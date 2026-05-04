import asyncio
from typing import Dict, List
from datetime import datetime, timedelta

books: List[Dict] = [
    {"id": 1, "title": "Python Basics", "available": True},
    {"id": 2, "title": "Data Structures", "available": True}
]

borrowed_books: Dict[int, Dict] = {}

FINE_PER_DAY = 500


async def borrow_book(user_id: int, book_id: int) -> str:
    await asyncio.sleep(1)  # simulate delay

    for book in books:
        if book["id"] == book_id:
            if not book["available"]:
                return f"Book {book_id} is not available"

            due_date = datetime.now() + timedelta(days=7)

            book["available"] = False
            borrowed_books[user_id] = {
                "book_id": book_id,
                "due_date": due_date
            }

            return f"User {user_id} borrowed '{book['title']}' (Due: {due_date.date()})"

    return "Book not found"


async def return_book(user_id: int) -> str:
    await asyncio.sleep(1)

    if user_id not in borrowed_books:
        return "No book to return"

    record = borrowed_books[user_id]
    book_id = record["book_id"]
    due_date = record["due_date"]

    today = datetime.now()
    days_overdue = (today - due_date).days
    fine = max(0, days_overdue * FINE_PER_DAY)

    for book in books:
        if book["id"] == book_id:
            book["available"] = True

    del borrowed_books[user_id]

    return f"User {user_id} returned book (Fine: {fine})"

async def main():
    print("\n--- MULTIPLE USERS BORROWING ---")

    results = await asyncio.gather(
        borrow_book(101, 1),
        borrow_book(102, 2),
        borrow_book(103, 1)  
    )

    for r in results:
        print(r)

    print("\n--- RETURNING BOOK ---")
    result = await return_book(101)
    print(result)


asyncio.run(main())