"""Check repository links without interpreting examples from source datasets."""
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def test_relative_markdown_targets():
    folders = ["docs", "reports", "tools", "schemas"]
    pages = [ROOT / "README.md"]
    for folder in folders:
        pages.extend((ROOT / folder).rglob("*.md"))
    for page in pages:
        text = re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", "", page.read_text(encoding="utf8"), flags=re.S | re.M)
        for link in re.findall(r"\]\(([^\s)]+)\)", text):
            ref = urlsplit(link)
            if ref.scheme or not ref.path:
                continue
            target = (page.parent / unquote(ref.path)).resolve()
            assert target.is_relative_to(ROOT) and target.exists(), (page, link)
