<div align="center">

<a href="https://github.com/awesomedatwork/bot-reality-check">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Bot Reality Check: a trading bot on a demo account, every trade logged, losses included." src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Closed trades](https://img.shields.io/badge/closed_trades-23-0F9488?style=flat-square)](#-the-full-log)
[![Wins and losses](https://img.shields.io/badge/wins_·_losses-12_·_11-57606A?style=flat-square)](#-scoreboard)
[![Net after costs](https://img.shields.io/badge/net_after_costs-−46.27_USD-CF222E?style=flat-square)](#-scoreboard)
[![Account](https://img.shields.io/badge/account-DEMO-1F2328?style=flat-square)](#-what-this-does-not-show)
[![Updated](https://img.shields.io/badge/updated-2026--12--13-0F9488?style=flat-square)](#-scoreboard)

[![Follow @AwesomeDatWork](https://img.shields.io/badge/Follow-@AwesomeDatWork-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=AwesomeDatWork)

**[📊 Scoreboard](#-scoreboard)** &nbsp;·&nbsp;
**[🧾 Full log](#-the-full-log)** &nbsp;·&nbsp;
**[🔍 Check it yourself](#-check-it-yourself)** &nbsp;·&nbsp;
**[🚫 What this does not show](#-what-this-does-not-show)**

<sub>⭐ Star it if you want the next update. The log is refreshed with every batch of trades, whichever way they go.</sub>

</div>

---

## ⚡ What is this?

My feed is full of bots that "make thousands of dollars a day". So I built one, pointed it at a demo account, and I publish every trade it makes.

- 🧾 **Every position is here**, wins and losses, with fees and swap included
- 🤖 **The bot trades by itself** on an MT5 demo account at Exness; I do not pick or close trades by hand
- 🔍 **The export script is in this repo**, so the method can be read and repeated
- 📉 **So far it has lost money.** That is the point of publishing it

> [!WARNING]
> Demo account, small sample, short period. This is a record of what one bot did, not advice and not a strategy to copy. See [What this does not show](#-what-this-does-not-show).

---

## 📊 Scoreboard

Snapshot taken **2026-12-13 14:00 UTC**. Period: 2 to 11 December 2026 (no trades over the weekend). Account currency: USD. Starting balance: about 10,000 (demo money).

| | |
|---|---:|
| Closed positions | **23** |
| Wins · losses | **12 · 11** |
| Gross result on closed positions | −8.01 |
| Commission, swap and fees | −38.26 |
| **Net result on closed positions** | **−46.27** |
| Average winning position | +18.67 |
| Average losing position | −24.57 |
| Still open | 3 |
| Account balance | 9,950.36 |

### What the numbers say

- **More than half the trades won and the account still went down.** The average loss was larger than the average win.
- **Costs did most of the damage.** Before costs the bot was down 8.01. Commission, swap and fees took another 38.26, which is 83% of the net loss.
- **Ten days and 23 positions prove nothing** about whether the strategy works. They do show how far a real log sits from a screenshot of one good day.

### Snapshot history

Earlier snapshots stay here, so a number quoted from this repo can still be checked after the log moves on.

| Snapshot (UTC) | Closed | Wins · losses | Net after costs |
|---|---:|---:|---:|
| 2026-12-11 12:00 | 22 | 11 · 11 | −53.90 |
| 2026-12-13 14:00 | 23 | 12 · 11 | −46.27 |

---

## 🧾 The full log

One row per position, in the order they were opened. `net` is profit after commission, swap and fees. Times are UTC. Position numbers replace the broker's ticket numbers.

| # | Symbol | Side | Opened | Closed | Gross | Costs | Net | |
|---|---|---|---|---|---:|---:|---:|---|
| P001 | XALUSD | long | 12-02 06:00 | 12-02 11:34 | +17.13 | −4.00 | **+13.13** | 🟢 |
| P002 | HKDJPY | long | 12-02 13:30 | — | 0.00 | −1.60 | **−1.60** | ⏳ open |
| P003 | AMD | long | 12-02 15:59 | 12-02 16:24 | −23.05 | −0.54 | **−23.59** | 🔴 |
| P004 | JD | short | 12-02 16:00 | 12-03 12:20 | +51.98 | −6.16 | **+45.82** | 🟢 |
| P005 | ADBE | short | 12-02 16:29 | 12-02 19:54 | −22.30 | −0.99 | **−23.29** | 🔴 |
| P006 | JD | short | 12-02 16:30 | 12-03 12:21 | +16.56 | −2.14 | **+14.42** | 🟢 |
| P007 | XZNUSD | short | 12-03 11:15 | 12-03 13:17 | +2.14 | −0.40 | **+1.74** | 🟢 |
| P008 | NZDZAR | short | 12-03 12:45 | 12-08 22:10 | −26.94 | −3.25 | **−30.19** | 🔴 |
| P009 | HK50 | short | 12-03 13:30 | 12-04 14:42 | +18.16 | −1.31 | **+16.85** | 🟢 |
| P010 | HK50 | short | 12-03 13:45 | 12-04 14:32 | +8.65 | −0.63 | **+8.02** | 🟢 |
| P011 | JP225 | short | 12-04 14:45 | 12-07 14:30 | +42.35 | −0.32 | **+42.03** | 🟢 |
| P012 | C | short | 12-07 14:45 | 12-08 12:00 | −30.75 | −2.73 | **−33.48** | 🔴 |
| P013 | C | short | 12-07 15:00 | 12-08 12:00 | −14.30 | −1.09 | **−15.39** | 🔴 |
| P014 | BTCUSDT | long | 12-08 12:14 | 12-08 13:06 | −23.98 | −0.44 | **−24.42** | 🔴 |
| P015 | AMZN | long | 12-08 14:45 | 12-08 15:00 | −25.00 | −0.36 | **−25.36** | 🔴 |
| P016 | US500 | short | 12-08 15:15 | 12-10 17:58 | +40.77 | −0.20 | **+40.57** | 🟢 |
| P017 | BTCUSDT | long | 12-08 23:44 | 12-09 02:32 | −23.76 | −0.44 | **−24.20** | 🔴 |
| P018 | JP225 | short | 12-09 03:00 | 12-09 14:30 | −29.60 | −0.32 | **−29.92** | 🔴 |
| P019 | BABA | long | 12-09 14:45 | 12-09 19:05 | −26.40 | −3.96 | **−30.36** | 🔴 |
| P020 | BABA | long | 12-09 15:45 | 12-09 19:00 | −8.80 | −1.32 | **−10.12** | 🔴 |
| P021 | AUS200 | short | 12-09 19:15 | 12-11 01:55 | +12.33 | −0.22 | **+12.11** | 🟢 |
| P022 | ABBV | long | 12-10 17:59 | — | +17.40 | −0.23 | **+17.17** | ⏳ open |
| P023 | BTCUSDT | short | 12-11 02:15 | 12-11 10:02 | +14.84 | −0.44 | **+14.40** | 🟢 |
| P024 | XNGUSD | long | 12-11 10:45 | 12-11 11:53 | +10.83 | −3.50 | **+7.33** | 🟢 |
| P025 | XNGUSD | long | 12-11 13:30 | 12-11 14:02 | +11.13 | −3.50 | **+7.63** | 🟢 |
| P026 | NOKJPY | short | 12-11 14:30 | — | 0.00 | −18.75 | **−18.75** | ⏳ open |

Open positions show what has been realised so far (a partial take-profit, or the opening fee). They are not counted in the scoreboard.

Raw files: [`data/positions.csv`](data/positions.csv) (one row per position) and [`data/deals.csv`](data/deals.csv) (every fill, with the bot's own order comments).

---

## 🤖 How the bot trades

- It reads two timeframes, 15 minutes and 1 hour.
- It takes profit in two parts, 60% and then 40%.
- It writes down its reason for every entry.
- It scans a list of symbols (FX, indices, metals, US stocks, BTC) and sizes each position by itself.

The strategy code is not in this repo yet. The log comes first: if the results are bad, you should see that before anything else.

---

## 🔍 Check it yourself

[`tools/export_deals.py`](tools/export_deals.py) is the script that produced the CSV files. It connects to a running MetaTrader 5 terminal, reads the deal history, removes ticket and account numbers, and writes the two files. It sends no orders.

```bash
pip install MetaTrader5
python tools/export_deals.py data
```

Run it against your own terminal to get the same tables for your own bot.

---

## 🚫 What this does not show

- **Live results.** A demo account fills orders more kindly than a live one. Slippage and rejected orders are missing.
- **A long enough record.** Ten days cannot tell skill from luck in either direction.
- **A reason to copy anything.** Nothing here is advice. I would not run this bot with real money in its current state.
- **A backtest.** Backtests will be published separately and labelled as backtests.

---

## 👤 Who runs this

<a href="https://x.com/AwesomeDatWork"><img src="assets/avatar-round.png" alt="dat, @AwesomeDatWork" width="96" align="left"></a>

**dat** · [@AwesomeDatWork](https://x.com/AwesomeDatWork) · [YouTube](https://www.youtube.com/@AwesomeDatWork)

Engineer. Systematic infrastructure in quant and AI.
I post the results, good or bad.

<br clear="left"/>

## ⚖️ Licence and disclaimer

Code: MIT. Data and text: CC BY 4.0, with credit to **@AwesomeDatWork** and a link back. See [LICENSE](LICENSE). **Nothing here is financial advice.** Trading carries a risk of loss.

<sub>Independent project. Not affiliated with or endorsed by Exness, MetaQuotes or any company named here.</sub>

---

<div align="center">

[![Follow @AwesomeDatWork](https://img.shields.io/badge/Follow-@AwesomeDatWork-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=AwesomeDatWork) [![Star](https://img.shields.io/github/stars/awesomedatwork/bot-reality-check?style=flat-square&label=Star&logo=github)](https://github.com/awesomedatwork/bot-reality-check)

<sub>Made by <a href="https://x.com/AwesomeDatWork">@AwesomeDatWork</a> · a record, not advice</sub>

</div>
