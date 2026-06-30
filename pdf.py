import markdown
from xhtml2pdf import pisa


def save_pdf(markdown_text: str, path: str) -> None:
    """Render a Markdown string to a PDF file at `path`."""
    # 1. Markdown text -> HTML. The "tables" extension makes the summary
    #    table render as a real table instead of raw pipes.
    html_body = markdown.markdown(markdown_text, extensions=["tables"])
    # 2. Wrap it with a little CSS so the PDF isn't ugly.
    html = f"""<html><head><meta charset="utf-8"><style>
      body {{ font-family: Helvetica, Arial, sans-serif; font-size: 11px; }}
      h1 {{ font-size: 20px; }}  h2 {{ font-size: 15px; }}
      table {{ border-collapse: collapse; width: 100%; }}
      th, td {{ border: 1px solid #999; padding: 4px; text-align: left; }}
    </style></head><body>{html_body}</body></html>"""
    # 3. HTML -> PDF, written to disk.
    with open(path, "wb") as f:
        pisa.CreatePDF(html, dest=f)
