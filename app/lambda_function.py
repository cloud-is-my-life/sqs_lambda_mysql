import json

from db import get_connection


def lambda_handler(event, context):
    records = event.get("Records", [])
    print(f"Processing {len(records)} record(s)")

    batch_item_failures = []

    conn = get_connection()
    for record in records:
        try:
            body = json.loads(record["body"])
            print(f"Inserting order: {body['order_id']}")
            with conn.cursor() as cursor:
                _insert_order(cursor, body)
            conn.commit()
        except Exception as e:
            conn.rollback()
            print(f"Failed messageId={record['messageId']}: {e}")
            batch_item_failures.append({"itemIdentifier": record["messageId"]})

    return {"batchItemFailures": batch_item_failures}


def _insert_order(cursor, order: dict) -> None:
    sql = """
        INSERT INTO orders (order_id, user_id, product, quantity, price, status)
        VALUES (%s, %s, %s, %s, %s, 'received')
    """
    cursor.execute(sql, (
        order["order_id"],
        order["user_id"],
        order["product"],
        order["quantity"],
        order["price"],
    ))
