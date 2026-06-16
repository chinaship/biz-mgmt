#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Templates 12-21 for 东南股份 Employee Onboarding & Contract Management
Append this to generate_templates.py or run standalone to generate the remaining templates
"""

import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable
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

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "pdf", "templates")

TITLE_STYLE = ParagraphStyle("TCN", fontName="SimHei", fontSize=20, alignment=TA_CENTER, spaceAfter=6*mm)
SUBTITLE_STYLE = ParagraphStyle("SCN", fontName="SimSun", fontSize=11, alignment=TA_CENTER, spaceAfter=10*mm, textColor=colors.HexColor("#555555"))
H1_STYLE = ParagraphStyle("H1C", fontName="SimHei", fontSize=14, spaceBefore=8*mm, spaceAfter=4*mm)
H2_STYLE = ParagraphStyle("H2C", fontName="SimHei", fontSize=12, spaceBefore=5*mm, spaceAfter=3*mm)
H3_STYLE = ParagraphStyle("H3C", fontName="SimHei", fontSize=10.5, spaceBefore=3*mm, spaceAfter=2*mm)
BODY_STYLE = ParagraphStyle("BCN", fontName="SimSun", fontSize=10, leading=16, spaceAfter=2*mm, alignment=TA_JUSTIFY)
BODY_INDENT_STYLE = ParagraphStyle("BIC", fontName="SimSun", fontSize=10, leading=16, spaceAfter=2*mm, leftIndent=8*mm, alignment=TA_JUSTIFY)
SMALL_STYLE = ParagraphStyle("SC", fontName="SimSun", fontSize=8.5, leading=13, spaceAfter=1*mm, textColor=colors.HexColor("#666666"))
NOTE_STYLE = ParagraphStyle("NC", fontName="KaiTi", fontSize=9.5, leading=14, spaceAfter=2*mm, leftIndent=4*mm, textColor=colors.HexColor("#333333"))
CHECK_ITEM_STYLE = ParagraphStyle("CIC", fontName="SimSun", fontSize=10, leading=16, leftIndent=6*mm, spaceAfter=1*mm)

def make_hr():
    return HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#aaaaaa"), spaceAfter=3*mm, spaceBefore=3*mm)

def company_info_block():
    data = [
        [Paragraph("南京东南工业装备股份有限公司", ParagraphStyle("CoN", fontName="SimHei", fontSize=16, alignment=TA_CENTER))],
        [Paragraph("NANJING SOUTHEAST INDUSTRIAL EQUIPMENT CO., LTD.",
          ParagraphStyle("CoE", fontName="SimSun", fontSize=8, alignment=TA_CENTER, textColor=colors.HexColor("#888888")))],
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

def doc_number():
    return Paragraph("文件编号：SEC-HR-________  版本号：V1.0  密级：内部资料", SMALL_STYLE)

# ── Template 12: 合同续签审批表 ────────────────────────────────────────
def template_contract_renewal():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "12-合同续签审批表.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1, 6*mm), company_info_block(), Spacer(1, 4*mm),
             Paragraph("合同续签审批表", TITLE_STYLE), make_hr()]
    for l, v in [("员工姓名","____________________"),("部门","____________________"),("岗位","____________________"),
                 ("现合同期限","______年____月____日至______年____月____日"),("入职日期","______年____月____日")]:
        story.append(Paragraph(f'<b>{l}</b>：{v}', BODY_STYLE))
    story += [Spacer(1,3*mm), Paragraph("一、部门续签意见", H3_STYLE),
              Paragraph("续签意向：□ 同意续签  □ 不同意续签（合同到期终止）", BODY_INDENT_STYLE),
              Paragraph("建议续签期限：□ 固定期限____年  □ 无固定期限", BODY_INDENT_STYLE),
              Spacer(1,2*mm), Paragraph("续签理由/工作表现评价：", BODY_STYLE),
              Spacer(1,8*mm), Paragraph("_______________________________________________________________________________", BODY_STYLE),
              Paragraph("部门负责人签字：____________________  日期：______年____月____日", BODY_STYLE),
              Spacer(1,3*mm), Paragraph("二、综合管理部审核", H3_STYLE),
              Paragraph("审核意见：____________________  签字：____________________  日期：______年____月____日", BODY_STYLE),
              Paragraph("三、总经理审批", H3_STYLE),
              Paragraph("审批意见：□ 批准  □ 不批准", BODY_INDENT_STYLE),
              Paragraph("签字：____________________  日期：______年____月____日", BODY_STYLE),
              Spacer(1,6*mm), make_hr(),
              Paragraph("本人确认续签意向：", BODY_STYLE),
              Paragraph("□ 同意续签  □ 不同意续签（合同到期不再续签）", BODY_INDENT_STYLE),
              Paragraph("员工签字：____________________  日期：______年____月____日", BODY_STYLE),
              Spacer(1,2*mm),
              Paragraph("【注意】如双方同意续签，应在原合同期满前三十日内重新订立劳动合同。", NOTE_STYLE)]
    return doc.filename

# ── Template 13: 劳动合同变更协议 ────────────────────────────────────
def template_contract_amendment():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "13-劳动合同变更协议.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("劳动合同变更协议", TITLE_STYLE), make_hr(),
             Paragraph("甲方：南京东南工业装备股份有限公司", BODY_STYLE),
             Paragraph("乙方：____________________  身份证号：____________________", BODY_STYLE),
             Paragraph("原合同签订日期：______年____月____日  期限：______年____月____日至______年____月____日", BODY_STYLE),
             Spacer(1,3*mm), Paragraph("经甲乙双方协商一致，同意对原劳动合同作如下变更：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("变更事项（可多选）：", H3_STYLE)]
    for item in ["□ 工作岗位变更：原岗位____________________ 变更为____________________",
                 "□ 工作地点变更：原地点____________________ 变更为____________________",
                 "□ 劳动报酬变更：原薪资________元/月 变更为________元/月",
                 "□ 合同期限变更：原期限____________________ 变更为____________________",
                 "□ 工时制度变更：原____________________ 变更为____________________",
                 "□ 其他变更：______________________________________________________________"]:
        story.append(Paragraph(item, BODY_INDENT_STYLE))
    story += [Spacer(1,3*mm), Paragraph("变更事由：", H3_STYLE),
              Paragraph("□ 员工不胜任工作，经培训/调整后仍不胜任，协商一致调整", BODY_INDENT_STYLE),
              Paragraph("□ 客观情况发生重大变化，经协商一致变更", BODY_INDENT_STYLE),
              Paragraph("□ 生产经营需要，经双方协商一致", BODY_INDENT_STYLE),
              Paragraph("□ 员工本人提出申请", BODY_INDENT_STYLE),
              Paragraph("□ 其他：____________________", BODY_INDENT_STYLE),
              Spacer(1,3*mm), Paragraph("变更生效日期：______年____月____日", H3_STYLE),
              Paragraph("除上述变更事项外，原劳动合同的其他条款继续有效。", NOTE_STYLE),
              Spacer(1,8*mm), make_hr()]
    sig_data = [
        [Paragraph("甲方（盖章）：南京东南工业装备股份有限公司", BODY_STYLE), Paragraph("乙方（签字）：____________________", BODY_STYLE)],
        [Paragraph("授权代表：____________________", BODY_STYLE), Paragraph("", BODY_STYLE)],
        [Paragraph("日期：______年____月____日", BODY_STYLE), Paragraph("日期：______年____月____日", BODY_STYLE)],
    ]
    story += [
        Table(sig_data, colWidths=[80*mm,80*mm],
              style=TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4)])),
        Spacer(1,2*mm), Paragraph("本协议一式两份，甲乙双方各执一份。", SMALL_STYLE)]
    return doc.filename

# ── Template 14: 解除劳动合同通知书（公司方） ──────────────────────────
def template_termination_by_company():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "14-解除劳动合同通知书（公司方）.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("解除劳动合同通知书（公司方）", TITLE_STYLE), make_hr(),
             Paragraph("__________先生/女士：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("您与公司于______年____月____日签订的劳动合同，现因以下情形通知解除：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("【第39条——无需提前通知、无需支付经济补偿】", H3_STYLE),
             Paragraph("□ 在试用期间被证明不符合录用条件（详见录用条件确认书）", BODY_INDENT_STYLE),
             Paragraph("□ 严重违反公司规章制度（具体违纪事实：____________________）", BODY_INDENT_STYLE),
             Paragraph("□ 严重失职、营私舞弊，给公司造成重大损害（损失金额约________元）", BODY_INDENT_STYLE),
             Paragraph("□ 劳动者同时与其他用人单位建立劳动关系，对完成本单位工作造成严重影响，或经公司提出拒不改正", BODY_INDENT_STYLE),
             Paragraph("□ 以欺诈手段使公司在违背真实意思下订立劳动合同", BODY_INDENT_STYLE),
             Paragraph("□ 被依法追究刑事责任", BODY_INDENT_STYLE),
             Spacer(1,2*mm),
             Paragraph("【第40条——提前30日通知或额外支付一个月工资，依法支付经济补偿】", H3_STYLE),
             Paragraph("□ 员工患病或非因工负伤，医疗期满后不能从事原工作也不能从事另行安排的工作", BODY_INDENT_STYLE),
             Paragraph("□ 员工不能胜任工作，经过培训或调整岗位后仍不能胜任", BODY_INDENT_STYLE),
             Paragraph("□ 客观情况发生重大变化，致使合同无法履行，经协商未能就变更达成协议", BODY_INDENT_STYLE),
             Spacer(1,3*mm), Paragraph("解除生效日期：______年____月____日", H3_STYLE),
             Paragraph("工作交接期限：______年____月____日前", BODY_STYLE),
             Paragraph("请于上述日期前到综合管理部办理离职交接手续。如有异议，可依法申请劳动争议仲裁。", BODY_INDENT_STYLE),
             Spacer(1,2*mm), Paragraph("经济补偿说明：", H3_STYLE),
             Paragraph("□ 依据《劳动合同法》第46条，本次解除属于应支付经济补偿的情形。金额将依法核算。", BODY_INDENT_STYLE),
             Paragraph("□ 依据《劳动合同法》第39条，本次解除不属于应支付经济补偿的情形。", BODY_INDENT_STYLE),
             Spacer(1,3*mm), make_hr()]
    sig_data = [
        [Paragraph("南京东南工业装备股份有限公司（盖章）", BODY_STYLE), Paragraph("员工签收：____________________", BODY_STYLE)],
        [Paragraph("日期：______年____月____日", BODY_STYLE), Paragraph("日期：______年____月____日", BODY_STYLE)],
        [Paragraph("送达方式：□ 当面送达 □ EMS邮寄 □ 其他：________", SMALL_STYLE), Paragraph("", SMALL_STYLE)],
    ]
    story += [Table(sig_data, colWidths=[80*mm,80*mm],
              style=TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4)])),
              Spacer(1,2*mm),
              Paragraph("【合规提示】如员工拒绝签收，公司应以EMS邮寄至员工登记住址，保留邮寄凭证作为送达证据。", NOTE_STYLE)]
    return doc.filename

# ── Template 15: 解除劳动合同通知书（员工方） ──────────────────────────
def template_resignation_by_employee():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "15-解除劳动合同通知书（员工方）.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("解除劳动合同通知书（员工方）", TITLE_STYLE), make_hr(),
             Paragraph("致南京东南工业装备股份有限公司：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("本人____________________（身份证号：____________________），现正式向公司提出解除劳动合同。", BODY_STYLE),
             Spacer(1,3*mm), Paragraph("解除类型：", H3_STYLE),
             Paragraph("□ 员工主动辞职（依据《劳动合同法》第37条）", BODY_INDENT_STYLE),
             Paragraph("  试用期内提前3日通知：拟离职日期______年____月____日", BODY_INDENT_STYLE),
             Paragraph("  转正后提前30日通知：拟离职日期______年____月____日", BODY_INDENT_STYLE),
             Paragraph("□ 因公司存在以下情形，依据《劳动合同法》第38条即时解除：", BODY_INDENT_STYLE),
             Paragraph("  □ 未按照劳动合同约定提供劳动保护或劳动条件", BODY_INDENT_STYLE),
             Paragraph("  □ 未及时足额支付劳动报酬", BODY_INDENT_STYLE),
             Paragraph("  □ 未依法缴纳社会保险费", BODY_INDENT_STYLE),
             Paragraph("  □ 其他：____________________", BODY_INDENT_STYLE),
             Spacer(1,3*mm),
             Paragraph("本通知自发出之日起生效。请公司及时安排工作交接，并依法办理劳动合同解除手续及工资结算。", BODY_STYLE),
             Spacer(1,8*mm), make_hr(),
             Paragraph("员工签字：____________________  日期：______年____月____日", BODY_STYLE),
             Paragraph("公司签收人：____________________  日期：______年____月____日", BODY_STYLE),
             Spacer(1,2*mm),
             Paragraph("【重要提示】员工提前三十日书面通知即可解除劳动合同，无需公司批准。通知期满，劳动合同即告解除。", NOTE_STYLE)]
    return doc.filename

# ── Template 16: 劳动合同终止通知书 ──────────────────────────────────
def template_contract_expiry():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "16-劳动合同终止通知书.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("劳动合同终止通知书", TITLE_STYLE), make_hr(),
             Paragraph("__________先生/女士：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("您与公司于______年____月____日签订的劳动合同，现因以下情形终止：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("终止依据（请勾选）：", H3_STYLE),
             Paragraph("□ 劳动合同期满，公司决定不再续签（《劳动合同法》第44条第1项）", BODY_INDENT_STYLE),
             Paragraph("  说明：公司维持/提高条件续签，员工不同意续签 □ 是 □ 否", BODY_INDENT_STYLE),
             Paragraph("□ 劳动者开始依法享受基本养老保险待遇（第44条第2项）", BODY_INDENT_STYLE),
             Paragraph("□ 劳动者死亡或被人民法院宣告死亡/失踪（第44条第3项）", BODY_INDENT_STYLE),
             Paragraph("□ 公司被依法宣告破产（第44条第4项）", BODY_INDENT_STYLE),
             Paragraph("□ 公司被吊销营业执照、责令关闭、撤销或提前解散（第44条第5项）", BODY_INDENT_STYLE),
             Paragraph("□ 法律、行政法规规定的其他情形", BODY_INDENT_STYLE),
             Spacer(1,3*mm), Paragraph("终止生效日期：______年____月____日", H3_STYLE),
             Paragraph("工作交接期限：______年____月____日前", BODY_STYLE),
             Spacer(1,2*mm), Paragraph("经济补偿说明：", H3_STYLE),
             Paragraph("□ 依据《劳动合同法》第46条，本次终止属于应支付经济补偿的情形。金额将依法核算。", BODY_INDENT_STYLE),
             Paragraph("□ 本次终止不属于应支付经济补偿的情形。", BODY_INDENT_STYLE),
             Spacer(1,3*mm), make_hr()]
    sig_data = [
        [Paragraph("南京东南工业装备股份有限公司（盖章）", BODY_STYLE), Paragraph("员工签收：____________________", BODY_STYLE)],
        [Paragraph("日期：______年____月____日", BODY_STYLE), Paragraph("日期：______年____月____日", BODY_STYLE)],
    ]
    story += [Table(sig_data, colWidths=[80*mm,80*mm],
              style=TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4)]))]
    return doc.filename

# ── Template 17: 离职交接清单 ────────────────────────────────────────
def template_clearance_checklist():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "17-离职交接清单.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("离职交接清单", TITLE_STYLE),
             Paragraph("（请逐项完成交接，相关责任人在对应栏目签字确认）", SUBTITLE_STYLE), make_hr(),
             Paragraph("员工姓名：____________________  部门：____________________  岗位：____________________", BODY_STYLE),
             Paragraph("入职日期：______年____月____日  最后工作日：______年____月____日", BODY_STYLE),
             Spacer(1,3*mm)]
    items = [
        ["交接项目", "具体内容", "责任人签字", "日期"],
        ["所在部门", "工作资料、文件、代码、密码等移交\n已完成工作说明\n未完成工作清单", "__________", "______年____月____日"],
        ["库房/物料", "归还领用的工具、设备、物料等", "__________", "______年____月____日"],
        ["IT/信息系统", "归还电脑、账号权限关闭\n办公系统、邮箱停用", "__________", "______年____月____日"],
        ["后勤保障", "归还工服、工牌、钥匙、办公用品等", "__________", "______年____月____日"],
        ["综合管理部", "归还《员工手册》\n员工上岗证回收\n社保/公积金停缴办理", "__________", "______年____月____日"],
    ]
    t = Table(items, colWidths=[28*mm, 62*mm, 30*mm, 30*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('ALIGN',(0,0),(0,-1),'CENTER'), ('ALIGN',(2,0),(3,-1),'CENTER'),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),4), ('BOTTOMPADDING',(0,0),(-1,-1),4),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story += [t, Spacer(1,3*mm),
              Paragraph("工资结算确认（由财务部填写）：", H3_STYLE),
              Paragraph("应发工资期间：______年____月____日至______年____月____日", BODY_INDENT_STYLE),
              Paragraph("应发金额：人民币________元", BODY_INDENT_STYLE),
              Paragraph("扣款项目及金额：____________________", BODY_INDENT_STYLE),
              Paragraph("实发金额：人民币________元", BODY_INDENT_STYLE),
              Paragraph("发薪日期：______年____月____日", BODY_INDENT_STYLE),
              Paragraph("财务经办人签字：____________________  日期：______年____月____日", BODY_STYLE),
              Spacer(1,2*mm),
              Paragraph("【重要】公司依法结算您实际工作期间的工资。对于实际经济损失，公司保留依法追偿的权利（《劳动合同法》第90条）。", NOTE_STYLE),
              Spacer(1,3*mm), make_hr()]
    sig_data = [
        [Paragraph("员工确认以上交接及工资结算内容无误：", BODY_STYLE)],
        [Paragraph("员工签字：____________________  日期：______年____月____日", BODY_STYLE)],
        [Paragraph("综合管理部经办人：____________________  日期：______年____月____日", BODY_STYLE)],
    ]
    story.append(Table(sig_data, colWidths=[160*mm]))
    return doc.filename

# ── Template 18: 调岗审批表 ──────────────────────────────────────────
def template_transfer_approval():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "18-调岗审批表.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("调岗审批表", TITLE_STYLE), make_hr()]
    for l, v in [("员工姓名","____________________"),("部门","____________________"),("现岗位","____________________"),
                 ("入职日期","______年____月____日"),("现薪酬","________元/月")]:
        story.append(Paragraph(f'<b>{l}</b>：{v}', BODY_STYLE))
    story += [Spacer(1,3*mm), Paragraph("一、拟调信息", H3_STYLE),
              Paragraph("拟调部门：____________________", BODY_INDENT_STYLE),
              Paragraph("拟调岗位：____________________", BODY_INDENT_STYLE),
              Paragraph("拟调薪酬：________元/月（调薪幅度：____%）", BODY_INDENT_STYLE),
              Paragraph("拟生效日期：______年____月____日", BODY_INDENT_STYLE),
              Spacer(1,3*mm), Paragraph("二、调岗事由", H3_STYLE)]
    reasons = [
        "□ 客观经营需要（部门调整/岗位撤销/业务变化），已与员工协商一致",
        "□ 员工不能胜任工作，经培训/调整岗位后仍不能胜任，协商一致调整",
        "□ 劳动合同订立时的客观情况发生重大变化，经协商一致调整",
        "□ 员工主动申请调岗",
        "□ 其他：____________________",
    ]
    for r in reasons:
        story.append(Paragraph(r, BODY_INDENT_STYLE))
    story += [Spacer(1,3*mm), Paragraph("三、审批流程", H3_STYLE)]
    appr = [
        ["审批层级", "意见", "签字", "日期"],
        ["现任部门负责人", "□ 同意 □ 不同意", "__________", "______年____月____日"],
        ["拟调部门负责人", "□ 同意 □ 不同意", "__________", "______年____月____日"],
        ["综合管理部", "□ 同意 □ 不同意", "__________", "______年____月____日"],
        ["总经理", "□ 批准 □ 不批准", "__________", "______年____月____日"],
    ]
    t = Table(appr, colWidths=[32*mm, 30*mm, 28*mm, 28*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),9),
        ('ALIGN',(0,0),(0,-1),'CENTER'), ('ALIGN',(1,0),(3,-1),'CENTER'),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'), ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),6), ('BOTTOMPADDING',(0,0),(-1,-1),6),
    ]))
    story += [t, Spacer(1,3*mm), make_hr(),
              Paragraph("【员工确认——调岗须双方协商一致】", H3_STYLE),
              Paragraph("本人已知悉并理解上述调岗内容：", BODY_STYLE),
              Paragraph("□ 本人同意本次岗位调整", BODY_INDENT_STYLE),
              Paragraph("□ 本人不同意本次岗位调整（按《劳动合同法》第40条相关规定处理）", BODY_INDENT_STYLE),
              Paragraph("员工签字：____________________  日期：______年____月____日", BODY_STYLE),
              Paragraph("【注意】调岗属于变更劳动合同内容，须双方协商一致并签署书面变更协议。无法协商一致的，按《劳动合同法》第40条处理。单方强制调岗为无效行为。", NOTE_STYLE)]
    return doc.filename

# ── Template 19: 调岗通知书 ──────────────────────────────────────────
def template_transfer_notice():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "19-调岗通知书.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("调岗通知书", TITLE_STYLE), make_hr(),
             Paragraph("__________先生/女士：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("经双方协商一致，现对您的工作岗位作如下调整：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("一、调整内容", H3_STYLE),
             Paragraph("原部门：____________________  原岗位：____________________  原薪酬：________元/月", BODY_INDENT_STYLE),
             Paragraph("拟调部门：____________________  拟调岗位：____________________  拟调薪酬：________元/月", BODY_INDENT_STYLE),
             Paragraph("调岗生效日期：______年____月____日", BODY_INDENT_STYLE),
             Spacer(1,3*mm), Paragraph("二、调岗依据", H3_STYLE),
             Paragraph("□ 客观经营需要（部门调整/岗位撤销/业务变化），经协商一致", BODY_INDENT_STYLE),
             Paragraph("□ 员工不能胜任工作，经培训或调整后仍不能胜任，经协商一致", BODY_INDENT_STYLE),
             Paragraph("□ 劳动合同订立时的客观情况发生重大变化，经协商一致", BODY_INDENT_STYLE),
             Paragraph("□ 员工主动申请，经公司审核同意", BODY_INDENT_STYLE),
             Paragraph("□ 其他：____________________", BODY_INDENT_STYLE),
             Spacer(1,3*mm), Paragraph("三、报到要求", H3_STYLE),
             Paragraph("请在收到本通知后3天内完成工作交接，并到新岗位报到。超期未报到按旷工处理（旷工达2日以上视为自动离职）。", BODY_INDENT_STYLE),
             Spacer(1,3*mm), Paragraph("四、其他说明", H3_STYLE),
             Paragraph("其他劳动合同条款不变。如您对本次调岗有异议，可向综合管理部或公司总经理申诉。", BODY_INDENT_STYLE),
             Spacer(1,8*mm), make_hr()]
    sig_data = [
        [Paragraph("南京东南工业装备股份有限公司（盖章）", BODY_STYLE), Paragraph("员工签收：____________________", BODY_STYLE)],
        [Paragraph("日期：______年____月____日", BODY_STYLE), Paragraph("日期：______年____月____日", BODY_STYLE)],
    ]
    story += [Table(sig_data, colWidths=[80*mm,80*mm],
              style=TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4)]))]
    return doc.filename

# ── Template 20: 员工手册签收声明 ────────────────────────────────────
def template_handbook_receipt():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "20-员工手册签收声明.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("员工手册签收声明", TITLE_STYLE), make_hr(),
             Spacer(1,3*mm),
             Paragraph("致南京东南工业装备股份有限公司：", BODY_STYLE), Spacer(1,3*mm),
             Paragraph("本人承诺在与公司签订劳动合同时，公司规章制度和岗位职责我已学习和明确，并愿意在劳动合同履行的过程中严格遵守公司及部门规定的各项管理、考勤及一切运行制度，遵守公司会议纪要中要求的各项合理规定；遵守公司分组讨论后通过并已有实际应用的一切制度；若有违反，愿意接受公司相关激励及行政考核，触犯法律的，愿承担法律责任。", BODY_INDENT_STYLE),
             Spacer(1,2*mm),
             Paragraph("本人已收到公司发给的《员工手册》，本人阅读后，完全了解员工的权利、义务和责任，现郑重声明，我愿认真履行《员工手册》各项权利和义务，为公司的发展作出积极贡献。", BODY_INDENT_STYLE),
             Spacer(1,3*mm),
             Paragraph("本人知悉《员工手册》中关于劳动合同解除、调岗、薪酬调整等条款均已依据《中华人民共和国劳动法》《劳动合同法》进行了合规修订。", NOTE_STYLE),
             Spacer(1,8*mm), make_hr(),
             Paragraph("员工签字：____________________  日期：______年____月____日", BODY_STYLE),
             Paragraph("综合管理部经办人：____________________  日期：______年____月____日", BODY_STYLE)]
    return doc.filename

# ── Template 21: 个人信息变更登记表 ──────────────────────────────────
def template_info_change():
    doc = SimpleDocTemplate(os.path.join(OUTPUT_DIR, "21-个人信息变更登记表.pdf"), pagesize=A4, 
        topMargin=15*mm, bottomMargin=15*mm, leftMargin=20*mm, rightMargin=20*mm)
    story = [doc_number(), Spacer(1,6*mm), company_info_block(), Spacer(1,4*mm),
             Paragraph("个人信息变更登记表", TITLE_STYLE), make_hr(),
             Paragraph("员工姓名：____________________  部门：____________________  岗位：____________________", BODY_STYLE),
             Spacer(1,3*mm),
             Paragraph("一、变更内容（请在变更项目前打勾，并填写新信息）", H3_STYLE)]
    changes = [
        "□ 联系电话：原____________________ 变更为____________________",
        "□ 家庭住址：原____________________ 变更为____________________",
        "□ 紧急联系人：原____________________ 变更为____________________",
        "□ 紧急联系人电话：原____________________ 变更为____________________",
        "□ 学历/教育信息：原____________________ 变更为____________________",
        "□ 专业技术资格：原____________________ 变更为____________________",
        "□ 婚姻状况：原____________________ 变更为____________________",
        "□ 子女信息：原____________________ 变更为____________________",
        "□ 银行卡号：原____________________ 变更为____________________",
        "□ 其他：____________________________________________________________",
    ]
    for c in changes:
        story.append(Paragraph(c, BODY_INDENT_STYLE))
    story += [Spacer(1,3*mm), Paragraph("二、变更原因", H3_STYLE),
              Spacer(1,4*mm), Paragraph("_______________________________________________________________________________", BODY_STYLE),
              Spacer(1,3*mm), Paragraph("三、相关证明材料", H3_STYLE),
              Paragraph("□ 已附相关证明材料（文件名称：____________________）", BODY_INDENT_STYLE),
              Paragraph("□ 后续补交（承诺补交日期：______年____月____日）", BODY_INDENT_STYLE),
              Spacer(1,8*mm), make_hr(),
              Paragraph("本人保证上述变更信息真实、准确。如提供虚假信息，本人承担由此产生的一切法律后果。", BODY_STYLE),
              Spacer(1,2*mm),
              Paragraph("员工签字：____________________  日期：______年____月____日", BODY_STYLE),
              Paragraph("综合管理部确认：____________________  日期：______年____月____日", BODY_STYLE)]
    return doc.filename

# ── MAIN ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    templates = [
        ("12-合同续签审批表", template_contract_renewal),
        ("13-劳动合同变更协议", template_contract_amendment),
        ("14-解除劳动合同通知书（公司方）", template_termination_by_company),
        ("15-解除劳动合同通知书（员工方）", template_resignation_by_employee),
        ("16-劳动合同终止通知书", template_contract_expiry),
        ("17-离职交接清单", template_clearance_checklist),
        ("18-调岗审批表", template_transfer_approval),
        ("19-调岗通知书", template_transfer_notice),
        ("20-员工手册签收声明", template_handbook_receipt),
        ("21-个人信息变更登记表", template_info_change),
    ]
    print(f"Generating remaining templates in: {OUTPUT_DIR}")
    print("=" * 60)
    for name, func in templates:
        try:
            func()
            print(f"  OK  [{name}]")
        except Exception as e:
            print(f"  FAIL [{name}]: {e}")
    print("=" * 60)
    print("Done!")
