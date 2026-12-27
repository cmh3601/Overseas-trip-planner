#!/usr/bin/env python3
"""列出旅程每天的日期與星期、旅客實歲、護照效期試算。

用法：
  python3 trip_dates.py --start 2027-07-28 --end 2027-08-08 \
      --birth 姊姊=2017-03-02 --passport 媽媽=2028-01-15 --passport-months 6

--passport-months 填查到的規定要剩幾個月，預設從回程日起算。
規定是從入境日起算時，加 --passport-from 入境日。
這裡只算日期，不代表符合入境資格。
"""
import argparse
import calendar
import sys
from datetime import date, timedelta

WEEK = "一二三四五六日"


class Once(argparse.Action):
    """同一個參數給兩次時報錯，避免後面的值默默蓋掉前面的。"""

    def __call__(self, parser, namespace, values, option_string=None):
        seen = namespace.__dict__.setdefault("_seen", set())
        if self.dest in seen:
            parser.error(f"{option_string} 只能給一次")
        seen.add(self.dest)
        setattr(namespace, self.dest, values)


def parse_date(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"日期要寫成 YYYY-MM-DD：{text}")


def parse_person(text):
    name, sep, value = text.partition("=")
    if not sep or not name.strip():
        raise argparse.ArgumentTypeError(f"要寫成 名字=YYYY-MM-DD：{text}")
    return name.strip(), parse_date(value.strip())


def age_on(birth, day):
    # 2 月 29 日出生者，平年到 3 月 1 日才加一歲
    return day.year - birth.year - ((day.month, day.day) < (birth.month, birth.day))


def add_months(day, months):
    index = day.month - 1 + months
    year, month = day.year + index // 12, index % 12 + 1
    return date(year, month, min(day.day, calendar.monthrange(year, month)[1]))


def unique(parser, items, label):
    names = [name for name, _ in items]
    for name in names:
        if names.count(name) > 1:
            parser.error(f"{label} 重複輸入：{name}")


def main():
    parser = argparse.ArgumentParser(description="旅程日期、實歲、護照效期試算")
    parser.add_argument("--start", type=parse_date, required=True, action=Once, help="出發日")
    parser.add_argument("--end", type=parse_date, required=True, action=Once, help="回程日")
    parser.add_argument("--birth", type=parse_person, action="append", default=[],
                        metavar="名字=生日")
    parser.add_argument("--passport", type=parse_person, action="append", default=[],
                        metavar="名字=護照到期日")
    parser.add_argument("--passport-months", type=int, action=Once,
                        help="查到的規定：護照要剩幾個月（0 到 24）")
    parser.add_argument("--passport-from", type=parse_date, action=Once,
                        help="效期從哪一天起算，預設回程日")
    args = parser.parse_args()

    if args.end < args.start:
        parser.error("回程日早於出發日")
    if (args.end - args.start).days > 366 or args.end.year > 2200:
        parser.error("日期範圍不合理，請檢查年份")
    if args.passport_from and not args.start <= args.passport_from <= args.end:
        parser.error("--passport-from 要在旅程日期之內")
    if args.passport_months is not None and not 0 <= args.passport_months <= 24:
        parser.error("--passport-months 要在 0 到 24 之間")
    unique(parser, args.birth, "--birth")
    unique(parser, args.passport, "--passport")
    for name, birth in args.birth:
        if birth > args.start:
            parser.error(f"{name} 的生日晚於出發日")

    days = (args.end - args.start).days + 1
    print(f"共 {days} 天 {days - 1} 夜（含機上或夜車過夜，飯店晚數另計）\n")
    print("| 天 | 日期 | 星期 |")
    print("|---|---|---|")
    for i in range(days):
        day = args.start + timedelta(days=i)
        print(f"| {i + 1} | {day.isoformat()} | {WEEK[day.weekday()]} |")

    if args.birth:
        print("\n旅行期間實歲：")
        for name, birth in args.birth:
            first, last = age_on(birth, args.start), age_on(birth, args.end)
            if first == last:
                print(f"- {name}：{first} 歲")
            else:
                print(f"- {name}：出發時 {first} 歲，途中滿 {last} 歲。"
                      "訂票訂房要分別確認以哪一天的年齡計價")

    if args.passport:
        months = args.passport_months
        base = args.passport_from or args.end
        need = add_months(base, 6 if months is None else months)
        rule = f"{base.isoformat()} 起算 {months} 個月"
        print("\n護照效期試算：")
        for name, expiry in args.passport:
            if expiry < args.end:
                status = "回程前就過期，必須換發"
            elif months is not None:
                status = (f"符合「{rule}」" if expiry >= need
                          else f"不足「{rule}」，需到 {need.isoformat()}")
            elif expiry < need:
                status = f"{base.isoformat()} 起算不到 6 個月，先查目的地與轉機國規定"
            else:
                status = f"{base.isoformat()} 起算滿 6 個月，仍要查目的地與轉機國規定"
            print(f"- {name}：{expiry.isoformat()} 到期，{status}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
