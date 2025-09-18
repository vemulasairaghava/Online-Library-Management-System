from supabase import create_client, Client
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)


def add_member(name, email):
    payload = {"name": name, "email": email}
    resp = sb.table("members").insert(payload).execute()
    return resp.data

def update_member(member_id, name=None, email=None):
    data = {}
    if name: data["name"] = name
    if email: data["email"] = email
    resp = sb.table("members").update(data).eq("member_id", member_id).execute()
    return resp.data

def delete_member(member_id):
    borrowed = sb.table("borrow_records").select("*").eq("member_id", member_id).is_("return_date", None).execute()
    if borrowed.data:
        return f"Cannot delete member {member_id}: books not returned."
    resp = sb.table("members").delete().eq("member_id", member_id).execute()
    return resp.data

def list_members():
    resp = sb.table("members").select("*").execute()
    return resp.data

# ------------------ BOOK FUNCTIONS ------------------
def add_book(title, author, category=None, stock=1):
    payload = {"title": title, "author": author, "category": category, "stock": stock}
    resp = sb.table("books").insert(payload).execute()
    return resp.data

def update_book_stock(book_id, stock):
    resp = sb.table("books").update({"stock": stock}).eq("book_id", book_id).execute()
    return resp.data

def delete_book(book_id):
    borrowed = sb.table("borrow_records").select("*").eq("book_id", book_id).is_("return_date", None).execute()
    if borrowed.data:
        return f"Cannot delete book {book_id}: it is currently borrowed."
    resp = sb.table("books").delete().eq("book_id", book_id).execute()
    return resp.data

def list_books():
    resp = sb.table("books").select("*").execute()
    return resp.data

def search_books(keyword):
    resp = sb.table("books").select("*").ilike("title", f"%{keyword}%").execute()
    return resp.data

# ------------------ BORROW / RETURN ------------------
def borrow_book(member_id, book_id):
    book = sb.table("books").select("*").eq("book_id", book_id).execute().data
    if not book:
        return "Book not found."
    if book[0]["stock"] <= 0:
        return "Book out of stock."
    sb.table("borrow_records").insert({"member_id": member_id, "book_id": book_id}).execute()
    sb.table("books").update({"stock": book[0]["stock"] - 1}).eq("book_id", book_id).execute()
    return "Book borrowed successfully."

def return_book(record_id):
    record = sb.table("borrow_records").select("*").eq("record_id", record_id).execute().data
    if not record or record[0]["return_date"]:
        return "Invalid record or already returned."
    sb.table("borrow_records").update({"return_date": datetime.now().isoformat()}).eq("record_id", record_id).execute()
    book_id = record[0]["book_id"]
    book = sb.table("books").select("*").eq("book_id", book_id).execute().data
    sb.table("books").update({"stock": book[0]["stock"] + 1}).eq("book_id", book_id).execute()
    return "Book returned successfully."

# ------------------ REPORTS ------------------
def borrowed_books_by_member(member_id):
    resp = sb.table("borrow_records").select("*, books(*)").eq("member_id", member_id).execute()
    return resp.data

def overdue_books():
    resp = sb.table("borrow_records").select("*, members(*), books(*)").is_("return_date", None).execute()
    overdue = []
    for r in resp.data:
        borrow_date = r["borrow_date"]
        if borrow_date and (datetime.now() - datetime.fromisoformat(borrow_date)).days > 14:
            overdue.append(r)
    return overdue

def most_borrowed_books(limit=5):
    resp = sb.table("borrow_records").select("book_id").execute()
    counts = {}
    for r in resp.data:
        counts[r["book_id"]] = counts.get(r["book_id"], 0) + 1
    sorted_books = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:limit]
    result = []
    for book_id, count in sorted_books:
        book = sb.table("books").select("*").eq("book_id", book_id).execute().data[0]
        result.append({"book": book, "borrow_count": count})
    return result
