"""Boards s11-s20: Q1 tables/EV + Q2 (s14-s16) + Q3 (s17-s20)."""
from board_helpers import bi, ii  # noqa: E402
from boards_a import th, td  # noqa: E402


def build(bs):
    out = []

    # ---------------- s11 Q1 lower half of the cost table ----------------
    sid = "s11"
    hdr = ('<div class="tr th">'
           + th("Cost item 成本项目", "成本项目", num=False)
           + th("Per unit", "每单位")
           + th("40k units", "四万册")
           + th("50k units", "五万册")
           + th("60k units", "六万册")
           + "</div>")

    def r11(label_en, label_zh, per, c40, c50, c60, cls="tr"):
        return (f'<div class="{cls}">'
                f'<div class="td l"><div class="li-line">{label_en} <span class="zi">{label_zh}</span></div></div>'
                + td(per) + td(c40) + td(c50) + td(c60) + "</div>")

    rows = (
        r11("Fixed costs (1.5 / 1.2 / 1.0)", "固定成本", "—", "60,000", "60,000", "60,000")
        + r11("<b>Total costs (12.9 / 12.2 / 12.4)</b>", "<b>总成本</b>", "—",
              "<b>516,000</b>", "<b>610,000</b>", "<b>744,000</b>", cls="tr total")
        + r11("<b>Profit 利润</b>", "<b>利润</b>", "—",
              "<b>124,000</b>", "<b>190,000</b>", "<b>216,000</b>", cls="tr total blue-row")
    )
    table = f'<div class="calc-table">{hdr}{rows}</div>'
    b2 = bs.el(
        "div",
        '<div class="en"><b>Against status quo:</b> small accounts earn £11,000/month → '
        + bs.circle(sid, "十三万二千", "£132,000", off=-0.15) + " / year of current profit</div>"
        '<div class="zh"><b>与现状比较：</b>小账户每月 11,000，一年现行利润 132,000 英镑</div>'
        '<div class="en">50k (190,000) &amp; 60k (216,000) beat it — <b>40k does not</b> · best = 60k '
        + bs.circle(sid, "二十一万六千", "216,000", off=-0.15) + "</div>"
        '<div class="zh">五万、六万册都高过 132,000，四万册不够；六万册最高</div>',
        sid, "和现状比较", cls="panel", track=True)
    tk = bs.el(
        "div",
        bi("<b>Conclusion:</b> " + bs.hl(sid, "结论：只接四万册", "only 40k is NOT worth it", off=-0.05)
           + " — take orders of 50,000+",
           "<b>结论：</b>只接四万册不划算，五万册以上才值得接"),
        sid, "结论：只接四万册", cls="takeaway", track=True)
    out.append(bs.scene(sid, table + b2 + tk))

    # ---------------- s12 Q1 expected profit (Part b) ----------------
    sid = "s12"
    b2 = bs.el(
        "div",
        '<div class="en"><b>Material price EV:</b> 0.5×4.50 + 0.3×5.00 + 0.2×5.50 = '
        + bs.circle(sid, "等于四点八五", "£4.85", off=-0.2) + " — <b>+£0.35/unit</b> vs £4.50</div>"
        '<div class="zh"><b>材料价格期望值：</b>4.85 英镑，比原价高 0.35，每册多花 0.35</div>',
        sid, "先看材料价格的期望值", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Demand probs:</b> 40k → <b>0.4</b> · 50k → <b>0.5</b> · 60k → <b>0.1</b></div>'
        '<div class="zh"><b>订单量概率：</b>四万册 0.4，五万册 0.5，六万册 0.1</div>',
        sid, "订单量也有概率", cls="panel", track=True)
    hdr12 = ('<div class="tr th">'
             + th("Order 订单量", "订单量", num=False)
             + th("Orig. 原利润", "原利润")
             + th("+Mat. 多花", "多花")
             + th("Rev. 修订后", "修订后")
             + th("Prob 概率", "概率")
             + th("EV 期望", "期望")
             + "</div>")

    def r12(label_en, label_zh, orig, extra, rev, p, ev, cls="tr"):
        return (f'<div class="{cls}">'
                f'<div class="td l"><div class="li-line">{label_en} <span class="zi">{label_zh}</span></div></div>'
                + td(orig) + td(extra) + td(rev) + td(p) + td(ev) + "</div>")

    rows12 = (
        r12("40,000 units", "四万册", "124,000", "14,000", "110,000", "0.4", "44,000")
        + r12("50,000 units", "五万册", "190,000", "17,500", "172,500", "0.5", "86,250")
        + r12("60,000 units", "六万册", "216,000", "21,000", "195,000", "0.1", "19,500")
        + r12("<b>Expected profit</b>", "<b>期望利润</b>", "", "", "", "",
              "<b>" + bs.circle(sid, "十四万九千七百五", "149,750", off=-0.15) + "</b>",
              cls="tr total red-row")
    )
    table12 = f'<div class="calc-table">{hdr12}{rows12}</div>'
    tk = bs.el(
        "div",
        bi("EV 149,750 &gt; opportunity cost 132,000 → " + bs.hl(sid, "这个数高于机会成本", "accept the contract", off=-0.05),
           "期望利润 149,750 &gt; 机会成本 132,000 → 值得接"),
        sid, "这个数高于机会成本", cls="takeaway", track=True)
    fact_col = ('<div class="qlist" style="flex:0 0 34%;min-width:0;order:0">' + b2 + b3 + "</div>")
    out.append(bs.scene(sid, '<div class="vs-row">' + fact_col
                        + '<div style="flex:1 1 0;min-width:0;order:2">' + table12 + "</div></div>" + tk))

    # ---------------- s13 Q1 accept or reject (Part c) ----------------
    sid = "s13"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "讨论接受还是拒绝", "Part c · accept or reject?", off=-0.05) + "</div>"
        '<div class="zh">第 (c) 问：讨论接受还是拒绝这份合同</div>',
        sid, "讨论接受还是拒绝", cls="sec-label", kind="write", track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>Reasons to ACCEPT:</b> EV 149,750 − 132,000 = net '
        + bs.circle(sid, "一万七千七百五", "+17,750", off=-0.15) + " · absorbs fixed costs · uses idle capacity</div>"
        '<div class="zh"><b>接单理由：</b>净赚 17,750，还能吸收固定成本、利用闲置产能</div>',
        sid, "接单的理由", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Reasons to REJECT:</b> keep £11,000/month small-account profit · avoid capacity strain · keep existing customers</div>'
        '<div class="zh"><b>不接的理由：</b>保住每月 11,000 的小账户利润，避免产能紧张，留住现有客户</div>',
        sid, "不接的理由", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Risk to check:</b> £5.50 materials → 40k = '
        + bs.circle(sid, "八万四", "84,000", off=-0.15) + " (&lt; 132,000), 50k = 140,000; at 120% capacity, indirect materials → 74,400</div>"
        '<div class="zh"><b>风险：</b>材料 5.5 时四万册 84,000（&lt;132,000），五万册 140,000；120% 产能时间接材料涨到 74,400</div>',
        sid, "风险要看清楚", cls="warn-bar", track=True)
    b5 = bs.el(
        "div",
        '<div class="en"><b>Biggest trap:</b> taking the contract means <b>permanently</b> giving up the small accounts</div>'
        '<div class="zh"><b>最要命的：</b>接单就要永久放弃小账户业务</div>',
        sid, "最要命的是", cls="panel red-panel", track=True)
    tk = bs.el(
        "div",
        bi("<b>Verdict:</b> " + bs.hl(sid, "定量上值得接", "worth it numerically", off=-0.05)
           + " — but confirm material prices &amp; long-term customer relations first",
           "<b>结论：</b>定量上值得接，但要先确认材料价格和长期客户关系"),
        sid, "定量上值得接", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>" + b4 + b5 + tk))

    # ---------------- s14 Q2 setup: Ticket Agent ----------------
    sid = "s14"
    b1 = bs.el(
        "div",
        '<div class="en sec-label">' + bs.hl(sid, "Ticket Agent 票务代理", "Q2 · Ticket Agent", off=-0.05)
        + " — buys tickets for 60 concerts/year, £3 average price</div>"
        '<div class="zh">第二题：票务代理，每年 60 场，平均票价 3 英镑</div>',
        sid, "Ticket Agent 票务代理", cls="sec-label", kind="write", track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>Bulk discount:</b> 200 → 80% · 300 → 75% · 400 → 70% · 500 → 60% of face value</div>'
        '<div class="zh"><b>整百张购买折扣：</b>200 八折，300 七五折，400 七折，500 六折</div>',
        sid, "买得越多折扣越大", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Returns:</b> box office sells 10% of returns, pays agent <b>60% of price (£1.80)</b> · admin fee same every concert</div>'
        '<div class="zh"><b>退回票：</b>售票处卖出退回票的 10%，按票价六成（1.8 英镑）付给代理；行政费每场相同</div>',
        sid, "卖不掉的票退回售票处", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Demand tiers:</b> popular 热门 ' + bs.hl(sid, "热门艺人五百张", "500", off=-0.05)
        + " · lesser known 小有名气 " + bs.hl(sid, "小有名气三百五十张", "350", off=-0.05)
        + " · unknown 无人知晓 " + bs.hl(sid, "无人知晓两百张", "200", off=-0.05) + "</div>"
        '<div class="zh"><b>三档需求：</b>热门 500，小有名气 350，无人知晓 200</div>',
        sid, "按艺人类型分三档需求", cls="panel", track=True)
    b5 = bs.el(
        "div",
        '<div class="en"><b>Scenario 1:</b> every concert is lesser-known → EV demand <b>350</b></div>'
        '<div class="en"><b>Scenario 2:</b> 0.45×500 + 0.3×350 + 0.25×200 = '
        + bs.circle(sid, "三百八十张", "380", off=-0.15) + " tickets</div>"
        '<div class="zh">情景一：全是小有名气 → 350；情景二：225 + 105 + 50 = 380 张</div>',
        sid, "情景一", cls="panel", track=True)
    tk = bs.el(
        "div",
        bi("Scenario 2 demand " + bs.hl(sid, "三百八十张", "380 &gt; 350", off=-0.05)
           + " — higher than Scenario 1's 350",
           "情景二期望需求 380 高于情景一的 350"),
        sid, "三百八十张", cls="takeaway", off=-0.15, track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>"
                        + '<div class="bsc2">' + b4 + b5 + "</div>" + tk))

    # ---------------- s15 Q2 EV by order quantity (Part b) ----------------
    sid = "s15"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "评估每个采购量", "Part b · EV of long-run profit", off=-0.05) + "</div>"
        '<div class="zh">第 (b) 问：评估每个采购量的长期利润</div>',
        sid, "评估每个采购量", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>Worked row:</b> buy 500, lesser-known → rev 1,050 − cost 900 + returns 27 = <b>profit £177</b></div>'
        '<div class="zh"><b>样例：</b>买 500 遇小有名气：收入 1,050 − 成本 900 + 退回 27 = 利润 177</div>',
        sid, "先看一张样例", cls="panel", track=True)
    hdr15 = ('<div class="tr th">'
             + th("Purchase 采购量", "采购量", num=False)
             + th("Popular 热门", "热门")
             + th("Lesser-known 小有名气", "小有名气")
             + th("Unknown 无人知晓", "无人知晓")
             + th("EV 期望利润", "期望")
             + "</div>")

    def r15(label_en, label_zh, a, b, c, ev, cls="tr"):
        return (f'<div class="{cls}">'
                f'<div class="td l"><div class="li-line">{label_en} <span class="zi">{label_zh}</span></div></div>'
                + td(a) + td(b) + td(c) + td(ev) + "</div>")

    rows15 = (
        r15("Buy 200", "买 200", "120", "120", "120", "120")
        + r15("Buy 300", "买 300", "225", "225", "(57)", "154.5")
        + r15("Buy 400", "买 400", "360", "190", "(204)", "176.7")
        + r15("Buy 500", "买 500", "600", "177", "(246)",
              "<b>" + bs.circle(sid, "二百六十一点六", "261.6", off=-0.15) + "</b>", cls="tr total blue-row")
    )
    table15 = f'<div class="calc-table">{hdr15}{rows15}</div>'
    tk = bs.el(
        "div",
        bi("<b>Scenario 1:</b> demand always 350 → best is <b>buy 300 (£225)</b> · "
           + bs.hl(sid, "情景二选五百张", "Scenario 2 → buy 500 (EV 261.6)", off=-0.05),
           "<b>情景一：</b>需求恒为 350 → 最优买 300（225）；<b>情景二：</b>选买 500，期望 261.6"),
        sid, "情景二选五百张", cls="takeaway", track=True)
    qcol = ('<div class="qlist" style="flex:0 0 34%;min-width:0">' + b2 + "</div>")
    tcol = ('<div style="flex:1 1 0;min-width:0">' + table15 + "</div>")
    out.append(bs.scene(sid, b1 + '<div class="vs-row">' + qcol + tcol + "</div>" + tk))

    # ---------------- s16 Q2 value of perfect info (Part c) ----------------
    sid = "s16"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "如果专家能准确预测", "Part c · perfect prediction of artist type", off=-0.05) + "</div>"
        '<div class="zh">第 (c) 问：如果专家能准确预测每场的艺人类型</div>',
        sid, "如果专家能准确预测", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    hdr16 = ('<div class="tr th">'
             + th("Probability 概率", "概率", num=False)
             + th("Best buy 最优采购", "最优采购", num=False)
             + th("Profit 利润", "利润")
             + th("Weighted 加权", "加权")
             + "</div>")

    def r16(p_en, p_zh, buy_en, buy_zh, profit, weighted, cls="tr"):
        return (f'<div class="{cls}">'
                f'<div class="td l"><div class="li-line">{p_en} <span class="zi">{p_zh}</span></div></div>'
                f'<div class="td l"><div class="li-line">{buy_en} <span class="zi">{buy_zh}</span></div></div>'
                + td(profit) + td(weighted) + "</div>")

    rows16 = (
        r16("Popular 0.45", "热门", "Buy 500", "买 500", "600", "270")
        + r16("Lesser-known 0.3", "小有名气", "Buy 300", "买 300", "225", "67.5")
        + r16("Unknown 0.25", "无人知晓", "Buy 200", "买 200", "120", "30")
        + r16("<b>With prediction</b>", "<b>有预测</b>", "", "",
              "", "<b>" + bs.circle(sid, "三百六十七点五", "367.5", off=-0.15) + "</b>",
              cls="tr total blue-row")
    )
    table16 = f'<div class="calc-table">{hdr16}{rows16}</div>'
    b2 = bs.el(
        "div",
        '<div class="en"><b>Per-concert gap:</b> 367.5 − 261.6 = <b>105.9</b> per concert</div>'
        '<div class="zh"><b>每场差额：</b>367.5 − 261.6 = 105.9 英镑</div>',
        sid, "所以每场的差额", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Per year:</b> 105.9 × 60 concerts = '
        + bs.circle(sid, "六千三百五十四", "£6,354", off=-0.15) + " / year</div>"
        '<div class="zh"><b>每年：</b>105.9 × 60 = 6,354 英镑/年</div>',
        sid, "一年六十场", cls="panel", track=True)
    tk = bs.el(
        "div",
        bi("That is " + bs.hl(sid, "这就是每年能付给专家的上限", "the max yearly fee for the expert", off=-0.05)
           + " — never more",
           "这就是每年能付给专家的上限，不能更多"),
        sid, "这就是每年能付给专家的上限", cls="takeaway", track=True)
    right = ('<div class="qlist" style="flex:1 1 0;min-width:0;order:2">' + b2 + b3 + "</div>")
    left = ('<div style="flex:0 0 56%;min-width:0;order:0">' + table16 + "</div>")
    out.append(bs.scene(sid, b1 + '<div class="vs-row">' + left + right + "</div>" + tk))

    # ---------------- s17 Q3 relevant-cost analysis ----------------
    sid = "s17"
    b1 = bs.el(
        "div",
        '<div class="en sec-label">' + bs.hl(sid, "Warren Ltd", "Q3 · relevant-cost analysis", off=-0.05)
        + " — ad in Q1, produce &amp; sell in Q2</div>"
        '<div class="zh">第三题：Warren Ltd — 一季度打广告，二季度生产销售</div>',
        sid, "Warren Ltd", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Grade 1 一级人工", "<b>Grade 1 一级人工</b>", off=-0.05)
        + "</b> 0.4h × £10 = £4 · Grade 2 0.2h × £15 — 800 idle hours, still paid → incremental cost = "
        + bs.circle(sid, "有八百小时闲置", "800h", off=-0.15) + "</div>"
        '<div class="zh"><b>一级人工：</b>0.4 小时 × 10 英镑；但二季度有 800 小时闲置且照付工资，增量成本为 0</div>',
        sid, "Grade 1 一级人工", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Manufacturing overheads:</b> variable £10/h × 0.6h = <b>£6/unit</b> · fixed £3/h '
        + bs.ul(sid, "不随产量变化", "ignorable", off=-0.05) + "</div>"
        '<div class="zh"><b>制造费用：</b>变动每件 6 英镑；固定每小时 3 英镑不随产量变化，忽略</div>',
        sid, "制造费用", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Material X", "<b>Material X 材料 X</b>", off=-0.05)
        + "</b> book £8 → use " + bs.ul(sid, "重置成本", "replacement cost £9", off=-0.05) + "</div>"
        '<div class="zh"><b>材料 X：</b>账面 8 英镑，按重置成本 9 英镑计算</div>',
        sid, "Material X", cls="panel", track=True)
    b5 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Material Y", "<b>Material Y 材料 Y</b>", off=-0.05)
        + "</b> obsolete stock (16,000 units) → scrap value −£2/unit (book £3.5 written off): first 8,000 units cost "
        + bs.circle(sid, "省下两英镑的处理费", "−£4", off=-0.15) + " · beyond → £8 to buy</div>"
        '<div class="zh"><b>材料 Y：</b>过时库存 16,000 单位，用一件省 2 英镑处理费：前 8,000 件 −4，超出 +8</div>',
        sid, "Material Y", cls="panel red-panel", track=True)
    tk = bs.el(
        "div",
        bi("<b>Summary:</b> ≤8,000 units → " + bs.circle(sid, "汇总：八千件以内", "£11", off=-0.15)
           + " · beyond → <b>£23/unit</b>",
           "<b>汇总：</b>八千件以内每件 11 英镑，超出以后每件 23 英镑"),
        sid, "汇总：八千件以内", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>"
                        + '<div class="bsc2">' + b4 + b5 + "</div>" + tk))

    # ---------------- s18 Q3 expected money value by price ----------------
    sid = "s18"
    b2 = bs.el(
        "div",
        '<div class="en"><b>Rule:</b> produce to demand · ≤8,000 units → <b>£11/unit</b> · beyond → <b>£23/unit</b></div>'
        '<div class="zh"><b>规则：</b>按需生产；八千件以内每件 11 英镑，超出部分每件 23 英镑</div>',
        sid, "按需生产", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Example £20 / 6k:</b> (20−11) × 6,000 − 20,000 ad = <b>£34,000</b></div>'
        '<div class="zh"><b>例：</b>20 英镑、需求 6,000：(20−11)×6,000 − 广告 2 万 = 3.4 万</div>',
        sid, "以二十英镑为例", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Beyond 8,000:</b> £40, demand 10,000 → 8,000×£29 + 2,000×£17 − 100,000 = <b>£166,000</b></div>'
        '<div class="zh"><b>超过八千件分段：</b>40 英镑、需求 1 万：前 8,000 件赚 29，后 2,000 件赚 17，减广告 10 万 = 16.6 万</div>',
        sid, "超过八千件时要分段", cls="panel", track=True)
    hdr18 = ('<div class="tr th">'
             + th("Price · Ad 价格·广告", "价格·广告", num=False)
             + th("Profit at each demand 各需求利润", "各需求利润", num=False)
             + th("EV 期望值", "期望值")
             + "</div>")

    def r18(label_en, label_zh, profits, ev, cls="tr"):
        return (f'<div class="{cls}">'
                f'<div class="td l"><div class="li-line">{label_en} <span class="zi">{label_zh}</span></div></div>'
                f'<div class="td l" style="font-size:18px;font-weight:700">{profits}</div>'
                + td(ev) + "</div>")

    rows18 = (
        r18("<b>£20</b> · adv £20,000", "20 英镑",
            "4k→16,000 · 6k→34,000 · 8k→52,000",
            "<b>" + bs.circle(sid, "期望四万一千二百", "41,200", off=-0.15) + "</b>", cls="tr blue-row")
        + r18("<b>£25</b> · adv £50,000", "25 英镑",
              "2k→(22,000) · 5k→20,000 · 6k→34,000 · 8k→62,000", "39,600")
        + r18("<b>£40</b> · adv £100,000", "40 英镑",
              "0→(100,000) · 3k→(13,000) · 10k→166,000 · 15k→251,000", "31,800")
    )
    table18 = f'<div class="calc-table">{hdr18}{rows18}</div>'
    tk = bs.el(
        "div",
        bi("Highest EV: " + bs.hl(sid, "期望值最高的是二十英镑", "£20 → 41,200", off=-0.05)
           + " — then check capacity, strategy &amp; risk attitude",
           "期望值最高的是二十英镑方案（41,200），再看产能、战略与风险态度"),
        sid, "期望值最高的是二十英镑", cls="takeaway", track=True)
    right_col = ('<div style="flex:0 0 46%;min-width:0;order:2;display:flex;flex-direction:column;gap:16px">'
                 + b4 + table18 + "</div>")
    left_col = ('<div class="qlist" style="flex:1 1 0;min-width:0;order:0">' + b2 + b3 + "</div>")
    panel_col = ('<div class="qlist" style="flex:1 1 0;min-width:0;order:0">' + b2 + b3 + b4 + "</div>")
    table_col = ('<div style="flex:0 0 52%;min-width:0;order:2">' + table18 + "</div>")
    out.append(bs.scene(sid, '<div class="vs-row">' + panel_col + table_col + "</div>" + tk))

    # ---------------- s19 Q3 why management may reject ----------------
    sid = "s19"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "为什么管理层可能拒绝", "Part b · why reject the £20 option?", off=-0.05) + "</div>"
        '<div class="zh">第 (b) 问：为什么管理层可能拒绝期望值最高的二十英镑方案</div>',
        sid, "为什么管理层可能拒绝", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>1 · Capacity:</b> 4k–8k units need 1,600–3,200 h of Grade 1 — but only '
        + bs.circle(sid, "闲置只有八百小时", "800 idle h", off=-0.15) + " exist → EV overstated</div>"
        '<div class="zh"><b>产能：</b>需 1,600–3,200 小时一级人工，闲置只有 800 小时，超出要按正常工资雇人，期望值被高估</div>',
        sid, "第一，产能", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>2 · Thinnest margin:</b> only <b>£9 profit per unit</b> — a small rise in materials or wages turns it into a loss</div>'
        '<div class="zh"><b>利润最薄：</b>每件只赚 9 英镑，材料或工资一涨就掉进亏损</div>',
        sid, "第二，利润最薄", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>3 · Strategy:</b> £20 anchors a low-end image — harder to raise prices later, invites price wars</div>'
        '<div class="zh"><b>战略：</b>20 英镑锚定低端形象，以后难提价，还要面对价格战</div>',
        sid, "第三，战略", cls="panel", track=True)
    b5 = bs.el(
        "div",
        '<div class="en"><b>4 · EV is only a long-run average</b> — a single year can land on the bad end; also the biggest ad spend strains working capital</div>'
        '<div class="zh"><b>期望值只是长期平均：</b>单一年份可能落在差的一端；且销量最大，营运资金与库存压力也最大</div>',
        sid, "第四，期望值只是长期平均", cls="panel", track=True)
    tk = bs.el(
        "div",
        bi("<b>Takeaway:</b> " + bs.hl(sid, "财务指标要和产能", "EV + capacity + strategy + risk attitude", off=-0.05),
           "<b>要点：</b>财务指标要和产能、战略、风险态度一起看"),
        sid, "财务指标要和产能", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>"
                        + '<div class="bsc2">' + b4 + b5 + "</div>" + tk))

    # ---------------- s20 Q3 value of information (Part c) ----------------
    sid = "s20"
    b0 = bs.el(
        "div",
        '<div class="en sec-label">' + bs.hl(sid, "判断花五千英镑买准确需求信息", "Part c · pay £5,000 for perfect demand info?", off=-0.05)
        + " · or spend £10,000 to cancel ads if demand is low</div>"
        '<div class="zh">第 (c) 问：花 5,000 买准确信息值不值？需求低时还可花 1 万取消广告</div>',
        sid, "判断花五千英镑买准确需求信息", cls="sec-label", kind="write", track=True)
    b1 = bs.el(
        "div",
        '<div class="en"><b>Rule:</b> demand 0/3k → <b>cancel (−£10,000)</b> · 10k+ → <b>continue</b></div>'
        '<div class="zh"><b>有信息时的决策：</b>需求 0 或 3,000 → 取消，亏 1 万；需求 1 万以上 → 继续做</div>',
        sid, "拿到信息之后的决策", cls="panel", track=True)
    hdr20 = ('<div class="tr th">'
             + th("Demand 需求", "需求", num=False)
             + th("Action 决策", "决策", num=False)
             + th("Outcome 结果", "结果")
             + "</div>")

    def r20(d_en, d_zh, act_en, act_zh, out_en, cls="tr"):
        return (f'<div class="{cls}">'
                f'<div class="td l"><div class="li-line">{d_en} <span class="zi">{d_zh}</span></div></div>'
                f'<div class="td l"><div class="li-line">{act_en} <span class="zi">{act_zh}</span></div></div>'
                f'<div class="td n3">{out_en}</div></div>')

    rows20 = (
        r20("0", "零", "Cancel 取消", "取消", "(10,000)")
        + r20("3,000", "三千", "Cancel 取消", "取消", "(10,000)")
        + r20("10,000", "一万", "Continue 继续", "继续", "166,000")
        + r20("15,000", "一万五", "Continue 继续", "继续", "251,000")
        + r20("<b>Weighted avg</b>", "<b>加权平均</b>", "", "", "<b>51,300</b>", cls="tr total blue-row")
    )
    table20 = f'<div class="calc-table">{hdr20}{rows20}</div>'
    b2 = bs.el(
        "div",
        '<div class="en"><b>Value:</b> 51,300 − 31,800 = '
        + bs.circle(sid, "等于一万九千五", "£19,500", off=-0.15) + " ≫ £5,000 → <b>buy it</b></div>"
        '<div class="zh"><b>信息价值：</b>51,300 − 31,800 = 19,500，远高于 5,000 → 值得买</div>',
        sid, "所以信息的价值", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Net:</b> 51,300 − 5,000 = '
        + bs.circle(sid, "付完信息费还剩", "£46,300", off=-0.15) + " &gt; £41,200 (£20)</div>"
        '<div class="zh"><b>净额：</b>51,300 − 5,000 = 46,300，高过二十英镑方案的 41,200 → 建议会改变</div>',
        sid, "付完信息费还剩", cls="panel", track=True)
    tk = bs.el(
        "div",
        bi("<b>Verdict:</b> " + bs.hl(sid, "结论：值得买", "buy the info — and switch to the £40 plan", off=-0.05),
           "<b>结论：</b>值得买，而且会改变建议：改选四十英镑并购买信息"),
        sid, "结论：值得买", cls="takeaway", track=True)
    left_col = ('<div style="flex:0 0 34%;min-width:0;order:0;display:flex;flex-direction:column;gap:16px">'
                + b0 + b1 + "</div>")
    out.append(bs.scene(sid, '<div class="vs-row">' + left_col
                        + '<div style="flex:1 1 0;min-width:0;order:2">' + table20 + "</div></div>"
                        + '<div class="bsc2">' + b2 + b3 + "</div>" + tk))

    return "".join(out)
