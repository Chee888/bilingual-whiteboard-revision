"""Boards s21-s28: TARA framework (landscape canvas 470px)."""
from board_helpers import bi, ii  # noqa: E402


def build(bs):
    out = []

    # ---------------- s21 What is TARA ----------------
    sid = "s21"
    b1 = bs.el(
        "div",
        '<div class="en"><b>' + bs.hl(sid, "TARA 是一张结构化的风险矩阵", "<b>TARA</b> = structured risk matrix", off=-0.05)
        + "</b> — categorise threats by <b>likelihood 可能性</b> × <b>severity 严重性</b> to guide management action</div>"
        '<div class="zh">TARA = 结构化风险矩阵：按可能性 × 严重性给威胁分类，指导管理层行动</div>',
        sid, "TARA 是一张结构化的风险矩阵", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>Dual meaning 双含义:</b> governance → <b>four risk responses</b> · engineering (ISO 21434) → <b>Threat Analysis and Risk Assessment</b></div>'
        '<div class="zh"><b>双重含义：</b>公司治理 = 四种风险处理；工程 ISO 21434 = 威胁分析与风险评估</div>',
        sid, "它有两个含义", cls="panel", track=True)
    cells = []
    for anchor, name, zh in [
        ("Transfer 转移", "Transfer 转移", "把负担交给第三方"),
        ("Avoid 规避", "Avoid 规避", "停止高暴露活动"),
        ("Reduce 降低", "Reduce 降低", "减少概率或影响"),
        ("Accept 接受", "Accept 接受", "保留低级别的风险"),
    ]:
        cells.append(bs.el(
            "div",
            '<div class="en"><b>' + bs.hl(sid, anchor, f"<b>{name}</b>", off=0.12) + "</b></div>"
            f'<div class="zh">{zh}</div>',
            sid, anchor, cls="panel", track=True))
    grid = '<div class="bsc2">' + "".join(cells) + "</div>"
    tk = bs.el(
        "div",
        bi("<b>Value:</b> " + bs.hl(sid, "明确的行动计划", "kills analysis paralysis", off=-0.05)
           + " — every threat maps to one clear action",
           "<b>价值：</b>消除分析瘫痪，每个威胁都对应明确的行动计划"),
        sid, "明确的行动计划", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + b2 + grid + tk))

    # ---------------- s22 TARA decision matrix ----------------
    sid = "s22"
    b1 = bs.el(
        "div",
        '<div class="en">Cross <b>likelihood</b> with <b>impact</b> → the ' + bs.hl(sid, "TARA 决策矩阵", "TARA decision matrix", off=-0.05) + "</div>"
        '<div class="zh">可能性 × 影响 交叉 → TARA 决策矩阵（可能性看行，影响看列）</div>',
        sid, "TARA 决策矩阵", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)

    def static(en, zh, dark=False):
        bg = "#1E2430" if dark else "#F1F5F9"
        ec = "#FFFFFF" if dark else "#1E2430"
        zc = "#CBD5E1" if dark else "#556274"
        return (f'<div style="background:{bg};border-radius:9px;padding:8px 12px;display:flex;'
                f'flex-direction:column;justify-content:center;font-weight:800">'
                f'<div class="en" style="color:{ec};font-size:18px">{en}</div>'
                f'<div class="zh" style="color:{zc};font-size:16.5px">{zh}</div></div>')

    def mcell(anchor, name, action):
        return bs.el(
            "div",
            '<div class="en"><b>' + bs.hl(sid, anchor, f"<b>{name}</b>", off=0.12) + "</b></div>"
            f'<div class="zh">{action}</div>',
            sid, anchor, cls="panel", track=True)

    matrix = ('<div style="display:grid;grid-template-columns:170px 1fr 1fr;gap:16px;flex:2 0 auto;'
              'grid-auto-rows:1fr;align-content:stretch">'
              + static("Impact →", "影响 →", dark=True)
              + static("Low impact", "低影响", dark=True)
              + static("High impact", "高影响", dark=True)
              + static("High likelihood", "高可能性")
              + mcell("用 Reduce 降低", "REDUCE", "install preventative controls 装预防性控制")
              + mcell("必须 Avoid 规避", "AVOID", "halt or exit the activity 停止高风险活动")
              + static("Low likelihood", "低可能性")
              + mcell("Accept 接受", "ACCEPT", "monitor, no active intervention 只监控不干预")
              + mcell("用 Transfer 转移", "TRANSFER", "insurance or partners 买保险 / 外包给伙伴")
              + "</div>")
    tk = bs.el(
        "div",
        bi("rows = " + bs.hl(sid, "记忆口诀", "likelihood · cols = impact", off=-0.05)
           + " · high+high → avoid · rare → transfer · low &amp; light → accept",
           "<b>口诀：</b>可能性看行、影响看列；高可能高影响规避或先降后转，低而轻就接受"),
        sid, "记忆口诀", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + matrix + tk))

    # ---------------- s23 Four-step workflow ----------------
    sid = "s23"
    b1 = bs.el(
        "div",
        '<div class="en">Run TARA in <b>four steps</b> — every time; all four written = full marks</div>'
        '<div class="zh">TARA 分四步走 — 每次都按这个顺序；<b>四步写全才拿满分</b></div>',
        sid, "TARA 分四步走", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    steps = []
    for n, anchor, name, zh, sub in [
        (1, "Identify Assets", "Identify Assets 识别资产", "梳理关键运营与系统", "Map critical operations &amp; systems"),
        (2, "Analyze Threats", "Analyze Threats 分析威胁", "找出漏洞与失效场景", "Uncover vulnerabilities &amp; failure scenarios"),
        (3, "Rate Risk", "Rate Risk 评级", "给可能性与严重性打分", "Score likelihood against severity"),
        (4, "Select Treatment", "Select Treatment 选择处理", "指定用哪种风险处理", "Assign Transfer / Avoid / Reduce / Accept"),
    ]:
        steps.append(bs.el(
            "div",
            f'<div class="en"><span class="step-n blue" style="display:inline-flex;vertical-align:middle;margin-right:8px">{n}</span>'
            '<b>' + bs.hl(sid, anchor, f"<b>{name}</b>", off=0.12) + "</b></div>"
            f'<div class="zh">{zh}</div>'
            f'<div class="en-sub">{sub}</div>',
            sid, anchor, cls="panel", track=True))
    grid = '<div class="cap-grid">' + "".join(steps) + "</div>"
    tk = bs.el(
        "div",
        bi("<b>Closed loop:</b> " + bs.hl(sid, "四步形成闭环", "re-rate whenever infrastructure changes", off=-0.05)
           + " — never a one-off table; each step needs a system &amp; owner",
           "<b>闭环：</b>基础设施一变就重新评级；每步落到具体系统与负责人，不能只写概念"),
        sid, "四步形成闭环", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + grid + tk))

    # ---------------- s24 Transfer & Avoid ----------------
    sid = "s24"
    b1 = bs.el(
        "div",
        '<div class="en">First pair: ' + bs.hl(sid, "先看 Transfer 转移", "Transfer 转移 &amp; Avoid 规避", off=-0.05) + " — the two extreme cells</div>"
        '<div class="zh">第一对：转移与规避 — 对应矩阵的两个极端格子</div>',
        sid, "先看 Transfer 转移", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)

    def li(sid_, anchor, en, zh):
        return (f'<div class="li-line">' + bs.hl(sid_, anchor, f"<b>{en}</b>", off=-0.05)
                + f' <span class="zi">{zh}</span></div>')

    b2 = bs.el(
        "div",
        '<div class="en"><b>Transfer 转移 — when:</b> low likelihood · high impact. <b>How:</b></div>'
        '<div class="li-line">' + bs.hl(sid, "买网络保险", "<b>Insurance 保险</b>", off=-0.05)
        + " · " + bs.hl(sid, "外包给专业团队", "<b>Outsourcing 外包</b>", off=-0.05)
        + " · " + bs.hl(sid, "赔偿条款", "<b>Indemnity 赔偿条款</b>", off=-0.05) + "</div>"
        '<div class="zh">低可能、高影响：保险、外包、合同赔偿 — 财务负担转给第三方</div>',
        sid, "Transfer 适用于", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Avoid 规避 — when:</b> high likelihood · high impact. <b>How:</b></div>'
        '<div class="li-line">' + bs.hl(sid, "停掉脆弱的产品线", "<b>Termination 停产</b>", off=-0.05)
        + " · " + bs.hl(sid, "删掉不必要的数据收集", "<b>Data 瘦身</b>", off=-0.05)
        + " · " + bs.hl(sid, "禁止未经验证的第三方工具", "<b>Policy 禁令</b>", off=-0.05) + "</div>"
        '<div class="zh">高可能、高影响：停产、删数据、禁用未验证工具 — 直接消除暴露面</div>',
        sid, "Avoid 适用于", cls="panel red-panel", track=True)
    tk = bs.el(
        "div",
        bi("<b>Trick:</b> keep the activity but fear the impact → transfer · activity too risky → avoid. "
           + bs.hl(sid, "转移是让别人扛", "Transfer = someone else carries it · Avoid = risk gone", off=0.12),
           "<b>区分：</b>想保留活动、只是怕出大事 → 转移；活动本身不值得做 → 规避。转移是让别人扛，规避是让风险消失"),
        sid, "区分技巧", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + b2 + b3 + tk))

    # ---------------- s25 Reduce & Accept ----------------
    sid = "s25"
    b1 = bs.el(
        "div",
        '<div class="en">Second pair: ' + bs.hl(sid, "再看 Reduce 降低", "Reduce 降低 &amp; Accept 接受", off=-0.05) + " — the everyday treatments</div>"
        '<div class="zh">第二对：降低与接受 — 日常最常用的两种处理</div>',
        sid, "再看 Reduce 降低", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    b2 = bs.el(
        "div",
        '<div class="en"><b>Technical controls:</b> encryption · firewalls · '
        + bs.hl(sid, "多因素认证", "MFA", off=-0.05) + "</div>"
        '<div class="zh">技术控制：加密、防火墙、多因素认证 — 降低事件概率或影响</div>',
        sid, "技术控制", cls="panel", track=True)
    b3 = bs.el(
        "div",
        '<div class="en"><b>Process &amp; training:</b> '
        + bs.hl(sid, "定期审计和员工安全演练", "regular audits &amp; security drills", off=-0.05) + "</div>"
        '<div class="zh">流程与培训：定期审计、员工安全演练</div>',
        sid, "流程与培训", cls="panel", track=True)
    b4 = bs.el(
        "div",
        '<div class="en"><b>Accept — low residual risks only:</b> '
        + bs.hl(sid, "应急准备金", "reserves", off=-0.05) + " absorb small losses · "
        + bs.hl(sid, "持续复查", "review", off=-0.1) + " re-checks</div>"
        '<div class="zh">接受：仅限低级别残余风险 — 应急准备金吸收小额损失，并持续复查，威胁升高就重新处理</div>',
        sid, "Accept 只用于", cls="panel", track=True)
    b5 = bs.el(
        "div",
        '<div class="en"><b>Trap &amp; rule:</b> high probability, low impact → <b>reduce with controls</b> · low &amp; low → <b>accept</b>. '
        + bs.ul(sid, "接受也要有记录、有预算、有复查", "recorded · budgeted · reviewed", off=-0.05) + "</div>"
        '<div class="zh"><b>陷阱与规则：</b>该降低的别写成接受；接受不等于忽略 — 必须有记录、预算与复查</div>',
        sid, "注意：接受不等于忽略", cls="warn-bar", track=True)
    tk = bs.el(
        "div",
        bi("<b>Takeaway:</b> an " + bs.hl(sid, "否则就是隐患", "unreviewed 'accepted' risk = hidden hazard", off=-0.05),
           "<b>要点：</b>不复查的“接受”就是隐患"),
        sid, "否则就是隐患", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="bsc2">' + b2 + b3 + "</div>" + b4 + b5 + tk))

    # ---------------- s26 Best practices ----------------
    sid = "s26"
    b1 = bs.el(
        "div",
        '<div class="en">Four <b>best practices</b> to make TARA stick in real organisations</div>'
        '<div class="zh">让 TARA 真正落地的四条最佳实践</div>',
        sid, "落地 TARA 有四条最佳实践", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
    cards = []
    for anchor, name, zh, sub in [
        ("Start Early", "Start Early 尽早开始", "设计阶段就纳入评估", "Integrate at system / project design"),
        ("Collaborate Across Teams", "Collaborate 跨团队协作", "工程、法务、运营都要参加", "Engineering · legal · operations"),
        ("Maintain Living Records", "Living Records 活文档", "基础设施一变就更新评分", "Update scores when infra changes"),
        ("Assign Clear Ownership", "Clear Ownership 责任归属", "每个被接受的风险要有负责人", "An owner for every accepted risk"),
    ]:
        cards.append(bs.el(
            "div",
            '<div class="en"><b>' + bs.hl(sid, anchor, f"<b>{name}</b>", off=0.12) + "</b></div>"
            f'<div class="zh">{zh}</div>'
            f'<div class="en-sub">{sub}</div>',
            sid, anchor, cls="panel", track=True))
    grid = '<div class="cap-grid">' + "".join(cards) + "</div>"
    tk = bs.el(
        "div",
        bi("<b>All four together:</b> " + bs.hl(sid, "四条一起做", "TARA stays alive, not a one-off form", off=-0.05),
           "<b>四条一起做：</b>TARA 才不会变成一次性表格"),
        sid, "四条一起做", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + grid + tk))

    # ---------------- s27 TARA x Management Accounting ----------------
    sid = "s27"
    COLS = "grid-template-columns:190px 1fr 1.35fr"
    b1 = bs.el(
        "div",
        '<div class="en">TARA actions map 1-to-1 onto ' + bs.hl(sid, "一一对应", "management-accounting tools", off=-0.05) + "</div>"
        '<div class="zh">TARA 四种处理与管理会计工具一一对应</div>',
        sid, "一一对应", cls="sec-label", kind="write", track=True)
    th_row = ('<div class="bi-th" style="' + COLS + '">'
              '<div class="li-line">TARA action <span class="zi">风险处理</span></div>'
              '<div class="li-line">Accounting tool <span class="zi">会计工具</span></div>'
              '<div class="li-line">Financial example <span class="zi">财务例子</span></div></div>')

    def r27(anchor, action, tool_en, tool_anchor, tool_zh, ex_en, ex_zh, off=-0.25):
        return bs.el(
            "div",
            f'<div class="c1"><div class="en"><b>{action}</b></div></div>'
            f'<div><div class="en">' + bs.hl(sid, tool_anchor, f"<b>{tool_en}</b>", off=-0.05)
            + f'</div><div class="zh">{tool_zh}</div></div>'
            f'<div><div class="en" style="font-size:18px;font-weight:600">{ex_en}</div>'
            f'<div class="zh" style="font-size:16.5px">{ex_zh}</div></div>',
            sid, anchor, cls="bi-tr", style=f"{COLS}", off=off, track=True)

    t1 = r27("一一对应", "Transfer 转移", "Cost-benefit &amp; hedging", "成本效益与套期分析",
              "成本效益与套期分析", "Premium vs expected loss · FX forwards lock margins",
              "保费与预期损失比较 · 远期汇率锁利润", off=-0.15)
    t2 = r27("Avoid 规避", "Avoid 规避", "Capital budgeting", "资本预算",
              "资本预算", "Reject negative risk-adjusted NPV · ZBB cuts old spend",
              "拒绝风险调整 NPV 为负的项目 · 零基预算")
    t3 = r27("Reduce 降低", "Reduce 降低", "Variance &amp; quality costing", "差异与质量成本",
              "差异与质量成本", "Fund prevention controls · ABC finds bottlenecks",
              "拨预算给预防控制 · 作业成本法找瓶颈")
    t4 = r27("Accept 接受", "Accept 接受", "Contingency budgeting", "或有预算",
              "或有预算", "Small operating reserves for minor variances",
              "小额差异的运营准备金")
    table = '<div class="bi-table">' + th_row + t1 + t2 + t3 + t4 + "</div>"
    tk = bs.el(
        "div",
        bi("<b>Exam formula:</b> " + bs.hl(sid, "把风险处理和会计工具配对", "treatment → tool → financial example", off=-0.05)
           + " — three columns, three blocks of marks",
           "<b>答题套路：</b>处理 → 工具 → 财务例子，三列对应三段分"),
        sid, "把风险处理和会计工具配对", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + table + tk))

    # ---------------- s28 TARA in action ----------------
    sid = "s28"
    COLS = "grid-template-columns:1.05fr 150px 1.35fr"
    b1 = bs.el(
        "div",
        '<div class="en">Finally, ' + bs.hl(sid, "最后看实战", "TARA in action", off=-0.05) + " — an e-commerce platform, then two industry cases</div>"
        '<div class="zh">最后看实战：电商平台 + 两个行业案例</div>',
        sid, "最后看实战", cls="sec-label", kind="write", track=True)
    th_row = ('<div class="bi-th" style="' + COLS + '">'
              '<div class="li-line">Scenario <span class="zi">场景</span></div>'
              '<div class="li-line">TARA action <span class="zi">处理</span></div>'
              '<div class="li-line">Mitigation <span class="zi">措施</span></div></div>')

    def r28(anchor, sc_en, sc_zh, act_anchor, act, mit_en, mit_zh):
        return bs.el(
            "div",
            f'<div class="c1"><div class="en" style="font-size:18px"><b>{sc_en}</b></div>'
            f'<div class="zh" style="font-size:16.5px">{sc_zh}</div></div>'
            f'<div><div class="en"><b>' + bs.hl(sid, act_anchor, f"<b>{act}</b>", off=-0.05) + "</b></div></div>"
            f'<div><div class="en" style="font-size:18px;font-weight:600">{mit_en}</div>'
            f'<div class="zh" style="font-size:16.5px">{mit_zh}</div></div>',
            sid, anchor, cls="bi-tr", style=f"{COLS}", track=True)

    e1 = r28("支付数据泄露风险", "Payment data breach", "支付数据泄露", "Transfer 转移", "TRANSFER",
             "PCI-compliant payment gateway", "外包给合规支付网关")
    e2 = r28("未经审核的 AI 插件", "Unvetted AI plugins", "未审核插件", "Avoid 规避", "AVOID",
             "Ban unverified code", "禁止未验证代码进生产")
    e3 = r28("流量激增导致宕机", "Traffic-surge outage", "流量激增宕机", "Reduce 降低", "REDUCE",
             "Auto-scaling + load balancer", "自动扩缩容 + 负载均衡")
    e4 = r28("轻微界面显示错误", "Minor UI display bug", "轻微界面错误", "Accept 接受", "ACCEPT",
             "Ticket · routine sprint fix", "记录工单，常规迭代处理")
    table = '<div class="bi-table">' + th_row + e1 + e2 + e3 + e4 + "</div>"
    case_col = (
        '<div class="qlist" style="flex:1 1 0;min-width:0;order:2">'
        + bs.el(
            "div",
            '<div class="en"><b>' + bs.hl(sid, "自动驾驶远程固件更新", "Connected vehicle OTA firmware", off=0.12) + "</b></div>"
            '<div class="zh">自动驾驶远程固件更新</div>'
            '<div class="en-sub">HSM signing → <b>Reduce</b> · block unsigned diagnostics → <b>Avoid</b> · supplier liability → <b>Transfer</b></div>',
            sid, "自动驾驶远程固件更新", cls="panel", track=True)
        + bs.el(
            "div",
            '<div class="en"><b>' + bs.hl(sid, "半导体供应中断", "Semiconductor supply disruption", off=0.12) + "</b></div>"
            '<div class="zh">半导体供应中断</div>'
            '<div class="en-sub">Dual-source → <b>Avoid</b> · 30-day stock → <b>Reduce</b> · forwards → <b>Transfer</b> · scrap allowance → <b>Accept</b></div>',
            sid, "半导体供应中断", cls="panel", track=True)
        + "</div>"
    )
    tk = bs.el(
        "div",
        bi("<b>Pattern:</b> " + bs.hl(sid, "每个场景都能对上四种处理之一", "every scenario → one of the four treatments", off=-0.05),
           "<b>规律：</b>每个场景都能对上四种处理之一"),
        sid, "每个场景都能对上四种处理之一", cls="takeaway", track=True)
    out.append(bs.scene(sid, b1 + '<div class="vs-row">'
                        + '<div style="flex:0 0 56%;min-width:0;order:0">' + table + "</div>"
                        + case_col + "</div>" + tk))

    return "".join(out)
