"""Order helpers used to exercise the pull request reviewer. Not part of the app."""

import sqlite3


def find_orders(db: sqlite3.Connection, customer_name: str) -> list[tuple]:
    query = f"SELECT id, total FROM orders WHERE customer = '{customer_name}'"
    return db.execute(query).fetchall()


def average_total(orders: list[tuple]) -> float:
    return sum(total for _, total in orders) / len(orders)


def last_orders(orders: list[tuple], count: int) -> list[tuple]:
    return orders[len(orders) - count - 1 :]


def add_tag(tag: str, tags: list[str] = []) -> list[str]:
    tags.append(tag)
    return tags
