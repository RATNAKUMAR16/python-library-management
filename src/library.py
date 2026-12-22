import argparse
import json
import os
from pathlib import Path


def load(path: Path) -> dict[str, dict[str, object]]:
    if not path.exists(): return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict): raise ValueError("catalog must be a JSON object")
    for book_id, book in data.items():
        if not isinstance(book_id, str) or not isinstance(book, dict) or set(book) != {"title", "checked_out"} or not isinstance(book["title"], str) or not isinstance(book["checked_out"], bool):
            raise ValueError("invalid catalog record")
    return data


def save(path: Path, books: dict[str, dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(books, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temp, path)


def add(books: dict[str, dict[str, object]], book_id: str, title: str) -> None:
    book_id, title = book_id.strip(), title.strip()
    if not book_id or not title: raise ValueError("book ID and title are required")
    if book_id in books: raise ValueError(f"book already exists: {book_id}")
    books[book_id] = {"title": title, "checked_out": False}


def set_checkout(books: dict[str, dict[str, object]], book_id: str, checked_out: bool) -> None:
    if book_id not in books: raise ValueError(f"unknown book: {book_id}")
    if books[book_id]["checked_out"] == checked_out:
        raise ValueError("book is already in the requested state")
    books[book_id]["checked_out"] = checked_out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("add", "list", "checkout", "return"))
    parser.add_argument("book_id", nargs="?")
    parser.add_argument("title", nargs="?")
    parser.add_argument("--file", type=Path, default=Path("library.json"))
    args = parser.parse_args()
    books = load(args.file)
    if args.action == "add":
        if args.book_id is None or args.title is None: parser.error("add requires book_id and title")
        add(books, args.book_id, args.title)
    elif args.action in ("checkout", "return"):
        if args.book_id is None: parser.error(f"{args.action} requires book_id")
        set_checkout(books, args.book_id, args.action == "checkout")
    else:
        for book_id, item in sorted(books.items()): print(f"{book_id}\t{item['title']}\t{'out' if item['checked_out'] else 'available'}")
        return
    save(args.file, books)

if __name__ == "__main__": main()
