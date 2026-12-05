import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from board_helpers import BoardScript, bi, ii

bs = BoardScript(os.path.join(HERE, "scenes.json"), os.path.join(HERE, "timeline.json"))

# Board 0: 3 sequential blocks (def -> uncertainty -> dialogue)
b0 = "".join([
    bs.el("div", bi("<b>Interactive Control Systems</b>", "互动控制系统"), "s0", "Interactive Control Systems", cls="def-bar blue-bar", kind="write", dur=0.4, track=True),
    bs.el("div", bi("<b>1. Focus:</b> Strategic uncertainties", "<b>关注：</b>战略不确定性（对手、技术、需求变化）"), "s0", "strategic uncertainties", cls="rule-cell wide", track=True, style="margin-top:12px"),
    bs.el("div", bi("<b>2. Action:</b> Continuous management dialogue", "<b>做法：</b>管理层持续对话与辩论，而非只看预算差异"), "s0", "management dialogue", cls="rule-cell wide red-rule", track=True, style="margin-top:10px"),
    bs.el("div", bi("<b>Exam link:</b> Use when facing disruptive market change", "<b>答题挂钩：</b>面对市场剧变时，用互动控制激发新战略"), "s0", "对话", off=1.2, cls="takeaway compact", track=True),
])

# Board 1: AMOEBA definition -> formula -> purpose
b1 = "".join([
    bs.el("div", bi("<b>AMOEBA Model</b> = Small self-sustaining micro-profit centers", "阿米巴模式 = 小型自负盈亏的微利润中心"), "s1", "AMOEBA Model", cls="def-bar", track=True),
    bs.el("div", '<div class="en"><b>Hourly Value-Added Efficiency</b></div><div class="en" style="margin-top:4px">= (Revenue − External Expenses) ÷ Total Working Hours</div><div class="zh">每小时附加价值效率 =（收入 − 外部费用）÷ 总工时</div>',
          "s1", "Hourly Value-Added Efficiency", cls="formula-bar red-f", track=True),
    bs.el("div", bi("<b>Purpose:</b> Frontline entrepreneurial accountability &amp; rapid adaptation", "<b>目的：</b>培养一线创业责任感与快速适应能力"), "s1", "frontline entrepreneurial", cls="takeaway compact", track=True),
])

# Board 2: 3 flow cards in exact spoken order
b2 = "".join([
    bs.el("div", bi("<b>Ferreira &amp; Otley's PMS Framework</b> — 12 Questions", "十二问整体绩效管理框架：把战略一路串到反馈与变革"), "s2", "Ferreira and Otley's", cls="def-bar blue-bar", track=True),
    bs.el("div", bi("<b>Block A · Direction:</b> Vision &amp; mission → KSFs → Structure → Strategies &amp; plans", "<b>方向层：</b>愿景使命 → 关键成功因素 → 组织架构 → 策略计划"), "s2", "vision and mission", cls="panel", track=True, style="margin-top:12px"),
    bs.el("div", bi("<b>Block B · Execution:</b> Performance measures → Target setting → Evaluation → Rewards", "<b>执行层：</b>绩效指标 → 目标设定 → 绩效评估 → 奖酬制度"), "s2", "performance measures", cls="panel", track=True),
    bs.el("div", bi("<b>Block C · Feedback:</b> Information flows → System change over time", "<b>反馈层：</b>信息流 → 系统随时间调整变革"), "s2", "information flows", cls="takeaway compact", track=True),
])

html = bs.scene("s0", b0) + bs.scene("s1", b1) + bs.scene("s2", b2)
open(os.path.join(HERE, "boards.html"), "w", encoding="utf-8").write(html)
print("boards.html written")
