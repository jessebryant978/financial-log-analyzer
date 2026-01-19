import random
from datetime import datetime, timedelta

EVENTS = [
    ("TRANSACTION_SUCCESS", "INFO"),
    ("TRANSACTION_FAILED", "ERROR"),
    ("REFUND_ISSUED", "INFO"),
    ("FRAUD_DETECTED", "WARNING"),
    ("BALANCE_UPDATE", "INFO"),
    ("API_TIMEOUT", "ERROR"),
]

CURRENCIES = ["EUR", "USD", "GBP"]
PAYMENT_METHODS = ["card", "paypal", "bank_transfer"]


def generate_log_line(timestamp: datetime) -> str:
    event, level = random.choice(EVENTS)
    base = f"{timestamp:%Y-%m-%d %H:%M:%S} {level} {event}"

    user_id = random.randint(1000, 5000)
    amount = round(random.uniform(5, 1500), 2)
    currency = random.choice(CURRENCIES)

    if event == "TRANSACTION_SUCCESS":
        return (
            f"{base} user_id={user_id} "
            f"amount={amount} currency={currency} "
            f"method={random.choice(PAYMENT_METHODS)}"
        )

    if event == "TRANSACTION_FAILED":
        return (
            f"{base} user_id={user_id} "
            f"amount={amount} currency={currency} "
            f"reason=insufficient_funds"
        )

    if event == "FRAUD_DETECTED":
        risk = round(random.uniform(0.7, 0.99), 2)
        return (
            f"{base} user_id={user_id} "
            f"amount={amount} currency={currency} "
            f"risk_score={risk}"
        )

    if event == "REFUND_ISSUED":
        return (
            f"{base} user_id={user_id} "
            f"amount={amount} currency={currency} "
            f"original_tx=tx_{random.randint(10000, 99999)}"
        )

    if event == "API_TIMEOUT":
        return (
            f"{base} service=payment_gateway "
            f"duration_ms={random.randint(1000, 7000)}"
        )

    return f"{base} user_id={user_id}"


def generate_logs(path: str, lines: int = 1000, seed: int | None = None):
    if seed is not None:
        random.seed(seed)

    current_time = datetime.now()

    with open(path, "w", encoding="utf-8") as f:
        for _ in range(lines):
            current_time += timedelta(seconds=random.randint(1, 5))
            f.write(generate_log_line(current_time) + "\n")