from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_

from datetime import datetime

from database import get_db
from models import Product

import json
import base64

from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://pagination-one-delta.vercel.app",
                  "https://pagination-ktjj23haj-shreesquad.vercel.app"],

    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def encode_cursor(data):
    return base64.urlsafe_b64encode(
        json.dumps(data).encode()
    ).decode()


def decode_cursor(cursor):
    return json.loads(
        base64.urlsafe_b64decode(cursor.encode()).decode()
    )

@app.get("/health")
def health():
    return {
        "status": "ok",
        "cors_enabled": True
    }

@app.get("/products")
def get_products(
    limit: int = Query(20, le=100),
    category: str = None,
    cursor: str = None,
    db: Session = Depends(get_db)
):

    if cursor:

        cursor_data = decode_cursor(cursor)

        cursor_updated_at = datetime.fromisoformat(
            cursor_data["updated_at"]
        )

        cursor_id = cursor_data["id"]

        snapshot_time = datetime.fromisoformat(
            cursor_data["snapshot_time"]
        )

    else:

        snapshot_time = datetime.utcnow()

        cursor_updated_at = None
        cursor_id = None

    query = db.query(Product)

    # Snapshot consistency
    query = query.filter(
        Product.updated_at <= snapshot_time
    )

    # Category filter
    if category:
        query = query.filter(
            Product.category == category
        )

    # Cursor filtering
    if cursor:

        query = query.filter(
            or_(
                Product.updated_at < cursor_updated_at,
                and_(
                    Product.updated_at == cursor_updated_at,
                    Product.id < cursor_id
                )
            )
        )

    products = (
        query
        .order_by(
            Product.updated_at.desc(),
            Product.id.desc()
        )
        .limit(limit + 1)
        .all()
    )

    has_more = len(products) > limit

    if has_more:
        products = products[:limit]

    next_cursor = None

    if has_more:

        last_product = products[-1]

        next_cursor = encode_cursor(
            {
                "updated_at":
                    last_product.updated_at.isoformat(),

                "id":
                    last_product.id,

                "snapshot_time":
                    snapshot_time.isoformat()
            }
        )

    return {
        "count": len(products),
        "has_more": has_more,
        "next_cursor": next_cursor,
        "data": [
            {
                "id": p.id,
                "product_name": p.product_name,
                "category": p.category,
                "price": p.price,
                "created_at": p.created_at,
                "updated_at": p.updated_at
            }
            for p in products
        ]
    }
