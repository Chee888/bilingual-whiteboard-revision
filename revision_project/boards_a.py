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
        '<div class="zh"><b>第十一章：</b>风险与不确定性下的决策 — 本章先分清 Risk 与 Uncertainty</div>',
        sid, "Chapter 11", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk 风险", "<b>Risk 风险</b>", off=-0.05)
        + "</b> : several possible outcomes, and past experience &amp; statistics exist to predict each outcome's probability</div>"
        '<div class="zh"><b>风险：</b>有多种可能结果，且有历史经验与统计数据可预测概率</div>',
        sid, "Risk 风险", cls="panel", track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Uncertainty 不确定性", "<b>Uncertainty 不确定性</b>", off=-0.05)
        + "</b> : several possible outcomes, but little previous evidence to predict them</div>"
        '<div class="zh"><b>不确定性：</b>有多种结果，但几乎没有历史证据可以预测</div>',
        sid, "Uncertainty 不确定性", cls="panel", track=True)
    b3 = bs.el(
        "div",
        bi("<b>Both:</b> " + bs.hl(sid, "同样有多种可能结果", "several possible outcomes", off=-0.05)
           + " — the only difference: can probabilities be estimated?",
           "<b>相同点：</b>都可能有多种结果；<b>唯一差别：</b>能否估出概率"),
        sid, "同样有多种可能结果", cls="takeaway", track=True)
    out.append(bs.scene(sid, b0 + b1 + b2 + b3))

    # ---------------- s01b Probability & the Risk Line (page 2/2) ----------------
    sid = "s01b"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Probability 概率", "<b>Probability 概率</b>", off=-0.05)
        + "</b> : 0 到 1 · <b>" + bs.hl(sid, "Probability Distribution 概率分布", "<b>Probability Distribution 概率分布</b>", off=-0.1)
        + "</b> : lists every outcome + its probability — <b>more useful than “most likely only”</b></div>"
        '<div class="zh">概率取 0 到 1；概率分布列出所有可能结果与各自概率 — <b>比只说最可能的结果有用得多</b></div>',
        sid, "Probability 概率", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "比如用历史销量预测需求", "Historical sales data → forecast demand", off=-0.05)
        + "</b> = <b>RISK</b> (data exists) · <b>brand-new product line, no data</b> = <b>UNCERTAINTY</b></div>"
        '<div class="zh">用历史销量预测需求 = <b>风险</b>（有数据）；全新产品线没有任何数据 = <b>不确定性</b></div>',
        sid, "比如用历史销量预测需求", cls="panel", track=True)
    b3 = bs.el(
        "div",
        bi("<b>Exam line:</b> data → <b>" + bs.hl(sid, "记住分界线", "Risk", off=-0.05)
           + "</b> · no data → <b>Uncertainty</b>",
           "<b>快判：</b>有数据能算概率的是 Risk，没数据只能猜的是 Uncertainty"),
        sid, "记住分界线", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + b2 + b3))

    # ---------------- s02 Expected Value ----------------
    sid = "s02"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "Expected Value 期望值", "<b>Expected Value 期望值</b>", off=0.12)
        + " (or <b>expected payoff 期望收益</b>): the long-run average payoff of a decision</div>"
        '<div class="zh">期望值（期望收益）= 某个决策长期重复多次的平均结果</div>',
        sid, "Expected Value 期望值", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en">EV = Σ ( <b>outcome × probability</b> )</div>'
        '<div class="zh">期望值 = Σ（每个结果 × 对应概率）</div>',
        sid, "计算方法很简单", cls="formula-bar blue-f", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Worked example:</b> 50% → £100k, 50% → £40k</div>'
        '<div class="en" style="margin-top:6px">EV = 0.5 × 100,000 + 0.5 × 40,000 = '
        + bs.circle(sid, "等于七万英镑", "70,000", off=-0.2) + "</div>"
        '<div class="zh">五万加两万 = 七万英镑</div>',
        sid, "举例说明", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Meaning:</b> an average over <b>many repetitions</b> — '
        + bs.ul(sid, "单次结果可能不同", "one single outcome may differ", off=-0.05) + "</div>"
        '<div class="zh"><b>含义：</b>大量重复后的平均数，单次结果可能更好也可能更差</div>',
        sid, "长期重复很多次之后的平均结果", cls="panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Decision rule:</b> always pick the <b>" + bs.hl(sid, "期望值最高", "highest-EV", off=-0.05)
           + "</b> alternative",
           "<b>决策规则：</b>总是选择期望值最高的方案"),
        sid, "期望值最高", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + b2 + '<div class="bsc2">' + b3 + b4 + "</div>" + b5))

    # ---------------- s03 Standard Deviation & CV ----------------
    sid = "s03"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "Standard Deviation 标准差", "<b>Standard Deviation 标准差</b>", off=-0.05)
        + " (σ): the spread of possible outcomes around the mean</div>"
        '<div class="zh"><b>标准差：</b>可能结果围绕均值的离散程度</div>',
        sid, "Standard Deviation 标准差", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>Rule:</b> ' + bs.hl(sid, "标准差越大", "bigger σ = riskier", off=-0.05)
        + " — outcomes spread further from the mean</div>"
        '<div class="zh"><b>判断：</b>标准差越大，结果越分散，风险越高</div>',
        sid, "标准差越大", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Coefficient of Variation 变异系数", "<b>Coefficient of Variation 变异系数</b>", off=-0.05)
        + "</b> = σ ÷ mean · <b>B &amp; D: both CV 24.1%, different σ</b></div>"
        '<div class="zh">变异系数 = 标准差 ÷ 均值；<b>B、D 产品都是 24.1%，标准差却不同</b></div>',
        sid, "Coefficient of Variation 变异系数", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Limits:</b> ' + bs.ul(sid, "使用时注意局限", "probabilities are human estimates", off=-0.05)
        + " — wrong input, wrong risk; they only describe the <b>past</b> distribution</div>"
        '<div class="zh"><b>局限：</b>概率靠人为估计，估错就错；且只描述过去分布，不保证重演</div>',
        sid, "使用时注意局限", cls="warn-bar", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Exam line:</b> σ and CV are " + bs.hl(sid, "只是辅助", "auxiliary", off=-0.05)
           + " — never the decision rule on their own",
           "<b>答题：</b>标准差与变异系数只是辅助，不能单独作为决策规则"),
        sid, "只是辅助", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>" + b4 + b5))

    # ---------------- s04 Attitudes to Risk ----------------
    sid = "s04"
    b1 = bs.el(
        "div",
        '<div class="en">Options A &amp; B, both with ' + bs.hl(sid, "期望值都是十万英镑", "EV £100,000", off=-0.05)
        + " — A is stable, B is volatile; attitude decides</div>"
        '<div class="zh">方案 A 与 B 期望值都是十万英镑 — A 稳、B 波动大，态度决定选择</div>',
        sid, "期望值都是十万英镑", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk seeker 风险追求者", "<b>Risk seeker 风险追求者</b>", off=-0.05)
        + "</b> picks the volatile <b>B</b> (0 or 200k, 50/50)</div>"
        '<div class="zh">风险追求者：选波动大的 B（要么 0 要么 200,000）</div>'
        '<div class="tag-row"><span class="tag red">Chase the upside</span></div>',
        sid, "Risk seeker 风险追求者", cls="panel red-panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk averter 风险厌恶者", "<b>Risk averter 风险厌恶者</b>", off=-0.05)
        + "</b> picks the stable <b>A</b> (90k–110k, sure)</div>"
        '<div class="zh">风险厌恶者：选稳定的 A（每年稳定 90,000–110,000）</div>'
        '<div class="tag-row"><span class="tag">Lock the sure thing</span></div>',
        sid, "Risk averter 风险厌恶者", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Risk neutral 风险中立者", "<b>Risk neutral 风险中立者</b>", off=-0.05)
        + "</b> is indifferent — just take the highest EV</div>"
        '<div class="zh">风险中立者：无所谓，直接选期望值最高的方案</div>',
        sid, "Risk neutral 风险中立者", cls="panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Exam:</b> " + bs.hl(sid, "考试要点", "attitude → which option", off=-0.05)
           + " — first identify the attitude, then the choice follows",
           "<b>答题：</b>先判断风险态度，再选对应方案"),
        sid, "考试要点", cls="takeaway", track=True)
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
        '<text x="216" y="14" font-size="13" fill="#334155">p=0.6 win</text>'
        '<text x="216" y="36" font-size="13" fill="#334155">p=0.4 lose</text>'
        '<text x="216" y="82" font-size="13" fill="#334155">p=0.5 win</text>'
        '<text x="216" y="112" font-size="13" fill="#334155">p=0.5 lose</text>'
        '<text x="332" y="8" font-size="13" fill="#334155">+£40k</text>'
        '<text x="332" y="38" font-size="13" fill="#334155">−£10k</text>'
        '<text x="332" y="82" font-size="13" fill="#334155">+£25k</text>'
        '<text x="332" y="112" font-size="13" fill="#334155">−£5k</text>'
        "</svg>"
    )
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Decision Tree 决策树", "<b>Decision Tree 决策树</b>", off=-0.05)
        + "</b> : use a diagram to lay out every alternative and every possible outcome</div>"
        '<div class="zh"><b>决策树：</b>用图形整理备选方案与可能结果；<b>□ 决策节点</b>（自己选）· <b>○ 概率节点</b>（分支标 p + 收益）</div>',
        sid, "Decision Tree 决策树", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    bnodes = bs.el(
        "div",
        '<div class="en"><b>Node types:</b> □ <b>decision node</b> (you choose) · ○ <b>chance node</b> — branch = outcome, p + payoff</div>'
        + tree_svg,
        sid, "方框是 decision node", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Build:</b> draw ' + bs.hl(sid, "画法从左往右展开", "left → right", off=-0.05)
        + " — actions first, then events + probabilities</div>"
        '<div class="zh"><b>画法：</b>从左往右展开，先列方案，再列每种结果并标概率</div>',
        sid, "画法从左往右展开", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Evaluate:</b> roll back ' + bs.hl(sid, "算的时候从右往左回推", "right → left", off=-0.05)
        + " — EV at each node, pick the highest branch</div>"
        '<div class="zh"><b>计算：</b>从右往左回推，算每个节点的期望值，选最高分支</div>',
        sid, "算的时候从右往左回推", cls="panel", track=True)
    bex = bs.el(
        "div",
        '<div class="en"><b>Exam drill:</b> fill-in tree — every branch gets <b>p + payoff</b>; <b>Σp = 1</b> per node</div>'
        '<div class="zh"><b>考题：</b>填空树 — 每条分支标概率与收益；<b>每个节点概率之和 = 1</b></div>',
        sid, "考题常给一张填空的树", cls="panel red-panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Why use it:</b> " + bs.hl(sid, "把所有可能性都摆出来", "lay out EVERY possibility", off=-0.05)
           + " — see the whole picture, not just the most likely outcome",
           "<b>价值：</b>把所有可能性都摆出来，看清全局，而非只盯最可能的结果"),
        sid, "决策树的价值在于", cls="takeaway", track=True)
    out.append(bs.scene(
        sid, b1 + '<div class="bsc2" style="grid-template-columns:1.6fr 1fr 1fr">'
        + bnodes + b3 + b4 + "</div>" + bex + b5))

    # ---------------- s06 Value of Perfect Information ----------------
    sid = "s06"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "还可以考虑买信息", "EVPI — Value of Perfect Information", off=-0.05)
        + ": what would perfect forecasting be worth?</div>"
        '<div class="zh"><b>完全信息的价值：</b>如果能准确预测，值多少钱？</div>',
        sid, "还可以考虑买信息", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>Compare two worlds:</b> ' + bs.ul(sid, "比较拿到信息前后", "with info vs without", off=-0.05)
        + " — best EV in each</div>"
        '<div class="zh"><b>对比两种情形：</b>有信息的最佳期望值 vs 无信息的最佳期望值</div>',
        sid, "比较拿到信息前后", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Without info (Ex 11.3):</b> ' + bs.hl(sid, "没有额外信息时", "choose machine A — EV £650,000", off=-0.05) + "</div>"
        '<div class="zh">无额外信息：选机器 A，期望值 650,000 英镑</div>',
        sid, "没有额外信息时", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>With perfect info:</b> ' + bs.hl(sid, "拿到信息后", "low demand → A · high demand → B — EV £750,000", off=-0.05) + "</div>"
        '<div class="zh">有完全信息：需求低选 A、需求高选 B，期望值升到 750,000 英镑</div>',
        sid, "拿到信息后", cls="panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Formula:</b> " + bs.hl(sid, "所以完全信息的价值", "EVPI = 750,000 − 650,000 = £100,000", off=-0.05)
           + " — the ceiling on the info fee · real life: imperfect info, same method, smaller value",
           "<b>公式：</b>完全信息的价值 = 750,000 − 650,000 = 100,000 英镑，就是信息费上限"),
        sid, "所以完全信息的价值", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + b2 + '<div class="bsc2">' + b3 + b4 + "</div>" + b5))

    # ---------------- s07 Maximin / Maximax / Regret ----------------
    sid = "s07"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "没有可靠的概率", "Uncertainty decisions", off=-0.05)
        + " — no probabilities → three non-probability rules (worked on <b>Ex 11.3</b> data)</div>"
        '<div class="zh"><b>不确定性决策：</b>没有概率 → 三条非概率准则（用 <b>例 11.3</b> 数据）</div>',
        sid, "没有可靠的概率", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Maximin 最大最小准则", "<b>Maximin 最大最小准则</b>", off=-0.05)
        + "</b> — pessimistic: best of the worst outcomes → <b>machine A</b></div>"
        '<div class="zh">最大最小：最悲观 — 每个方案先看最坏结果再选最好 → 例中机器 A</div>',
        sid, "Maximin 最大最小准则", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Maximax 最大最大准则", "<b>Maximax 最大最大准则</b>", off=-0.05)
        + "</b> — optimistic: best of the best outcomes → <b>machine B</b></div>"
        '<div class="zh">最大最大：最乐观 — 直接选最好的 → 例中机器 B</div>',
        sid, "Maximax 最大最大准则", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "Regret 后悔值准则", "<b>Regret 后悔值准则</b>", off=-0.05)
        + "</b> — minimise the biggest regret → <b>machine A</b></div>"
        '<div class="zh">最小后悔：选后悔值最低的 → 例中机器 A</div>',
        sid, "Regret 后悔值准则", cls="panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Exam line:</b> " + bs.hl(sid, "答题分界", "name the rule → best worst case", off=-0.05)
           + " — name the rule, then find the best worst case",
           "<b>答题：</b>先点名准则，再找「最坏中的最好」"),
        sid, "答题分界", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>" + b4 + b5))

    # ---------------- s08 Risk Reduction & Diversification ----------------
    sid = "s08"
    b1 = bs.el(
        "div",
        '<div class="en">' + bs.hl(sid, "Risk Reduction and Diversification", "<b>Risk Reduction and Diversification</b>", off=-0.05)
        + ": do not put all funds in one project</div>"
        '<div class="zh"><b>风险降低与多元化：</b>不要把所有资金压在一个项目上</div>',
        sid, "Risk Reduction and Diversification", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>Principle:</b> ' + bs.ul(sid, "不要把所有资金压在一个项目上", "spread across projects", off=-0.05)
        + " — if one fails, the damage is capped</div>"
        '<div class="zh"><b>原则：</b>同时投资多个项目，单个项目出问题时冲击有限</div>',
        sid, "不要把所有资金压在一个项目上", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Example 11.4:</b> ' + bs.hl(sid, "Example 11.4 说明", "projects co-vary with the existing business", off=-0.05) + "</div>"
        '<div class="zh"><b>例 11.4：</b>新项目风险与现有业务风险共同变动（co-vary）</div>',
        sid, "Example 11.4 说明", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Perfect hedge:</b> ' + bs.hl(sid, "完全负相关", "correlation = −1", off=-0.05)
        + " — losses cancel exactly; between −1 and 1, closer to −1 = better</div>"
        '<div class="zh"><b>完全负相关：</b>相关系数 −1 时风险完全抵消；越接近 −1 分散效果越好</div>',
        sid, "完全负相关", cls="panel", track=True)
    b5 = bs.el(
        "div",
        bi("<b>Takeaway:</b> " + bs.hl(sid, "多元化是管理风险的重要手段", "diversification manages risk", off=-0.05)
           + " — spread exposure, then tune the correlation",
           "<b>要点：</b>多元化是管理风险的重要手段 — 先分散，再看相关性"),
        sid, "多元化是管理风险的重要手段", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>" + b4 + b5))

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
