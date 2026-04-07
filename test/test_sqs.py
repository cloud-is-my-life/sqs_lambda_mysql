import json
import uuid
import boto3

# ── 설정 ──────────────────────────────────────────────
QUEUE_URL = "https://sqs.ap-northeast-2.amazonaws.com/156041424727/sqsql-queue"
REGION    = "ap-northeast-2"
# ──────────────────────────────────────────────────────

sqs = boto3.client("sqs", region_name=REGION)


def send_order(order: dict) -> dict:
    response = sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(order),
    )
    print(f"Sent MessageId: {response['MessageId']}  order_id: {order['order_id']}")
    return response


if __name__ == "__main__":
    sample_orders = [
        {
            "order_id": str(uuid.uuid4()),
            "user_id":  "user_001",
            "product":  "Mechanical Keyboard",
            "quantity": 1,
            "price":    129.99,
        },
        {
            "order_id": str(uuid.uuid4()),
            "user_id":  "user_002",
            "product":  "USB-C Hub",
            "quantity": 2,
            "price":    45.00,
        },
    ]

    for order in sample_orders:
        send_order(order)
