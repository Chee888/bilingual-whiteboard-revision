import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from board_helpers import BoardScript, bi, ii

bs = BoardScript(os.path.join(HERE, "scenes.json"), os.path.join(HERE, "timeline.json"))

# Board 0: ONE topic (Interactive Control) — font-level term emphasis + wavy underline + red pen
b0 = "".join([
    bs.el("div", '<div class="en">' + bs.hl("s0", "Interactive Control Systems", "<b>Interactive Control Systems</b>", off=0.12) + '</div><div class="zh">互动控制系统（Simons 四杠杆之一）</div>',
          "s0", "Interactive Control Systems", cls="def-bar blue-bar", kind="write", dur=0.4, track=True),
    bs.el("div", '<div class="en"><b>1. Focus:</b> ' + bs.ul("s0", "strategic uncertainties", "Strategic uncertainties", off=0.15) + '</div>'
          '<div class="zh"><b>关注：</b>' + bs.hl("s0", "战略不确定性", "战略不确定性", off=-0.1) + '（对手降价、技术替代、需求变化）</div>'
          '<div class="en-sub">Threats &amp; opportunities that can <b>invalidate today\'s strategy</b></div>'
          '<div class="tag-row"><span class="tag">External &amp; internal risks</span></div>',
          "s0", "strategic uncertainties", cls="panel", track=True),
    bs.el("div", '<div class="en"><b>2. Action:</b> Continuous ' + bs.hl("s0", "management dialogue", "<b>management dialogue</b>", off=0.12, color="pink") + '</div>'
          '<div class="zh"><b>做法：</b>管理层持续对话与辩论，而非只看预算差异</div>'
          '<div class="en-sub">Face-to-face debate · Challenge assumptions</div>'
          '<div class="tag-row"><span class="tag red">Not passive variance reporting</span></div>',
          "s0", "management dialogue", cls="panel red-panel", track=True),
    bs.el("div", bi("<b>Exam link:</b> Trigger emergent strategy under market disruption", "<b>答题挂钩：</b>面对市场剧变时，用互动控制激发新战略与组织学习"), "s0", "对话", off=0.35, cls="takeaway", track=True),
])

# Board 1: ONE topic (AMOEBA Model) — font-level emphasis on key unit, underline formula name, RED CIRCLE denominator
b1 = "".join([
    bs.el("div", '<div class="en"><b>AMOEBA Model</b> = Small self-sustaining ' + bs.hl("s1", "small self-sustaining micro-profit centers", "<b>micro-profit centers</b>", off=-0.1) + '</div>'
          '<div class="zh">阿米巴模式 = 小型自负盈亏的微利润中心（京瓷 / 稻盛和夫）</div>'
          '<div class="en-sub">Split the organisation into tiny units that track their own revenue &amp; expenses</div>',
          "s1", "AMOEBA Model", cls="panel", track=True),
    bs.el("div", '<div class="en">' + bs.ul("s1", "Hourly Value-Added Efficiency", "<b>Hourly Value-Added Efficiency</b>", off=0.15) + '</div>'
          '<div class="en" style="margin-top:8px">= ' + bs.hl("s1", "公式是 Revenue", "(Revenue − External Expenses)", off=-0.1) + ' ÷ ' + bs.circle("s1", "Total Working Hours", "Total Working Hours", off=-0.15, dur=0.55) + '</div>'
          '<div class="zh" style="margin-top:8px">每小时附加价值效率 =（收入 − 外部费用）÷ 总工时（不含折旧与内部人工费）</div>',
          "s1", "Hourly Value-Added Efficiency", cls="formula-bar red-f", track=True),
    bs.el("div", '<div class="en"><b>Purpose:</b> Frontline entrepreneurial accountability &amp; ' + bs.ul("s1", "rapid adaptation", "rapid adaptation", color="#1D5BD6", off=-0.1) + '</div>'
          '<div class="zh"><b>目的：</b>培养一线创业责任感与快速适应市场变化的能力</div>'
          '<div class="tag-row"><span class="tag">Market-based internal pricing</span><span class="tag green">Daily / hourly visibility</span></div>',
          "s1", "frontline entrepreneurial", cls="takeaway", track=True),
])

# Board 2: ONE topic (Ferreira & Otley 12Q) — RED CIRCLE on "12 Questions", synchronized term emphasis per block
b2 = "".join([
    bs.el("div", '<div class="en"><b>Ferreira &amp; Otley\'s PMS Framework</b> — ' + bs.circle("s2", "十二问整体绩效框架", "12 Questions", off=-0.15, dur=0.55) + '</div>'
          '<div class="zh">十二问整体绩效管理框架：把战略一路串到反馈与变革</div>',
          "s2", "Ferreira and Otley's", cls="def-bar blue-bar", track=True),
    bs.el("div", '<div class="en"><b>Block A · Direction:</b> Vision &amp; mission → ' + bs.hl("s2", "key success factors", "<b>KSFs</b>", off=-0.1) + ' → Structure → Strategies &amp; plans</div>'
          '<div class="zh"><b>方向层：</b>愿景使命 → 关键成功因素 → 组织架构 → 策略计划</div>'
          '<div class="tag-row"><span class="tag">Q1–Q5: Where are we going &amp; how?</span></div>',
          "s2", "vision and mission", cls="panel", track=True),
    bs.el("div", '<div class="en"><b>Block B · Execution:</b> Performance measures → Target setting → Evaluation → ' + bs.hl("s2", "reward systems", "<b>Rewards</b>", off=-0.1) + '</div>'
          '<div class="zh"><b>执行层：</b>绩效指标 → 目标设定 → 绩效评估 → 奖酬制度</div>'
          '<div class="tag-row"><span class="tag">Q6–Q9: Measure, target &amp; motivate</span></div>',
          "s2", "performance measures", cls="panel", track=True),
    bs.el("div", '<div class="en"><b>Block C · Feedback:</b> Information flows → ' + bs.ul("s2", "system change over time", "System change over time", off=-0.1) + '</div>'
          '<div class="zh"><b>反馈层：</b>信息流（反馈/前馈）→ PMS 随时间动态调整</div>'
          '<div class="tag-row"><span class="tag red">Q10–Q12: Learn &amp; adapt the system itself</span></div>',
          "s2", "information flows", cls="takeaway", track=True),
])

html = bs.scene("s0", b0) + bs.scene("s1", b1) + bs.scene("s2", b2)
open(os.path.join(HERE, "boards.html"), "w", encoding="utf-8").write(html)
print("boards.html written (with font-only emphasis / ul / red-pen circle annotations)")
