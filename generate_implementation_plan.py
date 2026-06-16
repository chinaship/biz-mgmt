#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
东南股份 员工入职与合同管理系统 — 实施计划书
Generate the implementation plan PDF
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, ListFlowable, ListItem
)
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from logo_utils import apply_logo

FONT_DIR = "C:\\Windows\\Fonts"
pdfmetrics.registerFont(TTFont("SimSun", os.path.join(FONT_DIR, "simsun.ttc")))
pdfmetrics.registerFont(TTFont("SimHei", os.path.join(FONT_DIR, "simhei.ttf")))
pdfmetrics.registerFont(TTFont("FangSong", os.path.join(FONT_DIR, "simfang.ttf")))
pdfmetrics.registerFont(TTFont("KaiTi", os.path.join(FONT_DIR, "simkai.ttf")))
pdfmetrics.registerFont(TTFont("MSYH", os.path.join(FONT_DIR, "msyh.ttc")))

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "pdf")

TITLE = ParagraphStyle("T", fontName="SimHei", fontSize=22, alignment=TA_CENTER, spaceAfter=4*mm)
SUBTITLE = ParagraphStyle("Sub", fontName="SimSun", fontSize=9, alignment=TA_CENTER, textColor=colors.HexColor("#666666"), spaceAfter=10*mm)
H0 = ParagraphStyle("H0", fontName="SimHei", fontSize=16, spaceBefore=6*mm, spaceAfter=4*mm)
H1 = ParagraphStyle("H1", fontName="SimHei", fontSize=14, spaceBefore=5*mm, spaceAfter=3*mm)
H2 = ParagraphStyle("H2", fontName="SimHei", fontSize=12, spaceBefore=4*mm, spaceAfter=2*mm)
H3 = ParagraphStyle("H3", fontName="SimHei", fontSize=10.5, spaceBefore=3*mm, spaceAfter=2*mm)
BODY = ParagraphStyle("B", fontName="SimSun", fontSize=10, leading=17, spaceAfter=2*mm, alignment=TA_JUSTIFY)
BODY_IND = ParagraphStyle("BI", fontName="SimSun", fontSize=10, leading=17, spaceAfter=2*mm, leftIndent=8*mm, alignment=TA_JUSTIFY)
SMALL = ParagraphStyle("S", fontName="SimSun", fontSize=8.5, leading=13, spaceAfter=1*mm, textColor=colors.HexColor("#666666"))
NOTE = ParagraphStyle("N", fontName="KaiTi", fontSize=9.5, leading=14, leftIndent=4*mm, spaceAfter=2*mm, textColor=colors.HexColor("#333333"))
CELL = ParagraphStyle("C", fontName="SimSun", fontSize=9, leading=13)

def make_hr():
    return HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#aaaaaa"), spaceAfter=3*mm, spaceBefore=3*mm)

def section(title, level=H0):
    return [title]

def para(text, style=BODY):
    return Paragraph(text, style)

def bullet(text, indent=20):
    return Paragraph(f'•&nbsp;&nbsp;{text}', ParagraphStyle("BUL", fontName="SimSun", fontSize=10, leading=17, spaceAfter=1.5*mm, leftIndent=indent*mm))

def sub_bullet(text, indent=34):
    return Paragraph(f'&nbsp;&nbsp;&nbsp;&nbsp;—&nbsp;{text}', ParagraphStyle("SBUL", fontName="SimSun", fontSize=10, leading=17, spaceAfter=1*mm, leftIndent=indent*mm))

def build():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "实施计划书.pdf"),
        pagesize=A4,
        topMargin=18*mm, bottomMargin=18*mm,
        leftMargin=22*mm, rightMargin=22*mm
    )
    story = []
    
    # ── Cover Page ──
    story.append(Spacer(1, 30*mm))
    story.append(Paragraph("南京东南工业装备股份有限公司", ParagraphStyle("CO", fontName="SimHei", fontSize=18, alignment=TA_CENTER)))
    story.append(Spacer(1, 8*mm))
    story.append(Paragraph("员工入职与合同管理系统", ParagraphStyle("PT", fontName="SimHei", fontSize=24, alignment=TA_CENTER, spaceAfter=6*mm)))
    story.append(Paragraph("文档模板包 &amp; 实施计划书", ParagraphStyle("PS", fontName="SimSun", fontSize=13, alignment=TA_CENTER, textColor=colors.HexColor("#555555"), spaceAfter=15*mm)))
    story.append(make_hr())
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("版本：V1.0", BODY))
    story.append(Paragraph("密级：内部资料", BODY))
    story.append(Paragraph("编制部门：综合管理部", BODY))
    story.append(Paragraph("日期：2026年6月", BODY))
    story.append(Paragraph("本计划书同时适用于东南股份下辖子公司—动装电科（南京）机电有限公司。", NOTE))
    story.append(PageBreak())
    
    # ── Table of Contents ──
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("目  录", H0))
    story.append(make_hr())
    toc_items = [
        "一、项目背景与目标",
        "二、合规审查结论（7项劳动法修正）",
        "三、文档模板清单（共21份）",
        "四、合规业务流程设计",
        "五、模板使用指南",
        "六、实施路线图",
        "七、边界情况及处理",
        "八、验证与测试计划",
        "附：文件目录索引",
    ]
    for item in toc_items:
        story.append(Paragraph(item, ParagraphStyle("TOC", fontName="SimSun", fontSize=11, leading=22, spaceAfter=2*mm)))
    story.append(PageBreak())

    # ── Section 1: Background ──
    story.append(Paragraph("一、项目背景与目标", H0))
    story.append(make_hr())
    story.append(para("《南京东南工业装备股份有限公司员工手册》作为公司人事管理的核心规范文件，涵盖了入职管理、薪酬福利、绩效考核、合同管理、调岗管理、离职管理等全部人事业务流程。"))
    story.append(para("为提升HR管理效率、规范操作流程、降低法律风险，本次项目以员工手册为依据，结合《中华人民共和国劳动法》《中华人民共和国劳动合同法》及相关司法解释，产出一套合规、实用的文档模板包及实施计划。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("核心目标", H2))
    story.append(bullet("系统性：覆盖员工入职到离职的全生命周期管理"))
    story.append(bullet("合规性：修正原手册中不符合劳动法的条款，降低仲裁/诉讼风险"))
    story.append(bullet("实用性：每份模板可直接用于日常业务，附场景说明"))
    story.append(bullet("标准化：统一格式、统一编号、统一审批流程"))

    # ── Section 2: Compliance Review ──
    story.append(PageBreak())
    story.append(Paragraph("二、合规审查结论", H0))
    story.append(make_hr())
    story.append(para("经逐条对照《劳动法》《劳动合同法》《就业促进法》及最高人民法院指导案例，在原手册中发现7处违反劳动法的条款。以下逐项说明："))
    story.append(Spacer(1, 3*mm))

    violations = [
        ["条款", "原文问题", "违法分析", "修正后表述"],
        ["§156\n辞职需批准", "正式员工离职须在公司\"未批准前\"\n未经批准不来上班按旷工", "《劳动合同法》第37条：\n劳动者提前30日书面通知即可解除，\n不需公司批准", "正式员工离职须提前三十日（试用期提前\n三日）书面通知。通知期满即解除。\n未提前通知造成实际损失的，\n公司可依法追偿（须举证实际损失）"],
        ["§444\n自离不结算工资", "自动离职者，\n公司不予以结算任何工资、福利", "《劳动法》第50条：\n严禁克扣工资。\n自离后实际工作期间工资必须支付", "公司依法结算实际工作期间的工资。\n给公司造成实际经济损失的，\n公司保留依法追偿的权利"],
        ["§177/196-198\n排名末位降薪调岗", "排名后10的人员降薪（2%-20%）\n或调岗调薪", "最高法指导案例18号：\n\"末位淘汰\"违法。\n《劳动合同法》第35条：\n变更合同须协商一致", "对绩效不达标的启动PIP（绩效改进计划），\n培训后仍不胜任的，协商一致调整。\n协商不成按第40条第2项处理。\n严禁以排名为唯一依据末位降薪/淘汰"],
        ["§202\n考核扣款递延扣除", "考核扣款超过当月20%的\n在后续月工资/年终奖扣除", "《工资支付暂行规定》第15条：\n扣款后实发工资不得低于\n当地最低工资标准", "扣款应在当月中执行，\n实发不得低于南京市最低工资标准。\n超额部分不得强制递延扣除"],
        ["§204\n离职待遇抵扣", "解除劳动关系时，考核/赔偿费用\n可从离职待遇中抵扣", "经济补偿金（第46-47条）\n是法定权利，不可任意抵扣", "确有实际经济损失的，\n应通过协商或法律途径追偿，\n不得从法定经济补偿中抵扣"],
        ["§167/172\n单方强制调岗", "据经营需要\"需要调岗\"\n\"有权调整岗位\"", "《劳动合同法》第35条：\n调岗属变更合同，须双方协商一致", "调岗须基于客观经营需要或法定情形，\n与员工协商一致。无法协商一致的\n按《劳动合同法》第40条执行"],
        ["§144\n除名者不予录用", "\"曾被我司或其他公司\n除名者\"不予录用", "《就业促进法》第3条：\n禁止就业歧视", "删除硬性排除。改为：\n曾严重违纪或诚信问题者，\n重点考察后经总经理签批决定是否录用"],
    ]
    t = Table(violations, colWidths=[22*mm, 32*mm, 32*mm, 60*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),7.5),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)

    # ── Section 3: Template List ──
    story.append(PageBreak())
    story.append(Paragraph("三、文档模板清单（共21份）", H0))
    story.append(make_hr())

    story.append(Paragraph("3.1 入职管理（10份）", H1))
    data_in = [
        ["序号", "文件名", "用途", "合规要点"],
        ["01", "录用通知书", "正式录用，附报到材料清单", "—"],
        ["02", "新员工入职须知", "入职告知，含权利义务", "告知手册中已修正的条款"],
        ["03", "保密协议书", "商业秘密保护", "—"],
        ["04", "入职材料清单", "报到核验材料逐项勾选", "删除\"被除名者不予录用\""],
        ["05", "入职引导登记表", "指定入职导师", "—"],
        ["06", "三级安全教育记录", "公司/部门/班组教育签字", "—"],
        ["07", "入职手续办理清单（HR用）", "HR逐项确认", "—"],
        ["08", "试用期工作目标书", "明确KPI/任务目标", "含录用条件量化条款"],
        ["09", "试用期考核表", "面谈评价+部门评定", "考核项含具体、客观录用条件"],
        ["10", "转正审批表", "逐级审批，含延长选项", "—"],
    ]
    t = Table(data_in, colWidths=[12*mm, 30*mm, 48*mm, 56*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)
    story.append(Spacer(1, 4*mm))

    story.append(Paragraph("3.2 合同管理（7份）", H1))
    data_ct = [
        ["序号", "文件名", "用途", "合规要点"],
        ["11", "劳动合同模板", "三种合同类型", "含修正后条款"],
        ["12", "合同续签审批表", "续签意向确认+审批", "—"],
        ["13", "劳动合同变更协议", "调岗/调薪等变更", "双方协商一致"],
        ["14", "解除劳动合同通知书（公司方）", "公司单方解除", "法条勾选（第39/40条）"],
        ["15", "解除劳动合同通知书（员工方）", "员工辞职", "不需公司批准"],
        ["16", "劳动合同终止通知书", "合同到期/裁员等", "按第44/46条"],
        ["17", "离职交接清单", "部门/库房/财务逐项", "含工资结算确认栏"],
    ]
    t = Table(data_ct, colWidths=[12*mm, 36*mm, 42*mm, 56*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)
    story.append(Spacer(1, 4*mm))

    story.append(Paragraph("3.3 调岗管理（2份）", H1))
    data_tr = [
        ["序号", "文件名", "用途", "合规要点"],
        ["18", "调岗审批表", "逐级审批+员工签字确认", "含员工同意签字栏"],
        ["19", "调岗通知书", "调岗说明", "注明法律依据，附协商记录"],
    ]
    t = Table(data_tr, colWidths=[12*mm, 36*mm, 42*mm, 56*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)
    story.append(Spacer(1, 4*mm))

    story.append(Paragraph("3.4 通用文件（2份）", H1))
    data_gn = [
        ["序号", "文件名", "用途"],
        ["20", "员工手册签收声明", "签收确认存档联"],
        ["21", "个人信息变更登记表", "员工信息更新登记"],
    ]
    t = Table(data_gn, colWidths=[12*mm, 36*mm, 60*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)

    # ── Section 4: Process Design ──
    story.append(PageBreak())
    story.append(Paragraph("四、合规业务流程设计", H0))
    story.append(make_hr())

    story.append(Paragraph("4.1 入职流程", H1))
    story.append(para("录用条件明确化 → 试用期考核客观化 → 转正/延长/解除均依法条"))
    story.append(Spacer(1, 2*mm))
    steps_onboard = [
        "录用通知书发出 → 员工确认 → 报到手续（核验材料清单）→ 签署保密协议 & 员工手册签收",
        "入职引导（指定导师、填写工作目标书）→ 三级安全教育",
        "试用期考核（面谈 + 部门评定）→ 合格 → 转正审批 → 签署正式劳动合同（入职一个月内）",
        "试用期考核不合格 → 延长试用期（须符合条件）/ 不符合录用条件解除（第39条第1项）",
    ]
    for s in steps_onboard:
        story.append(Paragraph(f'→&nbsp;&nbsp;{s}', BODY_IND))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("4.2 合同管理流程", H1))
    steps_ct = [
        "签订：入职一个月内签订书面劳动合同（固定/无固定/完成工作三种）",
        "续签：合同到期前30天发起续签审批 → 双方确认意向 → 重新签订",
        "变更：协商一致签署《劳动合同变更协议》→ 调岗/调薪等变更生效",
        "解除（公司方）：勾选具体法条依据（第39条或第40条）→ 说明经济补偿 → 送达并留存证据",
        "解除（员工方）：提前30天（试用期3天）书面通知 → 无需批准 → 到期即解除",
        "终止：合同到期/退休/破产等 → 依第44条勾选终止情形",
    ]
    for s in steps_ct:
        story.append(Paragraph(f'→&nbsp;&nbsp;{s}', BODY_IND))

    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("4.3 调岗流程", H1))
    steps_tr = [
        "识别调岗需要（客观经营需要/员工不胜任/客观情况重大变化/员工主动申请）",
        "协商：与员工沟通调岗方案 → 达成一致或说明法律依据",
        "审批：部门 → 综合管理部 → 总经理",
        "员工确认签字（协商一致）：签署《劳动合同变更协议》",
        "员工不同意：按《劳动合同法》第40条处理（培训/调整/解除）",
    ]
    for s in steps_tr:
        story.append(Paragraph(f'→&nbsp;&nbsp;{s}', BODY_IND))

    # ── Section 5: Usage Guide ──
    story.append(PageBreak())
    story.append(Paragraph("五、模板使用指南", H0))
    story.append(make_hr())
    story.append(para("每份模板以PDF格式提供，可直接打印填写或作为电子文档使用。"))
    story.append(Spacer(1, 2*mm))
    usage_items = [
        ("01 录用通知书", "发出前应由总经理或授权代表签字确认；员工签字后返HR存档"),
        ("02 新员工入职须知", "与录用通知书一并发出或入职当天签署"),
        ("03 保密协议书", "所有员工均须签署，一式两份（公司+员工各执一份）"),
        ("04 入职材料清单", "HR逐项核验后签字确认；原件存档，复印件归员工档案"),
        ("05 入职引导登记表", "入职2个工作日内完成导师指定和目标确认"),
        ("06 三级安全教育记录", "三级教育完成后分别由各级教育人签字"),
        ("07 HR办理清单", "员工报到后逐项办理并勾选，避免遗漏"),
        ("08 试用期工作目标书", "含录用条件量化条款，作为转正考核的核心依据"),
        ("09 试用期考核表", "试用期结束前10天启动考核流程"),
        ("10 转正审批表", "考核通过后逐级审批，延长试用期须注明顺延天数"),
        ("11 劳动合同模板", "一式两份，公司盖章+员工签字后生效，各执一份"),
        ("12 合同续签审批表", "原合同到期前30天启动续签流程"),
        ("13 劳动合同变更协议", "调岗调薪等变更须经员工签字确认后方可执行"),
        ("14 解除通知书（公司方）", "须明确勾选法律依据条款，并通过有效方式送达员工"),
        ("15 解除通知书（员工方）", "员工签字后交HR；不需要公司\"批准\"，通知期满即解除"),
        ("16 终止通知书", "合同到期前须提前通知；须明确是否支付经济补偿"),
        ("17 离职交接清单", "所有部门逐项签字确认后方可办理工资结算"),
        ("18 调岗审批表", "员工签字确认栏为必填项，不得跳过"),
        ("19 调岗通知书", "须注明协商过程和法律依据"),
        ("20 员工手册签收声明", "入职当天签署，HR撕下存档联入员工档案"),
        ("21 个人信息变更登记表", "信息变更后一个月内提交，附相关证明材料"),
    ]
    for name, desc in usage_items:
        story.append(Paragraph(f'<b>{name}</b>：{desc}', ParagraphStyle("USG", fontName="SimSun", fontSize=9.5, leading=15, spaceAfter=1.5*mm)))

    # ── Section 6: Roadmap ──
    story.append(PageBreak())
    story.append(Paragraph("六、实施路线图", H0))
    story.append(make_hr())
    roadmap = [
        ["阶段", "内容", "周期", "交付物"],
        ["一", "合规确认 + 核心模板制作\n（入职管理 + 合同管理）", "2周", "01-17号模板\n合规审查报告"],
        ["二", "调岗管理及配套模板制作", "1周", "18-21号模板"],
        ["三", "法务审核\n（逐条对照劳动法复核）", "1周", "法务审核意见书\n模板修订稿"],
        ["四", "试运行 + 全员培训", "2周", "培训记录\n使用反馈"],
        ["五", "正式上线\n旧手册修订建议提交", "1周", "最终模板包\n手册修订稿"],
    ]
    t = Table(roadmap, colWidths=[18*mm, 50*mm, 22*mm, 56*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),4),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)

    # ── Section 7: Edge Cases ──
    story.append(PageBreak())
    story.append(Paragraph("七、边界情况及处理", H0))
    story.append(make_hr())
    edges = [
        ("员工拒签声明文件", "通过当面送达 + 证人签字，或EMS邮寄至登记住址，保留邮寄凭证。若仍拒收，双挂号信送达。"),
        ("员工对调岗不同意", "判断是否属于第40条情形（不胜任/客观变化）；如符合，协商不成则提前30天通知解除并支付补偿。如不符合，维持原合同。"),
        ("自动离职后追偿实际损失", "通过劳动争议仲裁或诉讼途径追偿，不得直接从法定经济补偿金中抵扣。"),
        ("绩效争议", "引入第三方（工会或调解委员会）介入。HR应保留完整的绩效改进计划和考核记录。"),
        ("合同到期员工不续签", "公司维持/提高条件续订，员工不同意续订的，公司可终止且不需支付经济补偿（第46条第5项但书）。"),
        ("试用期请假超过5天", "按手册约定自动顺延试用期，并书面通知员工。"),
        ("试用期考核不合格", "须有客观、量化的录用条件作为依据（详见《试用期工作目标书》），并保留考核原始记录。"),
    ]
    for title, desc in edges:
        story.append(Paragraph(f'<b>{title}</b>', H3))
        story.append(Paragraph(desc, BODY_IND))

    # ── Section 8: Testing ──
    story.append(PageBreak())
    story.append(Paragraph("八、验证与测试计划", H0))
    story.append(make_hr())
    testing = [
        ["验证类型", "方法", "覆盖范围"],
        ["法条合规审查", "逐条对照《劳动合同法》原文，\n由法务/合规人员审核", "解除、调岗、工资扣除、\n自动离职全部条款"],
        ["表单字段完整性", "模拟填写每份模板", "必填项、签章栏、日期栏"],
        ["流程闭环测试", "串联入职→试用→\n转正/解除全流程", "正常路径 + 异常路径"],
        ["边界场景检查", "逐项触发已列出的\n边界场景", "6个边界场景全覆盖"],
        ["劳动仲裁模拟", "选取修正前后条款各3组，\n模拟仲裁员判断", "确认修正后条款的\n仲裁可支持性"],
        ["模板渲染检查", "PDF渲染为页面截图", "布局完整、分页合理"],
    ]
    t = Table(testing, colWidths=[35*mm, 55*mm, 56*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)

    # ── Appendix: Index ──
    story.append(PageBreak())
    story.append(Paragraph("附：文件目录索引", H0))
    story.append(make_hr())
    story.append(para("以下为所有模板文件的完整索引，文件位于 output/pdf/templates/ 目录下："))
    story.append(Spacer(1, 3*mm))

    index_data = [["编号", "文件名", "文件大小"]]
    import glob
    pdf_dir = os.path.join(OUTPUT_DIR, "templates")
    for f in sorted(glob.glob(os.path.join(pdf_dir, "*.pdf"))):
        name = os.path.basename(f)
        size = os.path.getsize(f)
        index_data.append([name[:2], name, f"{size:,} bytes"])

    t = Table(index_data, colWidths=[12*mm, 80*mm, 30*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)

    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("— 全文完 —", ParagraphStyle("END", fontName="SimHei", fontSize=12, alignment=TA_CENTER, spaceBefore=10*mm)))
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("本计划书根据《东南股份员工手册》[劳动法合规修订版]编制", SMALL))
    story.append(Paragraph("编制日期：2026年6月15日    编制部门：综合管理部", SMALL))

    print(f"OK: 实施计划书.pdf → {doc.filename}")
    return doc.filename

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    build()
