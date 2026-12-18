#!/usr/bin/env python3
"""Bilingual (EN-first + ZH) lecture-note PDF for Chapter 11 + TARA.
Output: deliverables/bilingual_lecture_notes.pdf
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT

_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
pdfmetrics.registerFont(TTFont("NotoSC", os.path.join(_F, "NotoSansSC_400Regular.ttf")))
pdfmetrics.registerFont(TTFont("NotoSC-Bold", os.path.join(_F, "NotoSansSC_700Bold.ttf")))

BLUE = colors.HexColor("#1D5BD6")
DARK = colors.HexColor("#1F2937")
RED = colors.HexColor("#D6353B")
GREEN = colors.HexColor("#0F7B4F")
LIGHT = colors.HexColor("#EEF3FF")
CREAM = colors.HexColor("#FFF8E7")
GREY = colors.HexColor("#F3F4F6")

ZH = '<font name="NotoSC">'

import re as _re
_CJK = _re.compile(r"([\u2e80-\u9fff\u3000-\u303f\u3400-\u4dbf\uf900-\ufaff\uff00-\uffef]+)")

def bi(t, bold=False):
    """Auto-wrap every CJK run in the embedded Noto font (Latin stays Helvetica)."""
    f = "NotoSC-Bold" if bold else "NotoSC"
    return _CJK.sub(lambda m: f'<font name="{f}">{m.group(1)}</font>', t)

def z(s):
    """Legacy helper — now a passthrough; bi() does the wrapping."""
    return s

S = {}
S["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=21, leading=26,
                            textColor=DARK, alignment=TA_LEFT, spaceAfter=2)
S["subtitle"] = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=12.5, leading=17,
                               textColor=BLUE, spaceAfter=8)
S["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14.5, leading=18,
                         textColor=colors.white)
S["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.8, leading=15,
                         textColor=BLUE, spaceBefore=8, spaceAfter=3)
S["en"] = ParagraphStyle("en", fontName="Helvetica", fontSize=10, leading=14.2,
                         textColor=DARK, spaceAfter=2)
S["zh"] = ParagraphStyle("zh", fontName="Helvetica", fontSize=9.6, leading=14,
                         textColor=colors.HexColor("#374151"), spaceAfter=5)
S["cell"] = ParagraphStyle("cell", fontName="Helvetica", fontSize=8.6, leading=11.6,
                           textColor=DARK)
S["cellb"] = ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=8.6, leading=11.6,
                            textColor=DARK)
S["cellh"] = ParagraphStyle("cellh", fontName="Helvetica-Bold", fontSize=8.8, leading=11.8,
                            textColor=colors.white)
S["small"] = ParagraphStyle("small", fontName="Helvetica", fontSize=8.6, leading=12,
                            textColor=colors.HexColor("#6B7280"))

def en(t):
    return Paragraph(bi(t), S["en"])

def zh(t):
    return Paragraph(bi(t), S["zh"])

def cell(t, bold=False):
    return Paragraph(bi(t, bold), S["cellb"] if bold else S["cell"])

def section(title_en, title_zh, color=BLUE):
    tbl = Table([[Paragraph(bi(f"{title_en} &nbsp;·&nbsp; {title_zh}"), S["h1"])]],
                colWidths=[176 * mm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), color),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return [Spacer(1, 7), tbl, Spacer(1, 5)]

def h2(t_en, t_zh):
    return Paragraph(bi(f"{t_en} &nbsp;·&nbsp; {t_zh}"), S["h2"])

def box(flow, bg=LIGHT, border=BLUE):
    tbl = Table([[flow]], colWidths=[176 * mm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 1.1, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return tbl

def grid(data, widths, header_bg=DARK, zebra=True):
    data[0] = [Paragraph(bi(c.getPlainText()), S["cellh"]) if isinstance(c, Paragraph) else c
               for c in data[0]]
    tbl = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 8.8),
        ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#9CA3AF")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), GREY))
    tbl.setStyle(TableStyle(style))
    return tbl

def build():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "bilingual_lecture_notes.pdf")
    doc = SimpleDocTemplate(out, pagesize=A4,
                            leftMargin=17 * mm, rightMargin=17 * mm,
                            topMargin=14 * mm, bottomMargin=14 * mm,
                            title="Chapter 11 Lecture Notes (Bilingual) + TARA")
    F = []

    # ---------------- Cover ----------------
    F.append(Paragraph(bi("Chapter 11 — Decision-Making Under Conditions of Risk and Uncertainty"),
                       S["title"]))
    F.append(Paragraph(bi("第十一章：风险与不确定性下的决策 — 双语讲义 (English-first + 中文)"),
                       S["subtitle"]))
    F.append(box([
        en("<b>How to use this note:</b> each topic gives the idea in plain English first, then "
           "the same idea in Chinese, then the formula or table you must reproduce in an exam. "
           "Worked answers for all three questions are in Part 2; the TARA framework from your "
           "Week 9 lecture note is in Part 3."),
        zh("使用方法：每个知识点先用英语讲清楚，再给中文对照，最后是考试要默写的公式或表格。"
           "第二部分是三道题的完整计算答案；第三部分是 Week 9 讲义的 TARA 框架。"),
    ], bg=CREAM, border=colors.HexColor("#E8B931")))

    # ---------------- Part 1 ----------------
    F += section("Part 1 · Core Concepts", "第一部分 · 核心概念")

    F.append(h2("1.1 Risk vs Uncertainty", "风险 vs 不确定性"))
    F.append(en("<b>Risk 风险:</b> many possible outcomes exist <b>and</b> we have past data / "
                "statistics to estimate the probability of each outcome. "
                "<b>Uncertainty 不确定性:</b> many possible outcomes, but almost no historical "
                "evidence to estimate probabilities. "
                "<b>Certainty 确定性:</b> only one outcome is possible."))
    F.append(zh("风险：有多种可能结果，且有历史经验与统计资料可估算概率；"
                "不确定性：有多种结果，但几乎没有历史证据可估算概率；确定性：只有一种结果。"))

    F.append(h2("1.2 Probability, Risk Premium, Risk Attitudes", "概率、风险溢价与风险态度"))
    F.append(en("<b>Probability 概率</b> runs from 0 to 1. <b>Objective (prior) probability</b> "
                "comes from experience or statistics (e.g. 0.4). <b>Subjective probability</b> "
                "is a personal judgement. <b>Risk premium</b> = extra return investors demand "
                "for taking risk."))
    F.append(zh("概率取值 0 到 1。客观（先验）概率来自经验或统计（如 0.4）；主观概率是个人判断。"
                "风险溢价 = 投资者承担风险所要求的额外报酬。"))
    att = [
        [cell("Attitude 态度", True), cell("Choice 行为", True), cell("Typical case 典型场景", True)],
        [cell("Risk Averse 风险厌恶"), cell("Same EV → prefer the certain payoff<br/>"
              + z("同样期望选确定收益")),
         cell("Buy insurance 买保险<br/>" + z("要 5,000 确定，不要 50% 拿 10,000"))],
        [cell("Risk Neutral 风险中立"), cell("Only EV matters 只看期望值<br/>" + z("5,000 与期望 5,000 无差异")),
         cell("Diversified portfolios 分散组合")],
        [cell("Risk Seeking 风险偏好"), cell("Same EV → choose the gamble<br/>" + z("同样期望选高波动")),
         cell("Gambling / high-risk startups 赌博或高风险创业")],
    ]
    F.append(grid(att, [38 * mm, 68 * mm, 70 * mm]))
    F.append(Spacer(1, 3))
    F.append(box([en("<b>Memory aid 口诀:</b> averse wants insurance · neutral compares EV · "
                     "seeker gambles."),
                  zh("厌恶要保险，中立比期望，偏好赌一把。")], bg=GREY, border=DARK))

    F.append(h2("1.3 Expected Value (EV)", "期望值"))
    F.append(box([
        en("<b>Formula:</b> EV = Σ (outcome<sub>i</sub> × probability<sub>i</sub>). "
           "It is the probability-weighted average return — the number a risk-neutral decision "
           "maker maximises. <b>Worked mini-example:</b> 30% chance of winning a £20,000 contract, "
           "70% win nothing → EV = 0.3 × 20,000 + 0.7 × 0 = <b>£6,000</b>."),
        zh("公式：期望值 = Σ（各结果 × 各概率），即概率加权平均回报，是风险中立者最大化的目标。"
           "小例子：30% 概率中 2 万英镑合同，70% 一无所获 → EV = 0.3×20,000 = <b>6,000 英镑</b>。"),
        en("<b>Three caveats:</b> (1) EV is a long-run average, not a guaranteed single result; "
           "(2) probabilities must be reliable estimates; (3) EV ignores dispersion — compare "
           "risk separately (σ or scenarios)."),
        zh("三点注意：EV 是长期平均不是单次保证；概率必须可靠；EV 不看波动，风险要另比。"),
    ]))

    F.append(h2("1.4 Decision Trees", "决策树"))
    F.append(en("<b>Build (left → right):</b> decision nodes = □ (you choose), chance nodes = ○ "
                "(uncertain), each branch labelled with outcome + probability. "
                "<b>Evaluate (right → left):</b> roll back — EV at each chance node, then pick "
                "the highest-EV branch at each □."))
    F.append(zh("画法从左往右：方框 = 决策节点（自己选），圆圈 = 概率节点（结果不定），"
                "分支标结果与概率。计算从右往左回推：先算每个圆圈的期望值，再在方框处选最高分支。"))
    F.append(box([
        en("<b>Mini-example:</b> Project A: 40% → £50,000, 60% → £10,000 ⇒ EV = 26,000. "
           "Project B: 30% → £100,000, 70% → £0 ⇒ EV = 30,000 → choose B. "
           "Trees force you to list <i>all</i> outcomes and remove personal bias."),
        zh("小例：A 项目 40% 收益 5 万、60% 收益 1 万 → 期望 2.6 万；B 项目 30% 收益 10 万、"
           "70% 为 0 → 期望 3 万，选 B。决策树迫使你列全结果、减少偏见。"),
    ], bg=CREAM, border=colors.HexColor("#E8B931")))

    F.append(h2("1.5 Value of Perfect Information (EVPI)", "完全信息的价值"))
    F.append(box([
        en("EVPI = EV <i>with</i> perfect information − EV <i>without</i> information. "
           "If the fee to obtain information is below the EV of that information, buy it. "
           "Always subtract the information fee before comparing with the no-information plan."),
        zh("完全信息价值 = 有信息时的期望 − 无信息时的期望。若信息费用低于该价值就值得买；"
           "比较前记得先扣掉信息费。"),
    ], bg=colors.HexColor("#E9F7EF"), border=GREEN))

    # ---------------- Part 2 ----------------
    F += section("Part 2 · Worked Answers", "第二部分 · 三道题完整答案", color=DARK)

    F.append(h2("Q1 · Seeprint Limited — accept the new contract? (Part b: expected profit)",
                "Q1 · Seeprint 接单决策（b 问：期望利润）"))
    q1 = [
        [cell("Order 订单量", True), cell("Original 原利润", True),
         cell("+Material 材料多花", True), cell("Revised 修订后", True),
         cell("Prob 概率", True), cell("EV contribution 期望贡献", True)],
        [cell("40,000 units 四万册"), cell("124,000"), cell("14,000"), cell("110,000"),
         cell("0.4"), cell("44,000")],
        [cell("50,000 units 五万册"), cell("190,000"), cell("17,500"), cell("172,500"),
         cell("0.5"), cell("86,250")],
        [cell("60,000 units 六万册"), cell("216,000"), cell("21,000"), cell("195,000"),
         cell("0.1"), cell("19,500")],
        [cell("<b>Total 合计</b>", True), cell(""), cell(""), cell(""), cell(""),
         cell("<b>149,750</b>", True)],
    ]
    F.append(grid(q1, [34 * mm, 26 * mm, 30 * mm, 27 * mm, 18 * mm, 41 * mm]))
    F.append(Spacer(1, 3))
    F.append(box([
        en("<b>Decision:</b> EV of accepting = <b>149,750</b> vs opportunity cost of the small "
           "accounts = <b>132,000</b>/year (11,000 × 12). 149,750 &gt; 132,000 → "
           "<b>accept the contract</b>. Key cost logic: fixed cost £60,000 splits to "
           "1.5 / 1.2 / 1.0 per unit at 40k / 50k / 60k; variable cost 8.80/unit after the "
           "material-price EV of £4.85 (0.5×4.50 + 0.3×5.00 + 0.2×5.50)."),
        zh("决策：接单期望 149,750 &gt; 放弃小账户的机会成本 132,000（每月 1.1 万 × 12）→ 接单。"
           "成本要点：固定成本 6 万按量分摊为每册 1.5/1.2/1.0；材料期望价 4.85 → 变动成本 8.80/册。"),
    ], bg=colors.HexColor("#E9F7EF"), border=GREEN))

    F.append(h2("Q2 · Ticket Agent — buy the company? Value of perfect information?",
                "Q2 · 票务代理：买不买？信息值多少？"))
    q2 = [
        [cell("Strategy 方案", True), cell("EV of profit (£000)", True), cell("Note 说明", True)],
        [cell("A Keep status quo 维持现状"), cell("120.0"), cell("£2/ticket × 60k")],
        [cell("B Buy — 300k demand"), cell("154.5"), cell(z("概率 5/12"))],
        [cell("B Buy — 400k / 500k"), cell("176.7 / 261.6"), cell(z("500k 时最优"))],
        [cell("<b>B Buy 500 (best plan)</b>", True), cell("<b>261.6</b>", True),
         cell(z("买后选最优方案"))],
        [cell("With perfect information 完全信息"), cell("367.5"), cell(z("按需求选方案"))],
        [cell("<b>EVPI = 367.5 − 261.6</b>", True), cell("<b>105.9</b>", True),
         cell(z("每年 60 千张 → ×60 = £6,354/yr"))],
    ]
    F.append(grid(q2, [64 * mm, 44 * mm, 68 * mm]))
    F.append(Spacer(1, 3))
    F.append(box([
        en("<b>Decision:</b> buy the company (EV 261.6k beats status quo 120k). "
           "Market research is worth up to <b>£6,354 per year</b> (=105.9 × 60,000 ÷ 1,000); "
           "if the quote is below that, buy the research first."),
        zh("决策：买公司（期望 26.16 万 &gt; 现状 12 万）。市场调查最高值每年 6,354 英镑"
           "（105.9×60,000÷1,000），报价低于它就先调查。"),
    ], bg=colors.HexColor("#E9F7EF"), border=GREEN))

    F.append(h2("Q3 · Warren Ltd — pick a price for the new toy line",
                "Q3 · Warren：四个价位怎么选？"))
    F.append(en("<b>Relevant cost 相关成本:</b> £6 + £9 − £4 stock credit = <b>£11/unit up to "
                "8,000 units</b>, then <b>£23/unit</b> beyond (capacity splits at 8,000). "
                "<b>Fixed cost:</b> 144,000. Price ↓ £1 → demand ↑ 10,000 units. "
                "Ad cost £20,000 in the scenario analysis."))
    F.append(zh("相关成本：6+9−4（库存抵扣）= 前 8,000 件每件 11 英镑，超出部分每件 23 英镑；"
                "固定成本 144,000；每降价 1 英镑需求增 1 万件；情景分析中广告费 2 万。"))
    q3 = [
        [cell("Price 价格", True), cell("Demand 需求", True),
         cell("Outcomes by demand (probs 0.2/0.5/0.2/0.1)", True), cell("EV", True)],
        [cell("£20"), cell("6,000"),
         cell("−100k / −13k / 166k / 251k (with ad)"), cell("<b>41,200</b>", True)],
        [cell("£25"), cell("10,000"), cell("…"), cell("39,600")],
        [cell("£40"), cell("25,000"), cell("same four states"), cell("31,800")],
    ]
    F.append(grid(q3, [22 * mm, 26 * mm, 96 * mm, 32 * mm]))
    F.append(Spacer(1, 3))
    F.append(box([
        en("<b>(a)</b> Best price without information = <b>£20</b> (EV 41,200 &gt; 39,600 &gt; 31,800). "
           "<b>(b) Why not £40?</b> thinnest margin per unit + capacity strain beyond 8,000 units "
           "and idle capacity (800 hours) below it. "
           "<b>(c) With the £5,000 market survey:</b> EV with info = <b>51,300</b>; "
           "value of info = 51,300 − 31,800 = <b>19,500</b> &gt; 5,000 fee → buy it; "
           "net = 51,300 − 5,000 = <b>46,300</b> &gt; 41,200 → "
           "<b>advice changes: use £40 pricing + buy the survey</b>."),
        zh("（a）无信息最优 £20（EV 41,200）。（b）£40 每件利润最薄，且超 8,000 件产能吃紧、"
           "不足时又闲置 800 小时。（c）花 5,000 买调查后：有信息 EV 51,300；信息价值 "
           "51,300−31,800 = 19,500 &gt; 5,000 → 买；净 51,300−5,000 = 46,300 &gt; 41,200 → "
           "<b>结论改为：£40 定价 + 买调查</b>。"),
    ], bg=CREAM, border=colors.HexColor("#E8B931")))

    # ---------------- Part 3 TARA ----------------
    F += section("Part 3 · TARA Risk-Management Framework (Week 9 note)",
                 "第三部分 · TARA 风险管理框架（Week 9 讲义）", color=RED)

    F.append(h2("3.1 What is TARA?", "TARA 是什么？"))
    F.append(box([
        en("A structured <b>risk matrix</b> that categorises threats by likelihood and severity "
           "to guide management action. <b>Dual meaning:</b> in corporate governance TARA = four "
           "risk responses (Transfer, Avoid, Reduce, Accept); in engineering (ISO 21434) it = "
           "<b>Threat Analysis and Risk Assessment</b>."),
        zh("用结构化<b>风险矩阵</b>按可能性与严重程度给威胁分类，指导管理层行动。"
           "双重含义：公司治理中 TARA = 四种风险处理（转移、规避、降低、接受）；"
           "工程（ISO 21434）中 = 威胁分析与风险评估。"),
        en("<b>Why it matters:</b> the four quadrants kill analysis paralysis — every threat "
           "maps to one clear action plan."),
        zh("重要性：四个象限消除分析瘫痪 — 每个威胁都对应一个明确的行动方案。"),
    ], bg=colors.HexColor("#FDECEC"), border=RED))

    F.append(h2("3.2 The TARA Decision Matrix", "TARA 决策矩阵"))
    mtx = [
        [cell("Likelihood ↓ / Impact →", True), cell("Low Impact 轻影响", True),
         cell("High Impact 重影响", True)],
        [cell("<b>High 高</b>", True), cell("<b>REDUCE 降低</b> — implement preventative "
              "controls<br/>" + z("上预防控制")),
         cell("<b>AVOID 规避</b> — halt or exit risky activity<br/>" + z("停止或退出高风险活动"))],
        [cell("<b>Low 低</b>", True), cell("<b>ACCEPT 接受</b> — monitor without active "
              "intervention<br/>" + z("监控即可，不主动干预")),
         cell("<b>TRANSFER 转移</b> — shift risk via insurance or partners<br/>"
              + z("保险或伙伴转走风险"))],
    ]
    F.append(grid(mtx, [44 * mm, 66 * mm, 66 * mm], header_bg=RED))

    F.append(h2("3.3 Four-Step Workflow", "四步流程"))
    steps = [
        [cell("1 Identify Assets 识别资产", True), cell("2 Analyze Threats 分析威胁", True),
         cell("3 Rate Risk 评定风险", True), cell("4 Select Treatment 选处理", True)],
        [cell("Map critical operations and systems.<br/>" + z("梳理关键运营与系统")),
         cell("Uncover vulnerabilities &amp; failure scenarios.<br/>" + z("找出漏洞与失效场景")),
         cell("Score likelihood against severity.<br/>" + z("可能性 × 严重度打分")),
         cell("Assign Transfer / Avoid / Reduce / Accept.<br/>" + z("指定四种处理之一"))],
    ]
    F.append(grid(steps, [44 * mm] * 4, header_bg=DARK, zebra=False))

    F.append(h2("3.4 The Four Responses — when & how", "四种处理：时机与做法"))
    four = [
        [cell("Response", True), cell("When 时机", True), cell("How 做法", True)],
        [cell("<b>TRANSFER 转移</b>"),
         cell("Low likelihood · high impact<br/>" + z("低可能、高影响")),
         cell("Insurance 保险 · Outsourcing 外包 · Indemnity clauses 赔偿条款<br/>"
              + z("财务负担转给第三方"))],
        [cell("<b>AVOID 规避</b>"),
         cell("High likelihood · high impact<br/>" + z("高可能、高影响")),
         cell("Termination 停产 · Architecture (remove data) 瘦身 · Policy bans 禁令<br/>"
              + z("直接消除暴露面"))],
        [cell("<b>REDUCE 降低</b>"),
         cell("Medium / mixed risk<br/>" + z("中等风险")),
         cell("Technical: encryption, firewalls, MFA · Process: audits &amp; drills<br/>"
              + z("技术控制 + 流程培训，压概率或影响"))],
        [cell("<b>ACCEPT 接受</b>"),
         cell("Low-level residual only<br/>" + z("仅低级别残余风险")),
         cell("Contingency reserves 应急准备金 · Continuous review 持续复查<br/>"
              + z("小额损失兜底，威胁升高重处理"))],
    ]
    F.append(grid(four, [30 * mm, 44 * mm, 102 * mm], header_bg=RED))
    F.append(Spacer(1, 3))
    F.append(box([
        en("<b>Order of operations:</b> Reduce first, accept only what is left; high risk must "
           "be treated before it can be 'accepted'. Transfer ≠ elimination — it only moves the "
           "burden; Avoid is the only one that zeroes the risk. "
           "Memory aid: <b>rows = likelihood · cols = impact · high+high → avoid · rare → "
           "transfer · low &amp; light → accept</b>."),
        zh("顺序：先降低，剩下的小尾巴才接受；高风险必须先处理再谈接受。转移不等于消除，"
           "只有规避把风险归零。口诀：可能性看行、影响看列；高可能高影响规避，低可能重影响转移，"
           "低而轻就接受。"),
    ], bg=GREY, border=DARK))

    F.append(h2("3.5 Best Practices + Applications", "最佳实践与应用"))
    F.append(en("<b>Best practices:</b> start early in design · collaborate across engineering, "
                "legal, operations · keep living risk records · assign a clear owner to every "
                "accepted risk."))
    F.append(zh("最佳实践：设计阶段尽早介入；工程/法务/运营跨团队协作；风险台账持续更新；"
                "每个被接受的风险都有明确负责人。"))
    apps = [
        [cell("Domain 领域", True), cell("Example 例子", True)],
        [cell("Connected vehicles 联网汽车"), cell("OTA firmware signing (ISO 21434) — Reduce")],
        [cell("Financial services 金融"), cell("Cloud breach liability → cyber insurance — Transfer")],
        [cell("Supply chain 供应链"), cell("Multi-sourcing avoids single-vendor bottleneck — Avoid")],
        [cell("E-commerce 电商"), cell("Payment breach → PCI gateway · unvetted AI plugins → ban · "
              "traffic surge → auto-scaling · UI bug → ticket")],
        [cell("Healthcare / Energy / Aviation"), cell("Network segmentation (Reduce) · isolate legacy "
              "grids (Avoid) · schedule buffers (Accept)")],
    ]
    F.append(grid(apps, [52 * mm, 124 * mm], header_bg=DARK))

    F.append(h2("3.6 TARA × Management Accounting (exam favourite)",
                "TARA × 管理会计（高频考点）"))
    integ = [
        [cell("TARA action", True), cell("Accounting tool 会计工具", True),
         cell("Financial example 财务例子", True)],
        [cell("<b>TRANSFER</b>"), cell("Cost-benefit &amp; hedging analysis 成本效益与套期"),
         cell("Premium vs expected loss · FX forwards 保费比期望损失 · 远期锁汇率")],
        [cell("<b>AVOID</b>"), cell("Capital budgeting (NPV/IRR) 资本预算"),
         cell("Reject negative risk-adjusted NPV · ZBB 拒绝风险调整 NPV 为负 · 零基预算")],
        [cell("<b>REDUCE</b>"), cell("Variance &amp; quality costing 差异与质量成本"),
         cell("Fund prevention controls · ABC 拨预防控制预算 · 作业成本法")],
        [cell("<b>ACCEPT</b>"), cell("Contingency budgeting 或有预算"),
         cell("Small operating reserves 小额运营准备金")],
    ]
    F.append(grid(integ, [26 * mm, 66 * mm, 84 * mm], header_bg=RED))
    F.append(Spacer(1, 3))
    F.append(box([
        en("<b>Three case studies to quote:</b> (1) <i>Connected vehicle OTA</i> — Reduce: HSM "
           "signing · Avoid: block unsigned diagnostics · Transfer: supplier liability cover. "
           "(2) <i>Semiconductor supply</i> — Avoid dual-region suppliers · Reduce 30-day buffer "
           "via EOQ · Transfer fixed-price forwards · Accept within 0.5% scrap allowance. "
           "(3) <i>FinTech migration</i> — Reduce zero-trust encryption · Transfer SLA penalties "
           "+ cyber policy · Avoid cloud spend caps."),
        zh("三个可引用案例：（1）联网汽车 OTA：降低 = HSM 签名，规避 = 禁未签名诊断口，"
           "转移 = 供应商责任险。（2）半导体供应：规避 = 双区域供应商，降低 = EOQ 备 30 天缓冲，"
           "转移 = 固定价远期合同，接受 = 0.5% 废品率内。（3）FinTech 迁移：降低 = 零信任加密，"
           "转移 = SLA 罚则 + 网络保险，规避 = 云支出上限。"),
    ], bg=colors.HexColor("#FDECEC"), border=RED))

    # ---------------- Cheat sheet ----------------
    F += section("Exam Cheat Sheet", "考前速记表", color=GREEN)
    cheat = [
        [cell("Item", True), cell("Formula / rule 公式与规则", True)],
        [cell("EV 期望值"), cell("Σ (outcome × probability)")],
        [cell("EVPI 完全信息价值"), cell("EV with info − EV without info (then minus the fee)")],
        [cell("Relevant cost 相关成本"), cell("Future incremental costs only; ignore sunk 增量成本，"
              "忽略沉没成本")],
        [cell("Opportunity cost 机会成本"), cell("Best foregone alternative benefit 被放弃的最佳收益")],
        [cell("Decision tree 决策树"), cell("Build L→R · evaluate R→L · pick highest EV branch")],
        [cell("TARA order 处理顺序"), cell("Reduce → (leftover) Accept · Avoid high/high · "
              "Transfer rare/high 先降后接")],
    ]
    F.append(grid(cheat, [52 * mm, 124 * mm], header_bg=GREEN))
    F.append(Spacer(1, 6))
    F.append(Paragraph(
        bi("注：本讲义与配套视频（28 个白板场景）及在线测验（quiz.html）配套使用；"
           "TARA 内容整理自 Week 9《TARA Risk Management Framework》讲义。"),
        S["small"]))

    doc.build(F)
    print("wrote", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    build()
