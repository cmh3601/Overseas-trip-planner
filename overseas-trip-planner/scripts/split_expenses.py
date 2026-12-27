#!/usr/bin/env python3
"""旅費分帳。讀 CSV，算出每人該付多少，以及誰要給誰多少錢。

CSV 欄位：日期,項目,幣別,金額,付款人,分攤
分攤寫「全部」，或用分號列出名字。金額只用數字和小數點，不用逗號。

用法：
  python3 split_expenses.py 帳目.csv --people 阿明,小華,小孩:0.5 \
      --rate JPY=0.2 --merge 小孩=阿明

內部用分數計算，沒有浮點數或精度誤差，只在最後取整。
"""
import argparse
import csv
import math
import re
import sys
import unicodedata
from fractions import Fraction

COLUMNS = ["日期", "項目", "幣別", "金額", "付款人", "分攤"]
EVERYONE = "全部"
NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)")
CURRENCY = re.compile(r"[A-Za-z]{3}")
LIMIT = 10 ** 12
# 不屬於 Unicode 控制字元類別，但畫面上同樣看不見的字元
INVISIBLE = re.compile("[\u034f\u115f\u1160\u17b4\u17b5\u180b-\u180f\u2800\u3164\ufe00-\ufe0f"
                       "\uffa0\U000e0100-\U000e01ef]")


class InputError(Exception):
    pass


class Once(argparse.Action):
    """同一個參數給兩次時報錯，避免後面的值默默蓋掉前面的。"""

    def __call__(self, parser, namespace, values, option_string=None):
        seen = namespace.__dict__.setdefault("_seen", set())
        if self.dest in seen:
            parser.error(f"{option_string} 只能給一次")
        seen.add(self.dest)
        setattr(namespace, self.dest, values)


def number(text, label):
    text = text.strip()
    # 12,50 可能是十二塊半，也可能是漏打一位的千分位，所以不猜
    if "," in text or "，" in text:
        raise InputError(f"{label}含有逗號，請改成只用小數點，例如 1234.5：{text}")
    if len(text) > 40 or not NUMBER.fullmatch(text):
        raise InputError(f"{label}不是數字，只能用 0 到 9 和小數點：{text[:40]}")
    value = Fraction(text)
    if abs(value) >= LIMIT:
        raise InputError(f"{label}大得不合理，請檢查：{text}")
    return value


def clean_name(text):
    """去掉看不見的字元。從聊天室或網頁複製的名字常夾帶零寬空白。

    清完沒有任何看得見的字就回傳空字串。
    """
    text = "".join(c for c in INVISIBLE.sub("", text)
                   if not unicodedata.category(c).startswith("C"))
    text = unicodedata.normalize("NFC", text).strip()
    return text if any(unicodedata.category(c)[0] in "LNSP" for c in text) else ""


def currency_code(text, label):
    code = text.strip()
    if not CURRENCY.fullmatch(code):
        raise InputError(f"{label}要用三個英文字母的幣別代碼，例如 TWD、JPY：「{text}」")
    return code.upper()


def pairs(items, label):
    result = {}
    for item in items:
        key, sep, value = item.partition("=")
        if not sep or not key.strip() or not value.strip():
            raise InputError(f"{label} 要寫成 名稱=值：{item}")
        if key.strip() in result:
            raise InputError(f"{label} 重複設定：{key.strip()}")
        result[key.strip()] = value.strip()
    return result


def parse_people(text):
    people = {}
    for part in text.replace("，", ",").split(","):
        name, colon, weight = part.replace("：", ":").partition(":")
        name = clean_name(name)
        if not name:
            raise InputError("--people 有空白的人名，請檢查逗號")
        if name == EVERYONE:
            raise InputError(f"「{EVERYONE}」是分攤欄的保留字，不能當人名")
        if re.search(r"[;；=|]", name):
            raise InputError(f"人名不能含有 ; = | 這些符號：{name}")
        if name.replace(".", "").isdigit():
            raise InputError(f"--people 出現純數字「{name}」。份數請用小數點，例如 小孩:0.5")
        if name in people:
            raise InputError(f"人名重複：{name}")
        people[name] = number(weight, f"{name} 的份數") if colon else Fraction(1)
        if people[name] <= 0:
            raise InputError(f"{name} 的份數要大於 0")
    return people


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        try:
            header = [(name or "").strip() for name in reader.fieldnames or []]
            repeated = sorted({n for n in header if n and header.count(n) > 1})
            if repeated:
                raise InputError("CSV 欄位名稱重複：" + "、".join(repeated))
            missing = [c for c in COLUMNS if c not in header]
            if missing:
                raise InputError("CSV 缺少欄位：" + "、".join(missing))
            # 多一欄常是資料錯位，例如 1,200 被拆成兩格
            if len(header) != len(COLUMNS):
                raise InputError("CSV 只能有這六欄：" + "、".join(COLUMNS))
            reader.fieldnames = header
            for row in reader:
                line = reader.line_num
                if None in row or any(row[c] is None for c in COLUMNS):
                    raise InputError(f"第 {line} 列欄位數不對，金額不要用千分位逗號")
                if any(row[c].strip() for c in COLUMNS):
                    yield line, {c: row[c].strip() for c in COLUMNS}
        except csv.Error as error:
            raise InputError(f"CSV 第 {reader.line_num} 列附近格式有誤，"
                             f"請檢查引號有沒有成對：{error}")


def to_units(value, decimals):
    """四捨五入成最小單位的整數，例如兩位小數時 1.5 變成 150。"""
    scaled = abs(value) * 10 ** decimals
    units = math.floor(scaled + Fraction(1, 2))
    return -units if value < 0 else units


def share_units(exact, decimals, total):
    """把每人的金額取到最小單位，加總剛好等於 total，也不會把應收變成應付。

    每人先無條件捨去，剩下的單位依小數部分由大到小各補一個。
    """
    scaled = {n: v * 10 ** decimals for n, v in exact.items()}
    units = {n: math.floor(v) for n, v in scaled.items()}
    order = sorted(exact, key=lambda n: (units[n] - scaled[n], n))
    for name in order[:total - sum(units.values())]:
        units[name] += 1
    return units


def money(units, decimals, trim=False):
    digits = f"{abs(units):0{decimals + 1}d}"
    whole, part = (digits[:-decimals], digits[-decimals:]) if decimals else (digits, "")
    if trim:
        part = part.rstrip("0")
    sign = "-" if units < 0 else ""
    return f"{sign}{int(whole):,}" + (f".{part}" if part else "")


def settle(balance):
    """金額最大的債務人先付給金額最大的債權人。"""
    debt = sorted(([-v, n] for n, v in balance.items() if v < 0), reverse=True)
    credit = sorted(([v, n] for n, v in balance.items() if v > 0), reverse=True)
    result = []
    while debt and credit:
        amount = min(debt[0][0], credit[0][0])
        result.append((debt[0][1], credit[0][1], amount))
        debt[0][0] -= amount
        credit[0][0] -= amount
        debt = sorted((d for d in debt if d[0] > 0), reverse=True)
        credit = sorted((c for c in credit if c[0] > 0), reverse=True)
    return result


def main():
    parser = argparse.ArgumentParser(description="旅費分帳")
    parser.add_argument("csv_file")
    parser.add_argument("--people", required=True, action=Once,
                        help="例如 阿明,小華,小孩:0.5")
    parser.add_argument("--rate", action="append", default=[], metavar="幣別=匯率",
                        help="一單位外幣等於多少結算幣別")
    parser.add_argument("--merge", action="append", default=[], metavar="小孩=家長",
                        help="把某人的帳併到另一人")
    parser.add_argument("--base", default="TWD", action=Once, help="結算幣別，預設 TWD")
    parser.add_argument("--decimals", type=int, default=0, action=Once,
                        help="結算金額小數位數（0 到 4），預設 0")
    args = parser.parse_args()
    if not 0 <= args.decimals <= 4:
        raise InputError("--decimals 要在 0 到 4 之間")

    people = parse_people(args.people)
    base = currency_code(args.base, "--base ")
    rates = {}
    for key, value in pairs(args.rate, "--rate").items():
        code = currency_code(key, "--rate ")
        if code in rates:
            raise InputError(f"--rate 重複設定：{key}")
        rates[code] = (number(value, f"{key} 匯率"), value)
    if any(rate <= 0 for rate, _ in rates.values()):
        raise InputError("匯率要大於 0")
    if base in rates and rates[base][0] != 1:
        raise InputError(f"{base} 是結算幣別，匯率只能是 1")
    rates[base] = (Fraction(1), "1")
    merge = {}
    for child, parent in pairs(args.merge, "--merge").items():
        if clean_name(child) in merge:
            raise InputError(f"--merge 重複設定：{child}")
        merge[clean_name(child)] = clean_name(parent)
    for child, parent in merge.items():
        if child not in people or parent not in people:
            raise InputError(f"--merge 的名字不在 --people 裡：{child}={parent}")
        if parent in merge:
            raise InputError(f"--merge 不能接續合併：{child}={parent}")

    paid = {n: Fraction(0) for n in people}
    owed = {n: Fraction(0) for n in people}
    total, count = Fraction(0), 0
    for line, row in read_rows(args.csv_file):
        currency = currency_code(row["幣別"], f"第 {line} 列的幣別")
        if currency not in rates:
            raise InputError(f"第 {line} 列的幣別「{row['幣別']}」沒有匯率，請加 --rate")
        payer = clean_name(row["付款人"])
        if payer not in people:
            raise InputError(f"第 {line} 列的付款人不在 --people 裡：{row['付款人']}")
        if clean_name(row["分攤"]) == EVERYONE:
            sharers = list(people)
        else:
            names = row["分攤"].replace("；", ";").split(";")
            sharers = [clean_name(n) for n in names]
        if "" in sharers:
            raise InputError(f"第 {line} 列的分攤名單有漏填的人，請檢查分號：「{row['分攤']}」")
        if any(n not in people for n in sharers):
            raise InputError(f"第 {line} 列的分攤名單有誤：{row['分攤']}")
        if len(set(sharers)) != len(sharers):
            raise InputError(f"第 {line} 列的分攤名單有重複的人：{row['分攤']}")
        amount = number(row["金額"], f"第 {line} 列的金額") * rates[currency][0]
        paid[payer] += amount
        weight = sum(people[n] for n in sharers)
        for name in sharers:
            owed[name] += amount * people[name] / weight
        total += amount
        count += 1
    if not count:
        raise InputError("CSV 沒有任何帳目")

    for child, parent in merge.items():
        paid[parent] += paid.pop(child)
        owed[parent] += owed.pop(child)

    balance = share_units({n: paid[n] - owed[n] for n in paid}, args.decimals, 0)
    detail = max(2, args.decimals)
    total_units = to_units(total, detail)
    paid = share_units(paid, detail, total_units)
    owed = share_units(owed, detail, total_units)

    print(f"共 {count} 筆，合計 {money(total_units, detail, trim=True)} {base}")
    used = [f"1 {k} = {text} {base}" for k, (_, text) in rates.items() if k != base]
    if used:
        print("匯率：" + "、".join(used))
    print("\n| 姓名 | 已付 | 應分攤 | 結算差額（取整） |")
    print("|---|---|---|---|")
    for name in paid:
        sign = "+" if balance[name] > 0 else ""
        print(f"| {name} | {money(paid[name], detail, trim=True)} "
              f"| {money(owed[name], detail, trim=True)} "
              f"| {sign}{money(balance[name], args.decimals)} |")
    print("\n結算（全團一起算，互相抵銷後的付款）：")
    transfers = settle(balance)
    if not transfers:
        print("- 不用互相付錢")
    for giver, receiver, amount in transfers:
        print(f"- {giver} 付給 {receiver} {money(amount, args.decimals)} {base}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (InputError, OSError, UnicodeDecodeError) as error:
        print(f"錯誤：{error}", file=sys.stderr)
        sys.exit(2)
