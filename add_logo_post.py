#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Post-process all generated PDFs to add company logo in the header margin area.
Uses pypdf to merge logo overlay onto each page.
Header elements fit within 15mm top margin so they don't overlap content.
"""

import os, sys, io
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib import colors
from pypdf import PdfReader, PdfWriter

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
LOGO_PATH = os.path.join(ASSETS_DIR, "logo.jpeg")
TEMPLATES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "pdf", "templates")
PLAN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "pdf")

# Register Chinese font
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
FONT_DIR = "C:\\Windows\\Fonts"
pdfmetrics.registerFont(TTFont("SimSun", os.path.join(FONT_DIR, "simsun.ttc")))

COMPANY_NAME = "南京东南工业装备股份有限公司"

# Top margin = 15mm = 42.5 pts
# A4 page height = 841.89 pts
# Content area starts at y = 841.89 - 42.5 = 799.39
# Header must fit in y > 799.39 (within the top 15mm margin area)
# Logo: 25mm x 7mm, positioned 2mm from top → logo_top = 841.89, logo_bottom = 841.89 - 7*mm
LOGO_HEIGHT = 7*mm
LOGO_WIDTH = 25*mm
LOGO_FROM_TOP = 2.5*mm
COMPANY_NAME_FROM_TOP = 5.5*mm  # y for center of text
LINE_FROM_TOP = 11.5*mm  # y for separator line

def create_logo_overlay(page_w, page_h):
    """Create a PDF with just the header elements fitting within top 15mm margin."""
    buf = io.BytesIO()
    c = rl_canvas.Canvas(buf, pagesize=(page_w, page_h))
    
    # Logo - small, in top-left margin area
    if os.path.exists(LOGO_PATH):
        try:
            c.drawImage(LOGO_PATH, 
                       18*mm,  # x: 18mm from left
                       page_h - LOGO_FROM_TOP - LOGO_HEIGHT,  # y: bottom of logo
                       width=LOGO_WIDTH, height=LOGO_HEIGHT, 
                       preserveAspectRatio=True)
        except Exception as e:
            print(f"  [Logo Error] {e}")
    
    # Company name - tiny text on the right
    try:
        c.setFont("SimSun", 7)
    except:
        c.setFont("Helvetica", 7)
    c.setFillColor(colors.HexColor("#888888"))
    c.drawRightString(page_w - 18*mm, page_h - COMPANY_NAME_FROM_TOP, COMPANY_NAME)
    
    # Separator line - very thin, within margin
    c.setStrokeColor(colors.HexColor("#cccccc"))
    c.setLineWidth(0.3)
    c.line(18*mm, page_h - LINE_FROM_TOP, page_w - 18*mm, page_h - LINE_FROM_TOP)
    
    c.save()
    buf.seek(0)
    return buf

def add_logo_to_pdf(pdf_path):
    """Add logo overlay to every page of a PDF."""
    reader = PdfReader(pdf_path)
    writer = PdfWriter()
    
    if len(reader.pages) == 0:
        print(f"  Skipped (no pages): {pdf_path}")
        return
    
    page = reader.pages[0]
    page_w = float(page.mediabox.width)
    page_h = float(page.mediabox.height)
    
    overlay_buf = create_logo_overlay(page_w, page_h)
    overlay_reader = PdfReader(overlay_buf)
    overlay_page = overlay_reader.pages[0]
    
    for i in range(len(reader.pages)):
        page = reader.pages[i]
        page.merge_page(overlay_page, over=True)
        writer.add_page(page)
    
    with open(pdf_path, "wb") as f:
        writer.write(f)
    print(f"  OK: {os.path.basename(pdf_path)}")

def main():
    print("Adding logo header to all PDFs...")
    print("=" * 60)
    count = 0
    for fname in sorted(os.listdir(TEMPLATES_DIR)):
        if fname.endswith(".pdf"):
            try:
                add_logo_to_pdf(os.path.join(TEMPLATES_DIR, fname))
                count += 1
            except Exception as e:
                print(f"  FAIL: {fname}: {e}")
    
    plan_path = os.path.join(PLAN_DIR, "实施计划书.pdf")
    if os.path.exists(plan_path):
        try:
            add_logo_to_pdf(plan_path)
            count += 1
        except Exception as e:
            print(f"  FAIL: 实施计划书.pdf: {e}")
    
    print("=" * 60)
    print(f"Done! Processed {count} PDFs.")

if __name__ == "__main__":
    main()
