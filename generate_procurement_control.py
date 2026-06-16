#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
东南股份 采购控制流程 — 基于用友ERP
Generate the procurement control process PDF
"""

import os, glob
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
from swimlane_utils import make_swimlane
from swimlane_data import (sw_plan, sw_requisition, sw_supplier, sw_price,
       sw_contract, sw_order, sw_receiving, sw_settlement, sw_return)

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
CELL_S = ParagraphStyle("CS", fontName="SimSun", fontSize=8, leading=12)

def make_hr():
    return HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#aaaaaa"), spaceAfter=3*mm, spaceBefore=3*mm)

def para(text, style=BODY):
    return Paragraph(text, style)

def bullet(text, indent=20):
    return Paragraph(f'•&nbsp;&nbsp;{text}', ParagraphStyle("BUL", fontName="SimSun", fontSize=10, leading=17, spaceAfter=1.5*mm, leftIndent=indent*mm))

def sub_bullet(text, indent=34):
    return Paragraph(f'&nbsp;&nbsp;&nbsp;&nbsp;—&nbsp;{text}', ParagraphStyle("SBUL", fontName="SimSun", fontSize=10, leading=17, spaceAfter=1*mm, leftIndent=indent*mm))

def build():
    doc = SimpleDocTemplate(
        os.path.join(OUTPUT_DIR, "采购控制流程-基于用友ERP.pdf"),
        pagesize=A4,
        topMargin=28*mm, bottomMargin=18*mm,
        leftMargin=22*mm, rightMargin=22*mm
    )
    apply_logo(doc)
    story = []

    # ── Cover Page ──
    story.append(Spacer(1, 30*mm))
    story.append(Paragraph("南京东南工业装备股份有限公司", ParagraphStyle("CO", fontName="SimHei", fontSize=18, alignment=TA_CENTER)))
    story.append(Spacer(1, 8*mm))
    story.append(Paragraph("采购控制流程", ParagraphStyle("PT", fontName="SimHei", fontSize=24, alignment=TA_CENTER, spaceAfter=6*mm)))
    story.append(Paragraph("基于用友ERP系统 &nbsp;·&nbsp; 内控管理手册", ParagraphStyle("PS", fontName="SimSun", fontSize=13, alignment=TA_CENTER, textColor=colors.HexColor("#555555"), spaceAfter=15*mm)))
    story.append(make_hr())
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("版本：V1.0", BODY))
    story.append(Paragraph("密级：内部资料", BODY))
    story.append(Paragraph("编制部门：综合管理部 / 采购部", BODY))
    story.append(Paragraph("日期：2026年6月", BODY))
    story.append(Paragraph("本流程同时适用于东南股份下属子公司——动装电科（南京）机电有限公司。", NOTE))
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("适用范围：本流程规范公司所有生产性物料、非生产性物资及服务的采购活动，覆盖从需求识别到付款结算的全生命周期管理。", NOTE))
    story.append(PageBreak())

    # ── Table of Contents ──
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("目&nbsp;&nbsp;录", H0))
    story.append(make_hr())
    toc_items = [
        "一、项目背景与目标",
        "二、采购控制核心原则",
        "三、采购组织与职责分工",
        "四、采购流程详细设计",
        "    4.1&nbsp;&nbsp;采购计划管理",
        "    4.2&nbsp;&nbsp;请购管理",
        "    4.3&nbsp;&nbsp;供应商管理",
        "    4.4&nbsp;&nbsp;询价/招标/比价管理",
        "    4.5&nbsp;&nbsp;采购合同管理",
        "    4.6&nbsp;&nbsp;采购订单管理",
        "    4.7&nbsp;&nbsp;到货/检验/入库管理",
        "    4.8&nbsp;&nbsp;采购结算与付款管理",
        "    4.9&nbsp;&nbsp;退货与索赔管理",
        "五、权限控制与不相容职务分离",
        "六、用友ERP系统配置要点",
        "七、常见风险与控制措施",
        "八、附录：表单模板清单",
    ]
    for item in toc_items:
        story.append(Paragraph(item, ParagraphStyle("TOC", fontName="SimSun", fontSize=11, leading=22, spaceAfter=2*mm)))
    story.append(PageBreak())

    # ── Section 1: Background ──
    story.append(Paragraph("一、项目背景与目标", H0))
    story.append(make_hr())
    story.append(para("采购活动是公司运营的核心环节之一，直接关系到产品质量、成本控制与供应链稳定性。随着公司业务规模的扩大和用友ERP系统的深入应用，建立一套标准化、可执行、可追溯的采购控制流程成为内控管理的迫切需求。"))
    story.append(para("本流程以用友ERP系统为技术平台，结合《企业内部控制基本规范》及配套指引、ISO9001质量管理体系要求，对公司采购业务进行全流程梳理与规范，确保采购活动合规、透明、高效。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("核心目标", H2))
    story.append(bullet("系统性：覆盖采购全生命周期，从需求识别到付款结算"))
    story.append(bullet("合规性：符合内控规范与审计要求，降低经营风险"))
    story.append(bullet("可追溯性：在用友ERP中实现业务流、资金流、信息流的三流合一"))
    story.append(bullet("效率性：通过标准化流程与系统控制减少审批环节冗余"))
    story.append(bullet("成本控制：建立价格管控机制，实现采购成本有效管理"))
    story.append(PageBreak())

    # ── Section 2: Core Principles ──
    story.append(Paragraph("二、采购控制核心原则", H0))
    story.append(make_hr())
    principles = [
        ["原则", "说明", "系统实现方式"],
        ["不相容职务分离",
         "申请与审批分离、采购与验收分离、\n验收与付款分离、付款审批与执行分离",
         "用友ERP通过操作员权限与审批流配置实现岗位隔离"],
        ["预算控制",
         "采购活动须在年度预算及资金计划范围内执行，\n超预算采购需履行追加审批程序",
         "用友预算管理模块（预算控制引擎）进行事前控制与预警"],
        ["价格控制",
         "建立采购价格库与历史价格参考机制，\n大宗物资须经比价或招标流程",
         "用友供应商价格表、比价生单、采购限价控制"],
        ["供应商准入",
         "供应商须经资质审核与现场评估合格后\n方可进入合格供应商名录",
         "用友供应商档案管理+供应商协同平台"],
        ["三单匹配",
         "采购订单、到货单（入库单）、\n采购发票三者须一致后方可结算付款",
         "用友采购结算模块自动进行三单匹配校验"],
        ["全程留痕",
         "所有采购活动须在系统中留下完整、\n不可篡改的操作记录",
         "用友系统日志与审批记录全程可追溯"],
    ]
    t = Table(principles, colWidths=[30*mm, 60*mm, 56*mm], repeatRows=1)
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
    story.append(PageBreak())

    # ── Section 3: Organization & Roles ──
    story.append(Paragraph("三、采购组织与职责分工", H0))
    story.append(make_hr())
    story.append(para("根据不相容职务分离原则，采购业务涉及以下角色与部门。各角色在用友ERP系统中的权限设置须严格对应。"))
    story.append(Spacer(1, 2*mm))
    roles = [
        ["角色/部门", "主要职责", "用友ERP权限", "不相容限制"],
        ["需求部门\n（请购人）",
         "提出采购需求、编制请购单、\n提供技术规格与验收标准",
         "请购单录入权限\n采购申请查询权限",
         "不得兼任采购员\n不得自行采购"],
        ["采购部\n（采购员）",
         "供应商寻源、询价比价、\n编制采购订单、跟单催交",
         "采购订单录入与维护\n供应商档案查看\n询价比价操作权限",
         "不得兼任验收\n不得兼任请购审批"],
        ["采购部\n（采购主管）",
         "采购订单审核、价格审批、\n供应商评估组织",
         "采购订单审核权限\n供应商评估权限\n价格审批权限",
         "审批与执行分离"],
        ["质检部\n（检验员）",
         "到货检验、出具检验报告、\n判定合格/不合格",
         "到货单检验录入\n检验报告查询",
         "不得兼任采购\n不得兼任库管"],
        ["仓储部\n（库管员）",
         "实物验收、办理入库手续、\n库存台账管理",
         "采购入库单录入\n库存台账维护",
         "不得兼任采购\n不得兼任付款"],
        ["财务部\n（会计/出纳）",
         "发票审核、三单匹配校验、\n付款审批与支付",
         "采购发票录入\n付款单据审核\n结算与凭证生成",
         "付款审批与支付分离\n不得兼任采购"],
        ["综合管理部\n（审计/内控）",
         "采购合规监督、定期审计、\n流程优化",
         "采购全流程查询权限\n审计日志查看",
         "独立监督角色"],
        ["总经理\n（审批人）",
         "重大采购事项审批、\n超预算采购审批",
         "采购订单最终审批\n合同审批",
         "与执行人员分离"],
    ]
    t = Table(roles, colWidths=[24*mm, 40*mm, 38*mm, 44*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),8),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),2),
    ]))
    story.append(t)
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("特别说明", H3))
    story.append(para("对于单笔采购金额在人民币XXXX元以下的零星采购，可在简化流程下执行（详见第4.2节），但仍需保证事后公示与定期审计。"))
    story.append(PageBreak())

    # ── Section 4: Detailed Process Design ──
    story.append(Paragraph("四、采购流程详细设计", H0))
    story.append(make_hr())
    story.append(para("以下流程按采购业务的发生顺序逐一描述，每个子流程均说明其起点、操作步骤、审批节点、用友ERP系统操作要点及关键控制点。"))

    # -- 4.1 Procurement Planning --
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("4.1&nbsp;&nbsp;采购计划管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("采购计划是采购活动的起点。生产性物料应尽量通过用友ERP的MRP/MPS运算自动生成采购计划，非生产性物资由需求部门根据预算编制采购计划。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("操作流程", H2))
    steps_plan = [
        "生产计划员（或需求部门）在用友ERP中录入MPS主生产计划或独立需求",
        "运行MRP物料需求计划运算，系统自动生成建议采购计划（采购建议）",
        "计划员审核MRP运算结果，调整提前期、最小批量等参数，生成正式采购计划",
        "非生产性物资采购计划由需求部门填写《年度/月度采购计划表》，经部门负责人审批",
        "采购计划提交采购部汇总，采购经理审核计划合理性",
        "超出预算的采购计划须报总经理审批",
        "审批通过的采购计划作为后续请购的依据，在用友ERP中关联请购单或直接生成请购",
    ]
    for s in steps_plan:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_plan = [
        "MRP运算路径：生产制造 → 物料需求计划 → MRP运算 → 生成采购计划",
        "非生产采购计划可使用「采购计划」手工录入或导入",
        "计划版本管理：每次MRP运算生成新的计划版本号，支持追溯",
    ]
    for s in ops_plan:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("关键控制点", H2))
    ctrl_plan = [
        "MRP运算参数须定期维护（提前期、安全库存、批量规则等）",
        "采购计划与预算的联动控制：超预算计划须走例外审批",
    ]
    for s in ctrl_plan:
        story.append(bullet(s))

    story.append(Spacer(1, 3*mm))
    story.append(sw_plan())

    # -- 4.2 Purchase Requisition --
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("4.2&nbsp;&nbsp;请购管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("请购是采购需求的形式化发起。所有采购活动均须以请购单为起点，除非属于紧急采购（见后述）或框架协议下的直接下单。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("操作流程", H2))
    steps_req = [
        "需求部门人员登录用友ERP，进入「采购管理 → 请购单」模块",
        "填写请购单：物料编码、名称、规格型号、数量、需求日期、用途说明、预算科目",
        "生产性物料的请购单应关联采购计划号或MRP建议号",
        "请购单提交后进入审批流程：需求部门主管 → 采购部 → 财务部（预算审核）",
        "单笔请购金额≥XXXXX元时，须经总经理审批",
        "审批通过后请购单自动流转至采购部，采购员据此进行后续采购",
    ]
    for s in steps_req:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("紧急采购处理", H2))
    story.append(para("因生产急需等特殊情况需要紧急采购的，可按以下简化流程处理："))
    steps_urgent = [
        "需求部门电话/口头通知采购部，同时补办请购手续（24小时内完成系统录入）",
        "采购经理可先行安排采购，但须在请购单备注中注明“紧急采购”及原因",
        "紧急采购的事后补单须经总经理确认",
        "紧急采购的频率应纳入月度采购分析报告，作为管理改进的依据",
    ]
    for s in steps_urgent:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_req = [
        "请购单支持手工录入、MRP建议生单、采购计划生单三种来源",
        "预算控制：在系统选项启用「请购单预算控制」，超预算时系统自动拦截或预警",
        "请购单审批流通过工作流（WF）配置，支持多级审批、会签、加签",
    ]
    for s in ops_req:
        story.append(bullet(s))

    story.append(sw_requisition())
    story.append(Spacer(1, 2*mm))
    story.append(PageBreak())
    # -- 4.3 Supplier Management --
    story.append(Paragraph("4.3&nbsp;&nbsp;供应商管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("供应商是采购质量与成本的源头。所有采购活动原则上须从“合格供应商名录”中选择供应商。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("供应商准入流程", H2))
    steps_sup = [
        "采购部收集潜在供应商信息，要求其提交资质材料（营业执照、体系认证、行业许可等）",
        "采购部组织对供应商进行初步评估，填写《供应商准入申请表》",
        "对重要物资（A类物料），须组织质检部、技术部进行现场审核并出具评估报告",
        "审核通过后，采购部在用友ERP中创建供应商档案（供应商编号、基本信息、银行账号、税率等）",
        "供应商档案须经采购经理审核后方可生效",
        "合格供应商名录由采购部维护，定期（每年至少一次）复审",
    ]
    for s in steps_sup:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("供应商评估与分级", H2))
    story.append(para("每年末采购部牵头组织对合格供应商进行绩效评估，评估维度包括："))
    eval_data = [
        ["评估维度", "权重", "评分标准", "数据来源"],
        ["质量表现", "30%", "批次合格率、客诉次数", "质检部/IQC记录"],
        ["交货表现", "25%", "准时交付率、交期偏差", "采购到货记录"],
        ["价格竞争力", "20%", "价格水平、降价配合度", "采购价格库"],
        ["服务配合度", "15%", "售后服务响应、技术配合", "使用部门反馈"],
        ["资质合规", "10%", "资质有效性、合规记录", "供应商档案"],
    ]
    t = Table(eval_data, colWidths=[28*mm, 16*mm, 44*mm, 58*mm], repeatRows=1)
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
    story.append(Spacer(1, 2*mm))
    story.append(para("根据综合评分，供应商分为A（优秀，≥85分）、B（合格，70-84分）、C（待改进，60-69分）、D（不合格，<60分）四级。D级供应商应从名录中移除。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_sup = [
        "供应商档案维护路径：基础设置 → 客商信息 → 供应商档案",
        "建议启用供应商协同（SRM）模块实现线上询价、订单确认、发货通知等",
        "供应商评估可在ERP外进行，也可使用供应商协同平台内置的评价功能",
    ]
    for s in ops_sup:
        story.append(bullet(s))

    story.append(sw_supplier())
    story.append(Spacer(1, 2*mm))
    story.append(PageBreak())
    # -- 4.4 RFQ/Bidding --
    story.append(Paragraph("4.4&nbsp;&nbsp;询价/招标/比价管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("为获取合理价格，采购活动应根据金额大小和物资类型，执行对应的价格确定程序。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("分级管理标准", H2))
    price_tiers = [
        ["金额范围", "适用方式", "操作要求"],
        ["≤XXXX元", "直接采购", "参考历史价格，至少选择1家合格供应商下单"],
        ["XXXX元 ~ XXXXX元", "询价比价", "至少向3家合格供应商询价，填写《比价单》"],
        ["XXXXX元 ~ XXXXXX元", "竞价/议标", "至少5家供应商参与，采购部组织评审会议"],
        [">XXXXXX元", "公开招标", "按公司《招标管理办法》执行，招标文件报法务审核"],
    ]
    t = Table(price_tiers, colWidths=[28*mm, 28*mm, 90*mm], repeatRows=1)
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
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("询价比价操作流程", H2))
    steps_price = [
        "采购员根据请购需求，从合格供应商名录中选择询价对象",
        "采购员通过电话、邮件或用友询价单向供应商发出询价",
        "供应商报价后，采购员将报价录入用友「供应商价格表」或「询价单」",
        "采购员对比各供应商报价，填写《比价/议价记录表》，说明推荐理由",
        "比价结果经采购主管审批，重要采购须财务部会签",
        "审批通过后，选定供应商及价格作为采购订单的基准价格",
    ]
    for s in steps_price:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_price = [
        "询价模块：采购管理 → 询价单，支持向多个供应商一键发送询价",
        "价格表维护：供应商价格表可录入合同价、协议价、历史价，供比价生单时参考",
        "限价控制：在物料档案中设置最高采购限价，采购订单单价超过限价时系统提示或阻止",
        "比价生单：用友支持将比价结果直接生成采购订单，减少重复录入",
    ]
    for s in ops_price:
        story.append(bullet(s))

    story.append(sw_price())
    story.append(Spacer(1, 2*mm))
    story.append(PageBreak())
    # -- 4.5 Contract Management --
    story.append(Paragraph("4.5&nbsp;&nbsp;采购合同管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("大宗采购、长期供货、定制物资等须签订书面采购合同。合同作为采购订单的法律依据，应明确双方权利义务。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("合同审批流程", H2))
    steps_ct = [
        "采购员根据比价/招标结果编制采购合同文本",
        "合同金额≥XXXXX元的须经法务审核（或外部法律顾问审核）",
        "合同经逐级审批：采购主管 → 财务部 → 综合管理部（法务）→ 总经理",
        "审批通过后，采购员组织供应商签章，公司盖章后双方各执一份",
        "采购员在ERP中录入合同信息（合同编号、供应商、有效期、主要条款等）",
        "后续采购订单可直接引用合同，系统自动关联合同价格与条款",
    ]
    for s in steps_ct:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("合同执行跟踪", H2))
    steps_ct2 = [
        "采购员定期更新合同执行状态，在用友ERP中记录交货进度、付款节点",
        "合同变更须签署补充协议并重新审批",
        "合同到期前30天，采购部应启动续签或重新采购程序",
    ]
    for s in steps_ct2:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_ct = [
        "合同管理路径：采购管理 → 采购合同，支持合同模板生成",
        "合同与订单关联：采购订单可引用已生效的采购合同",
        "付款计划可在合同中定义，关联应付管理模块的付款计划",
    ]
    for s in ops_ct:
        story.append(bullet(s))

    story.append(Spacer(1, 3*mm))
    story.append(sw_contract())

    # -- 4.6 Purchase Order --
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("4.6&nbsp;&nbsp;采购订单管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("采购订单（PO）是采购执行的核心单据，是供应商履约的依据，也是后续到货、检验、入库、结算的基础。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("操作流程", H2))
    steps_po = [
        "采购员根据审批通过的请购单，在用友ERP中选择「请购单 → 生成采购订单」",
        "也可在框架合同下直接录入采购订单，关联已生效的采购合同",
        "填写订单详细信息：供应商、物料、数量、单价、税率、交货日期、付款条件",
        "订单单价须在价格表或合同约定的限价范围内",
        "采购订单提交后进入审批流程：采购主管审核 → 财务部审核 → 总经理（超标）",
        "审批通过后，采购员以书面或系统方式向供应商发送订单",
        "供应商确认订单后，采购员在系统中更新订单状态为「已确认」",
    ]
    for s in steps_po:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("订单跟踪与催交", H2))
    steps_po2 = [
        "采购员定期跟踪订单交货进度，临近交期时提醒供应商",
        "供应商逾期未交货的，采购员应发出催交通知并记录原因",
        "订单状态变更（确认、发货、到货、关闭）均应在系统中及时更新",
    ]
    for s in steps_po2:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_po = [
        "订单生成路径：采购管理 → 采购订单 → 请购单生单/合同生单/手工录入",
        "采购订单审批流配置：支持多级审批及金额条件分支",
        "订单锁价：订单审核后自动锁定单价，后续不允许修改（可开启选项控制）",
        "订单关闭：全部收货后系统自动关闭订单，也可手工关闭",
    ]
    for s in ops_po:
        story.append(bullet(s))

    story.append(PageBreak())
    story.append(Spacer(1, 3*mm))
    story.append(sw_order())

    # -- 4.7 Receiving/Inspection/Warehousing --
    story.append(Paragraph("4.7&nbsp;&nbsp;到货/检验/入库管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("到货、检验、入库是采购过程中隔离采购员与实物的关键环节，是防范虚假采购、以次充好的重要控制点。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("操作流程", H2))
    steps_riw = [
        "供应商发货后，采购员在系统中标记订单状态为「已发货」",
        "货物到达公司后，仓储部根据采购订单进行初步核对（数量、外观、包装完整性）",
        "核对无误后，库管员在ERP中参照采购订单生成「到货单」（采购管理 → 到货单）",
        "质检部根据到货单进行质量检验（IQC），出具检验报告",
        "检验合格的物料：库管员办理入库，生成「采购入库单」（库存管理 → 入库）",
        "检验不合格的物料：按《不合格品控制程序》处理（退货、让步接收、降级处理等）",
        "入库完成后，系统自动更新库存台账与采购订单的累计收货数量",
    ]
    for s in steps_riw:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("关键控制点", H2))
    ctrl_riw = [
        "到货单、检验报告、入库单三者均由不同角色完成，互不兼任",
        "入库单的数量不得超过采购订单数量（允许超收比例须在系统参数中设置）",
        "无订单的到货不得办理入库（严格控制）",
        "所有入库须在到货后24小时内完成系统操作",
    ]
    for s in ctrl_riw:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_riw = [
        "到货单路径：采购管理 → 到货单 → 订单生单",
        "入库单路径：库存管理 → 入库业务 → 采购入库单 → 到货单生单",
        "检验流程可在ERP外管理，也可启用质量管理模块进行系统检验",
        "选项设置：入库数量允许超额比例、到货单蓝字/红字管理",
    ]
    for s in ops_riw:
        story.append(bullet(s))

    story.append(Spacer(1, 3*mm))
    story.append(sw_receiving())

    # -- 4.8 Settlement & Payment --
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("4.8&nbsp;&nbsp;采购结算与付款管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("采购结算是确认采购成本、生成应付账款的关键环节，必须严格遵循三单匹配原则。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("操作流程", H2))
    steps_settle = [
        "供应商开具发票后，采购员核对发票内容与采购订单、到货/入库单是否一致",
        "财务部会计在ERP中录入采购发票（采购管理 → 采购发票 / 应付管理 → 应付单）",
        "系统自动进行三单匹配校验：采购订单、入库单、发票在数量、单价、金额上的一致性",
        "匹配成功：系统确认采购成本，生成应付账款凭证",
        "匹配失败：差异部分由采购员与供应商核实，查明原因后更正或做差异处理",
        "应付账款确认后，进入付款排程：财务部根据合同约定账期和资金计划安排付款",
        "付款申请经审批后，出纳在执行付款操作，会计生成付款凭证",
    ]
    for s in steps_settle:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("关键控制点", H2))
    ctrl_settle = [
        "三单匹配由系统自动执行，减少人为干预",
        "发票入账时须有对应的采购订单和入库单（例外须审批）",
        "付款时间严格按照合同约定执行，提前付款须说明理由并审批",
        "出纳不得同时负责应付账款的账务处理",
    ]
    for s in ctrl_settle:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_settle = [
        "采购发票录入：采购管理 → 采购发票（专用发票/普通发票）",
        "采购结算：采购管理 → 采购结算 → 自动结算/手工结算",
        "三单匹配检验：采购结算界面系统自动显示匹配结果",
        "付款处理：应付管理 → 付款处理 → 付款单 → 生成凭证",
        "资金计划可与付款排程关联，控制付款节奏",
    ]
    for s in ops_settle:
        story.append(bullet(s))

    story.append(sw_settlement())
    story.append(Spacer(1, 2*mm))
    story.append(PageBreak())
    # -- 4.9 Return & Claims --
    story.append(Paragraph("4.9&nbsp;&nbsp;退货与索赔管理", H1))
    story.append(Paragraph("流程说明", H2))
    story.append(para("因质量不合格、规格不符、逾期交付等原因需要退货或索赔的，须按规范流程处理。"))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("退货操作流程", H2))
    steps_ret = [
        "质检部或使用部门发现物料不合格，出具不合格报告",
        "采购员与供应商沟通退回事宜，取得供应商确认",
        "库管员在用友ERP中生成红字采购入库单（退货单）",
        "退货单关联原采购订单及原入库单，系统自动扣减库存",
        "财务部根据退货单进行红字发票处理或冲减应付账款",
        "退货出库后，采购员跟踪供应商补货或退款进度",
    ]
    for s in steps_ret:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("索赔管理", H2))
    steps_claim = [
        "因供应商原因造成公司损失的（如质量事故、交期延误导致停产），采购员应启动索赔程序",
        "采购员填写《供应商索赔单》，附相关证据材料（检验报告、停线记录、损失计算等）",
        "索赔金额经财务部与法务审核后，向供应商发出索赔函",
        "供应商确认赔款后，财务部在应付账款中扣抵或单独收取",
    ]
    for s in steps_claim:
        story.append(bullet(s))
    story.append(Spacer(1, 2*mm))
    story.append(Paragraph("用友ERP操作要点", H2))
    ops_ret = [
        "红字入库单：库存管理 → 入库业务 → 采购入库单 → 红字",
        "退补货流程：在采购订单上可查询退货历史记录",
        "索赔金额可在应付管理中做应付冲抵处理",
    ]
    for s in ops_ret:
        story.append(bullet(s))

    story.append(sw_return())
    story.append(Spacer(1, 2*mm))
    story.append(PageBreak())
    # ── Section 5: Access Control & Segregation of Duties ──
    story.append(Paragraph("五、权限控制与不相容职务分离", H0))
    story.append(make_hr())
    story.append(para("在用友ERP系统中，须通过系统权限管理实现以下不相容职务的强制分离。系统管理员应按照岗位职责配置操作员权限，并定期审计。"))
    story.append(Spacer(1, 2*mm))
    segregation = [
        ["业务活动", "执行人", "审核/审批人", "记录人", "控制目标"],
        ["请购", "需求部门人员", "需求部门主管", "系统自动记录", "防止虚报需求"],
        ["采购下单", "采购员", "采购主管", "系统自动记录", "防止私自采购"],
        ["到货验收", "库管员", "质检员（检验）", "系统自动记录", "防止虚假入库"],
        ["入库", "库管员", "仓储主管", "系统自动记录", "防止数据篡改"],
        ["发票录入", "会计（应付）", "财务主管", "系统自动记录", "防止虚假发票"],
        ["付款审批", "财务主管", "总经理/授权人", "系统自动记录", "防止资金挪用"],
        ["付款执行", "出纳", "财务主管确认", "系统自动记录", "防舞弊"],
        ["供应商档案维护", "采购部指定人员", "采购经理", "系统自动记录", "防止私建供应商"],
        ["价格维护", "采购主管", "财务部会签", "系统自动记录", "防止价格舞弊"],
    ]
    t = Table(segregation, colWidths=[22*mm, 28*mm, 28*mm, 30*mm, 38*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),8),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),2),
    ]))
    story.append(t)
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("用友ERP权限配置要点", H2))
    perm_items = [
        "系统管理 → 用户权限 → 设置操作员功能权限和数据权限",
        "按角色（岗位）配置权限模板，同一人员兼任多岗时保留最小必要权限",
        "定期（每季度）审计权限清单，检查是否存在权限冲突",
        "离职人员权限须即时冻结或删除",
        "敏感操作（如删除单据、修改价格）须开启系统日志记录",
    ]
    for s in perm_items:
        story.append(bullet(s))
    story.append(PageBreak())

    # ── Section 6: Yonyou ERP System Configuration ──
    story.append(Paragraph("六、用友ERP系统配置要点", H0))
    story.append(make_hr())
    story.append(para("以下配置项是实现采购控制流程的关键，建议在系统初始化或日常维护中逐一检查确认。"))
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("基础档案配置", H2))
    base_cfg = [
        ["配置项", "说明", "推荐设置"],
        ["物料档案", "启用采购、库存、MRP属性", "按物料分类设定采购类型"],
        ["供应商档案", "启用供应商资质管理", "必填：供应商编码、税号、银行信息"],
        ["仓库档案", "区分生产库、待检库、退货库", "设立待检区仓库"],
        ["采购类型", "区分生产采购、非生产采购、\n固定资产采购、服务采购等", "匹配会计科目"],
        ["费用科目", "采购费用科目设置", "采购运费、关税等科目"],
        ["审批流", "按照组织架构和金额权限\n分级配置审批流程", "启用工作流审批模块"],
        ["预算控制方案", "超预算请购/订单控制方式", "超预算严格控制+例外审批流程"],
    ]
    t = Table(base_cfg, colWidths=[32*mm, 50*mm, 64*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),8.5),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)
    story.append(Spacer(1, 3*mm))
    story.append(Paragraph("业务选项配置", H2))
    opt_cfg = [
        ["配置项", "说明", "推荐设置"],
        ["采购订单限价控制", "订单单价超过物料档案中的\n最高进价时系统控制方式", "严格：超出不能保存"],
        ["入库超收比例", "允许入库数量超过订单\n数量的百分比", "0% 或 5%（需审批）"],
        ["订单单价修改控制", "订单审核后是否允许\n修改单价", "审核后锁定单价"],
        ["零出库控制", "允许零出库/负库存", "严格禁止"],
        ["红蓝单控制", "红字单据的审批控制", "红字入库单须单独审批"],
        ["自动结算选项", "是否启用自动结算", "启用（匹配成功的自动结算）"],
    ]
    t = Table(opt_cfg, colWidths=[32*mm, 50*mm, 64*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),8.5),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),3),
    ]))
    story.append(t)
    story.append(PageBreak())

    # ── Section 7: Risk & Controls ──
    story.append(Paragraph("七、常见风险与控制措施", H0))
    story.append(make_hr())
    story.append(para("以下为采购业务中常见的风险点及对应的控制措施："))
    story.append(Spacer(1, 3*mm))
    risks = [
        ["风险类别", "具体风险描述", "控制措施", "责任部门"],
        ["需求风险",
         "需求不明确导致采购\n错误；需求重复造成\n库存积压",
         "1. 请购单须填写完整规格\n2. 系统自动查重提示\n3. MRP计划集中审核",
         "需求部门\n采购部"],
        ["供应商风险",
         "供应商资质造假；\n单一供应源依赖；\n供应商串通报价",
         "1. 严格准入审核与现场评估\n2. 关键物料储备替代供应商\n3. 比价须至少3家参与",
         "采购部\n质检部"],
        ["价格风险",
         "采购价格偏离市场；\n采购员与供应商串通\n虚高报价",
         "1. 价格库与限价控制\n2. 比价记录多级审批\n3. 定期市场价格对标审计",
         "采购部\n财务部\n审计"],
        ["质量风险",
         "接收不合格物料影响\n生产与产品质量",
         "1. 到货检验（IQC）\n2. 不合格品控制程序\n3. 供应商质量绩效评价",
         "质检部\n采购部"],
        ["合同风险",
         "合同条款不严谨\n导致法律纠纷",
         "1. 法务审核重大合同\n2. 标准合同模板\n3. 合同档案统一管理",
         "综合管理部\n采购部"],
        ["结算风险",
         "未收货即付款；\n发票与实物不一致",
         "1. 三单匹配强制校验\n2. 付款须关联入库单\n3. 预付账款须审批",
         "财务部\n采购部"],
        ["舞弊风险",
         "虚假采购、虚报价格、\n收受回扣",
         "1. 不相容职务分离\n2. 定期轮岗\n3. 外部审计与举报机制\n4. ERP操作日志审计",
         "综合管理部\n审计"],
        ["数据风险",
         "系统数据不准确导致\nMRP运算失真",
         "1. 库存数据定期盘点\n2. BOM数据维护审核\n3. 出入库及时操作",
         "仓储部\n技术部"],
    ]
    t = Table(risks, colWidths=[22*mm, 40*mm, 56*mm, 28*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('FONTNAME',(0,0),(-1,-1),'SimSun'), ('FONTSIZE',(0,0),(-1,-1),8),
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor("#cccccc")),
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#e8e8e8")),
        ('TOPPADDING',(0,0),(-1,-1),3),
        ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('LEFTPADDING',(0,0),(-1,-1),2),
    ]))
    story.append(t)
    story.append(PageBreak())

    # ── Section 8: Templates Appendix ──
    story.append(Paragraph("八、附录：表单模板清单", H0))
    story.append(make_hr())
    story.append(para("以下为配套的采购控制业务表单，可根据公司实际情况调整使用。"))
    story.append(Spacer(1, 3*mm))
    templates = [
        ["序号", "表单名称", "用途", "使用部门"],
        ["01", "采购请购单", "需求部门发起采购需求", "需求部门"],
        ["02", "采购计划表（年度/月度）", "年度/月度采购计划编制", "需求部门/采购部"],
        ["03", "供应商准入申请表", "新增供应商的资质审核申请", "采购部"],
        ["04", "供应商现场评估表", "重要物料的供应商实地审核", "采购部/质检部"],
        ["05", "合格供应商名录", "经审批的合格供应商清单", "采购部"],
        ["06", "供应商绩效评估表", "年度供应商考核评价", "采购部"],
        ["07", "询价单", "向供应商发出询价", "采购部"],
        ["08", "比价/议价记录表", "多供应商报价对比与选择记录", "采购部"],
        ["09", "采购合同审批表", "采购合同的逐级审批", "采购部"],
        ["10", "采购订单（PO）", "向供应商下达的正式订单", "采购部"],
        ["11", "到货单", "货物到达后的初步验收单", "仓储部"],
        ["12", "检验报告（IQC）", "质量检验结果记录", "质检部"],
        ["13", "采购入库单", "合格品入库凭证", "仓储部"],
        ["14", "退货单", "不合格品退货凭证", "仓储部/采购部"],
        ["15", "供应商索赔单", "因供应商原因造成损失的索赔", "采购部"],
        ["16", "采购发票", "供应商发票录入与三单匹配", "财务部"],
        ["17", "付款申请单", "采购付款的审批申请", "财务部"],
        ["18", "采购台账", "采购业务汇总登记", "采购部"],
        ["19", "紧急采购申请单", "紧急采购的事后补单", "需求部门"],
        ["20", "采购月报表", "月度采购数据分析与报告", "采购部"],
    ]
    t = Table(templates, colWidths=[12*mm, 42*mm, 50*mm, 42*mm], repeatRows=1)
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

    # ── Ending ──
    story.append(Spacer(1, 8*mm))
    story.append(Paragraph("—&nbsp;全文完&nbsp;—", ParagraphStyle("END", fontName="SimHei", fontSize=12, alignment=TA_CENTER, spaceBefore=10*mm)))
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("本流程依据《企业内部控制基本规范》及配套指引、ISO9001质量管理体系要求、用友ERP系统最佳实践编制", SMALL))
    story.append(Paragraph("编制日期：2026年6月15日&nbsp;&nbsp;&nbsp;&nbsp;编制部门：综合管理部&nbsp;/&nbsp;采购部", SMALL))
    story.append(Paragraph("版本：V1.0&nbsp;&nbsp;&nbsp;&nbsp;密级：内部资料&nbsp;&nbsp;&nbsp;&nbsp;审核人：________&nbsp;&nbsp;&nbsp;&nbsp;批准人：________", SMALL))

    print(f"OK: 采购控制流程-基于用友ERP.pdf → {doc.filename}")
    doc.build(story)
    return doc.filename

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    build()
