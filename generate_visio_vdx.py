#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
生成 Visio VDX 格式泳道流程图文件。
可直接用 Microsoft Visio 打开编辑。

用法:
  python generate_visio_vdx.py <input.json> [output.vdx]

JSON 数据格式同泳道编辑器:
{
  "title": "流程标题",
  "lanes": ["角色1", "角色2", ...],
  "rowLabels": ["行1", "行2", ...],
  "steps": [
    {"id": "s0", "lane": 0, "row": 0, "text": "步骤内容"},
    ...
  ],
  "connections": [
    {"from": "s0", "to": "s1"},
    ...
  ]
}
"""

import json, sys, os, uuid
from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom import minidom

# ---- 布局常量 ----
LANE_H = 40       # 每行高度 (mm)
LANE_W = 80       # 每列宽度 (mm)
HEADER_H = 12     # 顶部标题行高度
LABEL_W = 25      # 左侧标签列宽
STEP_W = 50       # 步骤卡片宽度
STEP_H = 18       # 步骤卡片高度
TITLE_H = 10      # 标题区高度
MARGIN = 5        # 边距
FONT_SIZE = 9     # 字号(pt)
FONT_NAME = "SimSun"

LANE_COLORS = [
    "#E8F5E9", "#E3F2FD", "#FFF3E0", "#F3E5F5", "#E0F7FA",
    "#FFF8E1", "#FBE9E7", "#EFEBE9", "#F1F8E9", "#FCE4EC"
]

HEADER_BG = "#37474F"
HEADER_FG = "#FFFFFF"
CORNER_BG = "#455A64"
BORDER_COLOR = "#90A4AE"
NUM_BG = "#1565C0"
NUM_FG = "#FFFFFF"
ARROW_COLOR = "#E53935"
ARROW_SAME = "#546E7A"


def mm_to_in(mm_val):
    """毫米转英寸 (Visio 使用英寸)"""
    return mm_val / 25.4


def to_visio_id(step_id):
    """步骤ID映射为 Visio shape ID（纯数字）"""
    return int(hash(step_id) % 100000 + 1000)


def prettify_xml(elem):
    """格式化 XML 输出"""
    rough = tostring(elem, encoding='unicode')
    dom = minidom.parseString(rough.encode('utf-8'))
    return dom.toprettyxml(indent="  ", encoding='utf-8').decode('utf-8')


def hex_to_rgb(hex_str):
    """#RRGGBB -> (R,G,B)"""
    h = hex_str.lstrip('#')
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def generate_vdx(data, output_path):
    """生成 VDX 文件"""
    lanes = data.get("lanes", [])
    row_labels = data.get("rowLabels", ["步骤"])
    steps = data.get("steps", [])
    connections = data.get("connections", [])
    title = data.get("title", "泳道流程图")

    num_lanes = len(lanes)
    num_rows = len(row_labels)

    # 页面尺寸计算
    total_w = LABEL_W + num_lanes * LANE_W + MARGIN * 2
    total_h = TITLE_H + HEADER_H + num_rows * LANE_H + MARGIN * 2

    page_w = mm_to_in(total_w)
    page_h = mm_to_in(total_h)

    # ---- 构建 VDX XML ----
    ns = "http://schemas.microsoft.com/visio/2003/core"
    vdx = Element("VisioDocument", xmlns=ns)

    # DocumentProperties
    dp = SubElement(vdx, "DocumentProperties")
    SubElement(dp, "Title").text = title
    SubElement(dp, "Creator").text = "Swimlane Editor"

    # Pages
    pages = SubElement(vdx, "Pages")
    page = SubElement(pages, "Page", ID="0", Name="Page-1")

    # PageSheet
    ps = SubElement(page, "PageSheet")
    pp = SubElement(ps, "PageProps")
    SubElement(pp, "PageWidth").text = f"{page_w:.3f} in."
    SubElement(pp, "PageHeight").text = f"{page_h:.3f} in."
    SubElement(pp, "PageScale").text = "1"
    SubElement(pp, "DrawingScale").text = "1 in. = 1 in."
    # 栅格
    SubElement(pp, "DrawingSizeType").text = "3"
    SubElement(pp, "PageLineJumpDirX").text = "0"
    SubElement(pp, "PageLineJumpDirY").text = "0"

    # Shapes
    shapes = SubElement(page, "Shapes")

    def add_rect(shape_id, name, x, y, w, h, fill_color, text="",
                 font_size=FONT_SIZE, font_color="#000000",
                 line_color="#000000", line_width="0.02", corner=False):
        """添加矩形形状"""
        s = SubElement(shapes, "Shape", ID=str(shape_id), NameU=name, Name=name)
        SubElement(s, "Text").text = text

        # 样式
        fill_r, fill_g, fill_b = hex_to_rgb(fill_color)
        text_r, text_g, text_b = hex_to_rgb(font_color)
        line_r, line_g, line_b = hex_to_rgb(line_color)

        # XForm
        xf = SubElement(s, "XForm")
        SubElement(xf, "PinX").text = f"{mm_to_in(x + w/2):.4f} in."
        SubElement(xf, "PinY").text = f"{mm_to_in(total_h - y - h/2):.4f} in."
        SubElement(xf, "Width").text = f"{mm_to_in(w):.4f} in."
        SubElement(xf, "Height").text = f"{mm_to_in(h):.4f} in."
        SubElement(xf, "LocPinX").text = f"Width*0.5"
        SubElement(xf, "LocPinY").text = f"Height*0.5"
        SubElement(xf, "Angle").text = "0"

        # FillFormat
        ff = SubElement(s, "FillFormat")
        SubElement(ff, "FillForegnd").text = f"RGB({fill_r:03d},{fill_g:03d},{fill_b:03d})"
        SubElement(ff, "FillBkgnd").text = f"RGB(255,255,255)"
        SubElement(ff, "FillPattern").text = "1"

        # LineFormat
        lf = SubElement(s, "LineFormat")
        SubElement(lf, "LineColor").text = f"RGB({line_r:03d},{line_g:03d},{line_b:03d})"
        SubElement(lf, "LineWeight").text = f"{line_width} in."
        SubElement(lf, "LinePattern").text = "1"

        # Char (font)
        if text:
            c = SubElement(s, "Char", IX="0")
            SubElement(c, "Size").text = f"{font_size:.2f} pt"
            SubElement(c, "Font").text = FONT_NAME
            SubElement(c, "Color").text = f"RGB({text_r:03d},{text_g:03d},{text_b:03d})"
            SubElement(c, "HorizontalAlign").text = "1"  # Center
            SubElement(c, "VerticalAlign").text = "1"    # Middle

        # Geometry
        if corner:
            # rounded rect
            geo = SubElement(s, "Geometry", IX="0")
            SubElement(geo, "MoveTo", IX="1").text = f"Width*0,Height*0"
            SubElement(geo, "LineTo", IX="2").text = f"Width*1,Height*0"
            SubElement(geo, "LineTo", IX="3").text = f"Width*1,Height*1"
            SubElement(geo, "LineTo", IX="4").text = f"Width*0,Height*1"
            SubElement(geo, "LineTo", IX="5").text = f"Width*0,Height*0"
        else:
            geo = SubElement(s, "Geometry", IX="0")
            SubElement(geo, "MoveTo", IX="1").text = f"Width*0,Height*0"
            SubElement(geo, "LineTo", IX="2").text = f"Width*1,Height*0"
            SubElement(geo, "LineTo", IX="3").text = f"Width*1,Height*1"
            SubElement(geo, "LineTo", IX="4").text = f"Width*0,Height*1"
            SubElement(geo, "LineTo", IX="5").text = f"Width*0,Height*0"

        return s

    def add_connector(shape_id, name, from_id, to_id, color="#E53935", dash=False):
        """添加连接线"""
        s = SubElement(shapes, "Shape", ID=str(shape_id), NameU=name, Name=name)

        # 设置为 connector
        SubElement(s, "Text").text = ""

        # XForm (dummy - routing uses BeginX/BeginY/EndX/EndY)
        xf = SubElement(s, "XForm")
        SubElement(xf, "PinX").text = "0 in."
        SubElement(xf, "PinY").text = "0 in."
        SubElement(xf, "Width").text = "0 in."
        SubElement(xf, "Height").text = "0 in."
        SubElement(xf, "LocPinX").text = "Width*0"
        SubElement(xf, "LocPinY").text = "Height*0"
        SubElement(xf, "Angle").text = "0"

        # 1-D shape (connector)
        SubElement(s, "XForm1D")
        # 连接线样式
        line_r, line_g, line_b = hex_to_rgb(color)
        lf = SubElement(s, "LineFormat")
        SubElement(lf, "LineColor").text = f"RGB({line_r:03d},{line_g:03d},{line_b:03d})"
        SubElement(lf, "LineWeight").text = "0.02 in."
        SubElement(lf, "LinePattern").text = "2" if dash else "1"
        # 箭头
        SubElement(lf, "BeginArrow").text = "0"
        SubElement(lf, "EndArrow").text = "1"  # 箭头在终点

        # 不填充
        ff = SubElement(s, "FillFormat")
        SubElement(ff, "FillPattern").text = "0"

        return s

    # ---- 1. 标题行 ----
    add_rect(1, "Title", MARGIN, MARGIN, total_w - MARGIN * 2, TITLE_H,
             HEADER_BG, text=title, font_color=HEADER_FG,
             line_color=HEADER_BG, font_size=11)

    title_y = MARGIN + TITLE_H

    # ---- 2. 列标题（泳道名称） ----
    # 左上角
    add_rect(2, "Corner", MARGIN, title_y, LABEL_W, HEADER_H,
             CORNER_BG, text="角色 \\ 步骤", font_color=HEADER_FG,
             font_size=7, line_color=CORNER_BG)

    shape_id = 3
    for li, lname in enumerate(lanes):
        x = MARGIN + LABEL_W + li * LANE_W
        c = LANE_COLORS[li % len(LANE_COLORS)]
        add_rect(shape_id, f"LaneHeader_{li}", x, title_y, LANE_W, HEADER_H,
                 HEADER_BG, text=lname, font_color=HEADER_FG,
                 font_size=FONT_SIZE, line_color=HEADER_BG)
        shape_id += 1

    body_y = title_y + HEADER_H

    # ---- 3. 每行 ----
    # row -> step_ids at each (lane,row)
    # Build grid: (lane, row) -> [step_ids]
    grid = {}
    for st in steps:
        key = (st["lane"], st["row"])
        if key not in grid:
            grid[key] = []
        grid[key].append(st["id"])

    # Map step id to shape id
    step_shape_ids = {}

    for ri in range(num_rows):
        row_y = body_y + ri * LANE_H

        # 左侧行标签
        add_rect(shape_id, f"RowLabel_{ri}", MARGIN, row_y, LABEL_W, LANE_H,
                 "#ECEFF1", text=row_labels[ri],
                 font_color="#37474F", font_size=FONT_SIZE, line_color=BORDER_COLOR)
        shape_id += 1

        for li in range(num_lanes):
            x = MARGIN + LABEL_W + li * LANE_W
            lane_color = LANE_COLORS[li % len(LANE_COLORS)]

            # 背景单元格
            add_rect(shape_id, f"Cell_{li}_{ri}", x, row_y, LANE_W, LANE_H,
                     lane_color, text="", line_color="#CFD8DC", line_width="0.01")
            shape_id += 1

            # 该单元格中的步骤
            key = (li, ri)
            cell_steps = grid.get(key, [])
            if not cell_steps:
                continue

            # 每个步骤占一行
            n = len(cell_steps)
            step_h = LANE_H / n
            for si, sid in enumerate(cell_steps):
                st_obj = next((s for s in steps if s["id"] == sid), None)
                if not st_obj:
                    continue
                sy = row_y + si * step_h
                # 步骤卡片
                sid_num = to_visio_id(sid)
                step_shape_ids[sid] = sid_num

                # 背景卡片
                card_x = x + 2
                card_w = LANE_W - 4
                card_h = step_h - 2

                add_rect(sid_num, f"Step_{sid}", card_x, sy + 1,
                         card_w, card_h,
                         "#FFFFFF", text=st_obj["text"],
                         font_color="#263238", font_size=7.5,
                         line_color=BORDER_COLOR, line_width="0.015")

                # 编号圆（用小矩形代替）
                num_r = 4  # radius in mm
                num_id = sid_num + 10000
                add_rect(num_id, f"Num_{sid}", card_x - 1, sy + 1,
                         num_r * 2, num_r * 2,
                         NUM_BG, text=str(si + 1),
                         font_color=NUM_FG, font_size=5,
                         line_color=NUM_BG)

    # ---- 4. 连接线 ----
    conn_id = 50000
    for ci, conn in enumerate(connections):
        from_id = conn.get("from")
        to_id = conn.get("to")
        if from_id not in step_shape_ids or to_id not in step_shape_ids:
            continue

        from_step = next((s for s in steps if s["id"] == from_id), None)
        to_step = next((s for s in steps if s["id"] == to_id), None)
        if not from_step or not to_step:
            continue

        is_cross = from_step["lane"] != to_step["lane"]
        color = ARROW_COLOR if is_cross else ARROW_SAME

        add_connector(conn_id, f"Conn_{ci}",
                      step_shape_ids[from_id],
                      step_shape_ids[to_id],
                      color=color, dash=is_cross)
        conn_id += 1

    # ---- 写文件 ----
    xml_str = prettify_xml(vdx)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(xml_str)

    print(f"Visio VDX 文件已生成: {output_path}")
    print(f"  页面尺寸: {page_w:.1f} 英寸 × {page_h:.1f} 英寸")
    print(f" 行: {num_rows} 行, 步骤: {len(steps)} 个, 连接: {len(connections)} 条")
    print(f"  提示: 请用 Microsoft Visio 打开此文件进行编辑")


def main():
    if len(sys.argv) < 2:
        print("用法: python generate_visio_vdx.py <input.json> [output.vdx]")
        print("")
        print("JSON 数据格式示例:")
        print(json.dumps({
            "title": "采购控制流程图",
            "lanes": ["需求部门", "采购部", "财务部", "总经理"],
            "rowLabels": ["提出需求", "审批", "执行"],
            "steps": [
                {"id": "s0", "lane": 0, "row": 0, "text": "提出采购申请"},
                {"id": "s1", "lane": 0, "row": 1, "text": "部门主管审批"},
                {"id": "s2", "lane": 1, "row": 1, "text": "采购员接收申请"},
            ],
            "connections": [
                {"from": "s0", "to": "s1"},
                {"from": "s1", "to": "s2"},
            ]
        }, ensure_ascii=False, indent=2))
        sys.exit(1)

    input_path = sys.argv[1]
    if len(sys.argv) >= 3:
        output_path = sys.argv[2]
    else:
        output_path = os.path.splitext(input_path)[0] + ".vdx"

    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    generate_vdx(data, output_path)


if __name__ == "__main__":
    main()


