#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Logo utility - v2 with robust error handling and proper coordinate calculation.
"""

import os, sys
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4

LOGO_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "logo.jpeg")
COMPANY_NAME = "南京东南工业装备股份有限公司"

def add_logo_and_header(canvas, doc):
    """Draw logo and company name on every page header."""
    canvas.saveState()
    
    # Draw logo in top-left corner (15mm from left, 15mm from top of page)
    # A4 = 595.27 x 841.89 points
    # Page dimensions
    page_w, page_h = A4
    
    if os.path.exists(LOGO_PATH):
        logo_x = 18 * mm
        logo_y = page_h - 11 * mm  # 11mm from top, so logo sits entirely above the separator line at 22mm
        try:
            canvas.drawImage(LOGO_PATH, logo_x, logo_y - 10*mm, 
                           width=35*mm, height=10*mm, preserveAspectRatio=True, mask='auto')
        except Exception as e:
            # Print error to stderr
            print(f"[Logo Error] {e}", file=sys.stderr)
    else:
        print(f"[Logo Error] File not found: {LOGO_PATH}", file=sys.stderr)
    
    # Company name on the right side of header
    try:
        canvas.setFont("SimSun", 7.5)
    except:
        canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(colors.HexColor("#888888"))
    
    # Draw company name, right-aligned
    canvas.drawRightString(page_w - 18*mm, page_h - 16*mm, COMPANY_NAME)
    
    # Draw a separator line
    canvas.setStrokeColor(colors.HexColor("#cccccc"))
    canvas.setLineWidth(0.5)
    line_y = page_h - 22 * mm
    canvas.line(18*mm, line_y, page_w - 18*mm, line_y)
    
    # Footer - page number
    canvas.setFont("SimSun", 7)
    canvas.drawCentredString(page_w / 2, 12*mm, f"- {doc.page} -")
    
    canvas.restoreState()

def apply_logo(doc):
    """Apply logo to a SimpleDocTemplate."""
    doc.onFirstPage = add_logo_and_header
    doc.onLaterPages = add_logo_and_header
    return doc
