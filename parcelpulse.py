"""ParcelPulse prototype.

Predicts which deliveries are likely to be missed, using simple,
explainable rules, and prints a nudge for each risky order.

Built with only Python's standard library + SQLite, so it runs anywhere:
    python3 parcelpulse.py
"""

import sqlite3

# Sample orders for a small seller. In a real version these rows would
# come from the seller's order system instead of being typed here.
# past_misses = how many earlier deliveries to this customer failed
# address_clear = 1 if the address has a landmark / house number, else 0
# customer_replied = 1 if the customer confirmed they will be available
ORDERS = [
    # order_id, customer, city, past_misses, address_clear, customer_replied, cod (cash on delivery)
    (101, "Asha",  "Vadodara", 0, 1, 1, 0),
    (102, "Rahul", "Surat",    2, 0, 0, 1),
    (103, "Meera", "Pune",     1, 1, 0, 1),
    (104, "Kiran", "Indore",   0, 0, 1, 0),
    (105, "Divya", "Vadodara", 3, 0, 0, 1),
    (106, "Arjun", "Ahmedabad", 0, 1, 1, 1),
]


def miss_risk(past_misses, address_clear, customer_replied, cod):
    """Return a 0-100 risk score and the reasons behind it.

    Every point comes from a reason a seller can understand and check.
    Later, these hand-set weights can be learned from real delivery data.
    """
    score = 0
    reasons = []

    if past_misses >= 2:
        score += 40
        reasons.append(f"{past_misses} past missed deliveries")
    elif past_misses == 1:
        score += 20
        reasons.append("1 past missed delivery")

    if not address_clear:
        score += 25
        reasons.append("address has no landmark/house number")

    if not customer_replied:
        score += 25
        reasons.append("customer has not confirmed availability")

    if cod:
        score += 10
        reasons.append("cash on delivery")

    return min(score, 100), reasons


def nudge(customer, score):
    """The message ParcelPulse would send before the courier leaves."""
    if score >= 60:
        return (f"Hi {customer}, your parcel arrives today. "
                "Please reply YES if you will be home, or pick a better time.")
    if score >= 30:
        return (f"Hi {customer}, your parcel is out for delivery today. "
                "Please keep your phone nearby.")
    return None  # low risk: no need to disturb the customer


def main():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE orders (order_id INTEGER, customer TEXT, city TEXT,"
        " past_misses INTEGER, address_clear INTEGER,"
        " customer_replied INTEGER, cod INTEGER)"
    )
    conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, ?)", ORDERS)

    print("ParcelPulse — today's delivery risk check\n")
    risky = 0
    for order_id, customer, city, past, clear, replied, cod in conn.execute(
        "SELECT * FROM orders ORDER BY order_id"
    ):
        score, reasons = miss_risk(past, clear, replied, cod)
        level = "HIGH" if score >= 60 else "MEDIUM" if score >= 30 else "LOW"
        print(f"Order {order_id} · {customer} ({city}) — risk {score}/100 [{level}]")
        if reasons:
            print(f"    why: {'; '.join(reasons)}")
        message = nudge(customer, score)
        if message:
            risky += 1
            print(f'    nudge: "{message}"')
        print()

    # One SQL summary a seller dashboard could show.
    total, cod_orders = conn.execute(
        "SELECT COUNT(*), SUM(cod) FROM orders"
    ).fetchone()
    print(f"Summary: {total} orders today, {cod_orders} cash-on-delivery, "
          f"{risky} need a nudge before dispatch.")


if __name__ == "__main__":
    main()
