"""Boards s01-s10: Chapter 11 concepts + Q1 setup (landscape, canvas 470px)."""
from board_helpers import bi, ii  # noqa: E402


def th(en, zh, num=True):
    cls = "td n3" if num else "td l"
    return f'<div class="{cls}"><div class="en">{en}</div><div class="zh">{zh}</div></div>'


def td(v):
    return f'<div class="td n3">{v}</div>'


def build(bs):
    out = []

    # ---------------- s01 Risk vs Uncertainty (page 1/2) ----------------
    sid = "s01"
    b0 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Chapter 11", "Chapter 11 · Decision Making under Risk and Uncertainty", off=-0.05)
        + "</b></div>"
        '<div class="zh"><b>第十一章：</b>风险与不确定性下的决策 — 先分清 Risk / Uncertainty / Certainty</div>',
        sid, "Chapter 11", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk 风险", "<b>Risk 风险</b>", off=-0.05)
        + "</b> : many possible outcomes, and past data / statistics exist to estimate each probability</div>"
        '<div class="zh"><b>风险：</b>有多种可能结果，且有历史经验与统计数据可估算概率</div>',
        sid, "Risk 风险", cls="panel", track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Uncertainty 不确定性", "<b>Uncertainty 不确定性</b>", off=-0.05)
        + "</b> : many possible outcomes, but almost no historical evidence to estimate probabilities</div>"
        '<div class="zh"><b>不确定性：</b>有多种结果，但几乎没有历史证据可估算概率</div>',
        sid, "Uncertainty 不确定性", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Certainty 确定性", "<b>Certainty 确定性</b>", off=-0.05)
        + "</b> : only one outcome is possible</div>"
        '<div class="zh"><b>确定性：</b>只有一种结果</div>',
        sid, "Certainty 确定性", cls="panel", track=True)
    b4 = bs.el(
        "div",
        bi("<b>The only line:</b> " + bs.hl(sid, "能不能估出概率", "can probabilities be estimated?", off=-0.05),
           "<b>分界只看一件事：</b>能不能估出概率"),
        sid, "能不能估出概率", cls="takeaway", track=True)
    out.append(bs.scene(sid, b0 + '<div class="bsc2">' + b1 + b2 + "</div>" + b3 + b4))

    # ---------------- s01b Probability: Objective vs Subjective ----------------
    sid = "s01b"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Probability 概率", "<b>Probability 概率</b>", off=-0.05)
        + "</b> :0 to 1 · <b>" + bs.hl(sid, "Objective probability 客观概率", "<b>Objective 客观概率</b>", off=-0.1)
        + "</b> from experience / statistics (e.g.0.4) · <b>" + bs.hl(sid, "Subjective probability 主观概率", "<b>Subjective 主观概率</b>", off=-0.1)
        + "</b> = personal judgement</div>"
        '<div class="zh">概率取 0 到 1；客观概率来自经验或统计（如 0.4）；主观概率是个人判断</div>',
        sid, "Probability 概率", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Probability Distribution 概率分布", "<b>Probability Distribution 概率分布</b>", off=-0.05)
        + "</b> : lists every outcome + its probability — <b>more useful than “most likely only”</b></div>"
        '<div class="zh">概率分布列出所有可能结果与各自概率 — <b>比只说最可能的结果有用得多</b></div>',
        sid, "Probability Distribution 概率分布", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "用历史销量预测需求", "Historical sales data → forecast demand", off=-0.05)
        + "</b> = <b>RISK</b> (data exists) · <b>brand-new product line, no data</b> = <b>UNCERTAINTY</b></div>"
        '<div class="zh">用历史销量预测需求 = <b>风险</b>（有数据）；全新产品线没有任何数据 = <b>不确定性</b></div>',
        sid, "用历史销量预测需求", cls="panel", track=True)
    b4 = bs.el(
        "div",
        bi("<b>Exam line:</b> data → <b>Risk</b> · no data → <b>Uncertainty</b> — the "
           + bs.hl(sid, "就是不确定性", "fast判 line", off=-0.05),
           "<b>快判：</b>有数据能算概率的是 Risk，没数据只能猜的是 Uncertainty"),
        sid, "就是不确定性", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>" + b4))

    # ---------------- s02 Risk Premium & Attitudes ----------------
    sid = "s02"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk premium 风险溢价", "<b>Risk premium 风险溢价</b>", off=-0.05)
        + "</b> : the extra return investors demand for taking risk</div>"
        '<div class="zh"><b>风险溢价：</b>投资者承担风险所要求的额外报酬</div>',
        sid, "Risk premium 风险溢价", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk Averse 风险厌恶", "<b>Risk Averse 风险厌恶</b>", off=-0.05)
        + "</b> : same EV → prefer the certain — want <b>5,000 certain</b>, not <b>50% × 10,000</b></div>"
        '<div class="zh">同样期望值选确定收益：要 5,000 确定，不要 50% 拿 10,000</div>'
        '<div class="tag-row"><span class="tag">Buy insurance 买保险</span></div>',
        sid, "Risk Averse 风险厌恶", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk Neutral 风险中立", "<b>Risk Neutral 风险中立</b>", off=-0.05)
        + "</b> : only EV matters — <b>5,000 sure = EV 5,000</b>, indifferent</div>"
        '<div class="zh">只看期望值：5,000 与期望 5,000 无差异</div>'
        '<div class="tag-row"><span class="tag">Diversified portfolios 分散组合</span></div>',
        sid, "Risk Neutral 风险中立", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk Seeking 风险偏好", "<b>Risk Seeking 风险偏好</b>", off=-0.05)
        + "</b> : same EV → choose the gamble</div>"
        '<div class="zh">同样期望值选高波动</div>'
        '<div class="tag-row"><span class="tag red">Gambling / high-risk startups 赌博或高风险创业</span></div>',
        sid, "Risk Seeking 风险偏好", cls="panel red-panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Memory aid:</b> " + bs.hl(sid, "口诀", "averse wants insurance · neutral compares EV · seeker gambles", off=-0.05),
           "<b>口诀：</b>厌恶要保险，中立比期望，偏好赌一把"),
        sid, "口诀", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>" + b4 + b5))

    # ---------------- s03 Expected Value ----------------
    sid = "s03"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Expected Value 期望值", "<b>Expected Value 期望值</b>", off=0.12)
        + "</b> : the <b>probability-weighted average return</b> — the number a risk-neutral decision maker maximises</div>"
        '<div class="zh">期望值 = 概率加权平均回报，是风险中立者最大化的目标</div>',
        sid, "Expected Value 期望值", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en">EV = Σ ( <b>outcome × probability</b> )</div>'
        '<div class="zh">期望值 = Σ（每个结果 × 对应概率）</div>',
        sid, "公式", cls="formula-bar blue-f", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Worked example:</b> 30% → £20,000 contract · 70% → nothing</div>'
        '<div class="en" style="margin-top:6px">EV = 0.3 × 20,000 + 0.7 × 0 = '
        + bs.circle(sid, "等于六千英镑", "6,000", off=-0.2) + "</div>"
        '<div class="zh">百分之三十中两万英镑合同，七十一无所获 → 六千英镑</div>',
        sid, "小例子", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Who maximises it:</b> the ' + bs.hl(sid, "风险中立者最大化的目标", "risk-neutral decision maker", off=-0.05) + "</div>"
        '<div class="zh"><b>谁最大化：</b>风险中立者 — 以期望值为决策目标</div>',
        sid, "风险中立者最大化的目标", cls="panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Exam steps:</b> " + bs.hl(sid, "先列所有结果和概率", "list outcomes & probs", off=-0.05)
           + " → multiply → add — two steps, full marks",
           "<b>考试两步：</b>先列所有结果和概率 → 相乘 → 相加"),
        sid, "先列所有结果和概率", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + b2 + '<div class="bsc2">' + b4 + b3 + "</div>" + b5))

    # ---------------- s04 Using EV: Three Caveats ----------------
    sid = "s04"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "用期望值要注意三点", "Three caveats when using EV", off=-0.05) + "</b></div>"
        '<div class="zh"><b>用期望值的三点注意：</b>主心骨，但不能一个说了算</div>',
        sid, "用期望值要注意三点", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>1.</b> ' + bs.hl(sid, "长期平均", "EV is a long-run average", off=-0.05)
        + " — not a guaranteed single result; a single outcome may differ</div>"
        '<div class="zh"><b>一：</b>EV 是长期平均，不是单次保证，单次结果可能更好也可能更差</div>',
        sid, "长期平均", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>2.</b> ' + bs.hl(sid, "可靠估计", "probabilities must be reliable estimates", off=-0.05)
        + " — wrong input, wrong result</div>"
        '<div class="zh"><b>二：</b>概率必须是可靠估计，输入错了结果就跟着错</div>',
        sid, "可靠估计", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>3.</b> ' + bs.hl(sid, "不看波动", "EV ignores dispersion", off=-0.05)
        + " — compare risk separately (σ or scenarios)</div>"
        '<div class="zh"><b>三：</b>EV 不看波动，风险要另比 — 用标准差或情景分析单独比较</div>',
        sid, "不看波动", cls="warn-bar", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Takeaway:</b> EV is the " + bs.hl(sid, "主心骨", "backbone", off=-0.05) + " — but never the only voice",
           "<b>要点：</b>期望值是主心骨，但不能一个说了算"),
        sid, "主心骨", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>" + b4 + b5))

    # ---------------- s05 Decision Trees ----------------
    sid = "s05"
    tree_svg = (
        '<svg viewBox="0 0 400 130" style="width:100%;height:84px;margin-top:6px;display:block">'
        '<line x1="52" y1="46" x2="176" y2="18" stroke="#1E2430" stroke-width="3"/>'
        '<line x1="52" y1="46" x2="176" y2="92" stroke="#1E2430" stroke-width="3"/>'
        '<line x1="196" y1="18" x2="320" y2="4" stroke="#1E2430" stroke-width="2.4"/>'
        '<line x1="196" y1="18" x2="320" y2="34" stroke="#1E2430" stroke-width="2.4"/>'
        '<line x1="196" y1="92" x2="320" y2="78" stroke="#1E2430" stroke-width="2.4"/>'
        '<line x1="196" y1="92" x2="320" y2="108" stroke="#1E2430" stroke-width="2.4"/>'
        '<rect x="14" y="30" width="38" height="32" fill="#fff" stroke="#1E2430" stroke-width="3"/>'
        '<circle cx="186" cy="18" r="10" fill="#fff" stroke="#1E2430" stroke-width="3"/>'
        '<circle cx="186" cy="92" r="10" fill="#fff" stroke="#1E2430" stroke-width="3"/>'
        '<text x="60" y="30" font-size="13" fill="#334155">Decision</text>'
        '<text x="60" y="72" font-size="13" fill="#334155">Option A</text>'
        '<text x="60" y="126" font-size="13" fill="#334155">Option B</text>'
        '<text x="216" y="14" font-size="13" fill="#334155">p + payoff</text>'
        '<text x="216" y="36" font-size="13" fill="#334155">p + payoff</text>'
        '<text x="216" y="82" font-size="13" fill="#334155">p + payoff</text>'
        '<text x="216" y="112" font-size="13" fill="#334155">p + payoff</text>'
        '<text x="332" y="8" font-size="13" fill="#334155">outcome</text>'
        '<text x="332" y="38" font-size="13" fill="#334155">outcome</text>'
        '<text x="332" y="82" font-size="13" fill="#334155">outcome</text>'
        '<text x="332" y="112" font-size="13" fill="#334155">outcome</text>'
        "</svg>"
    )
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Decision Tree 决策树", "<b>Decision Tree 决策树</b>", off=-0.05)
        + "</b> : build left → right, evaluate right → left — every branch carries outcome + probability</div>"
        '<div class="zh"><b>决策树：</b>从左往右画、从右往左算；每条分支标结果与概率</div>',
        sid, "Decision Tree 决策树", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    bnodes = bs.el(
        "div",
        '<div class="en"><b>Node types:</b> □ <b>decision node</b> (you choose) · ○ <b>chance node</b> — branch = outcome, p + payoff</div>'
        + tree_svg,
        sid, "方框是决策节点", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Build:</b> draw ' + bs.hl(sid, "画法从左往右", "left → right", off=-0.05)
        + " — actions first, then events + probabilities</div>"
        '<div class="zh"><b>画法：</b>从左往右，先列方案，再列每种结果并标概率</div>',
        sid, "画法从左往右", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Evaluate:</b> roll back ' + bs.hl(sid, "计算从右往左回推", "right → left", off=-0.05)
        + " — EV at each node, pick the highest branch</div>"
        '<div class="zh"><b>计算：</b>从右往左回推，先算每个圆圈的期望值，再在方框处选最高分支</div>',
        sid, "计算从右往左回推", cls="panel", track=True)
    bex = bs.el(
        "div",
        '<div class="en"><b>Exam drill:</b> fill-in tree — every branch gets <b>p + payoff</b>; <b>Σp = 1</b> per node</div>'
        '<div class="zh"><b>考题：</b>填空树 — 每条分支标概率与收益；<b>每个节点概率之和 = 1</b></div>',
        sid, "每个节点概率之和等于一", cls="panel red-panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Why:</b> " + bs.hl(sid, "减少个人偏见", "list ALL outcomes & remove bias", off=-0.05)
           + " — see the whole picture, not just the most likely outcome",
           "<b>价值：</b>逼你列全所有结果、减少个人偏见 — 看清全局"),
        sid, "减少个人偏见", cls="takeaway", track=True)
    out.append(bs.scene(
        sid, b1 + '<div class="bsc2" style="grid-template-columns:1fr 1.6fr 1fr">'
        + b3 + bnodes + b4 + "</div>" + bex + b5))

    # ---------------- s06 Decision Tree Mini-Example ----------------
    sid = "s06"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "看小例子", "Mini-example: roll back two projects", off=-0.05) + "</b></div>"
        '<div class="zh"><b>小例：</b>两个项目回推比较，选期望值高的</div>',
        sid, "看小例子", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    bA = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "项目 A", "<b>Project A 项目 A</b>", off=-0.05)
        + "</b> :40% → £50,000 ·60% → £10,000</div>"
        '<div class="en" style="margin-top:6px">EV =0.4 ×50,000 +0.6 ×10,000 = '
        + bs.circle(sid, "等于两万六", "26,000", off=-0.2) + "</div>"
        '<div class="zh">百分之四十收益五万，百分之六十收益一万 → 两万六</div>',
        sid, "项目 A", cls="panel", track=True)
    bB = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "项目 B", "<b>Project B 项目 B</b>", off=-0.05)
        + "</b> :30% → £100,000 ·70% → £0</div>"
        '<div class="en" style="margin-top:6px">EV =0.3 ×100,000 +0.7 ×0 = '
        + bs.circle(sid, "期望值三万", "30,000", off=-0.2) + "</div>"
        '<div class="zh">百分之三十收益十万，百分之七十为零 → 三万</div>',
        sid, "项目 B", cls="panel", track=True)
    b3 = bs.el(
        "div",
        bi("<b>Roll back:</b> " + bs.hl(sid, "回推比较", "compare EVs", off=-0.05)
           + " —26,000 vs30,000 → <b>choose B</b> · method: "
           + bs.hl(sid, "机会点", "EV at each chance node", off=-0.05)
           + " first, then the highest branch at each decision node",
           "<b>回推比较：</b>两万六对三万 → <b>选 B</b>；算法：先算每个机会点的期望值，再在决策点选最高的分支"),
        sid, "回推比较", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + bA + bB + "</div>" + b3))

    # ---------------- s07 Value of Perfect Information ----------------
    sid = "s07"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Value of Perfect Information", "<b>Value of Perfect Information 完全信息的价值</b>", off=-0.05)
        + "</b> — what would perfect forecasting be worth?</div>"
        '<div class="zh"><b>完全信息的价值：</b>如果能准确预测，值多少钱？</div>',
        sid, "Value of Perfect Information", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en">EVPI = ' + bs.hl(sid, "EVPI 等于", "EV with perfect information − EV without", off=-0.05) + "</div>"
        '<div class="zh">EVPI = 有完全信息时的期望值 − 没有信息时的期望值</div>',
        sid, "EVPI 等于", cls="formula-bar blue-f", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Buy rule:</b> ' + bs.hl(sid, "信息费低于", "fee &lt; value of that information → buy it", off=-0.05) + "</div>"
        '<div class="zh"><b>购买规则：</b>信息费低于这份信息的价值就值得买</div>',
        sid, "信息费低于", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Watch the order:</b> ' + bs.hl(sid, "先扣掉信息费", "subtract the fee FIRST", off=-0.05)
        + " — then compare with the no-information plan</div>"
        '<div class="zh"><b>顺序：</b>比较之前先扣掉信息费，再和无信息方案比</div>',
        sid, "先扣掉信息费", cls="warn-bar", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Q2 preview:</b> " + bs.hl(sid, "后面票务代理那道题", "105.9 ×60 = £6,354 / year", off=-0.05),
           "<b>Q2 预告：</b>每场 105.9 ×60 场 = 每年最多 6,354 英镑"),
        sid, "后面票务代理那道题", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + b2 + '<div class="bsc2">' + b3 + b4 + "</div>" + b5))

    # ---------------- s08 Part1 Exam Recap ----------------
    sid = "s08"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "第一部分小结", "Part 1 Exam Recap — formulas + triage lines", off=-0.05) + "</b></div>"
        '<div class="zh"><b>第一部分小结：</b>公式两个，判型三句</div>',
        sid, "第一部分小结", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "公式两个", "Formulas", off=-0.05)
        + "</b> : EV = Σ(outcome × probability) · EVPI = with − without <b>(fee first)</b></div>"
        '<div class="zh"><b>公式两个：</b>EV = Σ（结果 × 概率）；EVPI = 有信息期望 − 无信息期望（费用先扣）</div>',
        sid, "公式两个", cls="formula-bar blue-f", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Line 1:</b> data → <b>Risk</b> · no data → <b>Uncertainty</b></div>'
        '<div class="zh"><b>判型一：</b>' + bs.hl(sid, "有数据能估概率是风险", "有数据是风险，没数据是不确定性", off=-0.05) + "</div>",
        sid, "有数据能估概率是风险", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Line 2:</b> ' + bs.hl(sid, "厌恶要保险", "averse insurance · neutral EV · seeker gambles", off=-0.05) + "</div>"
        '<div class="zh"><b>判型二：</b>厌恶要保险，中立比期望，偏好赌一把</div>',
        sid, "厌恶要保险", cls="panel", track=True)
    b5 = bs.el(
        "div",
        '<div class="en"><b>Line 3:</b> tree — draw ' + bs.hl(sid, "从左往右画", "L→R", off=-0.05)
        + ", evaluate R→L</div>"
        '<div class="zh"><b>判型三：</b>决策树从左往右画，从右往左算</div>',
        sid, "从左往右画", cls="panel", track=True)
    b6 = bs.el(
        "div",
        bi("<b>Workflow:</b> " + bs.hl(sid, "看到题目先判型", "identify the type first", off=-0.05)
           + " → then apply the formula",
           "<b>做题顺序：</b>看到题目先判型，再套公式"),
        sid, "看到题目先判型", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + b2 + '<div class="bsc2">' + b3 + b4 + "</div>" + b5 + b6))

    # ---------------- s09 Seeprint cost classification ----------------
    sid = "s09"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "Seeprint Limited", "<b>Seeprint Limited</b>", off=-0.05)
        + " : £16/unit · normal capacity 50,000/yr — classify every cost first</div>"
        '<div class="zh"><b>Seeprint 有限公司：</b>每册售价 16 英镑、正常产能 5 万册/年，先给每项成本分类</div>',
        sid, "Seeprint Limited", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    c1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "变动成本包括直接材料", "<b>Variable 变动成本</b>", off=-0.05)
        + "</b> — materials £4.50 + wages £3.00 + expenses £1.30 = <b>£8.80/unit</b></div>"
        '<div class="zh"><b>变动成本：</b>材料 4.5 + 工资 3 + 其他直接 1.3 = 每册 8.8 英镑</div>',
        sid, "变动成本包括直接材料", cls="panel", track=True)
    c2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "半变动成本有间接材料", "<b>Semi-variable 半变动成本</b>", off=-0.05)
        + "</b> — indirect materials · wages · expenses (step with volume)</div>"
        '<div class="zh"><b>半变动成本：</b>间接材料、间接工资、间接费用，随产量分段变动</div>',
        sid, "半变动成本有间接材料", cls="panel", track=True)
    c3 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "固定成本有折旧八千", "<b>Fixed 固定成本</b>", off=-0.05)
        + "</b> — depreciation £8k + supervision £20k + other £32k = <b>£60,000</b></div>"
        '<div class="zh"><b>固定成本：</b>折旧 8 千 + 监管 2 万 + 其他分摊 3.2 万 = 6 万英镑</div>',
        sid, "固定成本有折旧八千", cls="panel", track=True)
    c4 = bs.el(
        "div",
        '<div class="en"><b>4 · Opportunity cost ' + bs.ul(sid, "最重要的是机会成本", "机会成本", off=-0.05) + ":</b> small accounts earn £11,000/month — accepting loses all of it</div>"
        '<div class="zh"><b>机会成本：</b>小账户业务每月 11,000 英镑利润，接单即放弃，一年 132,000 英镑</div>',
        sid, "最重要的是机会成本", cls="panel red-panel", track=True)
    b6 = bs.el(
        "div",
        bi("<b>Step 0:</b> " + bs.hl(sid, "先分清这四类成本", "classify the 4 cost types first", off=-0.05)
           + " — variable · semi-variable · fixed · opportunity",
           "<b>第一步：</b>先分清变动、半变动、固定、机会成本，计算才不会乱"),
        sid, "先分清这四类成本", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + c1 + c2 + c3 + c4 + "</div>" + b6))

    # ---------------- s10 Q1 relevant-cost table (Part a) ----------------
    sid = "s10"
    hdr = ('<div class="tr th">'
           + th("Cost item 成本项目", "成本项目", num=False)
           + th("Per unit", "每单位")
           + th("40,000 units", "四万册")
           + th("50,000 units", "五万册")
           + th("60,000 units", "六万册")
           + "</div>")

    def r10(label_en, label_zh, per, c40, c50, c60, cls="tr"):
        return (f'<div class="{cls}">'
                f'<div class="td l"><div class="li-line">{label_en} <span class="zi">{label_zh}</span></div></div>'
                f'<div class="td n3">{per}</div><div class="td n3">{c40}</div>'
                f'<div class="td n3">{c50}</div><div class="td n3">{c60}</div></div>')

    rows = (
        r10("Sales 销售额", "销售", "£16.00", "640,000", "800,000", "960,000")
        + r10("Direct materials 直接材料", "材料", "£4.50", "180,000", "225,000", "270,000")
        + r10("Direct wages 直接工资", "工资", "£3.00", "120,000", "150,000", "180,000")
        + r10("Direct expenses 直接费用", "其他直接", "£1.30", "52,000", "65,000", "78,000")
        + r10("<b>Total variable 变动合计</b>", "<b>变动合计</b>",
              "<b>" + bs.circle(sid, "八点八", "8.80", off=-0.15) + "</b>",
              "<b>352,000</b>", "<b>440,000</b>", "<b>528,000</b>", cls="tr total blue-row")
        + r10("Indirect materials 间接材料", "间料", "—", "46,800", "47,000", "74,400")
        + r10("Indirect wages 间接工资", "间工", "—", "51,200", "55,000", "72,000")
        + r10("Indirect expenses 间接费用", "其他间接", "—", "6,000", "8,000", "9,600")
    )
    table = f'<div class="calc-table">{hdr}{rows}</div>'
    tk = bs.el(
        "div",
        bi("Part a asks the <b>" + bs.hl(sid, "固定成本和利润在下一页", "fixed costs + profit", off=-0.05)
           + "</b> for each volume — the table above stays on screen",
           "第 (a) 问求每种销量的固定成本与利润 — 见下一页表格"),
        sid, "固定成本和利润在下一页", cls="takeaway", track=True)
    out.append(bs.scene(sid, table + tk))

    return "".join(out)
