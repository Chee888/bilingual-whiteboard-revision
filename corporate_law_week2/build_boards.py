# -*- coding: utf-8 -*-
"""Render boards.html for SFMC 2053 Week 2 — LANDSCAPE 16:9 (1280x720) v2 skill.

Layout law (v2 ui-design-system):
  * canvas = 1200 x 470; bs.scene wraps blocks in .fill-col (grow-only, >=82% fill).
  * landscape font floors 16.0px EN / 14.5px ZH come from the template; extra.css only
    adds .grid4 and panel padding.
  * 2-5 teacher-pen annotations per board via bs.hl / bs.ul / bs.circle; every pen
    anchor is verbatim in tts and sits at/after its parent block anchor.
  * Pen strokes are SINGLE continuous paths (circle = 1.15-turn loop, ul = one wavy
    line); the title underline is post-processed from the template's two-subpath
    double stroke into ONE continuous wave so no draw ever looks broken/chunky.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bilingual-whiteboard-revision", "scripts"))
from board_helpers import BoardScript, bi, ii  # noqa: E402

bs = BoardScript(os.path.join(HERE, "scenes.json"), os.path.join(HERE, "timeline.json"))
SC = {s["id"]: s for s in bs.scenes}
A = lambda sid, i: i if isinstance(i, str) else SC[sid]["_anchors"][i]

# ---------------------------------------------------------------- helpers
def P(sid, ai, en, zh, sub=None, tags=None, cls="panel", kind="write", off=-0.25, dur=0.4):
    body = f'<div class="en">{en}</div><div class="zh">{zh}</div>'
    if sub:
        body += f'<div class="en-sub">{sub}</div>'
    if tags:
        body += '<div class="tag-row">' + "".join(
            f'<span class="tag{t[1]}">{t[0]}</span>' for t in tags) + '</div>'
    return bs.el("div", body, sid, A(sid, ai), off=off, kind=kind, dur=dur, cls=cls, track=True)


def C(sid, ai, en, zh, red=False):
    return bs.el("div", bi(en, zh), sid, A(sid, ai), off=-0.25, kind="write", dur=0.4,
                 cls=("rule-cell red-rule" if red else "rule-cell"), track=True)


def L(sid, ai, en, zh, red=False):
    return P(sid, ai, en, zh, cls=("pair-bar" if red else "def-bar blue-bar"), dur=0.45)


def W(sid, ai, en, zh, sub=None):
    return P(sid, ai, en, zh, sub=sub, cls="warn-bar", kind="pop", dur=0.45)


def T(sid, ai, en, zh, cls="takeaway"):
    return P(sid, ai, en, zh, cls=cls, kind="pop", dur=0.4)


def G2(*cells):
    return '<div class="rule-grid">' + "".join(cells) + '</div>'


def G4(*cells):
    return '<div class="grid4">' + "".join(cells) + '</div>'


def F3(*cells):
    return '<div class="flow3">' + "".join(cells) + '</div>'


HL = lambda sid, ph, txt, off=0.12, color="yellow": bs.hl(sid, ph, txt, off=off, color=color)
UL = lambda sid, ph, txt, off=0.15, color="#D6353B": bs.ul(sid, ph, txt, off=off, color=color)
CI = lambda sid, ph, txt, off=-0.15, dur=0.6, color="#D6353B": bs.circle(sid, ph, txt, off=off, dur=dur, color=color)

B = {}

# ============================ TOPIC 1 =====================================
B["i1"] = (
    L("i1", "Incorporation 注册设立", HL("i1", "Incorporation 注册设立", "<b>Incorporation</b>") +
      " = the legal process that creates a <b>body corporate</b>",
      "注册设立 = 产生法人团体的法律程序")
    + G2(C("i1", 1, "<b>Week 3</b> · types &amp; formation", "第三周：公司类型与设立程序"),
         C("i1", 2, "<b>Week 4</b> · the constitution", "第四周：公司章程"))
    + P("i1", 2, "<b>① A registered company is a " +
        UL("i1", "a registered company is a legal person", "legal person", color="#1D5BD6") + "</b>",
        "① 已注册公司是法律上的人")
    + P("i1", 3, "<b>② Its legal identity is distinct from its members</b>",
        "② 法律身份与股东分开", sub="Shareholders own shares; the company owns the business")
    + T("i1", 4, "<b>③ The consequences begin on incorporation.</b>", "③ 法律后果自设立时开始。")
)

B["i2"] = (
    G2(C("i2", 0, "<b>BEFORE</b> — individuals trade under a business name; no separate company",
         "设立前：个人以商号经营，不产生独立公司"),
       C("i2", 1, "<b>AFTER</b> — a company exists as a legal person", "设立后：公司作为法律上的人存在"))
    + P("i2", 2, "<b>s.18(1)</b> existence — on the incorporation date in the s.15 notice of "
                 "registration, with its registered name &amp; number",
        "第18(1)条：以第15条注册通知所载日期、名称与编号成立")
    + G2(P("i2", 3, "<b>s.20</b> body corporate — personality " +
           HL("i2", "body corporate 法人团体", "separate from its members", off=-0.1, color="sky") +
           "; continues until removed from the register", "第20条：法人团体，人格与股东分开"),
         P("i2", 4, "<b>s.21</b> legal capacity — own property · transactions · " +
           UL("i2", "legal capacity 法律能力", "sue or be sued", color="#1D5BD6"),
           "第21条：法律能力——财产、交易、起诉与被起诉"))
    + T("i2", "sue or be sued", "<b>Key change = legal status</b>, not the name — the company can now "
                 + HL("i2", "sue or be sued", "sue or be sued", off=0.2),
        "关键改变是法律地位：公司可起诉与被起诉")
)

B["i3"] = (
    G2(C("i3", 0, "<b>Incorporation</b> = the process / legal event", "注册设立：程序与法律事件"),
       C("i3", 1, "<b>" + UL("i3", "separate legal entity 独立法人格 is the status",
                             "Separate legal entity", off=0.15) + "</b> = the status acquired after",
         "独立法人格：其后取得的地位", red=True))
    + P("i3", 2, "<b>Company ≠ shareholders</b> — even holding nearly all shares, it stays a "
                 "distinct person; a shareholder owns <b>shares</b>, not the company's assets",
        "公司 ≠ 股东：即使几乎全持股，公司仍独立；股东拥有股份而非公司资产")
    + P("i3", 3, "<b>Company ≠ directors</b> — a director acts for it, but is not identical to it",
        "公司 ≠ 董事：董事代表公司行事，但两者并不同一")
    + T("i3", 4, "<b>Consequence:</b> the company's contract or debt is its own — personal liability "
                 "needs an " + CI("i3", "personal liability requires an additional legal basis",
                                 "additional legal basis", off=0.1),
        "法律后果：合同与债务属公司；个人责任须另有法律依据")
)

B["i4"] = (
    L("i4", "Salomon v Salomon and Company Limited, 1897", "<b>Salomon v Salomon &amp; Co Ltd " + CI("i4", "Salomon v Salomon and Company Limited, 1897",
        "[1897]", off=0.1) + "</b> — facts", "所罗门案 [1897]：事实")
    + P("i4", 1, "Sole <b>boot manufacturer</b> → incorporated a company → sold his business to it for "
                 "<b>20,000 shares</b> + <b>£10,000 debentures</b> issued to himself",
        "独资制靴商 → 设立公司 → 以两万股加一万英镑债券为对价把生意卖给公司")
    + G2(C("i4", 2, "Held <b>" + CI("i4", "He held 20,001 of the 20,007 shares", "20,001 / 20,007") +
           "</b> shares; wife + 5 children held 6 as nominees", "持两万零一股；太太与五子女代名持六股"),
         C("i4", 3, "Company <b>insolvent</b> → wound up → his creditor claim rejected (“same person”)",
           "公司无力偿债 → 清盘 → 债权人索偿被拒（同一人）"))
    + W("i4", 4, "<b>Issue:</b> personally liable for its debts? Could he claim from his own company?",
        "争点：他是否负个人责任？能否向自己的公司索债？")
)

B["i5"] = (
    P("i5", 0, "Trial court &amp; Court of Appeal refused separate status → " +
      HL("i5", "the House of Lords reversed 推翻 them", "<b>House of Lords reversed</b>"),
      "初审与上诉法院否认独立地位 → 上议院推翻")
    + P("i5", 1, "<b>Held:</b> validly incorporated and " +
        CI("i5", "validly incorporated and legally distinct", "legally distinct") +
        " from Mr Salomon despite his dominant shareholding and control",
        "判决：公司有效设立，尽管他控股，仍与他法律上分开")
    + G2(P("i5", "it was not automatically his agent", "Not automatically his <b>agent</b>; its debts were <b>its own</b>",
           "不自动是他的代理人；债务是公司自己的"),
         P("i5", "Implication 影响", "On incorporation a company becomes a " +
           UL("i5", "a company becomes a separate legal entity", "separate legal entity", off=0.15) +
           " — creditors claim <b>only from the company</b>", "独立法人格：债权人只能向公司索偿"))
    + T("i5", 4, "<b>Sunrise Sdn Bhd v First Profile (M) Sdn Bhd [1996] 3 MLJ 533</b> (FC) — separate "
                 "personality affirmed; no veil lifting merely to identify a group structure",
        "Sunrise 案（联邦法院）：确认独立人格；仅为辨认集团架构无需揭开面纱")
)

B["i6"] = (
    L("i6", 0, "The " + HL("i6", "The veil of incorporation 公司面纱", "veil of incorporation") +
      " separates the company from the people behind it", "公司面纱：把公司与背后的人分开", red=True)
    + P("i6", 1, "Courts respect the veil — but it is " + UL("i6", "but it is not absolute", "not absolute") +
        "; exceptional cases lift it via <b>statutory</b> or <b>judicial</b> exceptions",
        "法院尊重面纱，但并非绝对；例外可经法定或司法例外揭开")
    + P("i6", 2, "<b>Apply:</b> Aisha owns <b>100%</b> of ABC Sdn Bhd — the company signs a supply "
                 "contract and fails to pay the supplier",
        "应用：Aisha 拥有 ABC 公司全部股份；公司签供应合同却未付款")
    + W("i6", 3, "<b>Who contracted?</b> Can the supplier automatically treat Aisha as the party?",
        "谁订了合同？供应商能否自动把 Aisha 当作合同一方？")
    + T("i6", 4, "<b>The contract belongs to the company</b> — separate legal entity; no pursuit of "
                 "Aisha without an additional basis", "合同属于公司：独立法人格；无其他依据不得追究 Aisha")
)

# ============================ TOPIC 2 =====================================
B["e1"] = (
    L("e1", 0, HL("e1", "Effects of incorporation 注册设立的六项法律后果", "<b>Six effects of incorporation</b>") +
      " — each with a section and a case", "注册设立的六项后果：各配法条与案例")
    + G2(C("e1", 1, "<b>① Body corporate</b> · s.20(a) · Salomon", "① 法人团体"),
         C("e1", 2, "<b>② " + UL("e1", "sue and be sued 起诉与被起诉", "Sue &amp; be sued", off=0.15) +
            "</b> · s.21(1)(a) · Foss", "② 起诉与被起诉"))
    + G2(C("e1", 3, "<b>③ Property</b> · s.21(1)(b) · Macaura", "③ 拥有与处置财产"),
         C("e1", 4, "<b>④ Contracts</b> · s.21(1)(c) · Lee", "④ 订约能力"))
    + G2(C("e1", 5, "<b>⑤ Members' liability</b> · s.192 · Yee Yut Ee", "⑤ 股东责任"),
         C("e1", 6, "<b>⑥ Perpetual succession</b> · s.20(b) · Noel Tedman", "⑥ 永久延续"))
    + T("e1", 6, "Statute gives the effect; the case shows how far it reaches.",
        "法条给出后果，案例显示其范围。")
)

B["e2"] = (
    L("e2", 0, "<b>Effect 1 · Body corporate</b>", "效果一：法人团体")
    + P("e2", 1, "<b>s.20(a)</b> — a company incorporated under this Act is a body corporate with legal "
                 "personality " + UL("e2", "legal personality separate from that of its members",
                                    "separate from that of its members"),
        "第20(a)条：依本法设立的公司是法人团体，人格与股东分开")
    + P("e2", 2, "On incorporation it becomes a <b>legal person</b> — distinct from members, directors, "
                 "officers and employees", "成为法律上的人：与股东、董事、职员、雇员分开")
    + G2(C("e2", 3, "It has its <b>own rights and obligations</b>", "它有自己的权利与义务"),
         C("e2", 3, "A body corporate — " + HL("e2", "a body corporate, not merely a business name",
            "not merely a business name", off=-0.1, color="sky"), "是法人团体，不只是商号"))
    + T("e2", 4, "<b>Salomon v Salomon [1897]</b> — the foundation authority", "所罗门案 [1897]：基础权威")
)

B["e3"] = (
    L("e3", 0, "<b>Effect 2 · Sue and be sued</b>", "效果二：可起诉与被起诉")
    + P("e3", 1, "<b>s.21(1)</b> — full capacity to carry on any business or activity, including "
                 "<b>(a) to sue and be sued</b>", "第21(1)条：有充分能力经营业务，包括(a)起诉与被起诉")
    + P("e3", 2, "Proceedings " + UL("e3", "bring proceedings in its own name", "in its own name") +
        " — and it may itself be sued", "可用自己名义提起诉讼，也可被起诉")
    + P("e3", 3, "<b>Rule:</b> for a wrong done to the company, the company is ordinarily the " +
        HL("e3", "the company is ordinarily the proper plaintiff", "proper plaintiff", off=-0.1) +
        "; a shareholder cannot simply substitute themselves", "规则：针对公司的不法行为，公司原则上是适格原告")
    + T("e3", 4, "<b>Foss v Harbottle (1843)</b> — the proper-plaintiff case", "福斯诉哈博特尔案 (1843)")
)

B["e4"] = (
    L("e4", 0, "<b>Foss v Harbottle (1843)</b>", "福斯诉哈博特尔案 (1843)")
    + P("e4", 0, "<b>Facts</b> — two shareholders sued the directors over <b>misapplied</b> company property",
        "事实：两名股东就公司财产被挪用起诉董事")
    + W("e4", 1, "<b>Issue</b> — could individual shareholders sue for a wrong done to the company?",
        "争点：个别股东能否就针对公司的不法行为起诉？")
    + P("e4", 2, "<b>Held</b> — separate persons; " +
        HL("e4", "the company itself was the proper party", "the company itself", off=-0.1) +
        " was the proper party to sue",
        "判决：公司与股东是分开主体；公司才是适格一方")
    + T("e4", 3, "<b>Principle</b> — the company is the proper plaintiff, subject to exceptions &amp; remedies",
        "原则：公司是适格原告，受例外与法定救济限制")
)

B["e5"] = (
    L("e5", 0, "<b>Effect 3 · Ownership of company property</b>", "效果三：公司财产所有权")
    + P("e5", 1, "<b>s.21(1)(b)</b> — to acquire, own, hold, develop or dispose of any property",
        "第21(1)(b)条：取得、拥有、持有、开发或处置财产")
    + P("e5", 2, "Property acquired in the <b>company's name</b> belongs to the company, "
                 "<b>not to its members</b>", "以公司名义取得的财产属于公司，不属于股东")
    + G2(C("e5", 3, "Owning <b>all the shares</b> ≠ owning the land, machinery or inventory",
           "持全部股份 ≠ 拥有土地、机器或存货"),
         W("e5", 3, "Mere share ownership gives <b>no automatic insurable interest</b>",
           "仅持股不自动产生可保利益"))
    + T("e5", 4, "<b>Macaura v Northern Assurance [1925]</b> — the insurable-interest case",
        "麦考拉案 [1925]：可保利益案")
)

B["e6"] = (
    L("e6", 0, "<b>Macaura v Northern Assurance Co [1925]</b>", "麦考拉诉北方保险公司案 [1925]")
    + G2(P("e6", 0, "<b>Facts</b> — sold his estate timber to <b>Irish Canadian Sawmills Ltd</b>; he and his "
           "nominees held all shares", "事实：把木材卖给公司；他与代名人持全部股份"),
         P("e6", 1, "Timber destroyed by <b>fire</b> — policy in his <b>personal name</b> → insurer refused",
           "木材被火烧毁：保单用个人名义 → 拒付"))
    + W("e6", 2, "<b>Issue</b> — did he personally have an insurable interest in company-owned timber?",
        "争点：他对公司拥有的木材是否有可保利益？")
    + G2(P("e6", 3, "<b>Held (HL)</b> — no insurable interest after the sale → <b>no recovery</b>",
           "判决（上议院）：卖出后无可保利益 → 无法获赔"),
         P("e6", 4, "<b>Principle</b> — company assets belong to the company, not the shareholder",
           "原则：公司资产属于公司，不属于股东"))
)

B["e7"] = (
    L("e7", 0, "<b>Effect 4 · Contractual capacity</b>", "效果四：订约能力")
    + P("e7", 1, "<b>s.21(1)(c)</b> — to do any act which it may do, or to " +
        UL("e7", "enter into transactions 进行交易", "enter into transactions"),
        "第21(1)(c)条：做它可做的行为，或进行交易")
    + P("e7", 2, "Contracts in its <b>own name</b> — suppliers · customers · employees",
        "可用自己名义订约：供应商 · 客户 · 雇员")
    + P("e7", 3, "Where legal requirements are met it can contract with its " +
        HL("e7", "contract with its own controlling shareholder or director",
           "own controlling shareholder or director", off=-0.1),
        "在法律要求满足时，可与自己的控股股东或董事订约")
    + T("e7", 4, "<b>Lee v Lee's Air Farming Ltd [1961]</b> — the controlling-shareholder contract case",
        "李氏空中耕作案 [1961]", cls="panel red-panel")
)

B["e8"] = (
    L("e8", 0, "<b>Lee v Lee's Air Farming Ltd [1961]</b> (PC)", "李氏空中耕作案 [1961]（枢密院）")
    + G2(P("e8", 0, "<b>Facts</b> — held " + CI("e8", "held 2,999 of its 3,000 shares", "2,999 / 3,000") +
           " shares; managing director <b>and</b> employed chief pilot",
           "事实：持两千九百九十九股；任董事总经理兼受雇首席飞行员"),
         P("e8", 1, "Insured as an employee; <b>died in an aircraft accident at work</b> → widow claimed",
           "公司为他投保；飞机意外身亡 → 遗孀申请赔偿"))
    + W("e8", 2, "<b>Issue</b> — could Lee be an employee of a company he substantially owned and controlled?",
        "争点：他能否成为自己实质拥有的公司的雇员？")
    + G2(P("e8", 3, "<b>Held (PC)</b> — personality separate → could <b>validly employ him</b>",
           "判决（枢密院）：人格分开 → 可有效雇佣"),
         P("e8", 4, "<b>Principle</b> — a company can contract with its controlling shareholder",
           "原则：公司可与控股股东订约"))
)

B["e9"] = (
    L("e9", 0, "<b>Effect 5 · Liability of members</b>", "效果五：股东责任")
    + P("e9", 1, "<b>s.192(1)</b> — a member shall <b>not</b> be liable " +
        UL("e9", "by reason only of being a member 不因仅为股东而负责", "by reason only of being a member"),
        "第192(1)条：股东不得仅因是股东而对公司义务负责")
    + P("e9", 2, "<b>s.192(2)(a)</b> — company limited by shares: liability is limited to any amount "
                 "<b>unpaid on the shares</b> held", "第192(2)(a)条：责任以所持股份未缴金额为限")
    + P("e9", 3, "The company is responsible for its <b>own debts</b>; a director is not liable solely "
                 "by holding office", "公司对自己的债务负责；董事不因任职而负责")
    + W("e9", 4, "<b>But separate bases may arise:</b> express guarantee · breach of duty · statutory "
                 "provision — the " + HL("e9", "These are the entry points to lifting the veil",
                 "entry points to lifting the veil", off=0.15),
        "但可另有依据：担保 · 违反义务 · 法定条文——揭开面纱的入口")
)

B["e10"] = (
    L("e10", 0, "<b>Re Application by Yee Yut Ee [1978] 2 MLJ 142</b>", "余育义案 [1978] 2 MLJ 142")
    + P("e10", 1, "<b>Facts</b> — director of a retrenching company; benefits awarded, company failed to comply → "
                  "ordered <b>him personally to pay</b>", "事实：裁员公司董事；公司未遵从裁决 → 命令他个人支付")
    + W("e10", 2, "<b>Issue</b> — could a director be personally liable merely because of his position?",
        "争点：董事会否仅因职位而负个人责任？")
    + G2(P("e10", 3, "<b>Held</b> — no: distinct legal persons; personal liability needs a separate basis",
           "判决：否。两者不同主体；个人责任须另有依据"),
         P("e10", 4, "<b>Principle</b> — company debts ≠ directors' debts automatically",
           "原则：公司债务不自动是董事的债务"))
)

B["e11"] = (
    L("e11", 0, "<b>Effect 6 · Perpetual succession</b>", "效果六：永久延续")
    + G2(P("e11", 1, "<b>s.20(b)</b> — a body corporate shall <b>continue in existence</b> until it is "
           "removed from the register", "第20(b)条：持续存在，直到从登记册移除"),
         P("e11", 2, "Its existence does <b>not</b> end because a shareholder or director dies, resigns "
           "or is replaced", "存在不因股东或董事死亡、辞职或替换而结束"))
    + G2(C("e11", 3, "<b>Re Noel Tedman Holdings Pty Ltd [1967]</b>", "诺尔泰德曼控股案 [1967]"),
         C("e11", 4, "Husband &amp; wife = only shareholders/directors; <b>both died in an accident</b>",
           "仅有的夫妻股东兼董事双双去世"))
    + G2(P("e11", 5, "<b>Held</b> — the <b>personal representatives</b> could appoint new directors",
           "判决：个人代表可委任新董事"),
         P("e11", 6, "<b>Principle</b> — death of members/directors does not terminate the company",
           "原则：股东或董事死亡不终止公司"))
)

# ============================ TOPIC 3 =====================================
B["v1"] = (
    L("v1", "Lifting the corporate veil 揭开公司面纱", HL("v1", "Lifting the corporate veil 揭开公司面纱", "<b>Lifting the corporate veil</b>") +
      " (piercing the veil)", "揭开公司面纱（刺破面纱）", red=True)
    + P("v1", 0, "In <b>exceptional circumstances</b> the court may ignore separate legal entity and make "
                 "the " + CI("v1", "make the company's members personally liable", "members personally liable") +
                 " for debts incurred in the company's name",
        "例外情况下，法院可忽略独立法人格，让股东对公司名义下的债务负个人责任")
    + P("v1", 2, "<b>Direction:</b> separate legal entity is " + UL("v1", "separate legal entity is the rule",
        "the rule", color="#1D5BD6") + "; lifting the veil is the <b>exception</b>",
        "方向：独立法人格是原则；揭开面纱是例外")
    + G2(C("v1", 3, "<b>Route 1 · Statutory</b> — written into statute", "路径一：法定例外，写在法条里", red=True),
         C("v1", 4, "<b>Route 2 · Judicial</b> — developed by case law", "路径二：司法例外，由判例法发展"))
)

B["v2"] = (
    L("v2", 0, "<b>Statutory exceptions</b> — 5 routes to personal liability", "法定例外：五条个人责任通道",
      red=True)
    + P("v2", 0, "Statute can impose personal liability on the individuals behind a company "
                 "<b>despite separate legal personality</b>", "法条可在独立人格下，对公司背后的个人课以责任")
    + G2(C("v2", 1, "<b>① Dividends</b> · ss.131–133", "① 从利润分派股息", red=True),
         C("v2", 2, "<b>② Fraudulent trading</b> · s.540(1)", "② 欺诈性交易", red=True))
    + G2(C("v2", 3, "<b>③ Liability for debts</b> · ss.539(3), 540(2)", "③ 债务责任", red=True),
         C("v2", 4, "<b>④ EPF default</b> · EPF Act s.46", "④ 拖欠公积金", red=True))
    + G2(C("v2", 5, "<b>⑤ SOCSO default</b> · SOCSO Act s.108A", "⑤ 拖欠社会保险", red=True),
         C("v2", 6, "Statutory liability mechanisms — <b>not</b> judicial veil lifting",
           "这是法定责任机制，不是司法揭开面纱", red=True))
)

B["v3"] = (
    P("v3", 0, "<b>Route 1 · Unlawful dividends &amp; distributions</b> — CA 2016 ss.131–133",
      "通道一：非法股息与分派：2016年公司法第131–133条", cls="pair-bar",
      sub="<b>s.131(1)</b> distributions only out of available profits &amp; where solvent · "
          "第131(1)条：仅可用利润且具偿债力")
    + G2(C("v3", 1, "<b>s.132</b> — directors' <b>authorisation</b> + assessment of solvency",
           "第132条：须董事授权并评估偿债能力"),
         W("v3", 2, "<b>s.133(2)</b> — wilfully paying an unlawful dividend → liable for the improper excess",
           "第133(2)条：故意支付非法股息 → 须就超额负责"))
    + bs.el("div",
            '<div class="bi-th" style="grid-template-columns:1fr 240px">'
            + bi("Example · s.133(2)", "例子") + '</div>'
            + '<div class="bi-tr" style="grid-template-columns:1fr 240px">'
            + ii("Available profits", "可用利润") + '<div class="c1">' + ii("RM100,000", "十万令吉") + '</div></div>'
            + '<div class="bi-tr" style="grid-template-columns:1fr 240px">'
            + ii("Dividends paid", "已付股息") + '<div class="c1">' + ii("RM150,000", "十五万令吉") + '</div></div>'
            + '<div class="bi-tr red-row" style="grid-template-columns:1fr 240px">'
            + ii("Unlawful excess", "非法超额") + '<div class="c1">'
            + CI("v3", "the excess fifty thousand", "RM50,000", off=-0.2) + '</div></div>',
            "v3", A("v3", 3), off=-0.25, kind="write", dur=0.55, cls="bi-table", track=True)
    + T("v3", 6, "<b>s.133 governs recovery</b> — not liability for all company debts.",
        "第133条管追回：不是对公司全部债务负责。")
)

B["v4"] = (
    L("v4", 0, "<b>Route 2 · Fraudulent trading</b> — s.540(1)", "通道二：欺诈性交易：第540(1)条", red=True)
    + P("v4", 0, "Business carried on with " + HL("v4", "intent to defraud creditors", "intent to defraud creditors") +
        ", or for a fraudulent purpose → the court may declare a <b>knowing participant</b> personally "
        "liable for all or some debts", "以意图欺诈债权人的方式经营 → 法院可宣告明知参与者负个人责任",
        sub="<b>Illustration</b> — knowingly continuing fraudulent sales while deceiving suppliers about "
            "payment · 说明：明知持续欺诈销售并欺骗供应商")
    + G2(W("v4", 2, "<b>Requires</b> evidence of fraudulent intent + knowing participation",
           "须证明：欺诈意图 + 明知参与"),
         C("v4", 3, "Business failure alone is <b>not</b> fraudulent trading", "单纯生意失败不构成欺诈交易"))
    + T("v4", 4, "<b>Lai Fee v Wong Yu Vee [2023] 3 MLJ 503</b> (FC) — fraudulent intent inferred from the "
                 "circumstances; directors held <b>personally liable</b>",
        "Lai Fee 案（联邦法院）：意图可从情况推断；董事负个人责任")
)

B["v5"] = (
    L("v5", 0, "<b>Route 3 · Contracting debts without reasonable expectation of payment</b>",
      "通道三：无偿付预期而举债", red=True)
    + W("v5", 1, "<b>s.539(3)</b> — an officer who <b>knowingly contracts a debt</b> without reasonable or "
                 "probable grounds to expect the company can pay it commits an <b>offence</b>",
        "第539(3)条：明知举债且无合理预期公司能偿还的高级职员，即属犯罪",
        sub="e.g. contracting a debt while the company is being wound up · 例如清盘过程中仍举债")
    + P("v5", 3, "<b>s.540(2)</b> — after conviction, the court may declare that person <b>personally "
                 "responsible</b> for the debt", "第540(2)条：定罪后，法院可宣告该人对债务负个人责任",
        tags=[("Step ① conviction 定罪", " red"), ("Step ② declaration 宣告", " red")])
    + T("v5", 5, HL("v5", "Key distinction 关键区别", "<b>Key distinction</b>") +
        ": s.539(3) = no expectation of repayment · fraudulent trading = intent to defraud",
        "关键区别：第539(3)条是无偿付预期；欺诈交易是欺诈意图。单凭无力偿债不足。")
)

B["v6"] = (
    L("v6", 0, "<b>Routes 4 &amp; 5 · EPF and SOCSO defaults</b>", "通道四与五：拖欠公积金与社会保险", red=True)
    + W("v6", 1, "<b>EPF Act 1991 s.46</b> — directors, including those in office while contributions were "
                 "payable, are " + HL("v6", "jointly and severally liable", "jointly and severally liable") +
                 " with the company for unpaid contributions",
        "1991年公积金法令第46条：董事（含供款到期时任职者）与公司负连带责任",
        sub="EPF may claim from the company or from a liable director personally · 可向公司或董事个人追讨")
    + W("v6", 3, "<b>SOCSO Act 1969 s.108A</b> — company &amp; covered directors jointly liable for "
                 "contributions <b>and interest</b>",
        "1969年社会保险法令第108A条：公司与涵盖董事就欠款与利息负连带责任",
        sub=UL("v6", "Jointly and severally 连带责任", "Jointly and severally") +
            " — each may pay the <b>full sum</b>; same debt not recovered twice · 每方可被追全额，不重复追讨")
    + T("v6", 5, "<b>Lembaga KWSP v Edwin Cassian</b> (FC 2021) — s.46 <b>itself</b> imposes joint liability",
        "公积金局诉 Edwin Cassian 案（联邦法院 2021）：第46条本身即课连带责任")
)

B["v7"] = (
    L("v7", 0, "<b>Judicial exceptions</b> — the court lifts the veil for serious misconduct",
      "司法例外：有严重不当行为时法院揭开面纱", red=True)
    + G4(C("v7", 1, "<b>① Fraud / improper purpose</b>", "① 欺诈或不当目的", red=True),
         C("v7", 2, "<b>② Avoiding obligations · sham companies</b>", "② 规避义务与空壳公司", red=True),
         C("v7", 3, "<b>③ Group of companies</b>", "③ 集团公司", red=True),
         C("v7", 4, "<b>④ Public policy / enemy character</b>", "④ 公共政策或敌方性质", red=True))
    + P("v7", 5, "<b>Head ① in principle</b> — where a company is used as " +
        UL("v7", "a device to perpetrate fraud", "a device to perpetrate fraud") +
        " or achieve an illegal purpose, the court looks beyond its separate personality",
        "第一类原则：公司被用作实施欺诈或非法目的的工具时，法院越过其独立人格")
    + G2(P("v7", 6, "<b>Lim Kar Bee v Duofortis Properties (M) Sdn Bhd [1992]</b> — courts have a "
           "<b>discretion</b> to lift the veil to discover an illegal or improper purpose",
           "Lim Kar Bee 案 [1992]：法院有酌情权揭开面纱，以发现非法或不当目的"),
         P("v7", 7, "<b>Re Bugle Press Ltd [1961]</b> — a new company formed as a device to force minority "
           "shareholder T to sell → compulsory acquisition <b>refused</b>",
           "号角出版社案 [1961]：新设公司是逼迫少数股东出售的工具 → 强制收购被拒"))
)

B["v8"] = (
    P("v8", 0, "<b>Head ② · Avoidance of contractual obligations &amp; sham companies</b>",
      "第二类：规避合同义务与空壳公司", cls="pair-bar",
      sub="The court looks beyond separate personality where the company is a <b>device to evade an "
          "existing obligation</b> · 当公司被用作规避既有义务的工具时，法院越过独立人格")
    + F3(bs.el("div", bi("<b>① Existing obligation</b> — the individual is already bound",
                         "① 既有义务：个人已受合同约束"), "v8", A("v8", 1), off=-0.25, kind="write",
               dur=0.4, cls="", track=True),
         bs.el("div", bi("<b>② A company is interposed</b> — to distance him from it",
                         "② 插入公司：把个人与义务拉开"), "v8", A("v8", 2), off=-0.25, kind="write",
               dur=0.4, cls="", track=True),
         bs.el("div", bi("<b>③ The court intervenes</b> — enforcement cannot be frustrated",
                         "③ 法院介入：执行不受妨碍"), "v8", A("v8", 2), off=0.35, kind="write",
               dur=0.4, cls="", track=True))
    + P("v8", 4, "<b>Jones v Lipman [1962]</b> — agreed to sell his house, then transferred it to a new company; "
                 "the company claimed it was <b>not a party</b>",
        "同意卖房后设公司并转让房屋；公司抗辩非原合同一方")
    + G2(P("v8", 5, "<b>Held</b> — a " + CI("v8", "the company was a device to avoid the sale agreement",
           "device to avoid the sale", dur=0.55) + "; specific performance against both",
           "判决：公司是规避买卖协议的工具；命令双方实际履行"),
         P("v8", 7, "<b>Principle</b> — a company cannot be a <b>sham</b> to evade an existing obligation",
           "原则：公司不得作为空壳规避既有合同义务"))
)

B["v9"] = (
    L("v9", 0, "<b>Gilford Motor Co Ltd v Horne [1933]</b> — non-solicitation",
      "吉尔福德汽车诉霍恩案 [1933]：禁止招揽", red=True)
    + P("v9", 1, "<b>Facts</b> — Horne's employment contract " +
        UL("v9", "prohibited him from soliciting", "prohibited him from soliciting") +
        " his former employer's customers", "事实：雇佣合同禁止他招揽前雇主的客户")
    + P("v9", 2, "After leaving, he established <b>J M Horne &amp; Co Ltd</b> and used it to approach those "
                 "customers despite the restriction", "离职后他设立 J M 霍恩有限公司，照样接触客户")
    + G2(C("v9", 3, "Gilford Motor sought an <b>injunction</b>", "吉尔福德公司申请禁令"),
         P("v9", 4, "<b>Held</b> — the company was " + HL("v9", "the company as a cloak used to circumvent",
            "a cloak", off=-0.1) + " to circumvent the restriction → injunction <b>granted</b>",
           "判决：公司是规避限制的外衣 → 禁令获发"))
    + T("v9", 5, "<b>Principle</b> — corporate personality cannot circumvent a binding restrictive covenant",
        "原则：法人人格不得用来规避具约束力的限制性约定")
)

B["v10"] = (
    L("v10", 0, "<b>Head ③ · Group of companies</b>", "第三类：集团公司", red=True)
    + W("v10", 1, "<b>General rule</b> — group companies <b>remain separate legal persons</b>",
        "一般规则：同一集团内的公司仍是分开的法律主体",
        sub="Parent &amp; subsidiary are <b>distinct entities</b>, even at 100% ownership · "
            "母子公司是不同实体，即使母公司持有全部股份")
    + G2(P("v10", 3, "<b>People's Insurance (M) Sdn Bhd v People's Insurance Co Ltd [1986] 1 MLJ 68</b> — "
           "holding company and subsidiary were separate", "人民保险公司案 [1986] 1 MLJ 68：两者分开"),
         P("v10", 4, "The <b>subsidiary's board resolution did not bind the parent</b>",
           "子公司董事会决议不约束母公司"))
    + T("v10", 5, "<b>Teaching point</b> — common ownership/management alone does not merge companies; DHN &amp; "
                  "Jaya Puri are " +
        HL("v10", "D H N and Hotel Jaya Puri are the exceptions", "the exceptions", off=0.15),
        "要点：仅共同持股或管理不会合并两间公司；DHN 与 Jaya Puri 才是例外")
)

B["v11"] = (
    L("v11", 0, "<b>DHN Food Distributors Ltd v Tower Hamlets LBC [1976]</b>",
      "DHN 食品分销诉陶尔哈姆莱茨案 [1976]", red=True)
    + P("v11", 0, "<b>Facts</b> — DHN ran a <b>grocery business</b> on land owned by its wholly owned "
                  "subsidiary <b>Bronze Investments Ltd</b>; another subsidiary owned the vehicles",
        "事实：DHN 在子公司 Bronze 的土地上营业；强制征收土地迫使 DHN 停业",
        sub="<b>Problem</b> — Bronze compensated for land; DHN <b>refused disturbance compensation</b> "
            "(no legal ownership) · 问题：Bronze 获土地补偿，DHN 被拒业务干扰补偿")
    + P("v11", 4, "<b>Held (CA)</b> — the three companies = a " +
        HL("v11", "a single economic entity", "single economic entity", off=-0.1) +
        " (common control, one integrated business) → DHN entitled",
        "判决（上诉法院）：三间公司构成单一经济实体 → DHN 有权获补偿")
    + G2(P("v11", 5, "<b>Principle</b> — group companies may be treated as one economic entity where the "
           "circumstances justify it", "原则：情况支持时，集团公司可被视为单一经济实体"),
         P("v11", 6, "<b>Note:</b> later restricted — <i>Woolfson</i>, <i>Adams v Cape Industries</i>",
           "注意：此宽松做法后来被限缩"))
)

B["v12"] = (
    L("v12", 0, "<b>Hotel Jaya Puri Bhd v National Union of Hotel, Bar &amp; Restaurant Workers "
                "[1980] 1 MLJ 109</b>", "Hotel Jaya Puri 案 [1980] 1 MLJ 109", red=True)
    + P("v12", 0, "<b>Facts</b> — the hotel owned a <b>restaurant subsidiary</b> on its premises; it closed at a "
                  "loss, staff lost jobs",
        "事实：酒店拥有在其场所经营的餐厅子公司；餐厅因亏损关闭，雇员失业")
    + P("v12", 2, "The <b>Industrial Court ordered the hotel to pay compensation</b>; the hotel challenged "
                  "the award", "工业法院命令酒店支付补偿；酒店挑战该裁决")
    + P("v12", 3, "<b>Held</b> — hotel &amp; restaurant (wholly owned, <b>same managing director</b>) were " +
        CI("v12", "were functionally one", "functionally one", dur=0.55) +
        " → treated as a single entity, separate personalities ignored",
        "判决：酒店与餐厅（同一董事总经理的全资子公司）功能一体 → 视为单一实体")
    + T("v12", 5, "<b>Significance</b> — courts may examine the <b>commercial reality</b> of a group",
        "意义：法院可审视集团的商业实态；并非每对母子公司自动成为一个实体")
)

B["v13"] = (
    L("v13", 0, "<b>Head ④ · Public policy / enemy character</b>", "第四类：公共政策与敌方性质", red=True)
    + P("v13", 1, "A company assumes an " + UL("v13", "A company assumes an enemy character", "enemy character") +
        " if its controllers reside in an <b>enemy country</b>; wartime courts examine <b>actual control</b>",
        "控制公司事务的人是敌国居民时，公司具敌方性质；战时法院可审查实际控制者")
    + P("v13", 4, "<b>Daimler Co Ltd v Continental Tyre &amp; Rubber Co (GB) Ltd [1916] 2 AC 307 · Facts</b> — "
                  "Continental Tyre was <b>registered in England</b> but controlled by German shareholders "
                  "and directors", "Daimler 诉 Continental Tyre 案 [1916] · 事实：英国注册，却由德国人控制",
        )
    + G2(C("v13", 5, "<b>Held</b> — lawsuit <b>not properly authorised</b>; could not proceed",
           "判决：诉讼未获适当授权，不能继续"),
         P("v13", 6, "<b>Principle</b> — veil lifted to determine <b>enemy character</b> in wartime",
           "原则：战时可揭开面纱以决定敌方性质"))
)

B["v14"] = (
    L("v14", 0, HL("v14", "Exam skeleton 答题骨架三步", "<b>Exam answer skeleton</b>") +
      " — three steps for any veil question", "答题骨架：任何面纱题的三步", red=True)
    + F3(bs.el("div", bi("<b>① State the principle</b> — separate entity · s.20 · <i>Salomon</i>",
                         "① 陈述原则：独立法人格 · 第20条 · 所罗门案"), "v14", A("v14", 1), off=-0.25,
               kind="write", dur=0.4, cls="", track=True),
         bs.el("div", bi("<b>② Apply the statute</b> — ss.131–133 · 540 · 539(3) · EPF · SOCSO",
                         "② 适用法条：五条通道"), "v14", A("v14", 2), off=-0.25,
               kind="write", dur=0.4, cls="", track=True),
         bs.el("div", bi("<b>③ Cite the case</b> — fraud · evasion · group · enemy",
                         "③ 引用案例：司法四类情形"),
               "v14", A("v14", 3), off=-0.25, kind="write", dur=0.4, cls="", track=True))
    + bs.el("div", bi("Company = " + CI("v14", "the company is the rule, the veil is the exception",
            "the rule", off=0.1, dur=0.55) + " · Veil = " +
            CI("v14", "the company is the rule, the veil is the exception", "the exception", off=0.5, dur=0.55),
            "公司是原则，面纱是例外"), "v14", A("v14", 5), off=-0.3, kind="pop", dur=0.5,
            cls="final-stamp", track=True)
)

# ---------------------------------------------------------------------------
ORDER = [s["id"] for s in bs.scenes]
missing = [sid for sid in ORDER if sid not in B]
assert not missing, f"boards missing content: {missing}"
html = "".join(bs.scene(sid, B[sid]) for sid in ORDER)

# ONE continuous hand stroke for every board title (the template default draws two
# separate sub-paths, which reads as a broken/chunky line while animating).
W = bs.head_w
SINGLE_UL = (f"M2,4 C{int(W*0.16)},1 {int(W*0.33)},6 {int(W*0.50)},3 "
             f"C{int(W*0.67)},0.8 {int(W*0.84)},5 {W-2},3")
html = re.sub(r'(<svg class="head-ul"[^>]*><path[^>]*?d=")[^"]*(")',
              lambda m: m.group(1) + SINGLE_UL + m.group(2), html)

warnings = bs.validate_all(html)
open(os.path.join(HERE, "boards.html"), "w", encoding="utf-8").write(html)
print(f"boards.html written — {len(ORDER)} landscape boards")
for w in warnings:
    print("WARN:", w)
if not warnings:
    print("no tight-spacing warnings")
