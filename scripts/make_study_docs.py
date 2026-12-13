"""Sunum konuşma metnini ve çalışma rehberini Word (.docx) ve PDF'e çevirir.

Girdi:  report/konusma_metni.md, report/projeyi_anlama_rehberi.md, report/konusma_<isim>.md (split_speakers.py)
Çıktı:  aynı adla .docx ve .pdf (report/ altında)

Biçim: Calibri 11, okunaklı başlıklar, kenarlıklı ve başlık satırı renkli tablolar, konuşma cümleleri
(Markdown'daki ">" satırları) sol çizgili ve hafif gri zeminli kutularda, sayfa numarası.
Gerekenler: pandoc, python-docx, LibreOffice (soffice).
Kullanım:  python scripts/make_study_docs.py
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_docx import fit_columns, set_cell_borders, shade  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "report"
FILES = ["konusma_metni", "projeyi_anlama_rehberi",
         "konusma_ceyda", "konusma_kubra", "konusma_neva", "konusma_hilal"]
FONT = "Calibri"
BLUE = (0x1F, 0x3A, 0x68)


def style_font(style, size, bold=None, italic=None, color=None):
    style.font.name = FONT
    style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), FONT)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    if bold is not None: style.font.bold = bold
    if italic is not None: style.font.italic = italic
    style.font.color.rgb = RGBColor(*(color or (0, 0, 0)))


def paragraph_border_and_shade(style):
    ppr = style.element.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    for k, v in (("w:val", "single"), ("w:sz", "24"), ("w:space", "8"), ("w:color", "2E75B6")):
        left.set(qn(k), v)
    bdr.append(left); ppr.append(bdr)
    shd = OxmlElement("w:shd")
    for k, v in (("w:val", "clear"), ("w:color", "auto"), ("w:fill", "F2F6FB")):
        shd.set(qn(k), v)
    ppr.append(shd)


def make_reference(path: Path) -> None:
    subprocess.run(["pandoc", "-o", str(path), "--print-default-data-file", "reference.docx"], check=True)
    doc = Document(str(path))
    st = {s.name: s for s in doc.styles}
    for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
        if name in st:
            style_font(st[name], 11)
            pf = st[name].paragraph_format
            pf.line_spacing = 1.15
            pf.space_after = Pt(5 if name != "Compact" else 2)
            pf.space_before = Pt(0)
    for name, size, before, after in (("Heading 1", 18, 0, 10), ("Heading 2", 14, 16, 6), ("Heading 3", 12, 10, 4)):
        style_font(st[name], size, bold=True, color=BLUE)
        pf = st[name].paragraph_format
        pf.space_before = Pt(before); pf.space_after = Pt(after); pf.keep_with_next = True
    if "Block Text" in st:
        style_font(st["Block Text"], 12)
        pf = st["Block Text"].paragraph_format
        pf.left_indent = Cm(0.6); pf.right_indent = Cm(0.2)
        pf.space_before = Pt(0); pf.space_after = Pt(0); pf.line_spacing = 1.25
        paragraph_border_and_shade(st["Block Text"])
    if "Hyperlink" in st:
        st["Hyperlink"].font.color.rgb = RGBColor(0x1F, 0x4E, 0x99)
    if "Verbatim Char" in st:
        style_font(st["Verbatim Char"], 10.5, color=(0x80, 0x20, 0x20))
        st["Verbatim Char"].font.name = "Consolas"
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.left_margin = sec.right_margin = Cm(2.2)
    sec.top_margin = sec.bottom_margin = Cm(2.0)
    doc.save(str(path))


def add_page_number(section) -> None:
    p = section.footer.paragraphs[0] if section.footer.paragraphs else section.footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for kind, text in (("begin", None), ("instr", " PAGE "), ("separate", None), ("text", "1"), ("end", None)):
        r = p.add_run(); r.font.size = Pt(9); r.font.name = FONT
        if kind == "instr":
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = text; r._r.append(it)
        elif kind == "text":
            r.text = text
        else:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); r._r.append(fc)


def postprocess(path: Path) -> None:
    doc = Document(str(path))
    sec = doc.sections[0]
    width = int((sec.page_width - sec.left_margin - sec.right_margin) / 635)  # EMU -> twip
    for t in doc.tables:
        set_cell_borders(t)
        fit_columns(t, width)
        for c in t.rows[0].cells:
            shade(c, "DCE6F2")
            for p in c.paragraphs:
                for r in p.runs:
                    r.bold = True
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    p.paragraph_format.space_after = Pt(1)
                    p.paragraph_format.line_spacing = 1.0
                    for r in p.runs:
                        r.font.size = Pt(10)
    # Tablodan hemen sonra gelen paragrafa biraz üst boşluk
    for t in doc.tables:
        nxt = t._tbl.getnext()
        if nxt is not None and nxt.tag == qn("w:p"):
            ppr = nxt.find(qn("w:pPr"))
            if ppr is None:
                ppr = OxmlElement("w:pPr"); nxt.insert(0, ppr)
            sp = OxmlElement("w:spacing"); sp.set(qn("w:before"), "160"); ppr.append(sp)
    # Ardışık konuşma kutusu paragrafları arasında küçük boşluk, son paragraftan sonra normal boşluk
    paras = doc.paragraphs
    for i, p in enumerate(paras):
        if p.style.name == "Block Text":
            nxt = paras[i + 1] if i + 1 < len(paras) else None
            if nxt is None or nxt.style.name != "Block Text":
                p.paragraph_format.space_after = Pt(8)
    add_page_number(sec)
    doc.save(str(path))


def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        ref = Path(td) / "ref.docx"
        make_reference(ref)
        for name in FILES:
            md, out = REPORT / f"{name}.md", REPORT / f"{name}.docx"
            subprocess.run(["pandoc", str(md), "-f", "markdown+pipe_tables-implicit_figures", "-t", "docx",
                            "--reference-doc", str(ref), "-o", str(out)], check=True)
            postprocess(out)
            subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(REPORT), str(out)],
                           check=True, capture_output=True)
            print("yazıldı:", out, out.with_suffix(".pdf"))


if __name__ == "__main__":
    main()
