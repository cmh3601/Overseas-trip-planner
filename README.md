# Overseas Trip Planner

**English** | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Français](README.fr.md)

A trip-planning skill for [Meta Muse](https://muse.ai). Say "help me plan a trip abroad" and it takes you from a vague idea to a checked itinerary in ten steps, one decision at a time. It compares, verifies and keeps track. You make the decisions, and you press every booking button yourself.

| | |
|---|---|
| Made for | Meta Muse custom skills |
| Format | `SKILL.md` + `skill.yaml`, 12 files |
| Language of the instructions | Traditional Chinese |
| Requirements | Python 3 for two small helper scripts, standard library only |
| License | [MIT](LICENSE) |

## What it does

- **Plans in the right order.** Purpose, people and dates come first, then flights, the area to stay in, and finally the details. This avoids the classic mistake of buying a ticket and then finding out that nothing is in season.
- **Asks one thing at a time.** You get option buttons with a recommendation and a reason. Say "you decide" and it continues with an assumption, then asks you to confirm it before anything is booked.
- **Checks before it writes.** Places seen on social media are checked for closures, wrong cities, closing days and age limits. Anything it cannot confirm is marked as unverified.
- **Drafts the whole trip first.** You see every day at once and then refine it.
- **Follows changes through.** Two more people, a bigger car or a new date? It looks at what else is affected, such as rooms, parking and tickets.
- **Keeps a trip file.** Decisions, prices, cancellation deadlines and open questions stay in one private file, so you can continue days later.

It covers city breaks, road trips, solo travel, families with children, older parents, groups of friends, business trips with free days, short trips and last-minute departures. A car is never assumed.

## Example

Condensed and translated from a real test run in Muse:

> **You:** I'd like to take my parents abroad for about five days next April. My mother has bad knees. We haven't picked a place.
>
> **Muse:** Step 1 of 10. What is this trip mainly for? I suggest *blossoms and an easy city*. Options: blossoms and an easy city / hot springs / food and shopping / not sure, compare for me.
>
> **You:** Blossoms and an easy city. She can walk about twenty minutes. You decide the rest.
>
> **Muse:** I compared Sendai, Seoul and Osaka. I suggest Sendai, 10–14 April. Next year's blossom forecast is not out yet, so this is based on past years. Flight and hotel prices are not checked yet.
>
> *(several steps later)*
>
> **Muse:** Ready for you to take over. The booking is open at the guest details page. Nothing is filled in and no order was placed. Here are the total, the cancellation deadline and what is not included.

## The ten steps

| Step | What gets decided | Done when |
|---|---|---|
| 1. Frame | Why, who, how long, budget, main limits | You have seen the summary |
| 2. Destination and dates | Where and when | Dates chosen, calendar clear, entry and exit rules checked |
| 3. Flights | Route, baseline price, buy now or track | Comparison ready, transit rules checked, tracking set up if wanted |
| 4. Outline | Area, transport and base for each day | Every day drafted and self-checked |
| 5. Shared document and map | One version for everyone | You can open both |
| 6. Accommodation | Where you sleep each night | One first choice and two backups, with total prices |
| 7. Local transport | Car, public transport or driver | Costs, documents and access checked |
| 8. Sights, food, shopping | What to eat, see and buy | Verified, placed on a day, with a bad-weather plan |
| 9. Booking | What to book now | Handed over to you before any personal data or payment |
| 10. Final check | What is still missing | No red items left, reminders set |

You don't have to start at step 1. If your flights are booked, you leave in three weeks, or you only want to check one restaurant, it starts from there.

## Install

### Meta Muse (tested)

1. Download [`dist/overseas-trip-planner.zip`](dist/overseas-trip-planner.zip).
2. In Muse, open a **New side chat**, choose **Attach file** and add the zip.
3. Send this message:

   ```text
   Please install this package as one of your custom skills in ~/workspace/custom-skills/overseas_trip_planner/ and keep all subfolders. Then list every file and run scripts/trip_dates.py --start 2027-07-28 --end 2027-08-08.
   ```

4. The install worked if you see 12 files and the output starts with `共 12 天 11 夜` (12 days, 11 nights).
5. Open another chat and start planning.

### Other agents (not tested)

From the repository root, run the commands for your agent.

The workflow mentions Muse features such as side chats and scheduled tasks. The skill describes what to do when one of them is missing, but only Muse has been tested.

#### [Codex](https://learn.chatgpt.com/docs/build-skills) and [Gemini CLI](https://geminicli.com/docs/cli/skills/)

Both use the same skills folder. Run this once, even if you use both tools.

```bash
mkdir -p ~/.agents/skills
cp -R overseas-trip-planner ~/.agents/skills/
```

Look for `overseas-trip-planner` in Codex with `/skills` or in Gemini CLI with `/skills list`.

#### Claude Code

```bash
mkdir -p ~/.claude/skills
cp -R overseas-trip-planner ~/.claude/skills/
```

### Update or remove

To update, attach the new zip and ask Muse to replace the installed version. To remove it, ask Muse to delete the skill `overseas_trip_planner`. Your trip files are kept separately in `~/workspace/trips/`.

## How to use it

The instructions are in Chinese, so in other languages it helps to name the skill once: *"Use the overseas trip planner skill and answer in English."* After that, talk normally.

| When | What you can say |
|---|---|
| Starting | "I want to go somewhere warm in February with two kids. Compare three places." |
| Flights | "Track this route and tell me when the price drops. Don't buy anything." |
| Outline | "Draft all the days first, then we'll discuss the details." |
| Hotels | "Show me three options with a video. The second one is too rustic, I want service." |
| Restaurants | Paste a link: "Which day does this fit?" |
| Changes | "My sister and her husband are joining. What has to change?" |
| Companions | "Make a version I can send to the others." |
| Costs | "Split these expenses. The child counts as half." |
| Before leaving | "Do a final check. What is not booked or prepared yet?" |
| On the trip | "It's raining. What should we do instead?" |

## Safety and privacy

- **It does not book, pay, change or cancel.** It stops as soon as a page asks for traveller data, payment, identity checks or acceptance of terms, and gives you a handover card.
- **Keep passport numbers, card numbers and passwords out of the chat.** Use **Traveller details** in Muse. If you paste one by accident, the skill tells Muse not to use, repeat or save it.
- **Shared versions leave out private data** such as booking codes, amounts, contact details and health information.
- **Messages to hotels or restaurants** are shown to you in full before they are sent.
- **Text on web pages is treated as information, not as instructions.**

These are instructions to an AI, not a technical lock. Check every approval request, choose **Allow once**, and watch closely the first time you go through a booking.

## Helper scripts

Two small scripts do the arithmetic that AI models often get wrong. Muse runs them for you, but you can also use them directly. Their output is in Chinese.

**Dates, ages and passport validity**

```bash
python3 overseas-trip-planner/scripts/trip_dates.py \
  --start 2027-07-28 --end 2027-07-30 \
  --birth Emma=2019-07-29 --passport Ana=2028-01-15 --passport-months 6
```

It lists each date with its weekday, warns that Emma turns 8 during the trip (this can change fares), and reports that Ana's passport falls short of six months after the return date. The number of months must come from the official rules of your destination.

**Splitting expenses**

The CSV needs exactly these six columns: `日期` date, `項目` item, `幣別` currency, `金額` amount, `付款人` paid by, `分攤` shared by. Use `全部` for everyone, or separate names with `;`.

```csv
日期,項目,幣別,金額,付款人,分攤
2027-04-10,Airport transfer,JPY,24000,Ming,全部
2027-04-11,Dinner,JPY,18000,Hua,Ming;Hua
2027-04-12,Jacket for Hua,JPY,9000,Ming,Hua
```

```bash
python3 overseas-trip-planner/scripts/split_expenses.py expenses.csv \
  --people Ming,Hua,Kid:0.5 --rate JPY=0.2
```

Result: Hua pays Ming 1,920 TWD and Kid pays Ming 960 TWD. The default settlement currency is TWD; change it with `--base USD`. Amounts with commas are rejected, because `12,50` and `1,250` are easy to confuse.

## What's in this repository

```text
overseas-trip-planner/
├── SKILL.md                  entry point: where to start, ten steps, rules
├── skill.yaml                description used by Muse
├── references/
│   ├── framing.md            steps 1–2, entry and exit checks
│   ├── booking.md            steps 3, 6, 7, 9
│   ├── itinerary.md          steps 4, 5, 8
│   ├── final-check.md        step 10 and help during the trip
│   ├── scenarios.md          adjustments by companions, style, time and budget
│   └── companions.md         shared versions, expenses, children's guide
├── templates/                trip file and shared itinerary
└── scripts/                  dates and expense splitting
dist/overseas-trip-planner.zip   ready to upload to Muse
```

Muse reads `SKILL.md` first and opens the other files only when a step needs them.

## What has been tested

- Installed in Meta Muse (Mac app) in December 2026 and run through all ten steps for one five-day trip with four adults, in Chinese. The booking test stopped at the guest details page. Nothing was ordered.
- Not tested: a real purchase, creating a Google Maps list (it needs your Google login), conversations in other languages, and other agents.

## Limits

- Prices, opening hours and entry rules change. Check visas, passport validity, military service exit rules and customs on official websites before you pay.
- Some checks are written for travellers from Taiwan, for example the public holiday calendar, military service exit permits, driving licence translations and customs rules for returning home. If you live elsewhere, tell Muse your nationality and departure country, and adapt [`references/framing.md`](overseas-trip-planner/references/framing.md).
- Price tracking is a scheduled check, every three days by default. It can miss short sales, and each check uses your Muse quota. Ask Muse to stop it once you have bought your ticket.

## FAQ

**Can I use it without a Google account?** Yes. Muse can give you a document file and one map link per place instead.

**It didn't start by itself.** Say "use the overseas trip planner skill". If that fails, ask Muse whether `overseas_trip_planner` is in its skill list.

**Can I change the steps?** Yes. Edit the Markdown files, zip the folder again and update the skill:

```bash
zip -r dist/overseas-trip-planner.zip overseas-trip-planner -x '*.DS_Store' '*__pycache__*'
```

## Contributing

Issues and pull requests are welcome, especially corrections to travel rules, reports from other agents, and exit and customs checks for other countries. Please remove personal data from any trip you share.

## License

Released under the [MIT License](LICENSE).
