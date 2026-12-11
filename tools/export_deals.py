"""Read-only export of deal history from the running MT5 terminal.

Sends no orders. Writes two CSV files with ticket and account numbers removed.
"""
import csv
import sys
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

import MetaTrader5 as mt5

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

if not mt5.initialize(timeout=15000):
    sys.exit(f"initialize failed: {mt5.last_error()}")
try:
    acc = mt5.account_info()
    is_demo = acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO
    start = datetime(2026, 12, 1, tzinfo=timezone.utc)
    stop = datetime.now(timezone.utc) + timedelta(days=1)
    deals = mt5.history_deals_get(start, stop) or ()
    open_positions = mt5.positions_get() or ()
    summary = {
        "demo": is_demo, "currency": acc.currency, "balance": acc.balance,
        "equity": acc.equity, "deals_total": len(deals),
        "open_positions": len(open_positions),
        "open_floating": round(sum(p.profit for p in open_positions), 2),
        "server_is_demo_named": "demo" in acc.server.lower() or "trial" in acc.server.lower(),
    }
finally:
    mt5.shutdown()

trade_types = {mt5.DEAL_TYPE_BUY: "buy", mt5.DEAL_TYPE_SELL: "sell"}
entries = {mt5.DEAL_ENTRY_IN: "in", mt5.DEAL_ENTRY_OUT: "out",
           mt5.DEAL_ENTRY_INOUT: "inout", mt5.DEAL_ENTRY_OUT_BY: "out_by"}
other = [d for d in deals if d.type not in trade_types]
fills = sorted((d for d in deals if d.type in trade_types), key=lambda d: d.time_msc)

ids = {}
def pid(position_id):
    return ids.setdefault(position_id, f"P{len(ids) + 1:03d}")

def ts(sec):
    return datetime.fromtimestamp(sec, timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

groups = defaultdict(list)
with open(out / "deals.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["position", "time_utc", "symbol", "side", "entry", "volume", "price",
                "profit", "commission", "swap", "fee", "magic", "comment"])
    for d in fills:
        groups[d.position_id].append(d)
        w.writerow([pid(d.position_id), ts(d.time), d.symbol, trade_types[d.type],
                    entries.get(d.entry, d.entry), d.volume, d.price, d.profit,
                    d.commission, d.swap, d.fee, d.magic, d.comment])

open_ids = {p.ticket for p in open_positions}
rows = []
for position_id, g in groups.items():
    vin = sum(d.volume for d in g if d.entry == mt5.DEAL_ENTRY_IN)
    vout = sum(d.volume for d in g if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY))
    first = g[0]
    closed = position_id not in open_ids and vout > 0 and abs(vin - vout) < 1e-9
    gross = sum(d.profit for d in g)
    costs = sum(d.commission + d.swap + d.fee for d in g)
    rows.append([pid(position_id), first.symbol, "long" if first.type == mt5.DEAL_TYPE_BUY else "short",
                 ts(first.time), ts(g[-1].time) if closed else "", round(vin, 4),
                 round(gross, 2), round(costs, 2), round(gross + costs, 2),
                 "closed" if closed else "open", first.magic])
rows.sort(key=lambda r: r[3])
with open(out / "positions.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["position", "symbol", "side", "opened_utc", "closed_utc", "volume",
                "gross_profit", "costs", "net_profit", "status", "magic"])
    w.writerows(rows)

closed = [r for r in rows if r[9] == "closed"]
summary.update({
    "fills": len(fills), "non_trade_deals": len(other),
    "non_trade_sum": round(sum(d.profit for d in other), 2),
    "positions": len(rows), "closed": len(closed),
    "wins": sum(r[8] > 0 for r in closed), "losses": sum(r[8] <= 0 for r in closed),
    "net_closed": round(sum(r[8] for r in closed), 2),
    "gross_closed": round(sum(r[6] for r in closed), 2),
    "costs_closed": round(sum(r[7] for r in closed), 2),
    "magics": sorted({r[10] for r in rows}),
    "first": rows[0][3] if rows else None, "last": max((r[4] for r in closed), default=None),
    "comments": sorted({d.comment for d in fills})[:15],
})
for k, v in summary.items():
    print(f"{k}: {v}")
