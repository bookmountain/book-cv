from pathlib import Path

from django.core.files import File
from django.db import migrations
from django.db.models import Max

COVER_DIR = Path(__file__).resolve().parent.parent / "seed_assets" / "book-covers"

NEW_BOOKS = [
    {
        "title": "The Algorithm Design Manual (3rd Edition)",
        "author": "Steven S. Skiena",
        "summary": (
            "The algorithms book I reach for when I want to know which technique fits a real problem, not just "
            "how to prove it. The war stories and the problem catalogue make it practical rather than academic."
        ),
        "takeaway": "Modelling the problem correctly matters more than knowing every algorithm by heart.",
        "cover_file": "algorithm-design-manual-3rd.jpg",
    },
    {
        "title": "Cracking the Coding Interview (6th Edition)",
        "author": "Gayle Laakmann McDowell",
        "summary": (
            "189 interview problems with worked solutions, plus a clear way to break down a question you have "
            "never seen before. Useful well beyond interviews for practising data structures under time pressure."
        ),
        "takeaway": "Talk through the brute force first, then optimise out loud.",
        "cover_file": "cracking-the-coding-interview-6th.jpg",
    },
]


def add_books(apps, _schema_editor):
    BookNote = apps.get_model("portfolio", "BookNote")
    next_order = (BookNote.objects.aggregate(Max("sort_order"))["sort_order__max"] or 0) + 1

    for payload in NEW_BOOKS:
        if BookNote.objects.filter(title=payload["title"]).exists():
            continue

        book = BookNote(
            title=payload["title"],
            author=payload["author"],
            summary=payload["summary"],
            takeaway=payload["takeaway"],
            sort_order=next_order,
        )
        cover_path = COVER_DIR / payload["cover_file"]
        if cover_path.exists():
            with cover_path.open("rb") as handle:
                book.cover.save(payload["cover_file"], File(handle), save=False)
        book.save()
        next_order += 1


def remove_books(apps, _schema_editor):
    BookNote = apps.get_model("portfolio", "BookNote")
    BookNote.objects.filter(title__in=[payload["title"] for payload in NEW_BOOKS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0010_project_impact_tier"),
    ]

    operations = [
        migrations.RunPython(add_books, remove_books),
    ]
