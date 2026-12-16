"""Build index.html for the free BIR Toolkit page (technext.asia look).

Run: python build.py   (writes index.html next to this file)
Item data lives in ITEMS; a tool goes live by giving it a "file" (or "href").
"""
import html, pathlib

BOOK = "https://technext.odoo.com/appointment/2?utm_source=bir-toolkit&utm_medium=toolkit-page&utm_content="
SITE = "https://technext.asia/"
FACTS_AS_OF = "16 December 2026"

PACKS = [  # key, label, who
    ("accountant", "Accountant"),
    ("owner", "Owner"),
    ("finance", "Finance team"),
    ("seller", "Online seller"),
    ("firm", "Accounting firm"),
]

# no, slug, title, line, formats, for, packs, file
ITEMS = [
    ("05", "cas-sample-reports", "BIR CAS Sample Reports Pack",
     "Books of accounts, 2307, SLSP and SAWT, each annotated so you can see what the BIR looks for. Sample data only.",
     ["PDF"], "Accountants", ["accountant", "firm"], None),
    ("06", "2307-sawt-tie-out", "2307 vs SAWT Tie-out Workbook",
     "Match the certificates you received against your SAWT and see which ones are still missing, per customer.",
     ["Excel", "Sheets"], "Accountants", ["accountant", "firm"], None),
    ("01", "field-guide", "BIR E-Invoicing Field Guide",
     "Who is covered, common myths, 8 checks on your system and the questions to ask e-invoicing providers. 9 pages.",
     ["PDF"], "Owners, finance teams", ["owner", "seller"],
     "assets/files/01-technext-bir-e-invoicing-field-guide.pdf"),
    ("02", "coverage-self-check", "Coverage Self-Check",
     "A few yes or no questions. You get Likely covered, Likely exempt or Not sure, then confirm with your RDO in writing.",
     ["HTML"], "Owners, online sellers", ["owner", "seller"], None),
    ("10", "bir-terms", "BIR Terms in Plain English",
     "CAS, CBA, EIS, ESP, 2307, SLSP, SAWT and more, each explained in one or two plain sentences.",
     ["HTML", "PDF"], "Everyone", ["accountant", "firm"], None),
    ("03", "8-check-tracker", "8-Check Team Tracker",
     "One row per check, with an owner, a status and a due date, so the whole team can see what is left.",
     ["Excel", "Sheets"], "Finance teams", ["finance"], None),
    ("04", "master-data-clean-up", "Customer Master Data Clean-up",
     "Flags wrong TINs, missing branch codes, incomplete addresses and duplicate customers before they reach an invoice.",
     ["Excel", "Sheets"], "Finance staff", ["finance"], None),
    ("07", "month-end-close", "Month-End Close Checklist",
     "The close and lock steps in order, from bank reconciliation to locking the period.",
     ["PDF", "Sheets"], "Finance teams", ["accountant", "finance"], None),
    ("08", "marketplace-payout-recon", "Marketplace Payout Recon",
     "Reconcile Shopee, Lazada and TikTok Shop payouts: fees, vouchers and withheld tax against your sales.",
     ["Excel", "Sheets"], "Online sellers", ["seller"], None),
    ("09", "provider-quote-comparison", "Provider Quote Comparison",
     "Put up to 3 quotes side by side against the same 7 questions before you choose a provider.",
     ["Excel", "Sheets"], "Owners", ["owner"], None),
    ("11", "e-invoicing-in-3-minutes", "E-invoicing in 3 minutes",
     "Three short videos: what changes, who is covered and what to check first.",
     ["Video"], "Owners", ["owner"], None),
    ("12", "walkthrough-one-sale", "Walkthrough: one sale to BIR outputs",
     "About 8 minutes following one sale from the invoice to the books, the 2307 and the SLSP. Sample data.",
     ["Video"], "Finance teams", ["finance"], None),
    ("13", "masterclass", "Masterclass: BIR CAS and e-invoicing from one set of books",
     "A 30-minute recorded session with the slides to keep.",
     ["Video", "PDF"], "Finance teams, accounting firms", ["firm"], None),
    ("14", "accounting-firm-client-kit", "Accounting Firm Client Kit",
     "A briefing PDF, a ready client email and the self-check link, for firms to send to their clients.",
     ["PDF", "Email"], "Accounting firms", ["firm"], None),
]

ARROW = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>')
CAL = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true"><path d="M3 6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4H3z" fill="currentColor" '
       'fill-opacity=".2" stroke="none"/><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>')
DL = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
      'stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg>')
CHECK = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')

# one format icon per main format (bare line icons, no tiles)
FMT_ICON = {
    "PDF": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" fill="currentColor" fill-opacity=".2" stroke="none"/><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M16 13H8M16 17H8"/>',
    "Excel": '<rect x="3" y="3" width="18" height="18" rx="2" fill="currentColor" fill-opacity=".2" stroke="none"/><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18"/>',
    "HTML": '<rect x="2" y="4" width="20" height="16" rx="2" fill="currentColor" fill-opacity=".2" stroke="none"/><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m9 10-2 2 2 2M15 10l2 2-2 2"/>',
    "Video": '<rect x="2" y="5" width="20" height="14" rx="2" fill="currentColor" fill-opacity=".2" stroke="none"/><rect x="2" y="5" width="20" height="14" rx="2"/><path d="m10 9 5 3-5 3z"/>',
}


def ficon(fmt):
    body = FMT_ICON.get(fmt, FMT_ICON["PDF"])
    return ('<svg class="ic tk-fi" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')


def card(i, it):
    no, slug, title, line, fmts, who, packs, f = it
    e = html.escape
    tags = "".join(f'<li>{e(x)}</li>' for x in fmts)
    if f:
        status = '<span class="tk-st tk-st--ok">' + CHECK + 'Ready to download</span>'
        act = (f'<a class="btn btn-primary tk-get" href="{f}" download data-item="{no}-{slug}">'
               f'Download {e(fmts[0])} {DL}</a>')
    else:
        status = '<span class="tk-st">Coming soon</span>'
        act = ''
    return f'''
        <li class="tk-card{' tk-card--ready' if f else ''}" data-packs="{' '.join(packs)}" style="--i:{i}">
          <div class="tk-card-top">{ficon(fmts[0])}<span class="tk-no">{no}</span>{status}</div>
          <h3>{e(title)}</h3>
          <p>{e(line)}</p>
          <ul class="tk-tags" aria-label="Formats">{tags}</ul>
          <p class="tk-for"><span>For</span> {e(who)}</p>
          <div class="tk-card-act">{act}
            <a class="btn-link tk-talk" href="{BOOK}{no}-{slug}" target="_blank" rel="noopener" data-cta="toolkit_item_book">Talk to BIR Expert Adviser {ARROW}</a>
          </div>
        </li>'''


def build():
    e = html.escape
    ready = sum(1 for it in ITEMS if it[7])
    tabs = ['<button type="button" class="tk-tab" aria-pressed="true" data-pack="all">All 14</button>']
    for k, label in PACKS:
        n = sum(1 for it in ITEMS if k in it[6])
        tabs.append(f'<button type="button" class="tk-tab" aria-pressed="false" data-pack="{k}">{e(label)} <span>{n}</span></button>')
    order = sorted(ITEMS, key=lambda it: it[7] is None)  # ready tools first, then plan order
    cards = "".join(card(i, it) for i, it in enumerate(order))

    page = TEMPLATE
    for k, v in {
        "{{BOOK}}": BOOK, "{{SITE}}": SITE, "{{ARROW}}": ARROW, "{{CAL}}": CAL, "{{DL}}": DL, "{{CHECK}}": CHECK,
        "{{TABS}}": "\n          ".join(tabs), "{{CARDS}}": cards, "{{READY}}": str(ready),
        "{{FACTS}}": FACTS_AS_OF, "{{PDF_ICON}}": ficon("PDF"), "{{XLS_ICON}}": ficon("Excel"),
        "{{HTML_ICON}}": ficon("HTML"), "{{VID_ICON}}": ficon("Video"),
    }.items():
        page = page.replace(k, v)
    assert "{{" not in page, page[page.find("{{"):page.find("{{") + 40]
    out = pathlib.Path(__file__).with_name("index.html")
    out.write_text(page, encoding="utf-8")
    print("wrote", out, len(page), "bytes,", len(ITEMS), "items,", ready, "ready")


TEMPLATE = pathlib.Path(__file__).with_name("template.html").read_text(encoding="utf-8")

if __name__ == "__main__":
    build()
