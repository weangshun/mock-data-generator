#!/usr/bin/env python3
"""Generate mock JSON data for frontend debugging.

Usage:
    python3 mock.py users 20
    python3 mock.py orders 50 --seed 42 > orders.json

Same seed always produces the same data, so a bug report can
be reproduced exactly.
"""
import argparse
import json
import random
import sys

SURNAMES = ["王", "李", "张", "刘", "陈", "杨", "黄", "周", "吴", "徐"]
GIVEN = ["伟", "芳", "娜", "敏", "静", "磊", "洋", "艳", "勇", "杰", "涛", "明", "雪", "晨", "子涵"]
CITIES = ["北京", "上海", "济南", "烟台", "青岛", "杭州", "成都", "武汉"]
PRODUCTS = ["机械键盘", "显示器支架", "降噪耳机", "笔记本支架", "移动硬盘", "鼠标垫"]


def make_user(rng: random.Random, i: int) -> dict:
    name = rng.choice(SURNAMES) + rng.choice(GIVEN)
    return {
        "id": i + 1,
        "name": name,
        "email": f"user{i + 1}@example.com",
        "phone": f"138{rng.randint(10000000, 99999999)}",
        "city": rng.choice(CITIES),
        "status": rng.choice(["active", "active", "active", "disabled"]),
    }


def make_order(rng: random.Random, i: int) -> dict:
    return {
        "id": f"ORD{20260000 + i}",
        "userId": rng.randint(1, 100),
        "product": rng.choice(PRODUCTS),
        "amount": round(rng.uniform(29, 1999), 2),
        "status": rng.choice(["pending", "paid", "shipped", "done", "cancelled"]),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=["users", "orders"])
    parser.add_argument("count", type=int)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    maker = make_user if args.kind == "users" else make_order
    data = [maker(rng, i) for i in range(args.count)]
    json.dump(data, sys.stdout, ensure_ascii=False, indent=2)
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
