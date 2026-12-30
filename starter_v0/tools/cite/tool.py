from __future__ import annotations

from dataclasses import fields
from typing import Any

from tools._shared import err

STYLES = {"apa", "bibtex"}


def make_citation(
    title: str = "",
    authors: str = "",
    year: int | str = "",
    url: str = "",
    style: str = "apa",
) -> dict[str, Any]:
    try:
        # Bước 1: làm sạch input
        title = str(title or "").strip()
        authors = str(authors or "").strip()
        year = str(year or "").strip()
        url = str(url or "").strip()
        style = str(style or "").strip().lower()

        # Bước 2: kiểm tra input
        if not title:
            raise ValueError("title is required")
        if style not in STYLES:
            raise ValueError(f"Invalid style. Please choose from: {', '.join(sorted(STYLES))}")
        if year and not year.isdigit():
            raise ValueError("year must be a number")

        # Bước 3: tạo trích dẫn
        if style == "bibtex":
            fields = [f"  title = {{{title}}}"]
            if authors:
                fields.append(f"  author = {{{authors}}}")
            if year:
                fields.append(f"  year = {{{year}}}")
            if url:
                fields.append(f"  url = {{{url}}}")
            last_name = authors.split(",")[0].strip().lower() if authors else "unknown"   # thiếu tác giả thì dùng từ gì?
            key = f"{last_name}{year}".replace(" ", "")
            citation = f"@misc{{{key},\n" + ",\n".join(fields) + "\n}"
        else:
            parts = []
            if authors:
                parts.append(authors)
            parts.append(f"({year or 'n.d.'}).")   # điền gì khi thiếu năm?
            parts.append(f"{title}.")
            if url:
                parts.append(url)
            citation = " ".join(parts)

        # Bước 4: trả kết quả
        return {"tool": "cite", "style": style, "citation": citation}
    except Exception as exc:
        return err("cite", exc)