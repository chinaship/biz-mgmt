#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
东南股份 — 员工入职与合同管理系统
21 份合规文档模板生成脚本
基于《东南股份员工手册》【劳动法合规修订版】
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from logo_utils import apply_logo

# ── Register Chinese fonts ──────────────────────────────────────────────
FONT_DIR = "C:\\Windows\\Fonts"
pdfmetrics.registerFont(TTFont("SimSun", os.path.join(FONT_DIR, "simsun.ttc")))
pdfmetrics.registerFont(TTFont("SimHei", os.path.join(FONT_DIR, "simhei.ttf")))
pdfmetrics.registerFont(TTFont("FangSong", os.path.join(FONT_DIR, "simfang.ttf")))
pdfmetrics.registerFont(TTFont("KaiTi", os.path.join(FONT_DIR, "simkai.ttf")))
pdfmetrics.registerFont(TTFont("MSYH", os.path.join(FONT_DIR, "msyh.ttc")))
pdfmetrics.registerFont(TTFont("MSYHB", os.path.join(FONT_DIR, "msyhbd.ttc")))

# ── Output directory ────────────────────────────────────────────────────
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "pdf", "templates")

# ── Styles ──────────────────────────────────────────────────────────────
TITLE_STYLE = ParagraphStyle("TitleCN", fontName="SimHei", fontSize=20, alignment=TA_CENTER, spaceAfter=6*mm)
SUBTITLE_STYLE = ParagraphStyle("SubtitleCN", fontName="SimSun", fontSize=11, alignment=TA_CENTER, spaceAfter=10*mm, textColor=colors.HexColor("#555555"))
H1_STYLE = ParagraphStyle("H1CN", fontName="SimHei", fontSize=14, spaceBefore=8*mm, spaceAfter=4*mm, borderWidth=0, borderPadding=2)
H2_STYLE = ParagraphStyle("H2CN", fontName="SimHei", fontSize=12, spaceBefore=5*mm, spaceAfter=3*mm)
H3_STYLE = ParagraphStyle("H3CN", fontName="SimHei", fontSize=10.5, spaceBefore=3*mm, spaceAfter=2*mm)
BODY_STYLE = ParagraphStyle("BodyCN", fontName="SimSun", fontSize=10, leading=16, spaceAfter=2*mm, alignment=TA_JUSTIFY)
BODY_INDENT_STYLE = ParagraphStyle("BodyIndentCN", fontName="SimSun", fontSize=10, leading=16, spaceAfter=2*mm, leftIndent=8*mm, alignment=TA_JUSTIFY)
SMALL_STYLE = ParagraphStyle("SmallCN", fontName="SimSun", fontSize=8.5, leading=13, spaceAfter=1*mm, textColor=colors.HexColor("#666666"))
SIGN_STYLE = ParagraphStyle("SignCN", fontName="SimSun", fontSize=10, leading=16, spaceBefore=3*mm)
NOTE_STYLE = ParagraphStyle("NoteCN", fontName="KaiTi", fontSize=9.5, leading=14, spaceAfter=2*mm, leftIndent=4*mm, textColor=colors.HexColor("#333333"))
CHECK_ITEM_STYLE = ParagraphStyle("CheckCN", fontName="SimSun", fontSize=10, leading=16, leftIndent=6*mm, spaceAfter=1*mm)
FIELD_STYLE = ParagraphStyle("FieldCN", fontName="SimSun", fontSize=10, leading=16, spaceBefore=2*mm)

# ── Helpers ─────────────────────────────────────────────────────────────

def make_hr():
    return HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#aaaaaa"), spaceAfter=3*mm, spaceBefore=3*mm)

def make_header(doc, title):
    """Add page header with company name"""
    pass  # Using SimpleDocTemplate's built-in header

def company_info_block():
    """Standard company info header block"""
    data = [
        [Paragraph("南京东南工业装备股份有限公司", ParagraphStyle("CoName", fontName="SimHei", fontSize=16, alignment=TA_CENTER))],
        [Paragraph("NANJING SOUTHEAST INDUSTRIAL EQUIPMENT CO., LTD.", ParagraphStyle("CoEng", fontName="SimSun", fontSize=8, alignment=TA_CENTER, textColor=colors.HexColor("#888888")))],
    ]
    t = Table(data, colWidths=[160*mm])
    t.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 1),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1),
    ]))
    return t

def make_checkbox(checked=False):
    """Return a checkbox symbol"""
    return "☑ " if checked else "☐ "

def field_line(label, width=60*mm):
    """Create a fill-in field with label"""
    return Paragraph(f'<u>{label}：____________________</u>', FIELD_STYLE)

def signature_block(rows=2):
    """Create signature area"""
    items = []
    for i in range(rows):
        items.append(Paragraph(f'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;____________________', BODY_STYLE))
    return items

def doc_number():
    return Paragraph("文件编号：SEC-HR-________  &nbsp;&nbsp;  版本号：V1.0  &nbsp;&nbsp;  密级：内部资料", SMALL_STYLE)

# ── Template 1: 录用通知书 ────────────────────────────────────────────
def template_offer_letter():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "01-录用通知书.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 8*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 6*mm))
    story.append(Paragraph("录 用 通 知 书", TITLE_STYLE))
    story.append(Paragraph("—— Offer Letter ——", ParagraphStyle("SubOff", fontName="SimSun", fontSize=9, alignment=TA_CENTER, textColor=colors.HexColor("#888888"))))
    story.append(make_hr())

    story.append(Paragraph("尊敬的 ________ 女士/先生：", BODY_STYLE))
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("感谢您对南京东南工业装备股份有限公司的关注与信任！经过慎重选拔，我们非常高兴地通知您，公司决定录用您加入我们的团队。", BODY_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("一、录用信息", H2_STYLE))
    info_items = [
        ("入职部门", "____________________"),
        ("岗　　位", "____________________"),
        ("入职日期", "______年____月____日"),
        ("合同期限", "□ 固定期限（____年）  □ 无固定期限  □ 以完成一定工作任务为期限"),
        ("试用期限", "____个月（自入职之日起计算）"),
        ("试用期薪资", "人民币 ________ 元/月（不低于合同约定薪资的80%）"),
        ("转正后薪资", "人民币 ________ 元/月"),
        ("薪资发放日", "每月____日（遇节假日顺延）"),
        ("工作地点", "____________________"),
        ("工作工时制", "□ 标准工时制  □ 综合计算工时制  □ 不定时工作制"),
    ]
    for label, value in info_items:
        story.append(Paragraph(f'<b>{label}</b>：{value}', BODY_INDENT_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("二、报到须知", H2_STYLE))
    story.append(Paragraph("请您于入职当日携带以下材料至公司综合管理部（人力资源）办理报到手续：", BODY_STYLE))
    materials = [
        "身份证原件及复印件",
        "学历学位证明原件及复印件",
        "与原单位解除/终止劳动关系的证明文件原件",
        "近期免冠一寸彩色照片2张",
        "健康体检表（近三个月内）",
        "就业失业登记证（如有）",
        "职业资格/职称证书原件及复印件",
        "本人工资卡（借记卡）信息",
    ]
    for m in materials:
        story.append(Paragraph(f'□&nbsp;&nbsp;{m}', CHECK_ITEM_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("三、其他说明", H2_STYLE))
    story.append(Paragraph("1. 本通知书的效力以您提供的入职材料真实、完整为前提。如提供虚假材料，公司有权解除劳动关系且不支付经济补偿。", NOTE_STYLE))
    story.append(Paragraph("2. 如您确认接受本录用通知，请于 ______ 年 ____ 月 ____ 日前签署本通知并回复。逾期未回复视为放弃。", NOTE_STYLE))
    story.append(Paragraph("3. 本通知书不构成劳动合同。入职后一个月内，公司将与您签署正式劳动合同。", NOTE_STYLE))

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    story.append(Spacer(1, 3*mm))

    # Signature area
    sig_data = [
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", BODY_STYLE),
         Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;", BODY_STYLE)],
        [Paragraph("批准人：____________________（总经理）", BODY_STYLE),
         Paragraph("日期：______年____月____日", BODY_STYLE)],
        [Paragraph("&nbsp;", BODY_STYLE), Paragraph("&nbsp;", BODY_STYLE)],
        [Paragraph("我确认接受上述录用条件：", BODY_STYLE), Paragraph("&nbsp;", BODY_STYLE)],
        [Paragraph("员工签字：____________________", BODY_STYLE),
         Paragraph("日期：______年____月____日", BODY_STYLE)],
    ]
    sig_table = Table(sig_data, colWidths=[80*mm, 80*mm])
    sig_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(sig_table)

    return doc.filename

# ── Template 2: 新员工入职须知 ────────────────────────────────────────
def template_onboarding_notice():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "02-新员工入职须知.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("新员工入职须知", TITLE_STYLE))
    story.append(make_hr())

    story.append(Paragraph("尊敬的同事：", BODY_STYLE))
    story.append(Paragraph("欢迎您加入南京东南工业装备股份有限公司！为了帮助您尽快了解公司、融入团队，请仔细阅读以下内容：", BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("一、公司基本制度", H2_STYLE))
    story.append(Paragraph("1. 公司实行全员劳动合同制，入职一个月内签订书面劳动合同。", BODY_INDENT_STYLE))
    story.append(Paragraph("2. 您有权了解与工作岗位相关的劳动安全卫生、工作条件等信息。", BODY_INDENT_STYLE))
    story.append(Paragraph("3. 您应严格遵守公司依法制定的各项规章制度，包括但不限于考勤、保密、安全等制度。", BODY_INDENT_STYLE))
    story.append(Paragraph("4. 公司按规定为您缴纳社会保险（养老、医疗、失业、工伤、生育保险）及住房公积金。", BODY_INDENT_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("二、试用期管理", H2_STYLE))
    story.append(Paragraph("1. 试用期期限已在劳动合同中明确约定，一般不超过六个月。试用期包含在劳动合同期限内。", BODY_INDENT_STYLE))
    story.append(Paragraph("2. 试用期薪资不低于劳动合同约定工资的80%，且不低于当地最低工资标准。", BODY_INDENT_STYLE))
    story.append(Paragraph("3. 试用期内，公司将为您指定入职导师，明确试用期工作目标与考核标准。", BODY_INDENT_STYLE))
    story.append(Paragraph("4. 如您的工作表现符合录用条件，试用期满后办理转正手续。", BODY_INDENT_STYLE))
    story.append(Paragraph("5. 如您在试用期内请假累计超过五天（含），试用期将按请假天数相应顺延。", BODY_INDENT_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("三、考勤与休假", H2_STYLE))
    story.append(Paragraph("请详见公司《考勤管理制度》。基本规则：", BODY_STYLE))
    story.append(Paragraph("• 工作时间：上午 8:00-12:00，下午 13:00-17:00", BODY_INDENT_STYLE))
    story.append(Paragraph("• 上下班须通过钉钉打卡", BODY_INDENT_STYLE))
    story.append(Paragraph("• 请假须提前申请并经批准后方可休假", BODY_INDENT_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("四、保密义务", H2_STYLE))
    story.append(Paragraph("您在任职期间接触到的公司商业秘密（包括但不限于技术信息、客户信息、财务数据等）负有保密义务。离职后该义务持续有效。具体详见《保密协议书》。", BODY_INDENT_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("五、沟通与申诉", H2_STYLE))
    story.append(Paragraph("如有疑问或建议，可向直接上级或综合管理部反映。如认为个人权益受到侵犯，可按申诉程序逐级或直接向公司总经理（邮箱：jy@secorp.cn）申诉。", BODY_INDENT_STYLE))

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    story.append(Spacer(1, 3*mm))
    sig_data = [
        [Paragraph("本人已阅读并理解上述全部内容。", BODY_STYLE)],
        [Paragraph("员工签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
    ]
    story.append(Table(sig_data, colWidths=[160*mm]))

    return doc.filename

# ── Template 3: 保密协议书 ────────────────────────────────────────────
def template_confidentiality():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "03-保密协议书.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("保 密 协 议 书", TITLE_STYLE))
    story.append(make_hr())

    story.append(Paragraph("甲方（公司）：南京东南工业装备股份有限公司", BODY_STYLE))
    story.append(Paragraph("乙方（员工）：____________________", BODY_STYLE))
    story.append(Paragraph("身份证号：____________________", BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("为维护甲乙双方的合法权益，根据《中华人民共和国劳动合同法》《中华人民共和国反不正当竞争法》及公司相关制度，经双方协商一致，签订本协议：", BODY_STYLE))
    story.append(Spacer(1, 2*mm))

    story.append(Paragraph("第一条 商业秘密范围", H3_STYLE))
    story.append(Paragraph("本协议所称商业秘密是指甲方拥有的、不为公众所知悉、能为甲方带来经济利益、具有实用性并经甲方采取保密措施的技术信息和经营信息，包括但不限于：", BODY_INDENT_STYLE))
    items_1 = [
        "技术方案、设计图纸、工艺规程、实验数据、计算机软件等",
        "客户名单、供应商信息、采购渠道、定价策略、投标文件等",
        "财务数据、经营计划、战略规划、合并与收购信息等",
        "人事信息、薪酬结构、培训资料、考核数据等",
        "甲方从第三方获取的应承担保密义务的信息",
    ]
    for i, item in enumerate(items_1, 1):
        story.append(Paragraph(f'（{i}）{item}', BODY_INDENT_STYLE))

    story.append(Paragraph("第二条 保密义务", H3_STYLE))
    story.append(Paragraph("1. 乙方在任职期间应遵守甲方的保密制度，未经甲方书面同意，不得以任何方式泄露、传播、复制或使用商业秘密。", BODY_INDENT_STYLE))
    story.append(Paragraph("2. 乙方不得利用甲方商业秘密为自己或任何第三方牟利。", BODY_INDENT_STYLE))
    story.append(Paragraph("3. 乙方离职时须将全部保密资料返还甲方，不得私自保留任何复制件。", BODY_INDENT_STYLE))

    story.append(Paragraph("第三条 保密期限", H3_STYLE))
    story.append(Paragraph("本协议约定的保密义务在乙方任职期间及离职后均持续有效，直至该商业秘密进入公有领域。", BODY_INDENT_STYLE))

    story.append(Paragraph("第四条 违约责任", H3_STYLE))
    story.append(Paragraph("乙方违反本协议约定的保密义务，给甲方造成经济损失的，应依法承担赔偿责任；构成犯罪的，甲方将依法移送司法机关处理。", BODY_INDENT_STYLE))

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    sig_data = [
        [Paragraph("甲方（盖章）：南京东南工业装备股份有限公司", BODY_STYLE),
         Paragraph("乙方（签字）：____________________", BODY_STYLE)],
        [Paragraph("授权代表：____________________", BODY_STYLE),
         Paragraph("日期：______年____月____日", BODY_STYLE)],
        [Paragraph("日期：______年____月____日", BODY_STYLE),
         Paragraph("&nbsp;", BODY_STYLE)],
    ]
    sig_table = Table(sig_data, colWidths=[80*mm, 80*mm])
    sig_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(sig_table)

    return doc.filename

# ── Template 4: 入职材料清单 ──────────────────────────────────────────
def template_doc_checklist():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "04-入职材料清单.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("入职材料清单", TITLE_STYLE))
    story.append(Paragraph("（请逐项核对，HR与员工共同签字确认）", SUBTITLE_STYLE))
    story.append(make_hr())

    story.append(Paragraph(f'员工姓名：____________________&nbsp;&nbsp;&nbsp;&nbsp;部门：____________________&nbsp;&nbsp;&nbsp;&nbsp;入职日期：______年____月____日', BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    materials = [
        ("1", "身份证原件及复印件", "□", "□"),
        ("2", "学历学位证明原件及复印件", "□", "□"),
        ("3", "与原单位解除/终止劳动关系证明文件原件", "□", "□"),
        ("4", "近期免冠一寸彩色照片 2 张", "□", "□"),
        ("5", "健康体检表（近三个月内）", "□", "□"),
        ("6", "就业失业登记证（如有）", "□", "□"),
        ("7", "职业资格/职称证书原件及复印件", "□", "□"),
        ("8", "工资卡开卡信息", "□", "□"),
        ("9", "社会保险及公积金转移材料（如有）", "□", "□"),
    ]

    header = [Paragraph("<b>序号</b>", BODY_STYLE),
              Paragraph("<b>材料名称</b>", BODY_STYLE),
              Paragraph("<b>员工确认</b>", BODY_STYLE),
              Paragraph("<b>HR核验</b>", BODY_STYLE)]

    tb_data = [header]
    for num, name, emp, hr in materials:
        tb_data.append([
            Paragraph(num, ParagraphStyle("Tbl", fontName="SimSun", fontSize=10, alignment=TA_CENTER)),
            Paragraph(name, ParagraphStyle("TblL", fontName="SimSun", fontSize=10)),
            Paragraph(emp, ParagraphStyle("TblC", fontName="SimSun", fontSize=10, alignment=TA_CENTER)),
            Paragraph(hr, ParagraphStyle("TblC", fontName="SimSun", fontSize=10, alignment=TA_CENTER)),
        ])

    col_widths = [12*mm, 90*mm, 28*mm, 28*mm]
    tbl = Table(tb_data, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'SimSun'),
        ('FONTSIZE', (0,0), (-1,-1), 10),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (2,0), (3,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8e8e8")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(tbl)
    story.append(Spacer(1, 5*mm))

    story.append(Paragraph("备注：请确保所提供材料真实有效。如有虚假，公司有权依据《劳动合同法》相关规定处理。", NOTE_STYLE))

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    sig_data = [
        [Paragraph("员工签字：____________________", BODY_STYLE),
         Paragraph("HR经办人：____________________", BODY_STYLE)],
        [Paragraph("日期：______年____月____日", BODY_STYLE),
         Paragraph("日期：______年____月____日", BODY_STYLE)],
    ]
    sig_table = Table(sig_data, colWidths=[80*mm, 80*mm])
    sig_table.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('TOPPADDING', (0,0), (-1,-1), 4)]))
    story.append(sig_table)

    return doc.filename

# ── Template 5: 入职引导登记表 ────────────────────────────────────────
def template_mentor_form():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "05-入职引导登记表.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("入职引导登记表", TITLE_STYLE))
    story.append(make_hr())

    fields = [
        ("新员工姓名", "____________________"),
        ("部　　门", "____________________"),
        ("岗　　位", "____________________"),
        ("入职日期", "______年____月____日"),
        ("入职导师姓名", "____________________"),
        ("导师职务", "____________________"),
    ]
    for label, value in fields:
        story.append(Paragraph(f'<b>{label}</b>：{value}', BODY_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("引导工作计划", H3_STYLE))

    guide_plan = [
        ["时间段", "引导内容", "预期目标", "完成情况"],
        ["第1周", "公司介绍、部门认识、制度学习", "了解公司文化、熟悉工作环境", "□ 完成 □ 未完成"],
        ["第2-3周", "岗位职责学习、工作流程培训", "掌握岗位基本技能", "□ 完成 □ 未完成"],
        ["第4周", "独立承担部分工作", "初步具备独立工作能力", "□ 完成 □ 未完成"],
        ["第2个月", "深入参与项目/任务", "达到岗位基础要求", "□ 完成 □ 未完成"],
        ["第3个月", "综合能力评估", "确认是否符合录用条件", "□ 完成 □ 未完成"],
    ]
    t = Table(guide_plan, colWidths=[28*mm, 44*mm, 44*mm, 28*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'SimSun'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (3,0), (3,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8e8e8")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t)

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    sig_data = [
        [Paragraph("入职导师签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("新员工签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("综合管理部确认：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
    ]
    story.append(Table(sig_data, colWidths=[160*mm]))

    return doc.filename

# ── Template 6: 三级安全教育记录 ──────────────────────────────────────
def template_safety_training():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "06-三级安全教育记录.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("三级安全教育记录", TITLE_STYLE))
    story.append(make_hr())

    fields = [
        ("员工姓名", "____________________"),
        ("部　　门", "____________________"),
        ("岗　　位", "____________________"),
        ("入职日期", "______年____月____日"),
    ]
    for label, value in fields:
        story.append(Paragraph(f'<b>{label}</b>：{value}', BODY_STYLE))

    story.append(Spacer(1, 3*mm))

    levels = [
        ["教育级别", "教育内容", "教育人", "学时", "日期", "员工签字"],
        ["公司级", "安全生产法律法规、公司安全管理制度、重大危险源介绍、应急预案概述", "__________", "____h", "______年____月____日", "__________"],
        ["部门级", "部门安全操作规程、设备安全使用、作业环境风险、事故案例", "__________", "____h", "______年____月____日", "__________"],
        ["班组级", "岗位安全操作细则、个人防护用品使用、现场应急处置", "__________", "____h", "______年____月____日", "__________"],
    ]

    t = Table(levels, colWidths=[18*mm, 52*mm, 24*mm, 14*mm, 30*mm, 22*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'SimSun'),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (2,0), (5,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8e8e8")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t)

    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("考核结果：□ 合格&nbsp;&nbsp;□ 不合格（须重新培训）", BODY_STYLE))

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    sig_data = [
        [Paragraph("综合管理部确认：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
    ]
    story.append(Table(sig_data, colWidths=[160*mm]))

    return doc.filename

# ── Template 7: 入职手续办理清单（HR用） ─────────────────────────────
def template_hr_onboarding_checklist():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "07-入职手续办理清单（HR用）.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("入职手续办理清单（HR用）", TITLE_STYLE))
    story.append(make_hr())

    story.append(Paragraph(f'员工姓名：____________________&nbsp;&nbsp;&nbsp;&nbsp;部门：____________________&nbsp;&nbsp;&nbsp;&nbsp;入职日期：______年____月____日', BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    items = [
        ("1", "核验并收取入职材料（见材料清单）", "□", ""),
        ("2", "签订《保密协议书》", "□", ""),
        ("3", "发放《员工手册》并引导签收声明", "□", ""),
        ("4", "添加至钉钉平台组织架构", "□", ""),
        ("5", "开通协同办公平台账号", "□", ""),
        ("6", "录入考勤系统（指纹/人脸）", "□", ""),
        ("7", "发放工牌、工服", "□", ""),
        ("8", "安排工位、办公用品", "□", ""),
        ("9", "通知部门负责人接收", "□", ""),
        ("10", "安排入职导师", "□", ""),
        ("11", "登记工资卡信息并通知财务", "□", ""),
        ("12", "办理社会保险增员", "□", ""),
        ("13", "办理住房公积金增员", "□", ""),
        ("14", "一个月内签订书面劳动合同", "□", "（锁定日期：______年____月____日）"),
    ]

    header = [Paragraph("<b>序号</b>", BODY_STYLE),
              Paragraph("<b>办理事项</b>", BODY_STYLE),
              Paragraph("<b>完成</b>", BODY_STYLE),
              Paragraph("<b>备注</b>", BODY_STYLE)]

    tb_data = [header]
    for num, name, check, note in items:
        tb_data.append([
            Paragraph(num, ParagraphStyle("Tc", fontName="SimSun", fontSize=9, alignment=TA_CENTER)),
            Paragraph(name, ParagraphStyle("Tl", fontName="SimSun", fontSize=9)),
            Paragraph(check, ParagraphStyle("Tc", fontName="SimSun", fontSize=9, alignment=TA_CENTER)),
            Paragraph(note, ParagraphStyle("Tl", fontName="SimSun", fontSize=9)),
        ])

    t = Table(tb_data, colWidths=[12*mm, 78*mm, 18*mm, 52*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'SimSun'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ALIGN', (0,0), (2,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8e8e8")),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t)

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    sig_data = [
        [Paragraph("HR经办人签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("新员工签字确认：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
    ]
    story.append(Table(sig_data, colWidths=[160*mm]))

    return doc.filename

# ── Template 8: 试用期工作目标书 ──────────────────────────────────────
def template_probation_goals():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "08-试用期工作目标书.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("试用期工作目标书", TITLE_STYLE))
    story.append(Paragraph("（本目标书作为录用条件的量化依据，用于转正考核）", SUBTITLE_STYLE))
    story.append(make_hr())

    fields = [
        ("员工姓名", "____________________"),
        ("部　　门", "____________________"),
        ("岗　　位", "____________________"),
        ("入职导师", "____________________"),
        ("试用期限", "______年____月____日 至 ______年____月____日（共____个月）"),
    ]
    for label, value in fields:
        story.append(Paragraph(f'<b>{label}</b>：{value}', BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("一、录用条件（试用期考核标准）", H3_STYLE))
    story.append(Paragraph("以下条件为录用条件，试用期内须全部达到方可转正：", BODY_INDENT_STYLE))

    conditions = [
        ("1", "基本条件", "入职材料真实完整；无违反公司基本制度的行为；出勤率不低于90%"),
        ("2", "岗位技能", "掌握岗位要求的核心技能（详见附件《岗位技能清单》）；能独立完成基础工作任务"),
        ("3", "工作任务", "完成本目标书约定的各项任务目标（见下表）"),
        ("4", "团队协作", "积极融入团队，配合完成部门工作"),
        ("5", "制度遵守", "无《劳动合同法》第39条规定的严重违纪情形"),
    ]

    cond_data = [
        [Paragraph("<b>序号</b>", ParagraphStyle("Tc", fontName="SimHei", fontSize=10, alignment=TA_CENTER)),
         Paragraph("<b>考核维度</b>", ParagraphStyle("Tc", fontName="SimHei", fontSize=10, alignment=TA_CENTER)),
         Paragraph("<b>具体要求</b>", ParagraphStyle("Tc", fontName="SimHei", fontSize=10, alignment=TA_CENTER))]
    ]
    for num, dim, req in conditions:
        cond_data.append([
            Paragraph(num, ParagraphStyle("Tc", fontName="SimSun", fontSize=9.5, alignment=TA_CENTER)),
            Paragraph(dim, ParagraphStyle("Tl", fontName="SimSun", fontSize=9.5)),
            Paragraph(req, ParagraphStyle("Tl", fontName="SimSun", fontSize=9.5)),
        ])

    t = Table(cond_data, colWidths=[14*mm, 32*mm, 100*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'SimSun'),
        ('FONTSIZE', (0,0), (-1,-1), 9.5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8e8e8")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t)

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("二、试用期工作任务", H3_STYLE))

    tasks = [
        ["任务序号", "任务内容", "完成标准", "计划完成时间"],
        ["1", "", "", ""],
        ["2", "", "", ""],
        ["3", "", "", ""],
        ["4", "", "", ""],
        ["5", "", "", ""],
    ]
    task_table = Table(tasks, colWidths=[18*mm, 50*mm, 46*mm, 32*mm], repeatRows=1)
    task_table.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'SimSun'),
        ('FONTSIZE', (0,0), (-1,-1), 9.5),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (3,0), (3,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8e8e8")),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(task_table)

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    sig_data = [
        [Paragraph("本人已阅读并明确上述录用条件及工作任务。", BODY_STYLE)],
        [Paragraph("员工签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("入职导师签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("部门负责人签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("综合管理部确认：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
    ]
    story.append(Table(sig_data, colWidths=[160*mm]))

    return doc.filename

# ── Template 9: 试用期考核表 ──────────────────────────────────────────
def template_probation_eval():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "09-试用期考核表.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("试用期考核表", TITLE_STYLE))
    story.append(make_hr())

    fields = [
        ("员工姓名", "____________________"),
        ("部　　门", "____________________"),
        ("岗　　位", "____________________"),
        ("入职日期", "______年____月____日"),
        ("试用期限", "______年____月____日 至 ______年____月____日"),
        ("考核日期", "______年____月____日"),
    ]
    for label, value in fields:
        story.append(Paragraph(f'<b>{label}</b>：{value}', BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("一、面谈评价", H3_STYLE))
    eval_items = [
        ["评价项目", "优秀（5分）", "良好（4分）", "一般（3分）", "待改进（2分）", "不合格（1分）", "得分"],
        ["职业素养", "□", "□", "□", "□", "□", "____"],
        ["工作能力", "□", "□", "□", "□", "□", "____"],
        ["工作态度", "□", "□", "□", "□", "□", "____"],
        ["团队协作", "□", "□", "□", "□", "□", "____"],
        ["学习能力", "□", "□", "□", "□", "□", "____"],
        ["纪律遵守", "□", "□", "□", "□", "□", "____"],
        ["", "", "", "", "", "总分", "____ / 30"],
    ]
    t = Table(eval_items, colWidths=[22*mm, 20*mm, 20*mm, 20*mm, 20*mm, 22*mm, 18*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'SimSun'),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8e8e8")),
        ('SPAN', (0,-1), (5,-1)),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t)
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("二、工作任务完成情况", H3_STYLE))
    story.append(Paragraph("详见《试用期工作目标书》中的任务完成情况。", BODY_INDENT_STYLE))
    story.append(Paragraph("任务完成率：____%（完成____项 / 共____项）", BODY_INDENT_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("三、部门评定", H3_STYLE))
    story.append(Paragraph("部门综合评价意见：", BODY_STYLE))
    story.append(Spacer(1, 10*mm))
    story.append(Paragraph("_______________________________________________________________________________", BODY_STYLE))
    story.append(Paragraph("_______________________________________________________________________________", BODY_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("四、考核结论", H3_STYLE))
    options_all = [
        "□ 符合录用条件，建议转正",
        "□ 基本符合录用条件，建议延长试用期（延长____个月）",
        "□ 不符合录用条件（具体说明：____________________），建议解除劳动合同",
    ]
    for opt in options_all:
        story.append(Paragraph(opt, BODY_INDENT_STYLE))

    story.append(Spacer(1, 6*mm))
    story.append(make_hr())
    sig_data = [
        [Paragraph("部门负责人签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("综合管理部签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("总经理审批：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
        [Paragraph("本人已阅读考核结果：", BODY_STYLE)],
        [Paragraph("员工签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE)],
    ]
    story.append(Table(sig_data, colWidths=[160*mm]))

    return doc.filename

# ── Template 10: 转正审批表 ───────────────────────────────────────────
def template_confirmation():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "10-转正审批表.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("转正审批表", TITLE_STYLE))
    story.append(make_hr())

    fields = [
        ("员工姓名", "____________________"),
        ("部　　门", "____________________"),
        ("岗　　位", "____________________"),
        ("入职日期", "______年____月____日"),
        ("试用期原定", "______年____月____日 至 ______年____月____日（共____个月）"),
        ("试用期请假天数", "____天（请假超过5天试用期顺延）"),
        ("顺延后转正日期", "______年____月____日"),
    ]
    for label, value in fields:
        story.append(Paragraph(f'<b>{label}</b>：{value}', BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("转正事由（由所在部门填写）：", H3_STYLE))
    story.append(Spacer(1, 8*mm))
    story.append(Paragraph("_______________________________________________________________________________", BODY_STYLE))
    story.append(Paragraph("_______________________________________________________________________________", BODY_STYLE))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("审批意见：", H3_STYLE))

    approval = [
        ["审批层级", "意见", "签字", "日期"],
        ["部门负责人", "□ 同意转正&nbsp;&nbsp;□ 延长试用&nbsp;&nbsp;□ 建议解除", "__________", "______年____月____日"],
        ["综合管理部", "□ 同意转正&nbsp;&nbsp;□ 延长试用&nbsp;&nbsp;□ 建议解除", "__________", "______年____月____日"],
        ["总经理", "□ 批准&nbsp;&nbsp;□ 不批准", "__________", "______年____月____日"],
    ]
    t = Table(approval, colWidths=[30*mm, 72*mm, 28*mm, 30*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'SimSun'),
        ('FONTSIZE', (0,0), (-1,-1), 9.5),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (2,0), (3,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cccccc")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#e8e8e8")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t)

    story.append(Spacer(1, 6*mm))
    story.append(make_hr())
    story.append(Paragraph("本人确认以上转正审批结果：", BODY_STYLE))
    story.append(Paragraph("员工签字：____________________&nbsp;&nbsp;&nbsp;&nbsp;日期：______年____月____日", BODY_STYLE))

    return doc.filename


# ── Template 11: 劳动合同模板 ──────────────────────────────────────────
def template_labor_contract():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "11-劳动合同模板.pdf"),
        pagesize=A4,
        topMargin=15*mm, bottomMargin=15*mm,
        leftMargin=20*mm, rightMargin=20*mm
    )
    story = []
    story.append(doc_number())
    story.append(Spacer(1, 6*mm))
    story.append(company_info_block())
    story.append(Spacer(1, 4*mm))
    story.append(Paragraph("劳 动 合 同", TITLE_STYLE))
    story.append(make_hr())

    story.append(Paragraph("甲方（用人单位）：南京东南工业装备股份有限公司", BODY_STYLE))
    story.append(Paragraph("法定代表人：____________________", BODY_STYLE))
    story.append(Paragraph("注册地址：____________________", BODY_STYLE))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("乙方（劳动者）：____________________", BODY_STYLE))
    story.append(Paragraph("身份证号码：____________________", BODY_STYLE))
    story.append(Paragraph("住址：____________________", BODY_STYLE))
    story.append(Paragraph("联系电话：____________________", BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("根据《中华人民共和国劳动法》《中华人民共和国劳动合同法》及相关法律法规，甲乙双方本着平等自愿、协商一致的原则，订立本合同。", BODY_STYLE))
    story.append(Spacer(1, 3*mm))

    story.append(Paragraph("第一条 合同期限", H3_STYLE))
    story.append(Paragraph("1.1 本合同类型为：", BODY_INDENT_STYLE))
    story.append(Paragraph("□ 固定期限劳动合同：自______年____月____日起至______年____月____日止。其中试用期自______年____月____日起至______年____月____日止。", BODY_INDENT_STYLE))
    story.append(Paragraph("□ 无固定期限劳动合同：自______年____月____日起。试用期自______年____月____日起至______年____月____日止。", BODY_INDENT_STYLE))
    story.append(Paragraph("□ 以完成一定工作任务为期限劳动合同：自______年____月____日起至__________________________工作任务完成时终止。", BODY_INDENT_STYLE))

    story.append(Paragraph("第二条 工作内容与工作地点", H3_STYLE))
    story.append(Paragraph("2.1 乙方同意在甲方____________________部门，担任____________________岗位工作。", BODY_INDENT_STYLE))
    story.append(Paragraph("2.2 工作地点：____________________。因工作需要，甲方可与乙方协商一致调整工作地点。", BODY_INDENT_STYLE))
    story.append(Paragraph("2.3 甲方可根据生产经营需要及乙方的能力、表现，经与乙方协商一致后调整工作岗位。如乙方不能胜任工作，甲方可依法进行培训或调整岗位。", BODY_INDENT_STYLE))

    story.append(Paragraph("第三条 工作时间与休息休假", H3_STYLE))
    story.append(Paragraph("3.1 工时制度：□ 标准工时制&nbsp;&nbsp;□ 综合计算工时制&nbsp;&nbsp;□ 不定时工作制", BODY_INDENT_STYLE))
    story.append(Paragraph("3.2 甲方依法保证乙方的休息休假权利。", BODY_INDENT_STYLE))

    story.append(Paragraph("第四条 劳动报酬", H3_STYLE))
    story.append(Paragraph("4.1 试用期工资为人民币________元/月（不低于本合同约定工资的80%及当地最低工资标准）。", BODY_INDENT_STYLE))
    story.append(Paragraph("4.2 转正后工资为人民币________元/月。", BODY_INDENT_STYLE))
    story.append(Paragraph("4.3 甲方于每月____日以银行转账形式支付上月工资。", BODY_INDENT_STYLE))
    story.append(Paragraph("4.4 绩效奖金、津贴补贴等按公司相关制度执行。", BODY_INDENT_STYLE))
    story.append(Paragraph("4.5 考核扣款后实发工资不得低于当地最低工资标准。", BODY_INDENT_STYLE))

    story.append(PageBreak())

    story.append(Paragraph("第五条 社会保险与福利", H3_STYLE))
    story.append(Paragraph("5.1 甲方依法为乙方缴纳养老保险、医疗保险、失业保险、工伤保险、生育保险及住房公积金。", BODY_INDENT_STYLE))
    story.append(Paragraph("5.2 乙方个人缴纳部分由甲方从乙方工资中代扣代缴。", BODY_INDENT_STYLE))

    story.append(Paragraph("第六条 劳动保护与劳动条件", H3_STYLE))
    story.append(Paragraph("6.1 甲方应为乙方提供符合国家规定的劳动安全卫生条件和必要的劳动保护用品。", BODY_INDENT_STYLE))
    story.append(Paragraph("6.2 乙方应严格遵守安全操作规程。", BODY_INDENT_STYLE))

    story.append(Paragraph("第七条 合同的变更、解除与终止", H3_STYLE))
    story.append(Paragraph("7.1 经甲乙双方协商一致，可以变更或解除本合同。", BODY_INDENT_STYLE))
    story.append(Paragraph("7.2 乙方提前三十日（试用期内提前三日）以书面形式通知甲方，可以解除本合同。", BODY_INDENT_STYLE))
    story.append(Paragraph("7.3 甲方有下列情形之一的，乙方可以解除本合同", BODY_INDENT_STYLE))
    story.append(Paragraph("（一）未按照劳动合同约定提供劳动保护或者劳动条件的；", BODY_INDENT_STYLE))
    story.append(Paragraph("（二）未及时足额支付劳动报酬的；", BODY_INDENT_STYLE))
    story.append(Paragraph("（三）未依法为劳动者缴纳社会保险费的。", BODY_INDENT_STYLE))
    story.append(Paragraph("7.4 乙方有下列情形之一的，甲方可以解除本合同：", BODY_INDENT_STYLE))
    story.append(Paragraph("（一）在试用期间被证明不符合录用条件的；", BODY_INDENT_STYLE))
    story.append(Paragraph("（二）严重违反甲方规章制度的；", BODY_INDENT_STYLE))
    story.append(Paragraph("（三）严重失职，营私舞弊，给甲方造成重大损害的；", BODY_INDENT_STYLE))
    story.append(Paragraph("（四）劳动者同时与其他用人单位建立劳动关系，对完成本单位工作造成严重影响，或经甲方提出拒不改正的；", BODY_INDENT_STYLE))
    story.append(Paragraph("（五）被依法追究刑事责任的。", BODY_INDENT_STYLE))
    story.append(Paragraph("7.5 有下列情形之一的，甲方提前三十日书面通知或额外支付一个月工资后解除本合同：", BODY_INDENT_STYLE))
    story.append(Paragraph("（一）乙方患病或非因工负伤，医疗期满后不能从事原工作也不能从事另行安排的工作的；", BODY_INDENT_STYLE))
    story.append(Paragraph("（二）乙方不能胜任工作，经过培训或调整岗位后仍不能胜任的；", BODY_INDENT_STYLE))
    story.append(Paragraph("（三）劳动合同订立时所依据的客观情况发生重大变化，致使合同无法履行，经协商未能就变更达成协议的。", BODY_INDENT_STYLE))

    story.append(Paragraph("第八条 经济补偿与赔偿", H3_STYLE))
    story.append(Paragraph("8.1 解除或终止本合同时，符合《劳动合同法》第46条规定情形的，甲方应依法支付经济补偿。", BODY_INDENT_STYLE))
    story.append(Paragraph("8.2 乙方自动离职的，甲方依法结算实际工作期间的工资。自动离职给甲方造成实际经济损失的，甲方保留依法追偿的权利。", BODY_INDENT_STYLE))
    story.append(Paragraph("8.3 任何一方违反本合同给对方造成经济损失的，应依法承担赔偿责任。赔偿责任以实际损失为限，由双方协商或通过法律途径确定。", BODY_INDENT_STYLE))

    story.append(Paragraph("第九条 保密与竞业限制", H3_STYLE))
    story.append(Paragraph("9.1 乙方应遵守甲方保密制度，具体详见双方另行签订的《保密协议书》。", BODY_INDENT_STYLE))
    story.append(Paragraph("9.2 双方可另行签订《竞业限制协议》。", BODY_INDENT_STYLE))

    story.append(Paragraph("第十条 争议处理", H3_STYLE))
    story.append(Paragraph("10.1 甲乙双方因履行本合同发生争议的，可协商解决；不愿协商或协商不成的，可依法申请劳动争议仲裁或提起诉讼。", BODY_INDENT_STYLE))

    story.append(Spacer(1, 8*mm))
    story.append(make_hr())
    sig_data = [
        [Paragraph("甲方（盖章）：南京东南工业装备股份有限公司", BODY_STYLE),
         Paragraph("乙方（签字）：____________________", BODY_STYLE)],
        [Paragraph("法定代表人/授权代表：____________________", BODY_STYLE),
         Paragraph("&nbsp;", BODY_STYLE)],
        [Paragraph("日期：______年____月____日", BODY_STYLE),
         Paragraph("日期：______年____月____日", BODY_STYLE)],
        [Paragraph("本合同一式两份，甲乙双方各执一份。", SMALL_STYLE), Paragraph("&nbsp;", BODY_STYLE)],
    ]
    sig_table = Table(sig_data, colWidths=[80*mm, 80*mm])
    sig_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('SPAN', (0,3), (1,3)),
    ]))
    story.append(sig_table)

    return doc.filename

# ── MAIN ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    templates = [
        ("录用通知书", template_offer_letter),
        ("新员工入职须知", template_onboarding_notice),
        ("保密协议书", template_confidentiality),
        ("入职材料清单", template_doc_checklist),
        ("入职引导登记表", template_mentor_form),
        ("三级安全教育记录", template_safety_training),
        ("入职手续办理清单（HR用）", template_hr_onboarding_checklist),
        ("试用期工作目标书", template_probation_goals),
        ("试用期考核表", template_probation_eval),
        ("转正审批表", template_confirmation),
        ("劳动合同模板", template_labor_contract),
    ]

    print(f"生成目录: {OUTPUT_DIR}")
    print("=" * 60)

    for i, (name, func) in enumerate(templates, 1):
        try:
            path = func()
            print(f"  OK  [{i:02d}] {name}")
        except Exception as e:
            print(f"  FAIL [{i:02d}] {name}: {e}")

    print("=" * 60)
    print(f"完成！共生成 {len(templates)} 份模板")
