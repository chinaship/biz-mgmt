#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Swimlane data definitions for procurement control process.
Each function returns a Swimlane flowable for a sub-process.
"""

from swimlane_utils import make_swimlane


def sw_plan():
    """4.1 采购计划管理泳道图"""
    roles = ['需求部门', '计划员/生产部', '采购部', '财务部', '总经理']
    steps = [
        {'lane': 1, 'text': '录入MPS主生产计划'},
        {'lane': 1, 'text': '运行MRP运算生成采购建议'},
        {'lane': 1, 'text': '审核MRP结果调整参数'},
        {'lane': 0, 'text': '编制年度/月度采购计划表', 'connects_to': [(0, 1)]},
        {'lane': 0, 'text': '部门负责人审批', 'connects_to': [(2, 0)]},
        {'lane': 2, 'text': '采购经理汇总审核', 'connects_to': [(3, 0)]},
        {'lane': 3, 'text': '预算审核'},
        {'lane': 3, 'text': '超预算?', 'connects_to': [(4, 0)]},
        {'lane': 4, 'text': '总经理审批'},
        {'lane': 3, 'text': '预算内通过', 'connects_to': [(1, 4)]},
        {'lane': 1, 'text': '生成正式采购计划'},
    ]
    return make_swimlane(roles, steps, "4.1 采购计划管理流程")


def sw_requisition():
    """4.2 请购管理泳道图"""
    roles = ['需求部门', '采购部', '财务部', '总经理']
    steps = [
        {'lane': 0, 'text': '填写请购单（含物料/数量/交期）'},
        {'lane': 0, 'text': '部门主管审批', 'connects_to': [(1, 0)]},
        {'lane': 1, 'text': '采购员接收请购单'},
        {'lane': 1, 'text': '采购部审核', 'connects_to': [(2, 0)]},
        {'lane': 2, 'text': '预算审核'},
        {'lane': 2, 'text': '超预算?', 'connects_to': [(3, 0)]},
        {'lane': 3, 'text': '总经理审批'},
        {'lane': 2, 'text': '预算内通过', 'connects_to': [(1, 2)]},
        {'lane': 1, 'text': '通知需求部门审批结果'},
    ]
    return make_swimlane(roles, steps, "4.2 请购管理流程")


def sw_supplier():
    """4.3 供应商管理泳道图"""
    roles = ['采购部', '质检部/技术部', '综合管理部', '总经理']
    steps = [
        {'lane': 0, 'text': '收集供应商资质材料'},
        {'lane': 0, 'text': '填写《供应商准入申请表》'},
        {'lane': 0, 'text': 'A类物料?', 'connects_to': [(1, 0)]},
        {'lane': 1, 'text': '组织现场审核评估', 'connects_to': [(0, 2)]},
        {'lane': 0, 'text': '综合评估打分'},
        {'lane': 0, 'text': '创建供应商档案', 'connects_to': [(2, 0)]},
        {'lane': 2, 'text': '法务/合规审核', 'connects_to': [(3, 0)]},
        {'lane': 3, 'text': '审批'},
        {'lane': 0, 'text': '纳入合格供应商名录'},
    ]
    return make_swimlane(roles, steps, "4.3 供应商准入流程")


def sw_price():
    """4.4 询价/招标/比价管理泳道图"""
    roles = ['采购员', '采购主管', '财务部', '总经理']
    steps = [
        {'lane': 0, 'text': '根据请购需求确定询价对象'},
        {'lane': 0, 'text': '向合格供应商发出询价'},
        {'lane': 0, 'text': '收集报价并录入价格表'},
        {'lane': 0, 'text': '填写《比价/议价记录表》', 'connects_to': [(1, 0)]},
        {'lane': 1, 'text': '审核比价结果', 'connects_to': [(2, 0), (3, 0)]},
        {'lane': 2, 'text': '财务会签'},
        {'lane': 3, 'text': '重大采购审批'},
        {'lane': 0, 'text': '选定供应商及价格'},
    ]
    return make_swimlane(roles, steps, "4.4 询价比价管理流程")


def sw_contract():
    """4.5 采购合同管理泳道图"""
    roles = ['采购部', '综合管理部', '财务部', '总经理']
    steps = [
        {'lane': 0, 'text': '编制采购合同文本'},
        {'lane': 0, 'text': '重大合同?', 'connects_to': [(1, 0)]},
        {'lane': 1, 'text': '法务审核', 'connects_to': [(2, 0)]},
        {'lane': 2, 'text': '财务审核', 'connects_to': [(3, 0)]},
        {'lane': 3, 'text': '总经理审批'},
        {'lane': 0, 'text': '组织供应商签章'},
        {'lane': 0, 'text': 'ERP录入合同信息'},
        {'lane': 0, 'text': '合同归档执行跟踪'},
    ]
    return make_swimlane(roles, steps, "4.5 采购合同管理流程")


def sw_order():
    """4.6 采购订单管理泳道图"""
    roles = ['采购员', '采购主管', '财务部', '总经理', '供应商']
    steps = [
        {'lane': 0, 'text': '请购单生成采购订单'},
        {'lane': 0, 'text': '填写订单明细（数量/单价/交期）'},
        {'lane': 0, 'text': '提交订单审批', 'connects_to': [(1, 0)]},
        {'lane': 1, 'text': '采购主管审核', 'connects_to': [(2, 0)]},
        {'lane': 2, 'text': '财务审核', 'connects_to': [(3, 0)]},
        {'lane': 3, 'text': '超标订单审批'},
        {'lane': 0, 'text': '向供应商发送订单', 'connects_to': [(4, 0)]},
        {'lane': 4, 'text': '供应商确认', 'connects_to': [(0, 4)]},
        {'lane': 0, 'text': '更新订单状态为已确认'},
    ]
    return make_swimlane(roles, steps, "4.6 采购订单管理流程")


def sw_receiving():
    """4.7 到货/检验/入库管理泳道图"""
    roles = ['供应商', '采购部', '仓储部', '质检部']
    steps = [
        {'lane': 0, 'text': '发货通知', 'connects_to': [(1, 0)]},
        {'lane': 1, 'text': '标记订单已发货'},
        {'lane': 1, 'text': '通知到货', 'connects_to': [(2, 0)]},
        {'lane': 2, 'text': '初步核对数量/外观'},
        {'lane': 2, 'text': '生成到货单', 'connects_to': [(3, 0)]},
        {'lane': 3, 'text': '质量检验（IQC）'},
        {'lane': 3, 'text': '合格?', 'connects_to': [(2, 2)]},
        {'lane': 2, 'text': '办理采购入库'},
        {'lane': 2, 'text': '更新库存台账'},
    ]
    return make_swimlane(roles, steps, "4.7 到货/检验/入库流程")


def sw_settlement():
    """4.8 采购结算与付款管理泳道图"""
    roles = ['供应商', '采购部', '财务部-会计', '财务部-出纳', '总经理']
    steps = [
        {'lane': 0, 'text': '开具发票', 'connects_to': [(1, 0)]},
        {'lane': 1, 'text': '核对发票与订单/入库单'},
        {'lane': 1, 'text': '传递发票至财务', 'connects_to': [(2, 0)]},
        {'lane': 2, 'text': 'ERP录入采购发票'},
        {'lane': 2, 'text': '三单匹配校验'},
        {'lane': 2, 'text': '确认应付账款', 'connects_to': [(3, 0), (4, 0)]},
        {'lane': 4, 'text': '付款审批'},
        {'lane': 3, 'text': '执行付款', 'connects_to': [(0, 1)]},
        {'lane': 2, 'text': '生成付款凭证'},
    ]
    return make_swimlane(roles, steps, "4.8 采购结算与付款流程")


def sw_return():
    """4.9 退货与索赔管理泳道图"""
    roles = ['质检部', '采购部', '仓储部', '财务部', '供应商']
    steps = [
        {'lane': 0, 'text': '出具不合格报告', 'connects_to': [(1, 0)]},
        {'lane': 1, 'text': '与供应商沟通退回事宜'},
        {'lane': 1, 'text': '确认退货', 'connects_to': [(2, 0)]},
        {'lane': 2, 'text': '生成红字入库单（退货单）'},
        {'lane': 2, 'text': '扣减库存', 'connects_to': [(3, 0)]},
        {'lane': 3, 'text': '红字发票/冲减应付'},
        {'lane': 1, 'text': '需要索赔?', 'connects_to': [(1, 1)]},
        {'lane': 1, 'text': '填写供应商索赔单', 'connects_to': [(3, 1)]},
        {'lane': 3, 'text': '应付账款扣抵'},
        {'lane': 0, 'text': '跟踪补货或退款'},
    ]
    return make_swimlane(roles, steps, "4.9 退货与索赔流程")
