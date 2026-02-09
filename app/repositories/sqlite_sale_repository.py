import sqlite3
from typing import List, Optional

from app.models.sale import Sale, PaymentMethod, SaleStatus
from app.exceptions.sale_exceptions import SaleNotFoundError


class SQLiteSaleRepository:
    def __init__(self, db_path: str = "sales.db") -> None:
        self._db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS sales (
                    sale_id TEXT PRIMARY KEY,
                    customer_name TEXT NOT NULL,
                    tickets INTEGER NOT NULL,
                    total_amount REAL NOT NULL,
                    payment_method TEXT NOT NULL,
                    status TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def add(self, sale: Sale) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO sales (sale_id, customer_name, tickets, total_amount, payment_method, status)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(sale_id) DO UPDATE SET
                    customer_name=excluded.customer_name,
                    tickets=excluded.tickets,
                    total_amount=excluded.total_amount,
                    payment_method=excluded.payment_method,
                    status=excluded.status
                """,
                (
                    sale.sale_id,
                    sale.customer_name,
                    sale.tickets,
                    sale.total_amount,
                    sale.payment_method.value,
                    sale.status.value,
                ),
            )
            conn.commit()

    def get(self, sale_id: str) -> Sale:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT sale_id, customer_name, tickets, total_amount, payment_method, status FROM sales WHERE sale_id=?",
                (sale_id,),
            ).fetchone()

        if row is None:
            raise SaleNotFoundError(f"Sale '{sale_id}' not found.")

        return Sale(
            sale_id=row["sale_id"],
            customer_name=row["customer_name"],
            tickets=int(row["tickets"]),
            total_amount=float(row["total_amount"]),
            payment_method=PaymentMethod(row["payment_method"]),
            status=SaleStatus(row["status"]),
        )

    def list_all(self) -> List[Sale]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT sale_id, customer_name, tickets, total_amount, payment_method, status FROM sales"
            ).fetchall()

        return [
            Sale(
                sale_id=r["sale_id"],
                customer_name=r["customer_name"],
                tickets=int(r["tickets"]),
                total_amount=float(r["total_amount"]),
                payment_method=PaymentMethod(r["payment_method"]),
                status=SaleStatus(r["status"]),
            )
            for r in rows
        ]