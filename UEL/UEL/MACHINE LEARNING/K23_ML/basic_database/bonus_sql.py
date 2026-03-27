import sqlite3
import pandas as pd


def get_top_invoices(a, b, N):
    """
    (1) TOP N danh sách các Invoice có tổng trị giá từ a -> b, sắp xếp giảm dần
    """
    query = """
        SELECT InvoiceId, CustomerId, InvoiceDate, Total
        FROM Invoice
        WHERE Total BETWEEN ? AND ?
        ORDER BY Total DESC
        LIMIT ?;
    """
    with sqlite3.connect("../database/databases/Chinook_Sqlite.sqlite") as conn:
        df = pd.read_sql_query(query, conn, params=(a, b, N))
    return df


def get_top_customers_by_invoice_count(N):
    """
    (2) TOP N khách hàng có nhiều Invoice nhất
    """
    query = """
        SELECT c.CustomerId, 
               c.FirstName || ' ' || c.LastName AS CustomerName,
               COUNT(i.InvoiceId) AS InvoiceCount
        FROM Customer c
        JOIN Invoice i ON c.CustomerId = i.CustomerId
        GROUP BY c.CustomerId
        ORDER BY InvoiceCount DESC
        LIMIT ?;
    """
    with sqlite3.connect("../database/databases/Chinook_Sqlite.sqlite") as conn:
        df = pd.read_sql_query(query, conn, params=(N,))
    return df


def get_top_customers_by_invoice_value(N):
    """
    (3) TOP N khách hàng có tổng giá trị Invoice cao nhất
    """
    query = """
        SELECT c.CustomerId,
               c.FirstName || ' ' || c.LastName AS CustomerName,
               SUM(i.Total) AS TotalInvoiceValue
        FROM Customer c
        JOIN Invoice i ON c.CustomerId = i.CustomerId
        GROUP BY c.CustomerId
        ORDER BY TotalInvoiceValue DESC
        LIMIT ?;
    """
    with sqlite3.connect("../database/databases/Chinook_Sqlite.sqlite") as conn:
        df = pd.read_sql_query(query, conn, params=(N,))
    return df


# ============================
# Demo chạy thử
# ============================
if __name__ == "__main__":
    print("DB Init")

    print("\n(1) TOP 5 invoices có Total từ 5 đến 25:")
    print(get_top_invoices(5, 25, 5))

    print("\n(2) TOP 5 khách hàng có nhiều Invoice nhất:")
    print(get_top_customers_by_invoice_count(5))

    print("\n(3) TOP 5 khách hàng có tổng giá trị Invoice cao nhất:")
    print(get_top_customers_by_invoice_value(5))

    print("\nSQLite Connection closed")
