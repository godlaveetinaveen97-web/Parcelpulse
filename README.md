# ParcelPulse

**Stop missed deliveries before they fail.**

ParcelPulse is a small prototype for small sellers: it scores each order's
risk of a missed delivery *before* the courier leaves, explains why, and
suggests a nudge message for the risky ones.

## Why

A failed delivery costs everyone — the customer waits, the courier makes a
second trip, and the seller pays for returns and reshipping. Most misses are
predictable: the customer missed deliveries before, the address is unclear,
or nobody confirmed they will be home.

## How it works

1. Orders are stored in a SQLite table.
2. Each order gets a 0–100 miss-risk score from simple, explainable rules:
   past missed deliveries, unclear address, no availability confirmation,
   and cash on delivery.
3. High-risk orders get a "reply YES or pick a better time" nudge;
   medium-risk orders get a "keep your phone nearby" nudge;
   low-risk customers are left alone.
4. A SQL summary shows the seller how many orders need attention today.

## Run it

```bash
python3 parcelpulse.py
```

No installs needed — Python standard library and SQLite only.

## Next steps

- Learn the risk weights from real delivery history instead of setting them by hand
- Send nudges over WhatsApp/SMS
- A simple dashboard for the seller: today's risky orders first

---

Built by Naveen Godlaveeti, BTech CSE (AIML), Parul University.
Idea submitted to the India AI Fest 2027 AI Hackathon.
