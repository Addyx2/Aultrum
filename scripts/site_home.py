"""The homepage's HTML, for pages that borrow its head, header and footer.
Leaves out the stylesheets only the homepage's own sections need."""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
home = (SITE / "index.html").read_text(encoding="utf-8")
home = re.sub(r'<link rel="stylesheet" href="(?:/assets/(?:highlights|numbers|persona-section)\.css|https://fonts\.googleapis\.com/css2\?family=Newsreader[^"]*)">\n', "", home)
