#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Swimlane diagram utility for procurement control process
Draws swimlane-style flowcharts using reportlab
"""

from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Flowable, Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

FONT_DIR = "C:\\Windows\\Fonts"
pdfmetrics.registerFont(TTFont("SimSun", os.path.join(FONT_DIR, "simsun.ttc")))
pdfmetrics.registerFont(TTFont("SimHei", os.path.join(FONT_DIR, "simhei.ttf")))

CELL_STYLE = ParagraphStyle("SC", fontName="SimSun", fontSize=7, leading=9, alignment=1)
CELL_STYLE_S = ParagraphStyle("SCS", fontName="SimSun", fontSize=6.5, leading=8.5, alignment=1)
LANE_STYLE = ParagraphStyle("LC", fontName="SimHei", fontSize=7.5, leading=10, alignment=1)

# Color palette for lanes
LANE_COLORS = [
    colors.HexColor("#E8F5E9"),  # 需求部门 - light green
    colors.HexColor("#E3F2FD"),  # 采购部 - light blue
    colors.HexColor("#FFF3E0"),  # 采购主管 - light orange
    colors.HexColor("#F3E5F5"),  # 质检部 - light purple
    colors.HexColor("#E0F7FA"),  # 仓储部 - light cyan
    colors.HexColor("#FFF8E1"),  # 财务部 - light amber
    colors.HexColor("#FBE9E7"),  # 综合管理部 - light deep orange
    colors.HexColor("#EFEBE9"),  # 总经理 - light brown
]
HEADER_COLOR = colors.HexColor("#37474F")
ARROW_COLOR = colors.HexColor("#546E7A")
BOX_STROKE = colors.HexColor("#455A64")


class Swimlane(Flowable):
    """Custom flowable to draw a swimlane diagram."""

    def __init__(self, title, lanes, steps, width=None, height=None):
        """
        lanes: list of (role_name, step_texts) where step_texts is a list of strings
        steps: list of dicts:
            {'lane': lane_index, 'text': str, 'connects_to': [(target_lane, target_step_idx), ...]}
        """
        Flowable.__init__(self)
        self._title = title
        self._lanes = lanes  # list of role names
        # steps organized by lane: list of list of step texts
        self._steps = steps  # list of {'lane':int, 'text':str, 'next':[(lane,idx),...] or None}
        self._width = width or 170 * mm
        self._height = height or None  # computed

        # Compute dimensions
        self._lane_label_width = 28 * mm
        self._num_lanes = len(lanes)
        self._max_steps = max(len(s) for s in self._steps_per_lane()) if self._steps_per_lane() else 1
        self._step_w = (self._width - self._lane_label_width - 8*mm) / max(self._max_steps, 1)
        self._step_h = 10 * mm
        self._lane_h = self._step_h + 6 * mm  # height per lane
        self._total_h = self._lane_h * self._num_lanes + 12 * mm  # + title area

    def _steps_per_lane(self):
        result = [[] for _ in range(self._num_lanes)]
        for s in self._steps:
            result[s['lane']].append(s)
        return result

    def wrap(self, availWidth, availHeight):
        self._width = min(self._width, availWidth)
        # Recalculate with actual width
        self._step_w = (self._width - self._lane_label_width - 8*mm) / max(self._max_steps, 1)
        self._total_h = self._lane_h * self._num_lanes + 14 * mm
        return (self._width, self._total_h)

    def draw(self):
        c = self.canv
        w = self._width
        h = self._total_h
        x0 = 0
        y0 = 0

        # Title bar
        c.setFillColor(HEADER_COLOR)
        c.roundRect(x0, h - 10*mm, w, 10*mm, 2*mm, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("SimHei", 9)
        c.drawCentredString(w / 2, h - 7.5*mm, self._title)

        # Lane labels (left column)
        lane_label_h = self._lane_h
        for i, lane_name in enumerate(self._lanes):
            lane_y = h - 10*mm - (i + 1) * lane_label_h
            c.setFillColor(LANE_COLORS[i % len(LANE_COLORS)])
            c.rect(x0, lane_y, self._lane_label_width, lane_label_h, fill=1, stroke=1)
            c.setStrokeColor(colors.HexColor("#B0BEC5"))
            c.setFillColor(colors.HexColor("#37474F"))
            c.setFont("SimHei", 7)
            # Draw lane name vertically if long, else centered
            text = lane_name
            if len(text) > 4:
                # Draw vertically
                for j, ch in enumerate(text):
                    c.drawString(4*mm, lane_y + lane_label_h - 3*mm - j*3*mm, ch)
            else:
                c.drawCentredString(self._lane_label_width / 2, lane_y + lane_label_h / 2 - 2.5*mm, text)

        # Steps in each lane
        steps_per_lane = self._steps_per_lane()
        self._step_coords = {}  # (lane_idx, step_idx) -> (x, y, w, h)

        for lane_idx, step_list in enumerate(steps_per_lane):
            lane_y = h - 10*mm - (lane_idx + 1) * lane_label_h
            num_steps = len(step_list)
            if num_steps == 0:
                continue
            available_w = w - self._lane_label_width - 4*mm
            step_total_w = available_w / num_steps
            step_w = step_total_w - 2*mm
            step_h = self._step_h

            for s_idx, step in enumerate(step_list):
                sx = self._lane_label_width + 2*mm + s_idx * step_total_w + 1*mm
                sy = lane_y + (lane_label_h - step_h) / 2

                # Draw step box
                c.setFillColor(colors.white)
                c.setStrokeColor(BOX_STROKE)
                c.setLineWidth(0.5)
                c.roundRect(sx, sy, step_w, step_h, 1.5*mm, fill=1, stroke=1)

                # Step number circle
                num_text = str(step.get('num', s_idx + 1))
                c.setFillColor(colors.HexColor("#1565C0"))
                c.circle(sx + 3*mm, sy + step_h - 3*mm, 2.2*mm, fill=1, stroke=0)
                c.setFillColor(colors.white)
                c.setFont("SimSun", 5)
                c.drawCentredString(sx + 3*mm, sy + step_h - 4*mm, num_text)

                # Step text
                c.setFillColor(colors.HexColor("#263238"))
                c.setFont("SimSun", 6)
                text = step['text']
                # Word wrap
                max_chars = int(step_w / 2.5)
                if len(text) > max_chars:
                    # Split into lines
                    lines = []
                    remaining = text
                    while remaining:
                        if len(remaining) <= max_chars:
                            lines.append(remaining)
                            break
                        # Try to break at a reasonable point
                        break_at = max_chars
                        lines.append(remaining[:break_at])
                        remaining = remaining[break_at:]
                    for li, line in enumerate(lines):
                        c.drawString(sx + 6*mm, sy + step_h - 3*mm - li * 3*mm, line)
                else:
                    c.drawCentredString(sx + step_w / 2, sy + step_h / 2 - 2.5*mm, text)

                self._step_coords[(lane_idx, s_idx)] = (sx, sy, step_w, step_h)

        # Draw connections (arrows between steps)
        c.setStrokeColor(ARROW_COLOR)
        c.setLineWidth(0.5)

        # Horizontal arrows within same lane
        for lane_idx, step_list in enumerate(steps_per_lane):
            for s_idx, step in enumerate(step_list):
                if s_idx < len(step_list) - 1:
                    # Arrow to next step in same lane
                    x1, y1, w1, h1 = self._step_coords[(lane_idx, s_idx)]
                    x2, y2, w2, h2 = self._step_coords[(lane_idx, s_idx + 1)]
                    # Draw arrow from right edge of step1 to left edge of step2
                    self._draw_arrow(c, x1 + w1, y1 + h1 / 2, x2, y2 + h2 / 2)

        # Cross-lane connections (from 'connects_to' in steps)
        for step in self._steps:
            if 'connects_to' in step:
                s_lane = step['lane']
                s_idx = self._get_step_index(s_lane, step)
                if s_idx is None:
                    continue
                x1, y1, w1, h1 = self._step_coords.get((s_lane, s_idx), (0, 0, 0, 0))
                if x1 == 0:
                    continue
                for t_lane, t_idx in step['connects_to']:
                    coord = self._step_coords.get((t_lane, t_idx))
                    if coord:
                        x2, y2, w2, h2 = coord
                        # Draw vertical arrow with bend
                        mid_x = (x1 + w1 / 2 + x2 + w2 / 2) / 2
                        if t_lane < s_lane:
                            # Arrow goes up
                            c.setLineWidth(0.5)
                            c.setStrokeColor(colors.HexColor("#E53935"))
                            c.line(x1 + w1 / 2, y1 + h1 / 2, x1 + w1 / 2, y2 + h2 / 2)
                            self._draw_arrow_head(c, x1 + w1 / 2, y2 + h2 / 2, 180)
                        else:
                            # Arrow goes down
                            c.setLineWidth(0.5)
                            c.setStrokeColor(colors.HexColor("#E53935"))
                            c.line(x1 + w1 / 2, y1 + h1 / 2, x1 + w1 / 2, y2 + h2 / 2)
                            self._draw_arrow_head(c, x1 + w1 / 2, y2 + h2 / 2, 0)

    def _get_step_index(self, lane, target_step):
        steps_in_lane = [s for s in self._steps if s['lane'] == lane]
        for i, s in enumerate(steps_in_lane):
            if s is target_step:
                return i
        return None

    def _draw_arrow(self, c, x1, y1, x2, y2):
        """Draw a horizontal arrow from (x1,y1) to (x2,y2)."""
        c.setLineWidth(0.5)
        c.line(x1, y1, x2, y2)
        self._draw_arrow_head(c, x2, y2, 0)

    def _draw_arrow_head(self, c, x, y, angle=0):
        """Draw a small arrowhead at (x,y)"""
        c.setLineWidth(0.5)
        s = 1.5 * mm
        c.saveState()
        c.setFillColor(ARROW_COLOR)
        p = c.beginPath()
        if angle == 0:
            p.moveTo(x, y)
            p.lineTo(x - s * 1.5, y - s)
            p.lineTo(x - s * 1.5, y + s)
            p.close()
        elif angle == 90:
            p.moveTo(x, y)
            p.lineTo(x - s, y + s * 1.5)
            p.lineTo(x + s, y + s * 1.5)
            p.close()
        elif angle == 270:
            p.moveTo(x, y)
            p.lineTo(x - s, y - s * 1.5)
            p.lineTo(x + s, y - s * 1.5)
            p.close()
        c.drawPath(p, fill=1, stroke=0)
        c.restoreState()


def make_swimlane(roles, steps_data, title="流程图"):
    """
    Helper to create a Swimlane flowable.

    roles: list of role name strings
    steps_data: list of dicts:
        { 'lane': int (index into roles), 'text': str,
          'next_same': bool (auto-connect to next step in same lane),
          'connects_to': [(lane_idx, step_num), ...] }
    """
    # Assign step numbers
    step_counts = [0] * len(roles)
    for sd in steps_data:
        step_counts[sd['lane']] += 1
        sd['num'] = step_counts[sd['lane']]

    return Swimlane(title, roles, steps_data)
