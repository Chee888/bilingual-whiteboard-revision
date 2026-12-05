# -*- coding: utf-8 -*-
"""Render boards.html for the SFMC 2053 Week 2 whiteboard lesson (31 boards).

Design rules honoured:
  * English first visually and verbally; Chinese stacked under it (bi()) at smaller, muted size.
  * One animated block per spoken anchor, emitted in narration order (validate_all enforces this).
  * 9:16 canvas is 650px tall -> every board keeps its stack inside that budget.
  * Dark table headers (.bi-th) inherit white EN / slate ZH from the template.
  * No custom CSS classes are used beyond the template's own vocabulary.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bilingual-whiteboard-revision", "scripts"))
from board_helpers import BoardScript, bi, ii  # noqa: E402

bs = BoardScript(os.path.join(HERE, "scenes.json"), os.path.join(HERE, "timeline.json"))
SC = {s["id"]: s for s in bs.scenes}

# ---------------------------------------------------------------------------
# Block shorthand. Each spec row is (anchor_index, kind, content, cls, opts)
# ---------------------------------------------------------------------------
def row(sid, ai, en, zh, cls="rule-cell wide", kind="write", style="", off=-0.25, dur=0.42):
    """A full-width bilingual block anchored to _anchors[ai]."""
    return bs.el("div", bi(en, zh), sid, SC[sid]["_anchors"][ai], off=off, kind=kind,
                 dur=dur, cls=cls, track=True, style=style)


def lead(sid, ai, en, zh, red=False):
    return row(sid, ai, en, zh, cls=("pair-bar" if red else "def-bar blue-bar"), dur=0.45)


def case(sid, ai, en, zh):
    return row(sid, ai, en, zh, cls="panel red-panel", kind="write", dur=0.5)


def note(sid, ai, en, zh):
    return row(sid, ai, en, zh, cls="takeaway compact", kind="pop", dur=0.4)


def warn(sid, ai, en, zh):
    return row(sid, ai, en, zh, cls="warn-bar", kind="pop", dur=0.45)


def step(sid, ai, n, en, zh, red=True):
    body = (f'<span class="step-n {"red" if red else "blue"}">{n}</span>'
            f'<div>{bi(en, zh)}</div>')
    return bs.el("div", body, sid, SC[sid]["_anchors"][ai], off=-0.25, kind="write",
                 dur=0.42, cls="sop-step", track=True)


def grid(sid, cells, style="margin:2px 0 6px"):
    """Static 2-col wrapper; `cells` are already-animated block strings."""
    return f'<div class="rule-grid" style="{style}">' + "".join(cells) + "</div>"


def cell(sid, ai, en, zh, red=False):
    return row(sid, ai, en, zh, cls=("rule-cell red-rule" if red else "rule-cell"), style="")


B = {}

# ============================ TOPIC 1 · INCORPORATION ======================
B["i1"] = (
    lead("i1", 0, "<b>Incorporation</b> = the legal process that creates a <b>body corporate</b>",
         "注册设立 = 产生法人团体的法律程序")
    + row("i1", 1, "<b>This week:</b> incorporation &amp; its legal consequences",
          "<b>本周</b>：注册设立与法律后果")
    + grid("i1", [
        cell("i1", 1, "Week 3<br>types &amp; formation", "第三周：类型与设立程序"),
        cell("i1", 2, "Week 4<br>the constitution", "第四周：公司章程"),
      ])
    + row("i1", 2, "<b>① A registered company is a legal person</b>",
          "<b>① 已注册公司是法律上的人</b>")
    + row("i1", 3, "<b>② Its legal identity is distinct from its members</b>",
          "<b>② 法律身份与股东分开</b>")
    + note("i1", 4, "<b>③ The consequences begin on incorporation.</b>",
           "<b>③ 法律后果自设立时开始。</b>")
)

B["i2"] = (
    lead("i2", 0, "<b>BEFORE</b> — individuals carry on a business; a name alone creates no company",
         "<b>设立前</b>：个人经营生意，商号本身不产生公司")
    + lead("i2", 1, "<b>AFTER</b> — a company exists as a legal person",
           "<b>设立后</b>：公司作为法律上的人存在")
    + row("i2", 2, "<b>s.18(1)</b> existence — on the incorporation date in the s.15 notice of "
                   "registration, with its registered name &amp; number",
          "<b>第18(1)条</b> 存在：以第15条注册通知所载日期、注册名称与编号成立")
    + row("i2", 3, "<b>s.20</b> body corporate — personality separate from members; continues "
                   "until removed from the register",
          "<b>第20条</b> 法人团体：人格与股东分开，持续到从登记册移除")
    + row("i2", 4, "<b>s.21</b> legal capacity — own property · transactions · sue or be sued",
          "<b>第21条</b> 法律能力：拥有财产 · 交易 · 起诉与被起诉")
)

B["i3"] = (
    grid("i3", [
        cell("i3", 0, "<b>Incorporation</b><br>the process / legal event", "注册设立：程序与法律事件"),
        cell("i3", 1, "<b>Separate legal entity</b><br>the status acquired after", "独立法人格：其后取得的地位", red=True),
      ])
    + row("i3", 2, "<b>Company ≠ shareholders</b> — even holding nearly all shares, it stays a "
                   "distinct person; a shareholder owns <b>shares</b>, not the company's assets",
          "<b>公司 ≠ 股东</b>：即使几乎全持股，公司仍是独立主体；股东拥有股份，而非公司资产")
    + row("i3", 3, "<b>Company ≠ directors</b> — a director acts for it, but is not identical to it",
          "<b>公司 ≠ 董事</b>：董事代表公司行事，但两者并不同一")
    + note("i3", 4, "<b>Consequence:</b> the company's contract or debt is its own — personal "
                    "liability needs an <b>additional legal basis</b>",
           "<b>法律后果</b>：合同与债务属公司自己；个人责任须另有法律依据")
)

B["i4"] = (
    lead("i4", 0, "<b>Salomon v Salomon &amp; Co Ltd [1897]</b> — facts",
         "<b>所罗门案 [1897]</b>：事实")
    + row("i4", 0, "Sole <b>boot manufacturer</b> → incorporated a company → sold his business to it",
          "独资制靴商 → 设立公司 → 把生意卖给公司")
    + row("i4", 1, "Consideration: <b>20,000 shares</b> + <b>£10,000 debentures</b> issued to himself",
          "对价：两万股 + 一万英镑债券，发行给他自己")
    + row("i4", 2, "Held <b>20,001 of 20,007</b> shares; wife + 5 children held 6 as nominees",
          "持两万零七股中的两万零一股；太太与五名子女代名持六股")
    + row("i4", 3, "Company <b>insolvent</b> → compulsorily wound up → his creditor claim rejected "
                   "(“same person”)",
          "公司无力偿债 → 强制清盘 → 债权人索偿被拒（理由：同一人）")
    + warn("i4", 4, "<b>Issue:</b> personally liable for its debts? Could he claim from his own company?",
           "<b>争点</b>：他是否负个人责任？能否向自己的公司索债？")
)

B["i5"] = (
    row("i5", 0, "Trial court &amp; Court of Appeal refused separate status → <b>House of Lords "
                 "reversed</b>",
          "初审与上诉法院否认独立地位 → 上议院推翻")
    + case("i5", 1, "<b>Held:</b> validly incorporated and <b>legally distinct</b> from Mr Salomon "
                    "despite his dominant shareholding and control",
           "<b>判决</b>：公司有效设立，尽管他控股，仍与他法律上分开")
    + row("i5", 1, "Not automatically his <b>agent</b>; its debts were <b>its own</b>",
          "不自动是他的代理人；债务是公司自己的")
    + note("i5", 2, "<b>Implication:</b> on incorporation a company becomes a separate legal entity",
           "<b>影响</b>：一经设立，公司即成为独立法人")
    + row("i5", 3, "→ creditors may claim <b>only from the company</b>",
          "→ 债权人只能向公司索偿")
    + case("i5", 4, "<b>Sunrise Sdn Bhd v First Profile (M) Sdn Bhd [1996] 3 MLJ 533</b> (FC) — "
                    "separate personality affirmed; no veil lifting merely to identify a group structure",
           "<b>Sunrise 案 [1996] 3 MLJ 533</b>（联邦法院）：确认独立人格；仅为辨认集团架构无需揭开面纱")
)

B["i6"] = (
    lead("i6", 0, "<b>The veil of incorporation</b> separates the company from the people behind it",
         "<b>公司面纱</b>：把公司与背后的人分开", red=True)
    + row("i6", 1, "Courts respect the veil — <b>but it is not absolute</b>",
          "法院尊重面纱，但面纱并非绝对")
    + row("i6", 1, "In exceptional cases it may be lifted via <b>statutory</b> or <b>judicial</b> "
                   "exceptions",
          "例外情况可经法定或司法例外揭开")
    + row("i6", 2, "<b>Apply:</b> Aisha owns <b>100%</b> of ABC Sdn Bhd. The company signs a supply "
                   "contract and fails to pay",
          "<b>应用</b>：Aisha 拥有 ABC 公司全部股份；公司签供应合同却未付款")
    + warn("i6", 3, "<b>Who contracted?</b> Can the supplier automatically treat Aisha as the party?",
           "<b>谁订了合同？</b>供应商能否自动把 Aisha 当作合同一方？")
    + note("i6", 4, "<b>The contract belongs to the company</b> — separate legal entity; no pursuit "
                    "of Aisha without an additional basis",
           "<b>合同属于公司</b>：独立法人格；无其他依据不得追究 Aisha")
)

# ============================ TOPIC 2 · EFFECTS ============================
B["e1"] = (
    lead("e1", 0, "<b>Six effects of incorporation</b> — each with a section and a case",
         "<b>注册设立的六项后果</b>：各配法条与案例")
    + grid("e1", [
        cell("e1", 1, "<b>① Body corporate</b><br>s.20(a) · Salomon", "① 法人团体"),
        cell("e1", 2, "<b>② Sue &amp; be sued</b><br>s.21(1)(a) · Foss", "② 起诉与被起诉"),
        cell("e1", 3, "<b>③ Property</b><br>s.21(1)(b) · Macaura", "③ 拥有与处置财产"),
        cell("e1", 4, "<b>④ Contracts</b><br>s.21(1)(c) · Lee", "④ 订约能力"),
        cell("e1", 5, "<b>⑤ Members' liability</b><br>s.192 · Yee Yut Ee", "⑤ 股东责任"),
        cell("e1", 6, "<b>⑥ Perpetual succession</b><br>s.20(b) · Noel Tedman", "⑥ 永久延续"),
      ])
    + note("e1", 6, "Statute gives the effect; the case shows how far it reaches.",
           "法条给出后果，案例显示其范围。")
)

B["e2"] = (
    lead("e2", 0, "<b>Effect 1 · Body corporate</b>", "<b>效果一：法人团体</b>")
    + row("e2", 1, "<b>s.20(a)</b> — a company incorporated under this Act is a body corporate with "
                   "legal personality <b>separate from its members</b>",
          "<b>第20(a)条</b>：依本法设立的公司是法人团体，人格与股东分开")
    + row("e2", 2, "It becomes a <b>legal person</b> — distinct from members, directors, officers "
                   "and employees",
          "成为法律上的人：与股东、董事、职员、雇员分开")
    + row("e2", 2, "It has its <b>own rights and obligations</b>",
          "它有自己的权利与义务")
    + note("e2", 3, "A body corporate — <b>not merely a business name</b>.",
           "是法人团体，不只是商号。")
    + case("e2", 4, "<b>Salomon v Salomon [1897]</b>", "<b>所罗门案 [1897]</b>")
)

B["e3"] = (
    lead("e3", 0, "<b>Effect 2 · Sue and be sued</b>", "<b>效果二：可起诉与被起诉</b>")
    + row("e3", 1, "<b>s.21(1)</b> — full capacity to carry on any business or activity, including "
                   "<b>(a) to sue and be sued</b>",
          "<b>第21(1)条</b>：有充分能力经营业务，包括 (a) 起诉与被起诉")
    + row("e3", 2, "Proceedings in its <b>own name</b> — and it may itself be sued",
          "可用自己名义提起诉讼，也可被起诉")
    + note("e3", 3, "<b>Rule:</b> for a wrong done to the company, the company is ordinarily the "
                    "<b>proper plaintiff</b>; a shareholder cannot simply substitute themselves",
           "<b>规则</b>：针对公司的不法行为，公司原则上是适格原告；股东不能仅因持股取代")
    + case("e3", 4, "<b>Foss v Harbottle (1843)</b>", "<b>福斯诉哈博特尔案 (1843)</b>")
)

B["e4"] = (
    lead("e4", 0, "<b>Foss v Harbottle (1843)</b>", "<b>福斯诉哈博特尔案 (1843)</b>")
    + row("e4", 0, "<b>Facts</b> — two Victoria Park shareholders sued the directors and others, "
                   "alleging company property had been <b>misapplied</b>",
          "<b>事实</b>：维多利亚公园公司两名股东起诉董事等人，指称公司财产被挪用")
    + warn("e4", 1, "<b>Issue</b> — could individual shareholders sue for a wrong done to the company?",
           "<b>争点</b>：个别股东能否就针对公司的不法行为起诉？")
    + case("e4", 2, "<b>Held</b> — company and members are separate persons; <b>the company itself "
                    "was the proper party</b>; shareholders could not claim in their own names",
           "<b>判决</b>：公司与股东是分开主体；公司才是适格一方；股东不能以自己名义索赔")
    + note("e4", 3, "<b>Principle</b> — the company is the proper plaintiff for wrongs done to it, "
                    "subject to recognised exceptions and statutory remedies",
           "<b>原则</b>：公司是适格原告，但受公认例外与法定救济限制")
)

B["e5"] = (
    lead("e5", 0, "<b>Effect 3 · Ownership of company property</b>", "<b>效果三：公司财产所有权</b>")
    + row("e5", 1, "<b>s.21(1)(b)</b> — to acquire, own, hold, develop or dispose of any property",
          "<b>第21(1)(b)条</b>：取得、拥有、持有、开发或处置财产")
    + row("e5", 2, "Property acquired in the <b>company's name</b> belongs to the company, "
                   "<b>not to its members</b>",
          "以公司名义取得的财产属于公司，不属于股东")
    + row("e5", 3, "Owning <b>all the shares</b> ≠ owning the land, machinery or inventory",
          "持有全部股份 ≠ 拥有土地、机器或存货")
    + warn("e5", 3, "Mere share ownership gives <b>no automatic insurable interest</b> in company "
                    "property",
           "仅持股不自动对公司财产产生可保利益")
    + case("e5", 4, "<b>Macaura v Northern Assurance [1925]</b>", "<b>麦考拉案 [1925]</b>")
)

B["e6"] = (
    lead("e6", 0, "<b>Macaura v Northern Assurance Co [1925]</b>", "<b>麦考拉诉北方保险公司案 [1925]</b>")
    + row("e6", 0, "<b>Facts</b> — sold the timber on his Irish estate to <b>Irish Canadian Sawmills "
                   "Ltd</b>; he and his nominees held all the shares",
          "<b>事实</b>：把爱尔兰产业上的木材卖给公司；他与代名人持全部股份")
    + row("e6", 1, "Timber destroyed by <b>fire</b> — the policy was in his <b>personal name</b>, "
                   "not the company's → insurer refused",
          "木材被火烧毁：保单用他个人名义，不是公司名义 → 保险公司拒付")
    + warn("e6", 2, "<b>Issue</b> — did he personally have an insurable interest in company-owned timber?",
           "<b>争点</b>：他对公司拥有的木材是否有可保利益？")
    + case("e6", 3, "<b>Held (HL)</b> — he no longer owned the timber after selling it; share "
                    "ownership gave no insurable interest → <b>no recovery</b>",
           "<b>判决（上议院）</b>：卖出后他不再拥有木材；持股不产生可保利益 → 无法获赔")
    + note("e6", 4, "<b>Principle</b> — company assets belong to the company; holding shares is not "
                    "holding each asset",
           "<b>原则</b>：公司资产属于公司；拥有股份不等于拥有每项资产")
)

B["e7"] = (
    lead("e7", 0, "<b>Effect 4 · Contractual capacity</b>", "<b>效果四：订约能力</b>")
    + row("e7", 1, "<b>s.21(1)(c)</b> — to do any act which it may do, or to enter into transactions",
          "<b>第21(1)(c)条</b>：做它可做的行为，或进行交易")
    + row("e7", 2, "Contracts in its <b>own name</b> — suppliers · customers · employees",
          "可用自己名义订约：供应商 · 客户 · 雇员")
    + note("e7", 3, "Where legal requirements are met it can contract with its <b>own controlling "
                    "shareholder or director</b>",
           "在法律要求满足时，可与自己的控股股东或董事订约")
    + case("e7", 4, "<b>Lee v Lee's Air Farming Ltd [1961]</b>", "<b>李氏空中耕作案 [1961]</b>")
)

B["e8"] = (
    lead("e8", 0, "<b>Lee v Lee's Air Farming Ltd [1961]</b> (PC)", "<b>李氏空中耕作案 [1961]</b>（枢密院）")
    + row("e8", 0, "<b>Facts</b> — formed the company, held <b>2,999 of 3,000</b> shares (solicitor "
                   "held 1 as nominee); managing director <b>and</b> separately employed chief pilot",
          "<b>事实</b>：设立公司并持三千股中两千九百九十九股（律师代名持一股）；任董事总经理，另受雇为首席飞行员")
    + row("e8", 1, "The company insured him as an employee; he <b>died in an aircraft accident at "
                   "work</b> → his widow claimed compensation",
          "公司为他投保；他执行工作时因飞机意外死亡 → 遗孀申请赔偿")
    + warn("e8", 2, "<b>Issue</b> — could Lee be an employee of a company he substantially owned and "
                    "controlled?",
           "<b>争点</b>：他能否成为自己实质拥有的公司的雇员？")
    + case("e8", 3, "<b>Held (PC)</b> — the company's personality was separate from his, so it could "
                    "<b>validly employ him</b>",
           "<b>判决（枢密院）</b>：公司人格与他分开，因此可有效雇佣他")
    + note("e8", 4, "<b>Principle</b> — a company can contract with its controlling shareholder or "
                    "director",
           "<b>原则</b>：公司可与控股股东或董事订约")
)

B["e9"] = (
    lead("e9", 0, "<b>Effect 5 · Liability of members</b>", "<b>效果五：股东责任</b>")
    + row("e9", 1, "<b>s.192(1)</b> — a member shall <b>not</b> be liable for an obligation of a "
                   "company <b>by reason only of being a member</b>",
          "<b>第192(1)条</b>：股东不得仅因是股东而对公司义务负责")
    + row("e9", 2, "<b>s.192(2)(a)</b> — company limited by shares: liability is limited to any "
                   "amount <b>unpaid on the shares</b> held",
          "<b>第192(2)(a)条</b>：股份有限公司股东责任以其所持股份未缴金额为限")
    + row("e9", 3, "The company is responsible for its <b>own debts</b>; a director is not liable "
                   "solely by holding office",
          "公司对自己的债务负责；董事不因任职而负责")
    + warn("e9", 4, "<b>But separate bases may arise:</b> express guarantee · breach of duty · "
                    "statutory provision — the entry points to lifting the veil",
          "<b>但可另有依据</b>：明示担保 · 违反义务 · 法定条文 —— 揭开面纱的入口")
)

B["e10"] = (
    lead("e10", 0, "<b>Re Application by Yee Yut Ee [1978] 2 MLJ 142</b>",
         "<b>余育义案 [1978] 2 MLJ 142</b>")
    + row("e10", 1, "<b>Facts</b> — a director of a company that retrenched employees; the Industrial "
                    "Court awarded benefits, the company failed to comply, and an order required "
                    "<b>him personally to pay</b>",
          "<b>事实</b>：裁员公司的董事；工业法院判给员工福利，公司未遵从，命令要求他个人支付")
    + warn("e10", 2, "<b>Issue</b> — could a director be personally liable merely because of his "
                     "position?",
           "<b>争点</b>：董事会否仅因职位而负个人责任？")
    + case("e10", 3, "<b>Held</b> — no. Director and company are <b>distinct legal persons</b>; "
                     "personal liability required a separate legal basis; directorship alone was "
                     "insufficient",
           "<b>判决</b>：否。董事与公司是不同主体；个人责任须另有依据；仅任董事不足")
    + note("e10", 4, "<b>Principle</b> — company debts are not automatically the directors' debts "
                     "(wrongdoing, guarantees and statutory duties are not excluded)",
           "<b>原则</b>：公司债务不自动是董事的债务（不当行为、担保与法定义务不除外）")
)

B["e11"] = (
    lead("e11", 0, "<b>Effect 6 · Perpetual succession</b>", "<b>效果六：永久延续</b>")
    + row("e11", 1, "<b>s.20(b)</b> — a body corporate shall <b>continue in existence</b> until it "
                    "is removed from the register",
          "<b>第20(b)条</b>：法人团体持续存在，直到被从登记册移除")
    + row("e11", 2, "Its existence does <b>not</b> end because a shareholder or director dies, "
                    "resigns or is replaced",
          "公司的存在不因股东或董事死亡、辞职或替换而结束")
    + row("e11", 3, "<b>Re Noel Tedman Holdings Pty Ltd [1967]</b>", "<b>诺尔泰德曼控股案 [1967]</b>")
    + row("e11", 4, "<b>Facts</b> — husband and wife were the only shareholders and directors; "
                    "<b>both died in an accident</b>, leaving an infant child",
          "<b>事实</b>：一对夫妻是仅有的股东与董事；两人在意外中去世，留下幼儿")
    + case("e11", 5, "<b>Held</b> — no living director could act, but the company continued; the "
                     "court allowed the <b>personal representatives</b> to appoint new directors so "
                     "the shares could be transferred",
           "<b>判决</b>：没有能行事的在世董事，但公司仍存在；法院允许个人代表委任新董事以便转让股份")
    + note("e11", 6, "<b>Principle</b> — death of members or directors does not terminate the company",
           "<b>原则</b>：股东或董事死亡不会终止公司的存在")
)

# ============================ TOPIC 3 · THE VEIL ===========================
B["v1"] = (
    lead("v1", 0, "<b>Lifting the corporate veil</b> (piercing the veil)",
         "<b>揭开公司面纱</b>（刺破面纱）", red=True)
    + row("v1", 0, "In <b>exceptional circumstances</b> the court may ignore separate legal entity",
          "在例外情况下，法院可忽略独立法人格")
    + warn("v1", 0, "→ and make the company's <b>members personally liable</b> for debts incurred in "
                    "the company's name",
           "→ 让股东对公司名义下产生的债务负个人责任")
    + row("v1", 2, "<b>Direction:</b> separate legal entity is the <b>rule</b>; lifting the veil is "
                   "the <b>exception</b>",
          "<b>方向</b>：独立法人格是原则；揭开面纱是例外")
    + grid("v1", [
        cell("v1", 3, "<b>Route 1 · Statutory</b><br>written into statute", "路径一：法定例外，写在法条里", red=True),
        cell("v1", 4, "<b>Route 2 · Judicial</b><br>developed by case law", "路径二：司法例外，由判例法发展"),
      ])
)

B["v2"] = (
    lead("v2", 0, "<b>Statutory exceptions</b> — 5 routes to personal liability",
         "<b>法定例外</b>：五条个人责任通道", red=True)
    + row("v2", 0, "Statute can impose personal liability on the individuals behind a company "
                   "<b>despite separate legal personality</b>",
          "法条可在独立人格下，对公司背后的个人课以责任")
    + grid("v2", [
        cell("v2", 1, "<b>① Dividends</b><br>ss.131–133", "① 从利润分派股息", red=True),
        cell("v2", 2, "<b>② Fraudulent trading</b><br>s.540(1)", "② 欺诈性交易", red=True),
        cell("v2", 3, "<b>③ Liability for debts</b><br>ss.539(3), 540(2)", "③ 债务责任", red=True),
        cell("v2", 4, "<b>④ EPF default</b><br>EPF Act s.46", "④ 拖欠公积金", red=True),
        cell("v2", 5, "<b>⑤ SOCSO default</b><br>SOCSO Act s.108A", "⑤ 拖欠社会保险", red=True),
      ])
    + note("v2", 6, "These are <b>statutory liability mechanisms</b>, not judicial veil lifting.",
           "这是法定责任机制，不是司法揭开面纱。")
)

B["v3"] = (
    lead("v3", 0, "<b>Route 1 · Unlawful dividends &amp; distributions</b> — CA 2016 ss.131–133",
         "<b>通道一：非法股息与分派</b>：2016年公司法第131–133条", red=True)
    + row("v3", 0, "<b>s.131(1)</b> — distributions only out of <b>available profits</b> and only "
                   "where the company is <b>solvent</b>",
          "<b>第131(1)条</b>：分派只能从可用利润做出，且公司须具偿债能力")
    + row("v3", 1, "<b>s.132</b> — directors' <b>authorisation</b> + their assessment of solvency",
          "<b>第132条</b>：须董事授权并评估偿债能力")
    + warn("v3", 2, "<b>s.133(2)</b> — a director or manager who <b>wilfully</b> pays an unlawful "
                    "dividend, knowing it is not from profits, is liable to the company for the "
                    "improper excess",
           "<b>第133(2)条</b>：明知非来自利润仍故意支付非法股息的董事或经理，须就超额对公司负责")
    + bs.el("div",
            '<div class="bi-th" style="grid-template-columns:1fr 96px">'
            + bi("Example · s.133(2)", "例子") + '</div>'
            + '<div class="bi-tr" style="grid-template-columns:1fr 96px">'
            + bi("Available profits", "可用利润") + '<div class="c1">' + bi("RM100,000", "十万令吉") + '</div></div>'
            + '<div class="bi-tr" style="grid-template-columns:1fr 96px">'
            + bi("Dividends paid", "已付股息") + '<div class="c1">' + bi("RM150,000", "十五万令吉") + '</div></div>'
            + '<div class="bi-tr red-row" style="grid-template-columns:1fr 96px">'
            + bi("Unlawful excess", "非法超额") + '<div class="c1">' + bi("RM50,000", "五万令吉") + '</div></div>',
            "v3", SC["v3"]["_anchors"][3], off=-0.25, kind="write", dur=0.55,
            cls="bi-table", track=True, style="margin-top:6px")
    + note("v3", 6, "<b>s.133 governs recovery</b> — not liability for all company debts.",
           "<b>第133条管追回</b>：不是对公司全部债务负责。")
)

B["v4"] = (
    lead("v4", 0, "<b>Route 2 · Fraudulent trading</b> — s.540(1)",
         "<b>通道二：欺诈性交易</b>：第540(1)条", red=True)
    + row("v4", 0, "Business carried on with <b>intent to defraud creditors</b>, or for a fraudulent "
                   "purpose → the court may declare a <b>knowing participant</b> personally liable "
                   "for all or some debts",
          "以意图欺诈债权人的方式或为欺诈目的经营 → 法院可宣告明知参与者对全部或部分债务负个人责任")
    + row("v4", 1, "<b>Illustration</b> — knowingly continuing fraudulent sales while deliberately "
                   "deceiving suppliers about payment",
          "<b>说明</b>：明知持续欺诈销售，并故意就付款欺骗供应商")
    + warn("v4", 2, "<b>Requires</b> evidence of fraudulent intent + knowing participation",
           "<b>须证明</b>：欺诈意图 + 明知参与")
    + note("v4", 3, "Business failure alone is <b>not</b> fraudulent trading.",
           "单纯生意失败不构成欺诈交易。")
    + case("v4", 4, "<b>Lai Fee v Wong Yu Vee [2023] 3 MLJ 503</b> (FC) — fraudulent intent inferred "
                    "from the circumstances; directors held <b>personally liable</b>",
           "<b>Lai Fee 案 [2023] 3 MLJ 503</b>（联邦法院）：意图可从情况推断；董事负个人责任")
)

B["v5"] = (
    lead("v5", 0, "<b>Route 3 · Contracting debts without reasonable expectation of payment</b>",
         "<b>通道三：无偿付预期而举债</b>", red=True)
    + warn("v5", 1, "<b>s.539(3)</b> — an officer who <b>knowingly contracts a debt</b> without "
                    "reasonable or probable grounds to expect the company can pay it (taking existing "
                    "liabilities into account) commits an <b>offence</b>",
           "<b>第539(3)条</b>：明知举债，且无合理或可能理由预期公司能偿还（计入现有负债）的高级职员，即属犯罪")
    + row("v5", 2, "e.g. contracting a debt <b>while the company is being wound up</b>",
          "例如：在公司清盘过程中仍举债")
    + row("v5", 3, "<b>s.540(2)</b> — following a conviction under s.539(3), the court may declare "
                   "that person <b>personally responsible</b> for the whole or part of that debt",
          "<b>第540(2)条</b>：经第539(3)条定罪后，法院可宣告该人对该债务全部或部分负个人责任")
    + grid("v5", [
        cell("v5", 4, "<b>Step ①</b> conviction", "第一步：定罪", red=True),
        cell("v5", 4, "<b>Step ②</b> declaration", "第二步：宣告个人责任", red=True),
      ])
    + note("v5", 5, "<b>Key distinction:</b> s.539(3) = no reasonable expectation of repayment · "
                    "fraudulent trading = intention to defraud. <b>Mere insolvency is not enough.</b>",
           "<b>关键区别</b>：第539(3)条是无偿付预期；欺诈交易是欺诈意图。单凭无力偿债不足。")
)

B["v6"] = (
    lead("v6", 0, "<b>Routes 4 &amp; 5 · EPF and SOCSO defaults</b>",
         "<b>通道四与五：拖欠公积金与社会保险</b>", red=True)
    + warn("v6", 1, "<b>EPF Act 1991 s.46</b> — directors, including those in office while "
                    "contributions were payable, are <b>jointly and severally liable</b> with the "
                    "company for unpaid contributions",
           "<b>1991年公积金法令第46条</b>：董事（含供款到期时任职者）与公司就未缴供款负连带责任")
    + row("v6", 1, "EPF may claim from the company <b>or from a liable director personally</b>",
          "公积金局可向公司或向应负责的董事个人追讨")
    + warn("v6", 3, "<b>SOCSO Act 1969 s.108A</b> — the company and covered directors are jointly "
                    "and severally liable for unpaid contributions <b>and interest</b>",
           "<b>1969年社会保险法令第108A条</b>：公司与涵盖董事就未缴供款与利息负连带责任")
    + note("v6", 4, "<b>Jointly and severally</b> — each may be required to pay the <b>full sum</b>, "
                    "but the same debt cannot be recovered twice",
           "<b>连带责任</b>：每方可被追全额，但同一债务不能追回两次")
    + case("v6", 5, "<b>Lembaga KWSP v Edwin Cassian Nagappan</b> (FC 2021) — s.46 <b>itself</b> "
                    "imposes joint and several liability",
           "<b>公积金局诉 Edwin Cassian 案</b>（联邦法院 2021）：第46条本身即课连带责任")
)

B["v7"] = (
    lead("v7", 0, "<b>Judicial exceptions</b> — the court lifts the veil for serious misconduct",
         "<b>司法例外</b>：有严重不当行为时法院揭开面纱", red=True)
    + grid("v7", [
        cell("v7", 1, "<b>① Fraud / improper purpose</b>", "① 欺诈或不当目的", red=True),
        cell("v7", 2, "<b>② Avoiding obligations · sham companies</b>", "② 规避义务与空壳公司", red=True),
        cell("v7", 3, "<b>③ Group of companies</b>", "③ 集团公司", red=True),
        cell("v7", 4, "<b>④ Public policy / enemy character</b>", "④ 公共政策或敌方性质", red=True),
      ])
    + row("v7", 5, "<b>Head ① in principle</b> — where a company is used as a <b>device to "
                   "perpetrate fraud</b> or achieve an illegal purpose, the court looks beyond its "
                   "separate personality",
          "<b>第一类原则</b>：公司被用作实施欺诈或达成非法目的的工具时，法院越过其独立人格")
    + case("v7", 6, "<b>Lim Kar Bee v Duofortis Properties (M) Sdn Bhd [1992]</b> — the Supreme Court "
                    "held courts have a <b>discretion</b> to lift the veil to discover an illegal or "
                    "improper purpose",
           "<b>Lim Kar Bee 案 [1992]</b>：最高法院认为法院有酌情权揭开面纱，以发现非法或不当目的")
    + case("v7", 7, "<b>Re Bugle Press Ltd [1961]</b> — a new company formed as a device to force "
                    "minority shareholder T to sell → compulsory acquisition <b>refused</b>",
           "<b>号角出版社案 [1961]</b>：新设公司作为逼迫少数股东 T 出售的工具 → 强制收购被拒")
)

B["v8"] = (
    lead("v8", 0, "<b>Head ② · Avoidance of contractual obligations &amp; sham companies</b>",
         "<b>第二类：规避合同义务与空壳公司</b>", red=True)
    + row("v8", 0, "The court looks beyond separate personality where the company is a <b>device to "
                   "evade an existing contractual obligation</b>",
          "当公司被用作规避既有合同义务的工具时，法院越过独立人格")
    + step("v8", 1, "①", "<b>Existing obligation</b> — the individual is already bound",
           "<b>既有义务</b>：个人已受合同约束")
    + step("v8", 2, "②", "<b>A company is interposed</b> — to distance him from the obligation",
           "<b>插入公司</b>：把个人与义务拉开")
    + step("v8", 2, "③", "<b>The court intervenes</b> — the corporate form cannot frustrate enforcement",
           "<b>法院介入</b>：公司形式不能妨碍执行")
    + row("v8", 4, "<b>Jones v Lipman [1962] · Facts</b> — Lipman agreed to sell his house to Jones, "
                   "then incorporated a company and <b>transferred the house to it</b>; Jones sought "
                   "specific performance against both",
          "<b>Jones v Lipman [1962] · 事实</b>：李普曼同意卖房给琼斯，后设立公司并把房子转让给它；琼斯请求对双方实际履行")
    + row("v8", 5, "The company argued it was <b>not a party</b> to the original contract",
          "公司抗辩它不是原合同的一方")
    + case("v8", 6, "<b>Held</b> — the company was a <b>device to avoid the sale agreement</b>; "
                    "specific performance ordered against both",
           "<b>判决</b>：公司是规避买卖协议的工具；命令双方实际履行")
    + note("v8", 7, "<b>Principle</b> — a company cannot be used as a <b>sham</b> to evade an "
                    "existing contractual obligation",
           "<b>原则</b>：公司不得作为空壳规避既有合同义务")
)

B["v9"] = (
    lead("v9", 0, "<b>Gilford Motor Co Ltd v Horne [1933]</b> — non-solicitation",
         "<b>吉尔福德汽车诉霍恩案 [1933]</b>：禁止招揽", red=True)
    + row("v9", 1, "<b>Facts</b> — Horne's employment contract <b>prohibited him from soliciting</b> "
                   "his former employer's customers",
          "<b>事实</b>：霍恩的雇佣合同禁止他招揽前雇主的客户")
    + row("v9", 2, "After leaving, he established <b>J M Horne &amp; Co Ltd</b> and used it to "
                   "approach those customers despite the restriction",
          "离职后他设立 J M 霍恩有限公司，并在限制下用它接触客户")
    + row("v9", 3, "Gilford Motor sought an <b>injunction</b>", "吉尔福德公司申请禁令")
    + case("v9", 4, "<b>Held</b> — the company was a <b>cloak</b> used to circumvent the contractual "
                    "restriction → injunction <b>granted</b>",
           "<b>判决</b>：公司是规避合同限制的外衣 → 禁令获发")
    + note("v9", 5, "<b>Principle</b> — corporate personality cannot circumvent a binding "
                    "restrictive covenant",
           "<b>原则</b>：法人人格不得用来规避具约束力的限制性约定")
)

B["v10"] = (
    lead("v10", 0, "<b>Head ③ · Group of companies</b>", "<b>第三类：集团公司</b>", red=True)
    + warn("v10", 1, "<b>General rule</b> — companies in the same group <b>remain separate legal "
                     "persons</b>",
           "<b>一般规则</b>：同一集团内的公司仍是分开的法律主体")
    + row("v10", 2, "Parent and subsidiary are <b>distinct entities</b>, even where the parent owns "
                    "<b>all</b> the shares",
          "母子公司是不同实体，即使母公司持有全部股份")
    + case("v10", 3, "<b>People's Insurance (M) Sdn Bhd v People's Insurance Co Ltd [1986] 1 MLJ 68</b>"
                     " — holding company and subsidiary were separate",
           "<b>人民保险公司案 [1986] 1 MLJ 68</b>：控股公司与子公司分开")
    + row("v10", 4, "The <b>subsidiary's board resolution did not bind the parent</b>",
          "子公司董事会决议不约束母公司")
    + note("v10", 5, "<b>Teaching point</b> — common ownership or management alone does <b>not</b> "
                     "merge two companies; DHN and Hotel Jaya Puri are the <b>exceptions</b>",
           "<b>要点</b>：仅共同持股或管理不会合并两间公司；DHN 与 Hotel Jaya Puri 才是例外")
)

B["v11"] = (
    lead("v11", 0, "<b>DHN Food Distributors Ltd v Tower Hamlets LBC [1976]</b>",
         "<b>DHN 食品分销诉陶尔哈姆莱茨案 [1976]</b>", red=True)
    + row("v11", 0, "<b>Facts</b> — DHN ran a <b>grocery business</b> on land owned by its wholly "
                    "owned subsidiary <b>Bronze Investments Ltd</b>",
          "<b>事实</b>：DHN 在全资子公司 Bronze 拥有的土地上经营杂货业务")
    + row("v11", 1, "Another subsidiary, <b>DHN Food Transport</b>, owned the vehicles",
          "另一子公司 DHN Food Transport 拥有车辆")
    + row("v11", 2, "The local authority <b>compulsorily acquired the land</b> → DHN forced to close",
          "地方当局强制征收土地 → DHN 被迫停业")
    + warn("v11", 3, "<b>The problem</b> — Bronze was compensated for the land, but DHN was "
                     "<b>refused business-disturbance compensation</b> because it did not legally own "
                     "the land",
           "<b>问题</b>：Bronze 就土地获补偿，但 DHN 因不拥有土地而被拒业务干扰补偿")
    + case("v11", 4, "<b>Held (CA)</b> — the three companies were a <b>single economic entity</b> "
                     "(common ownership and control, one integrated business) → DHN entitled to "
                     "compensation",
           "<b>判决（上诉法院）</b>：三间公司构成单一经济实体（共同持股控制、一个整合业务）→ DHN 有权获补偿")
    + note("v11", 5, "<b>Principle</b> — group companies may be treated as one economic entity where "
                     "the circumstances justify it",
           "<b>原则</b>：情况支持时，集团公司可被视为单一经济实体")
    + row("v11", 6, "<b>Note:</b> this broad approach was later restricted — <i>Woolfson</i>, "
                    "<i>Adams v Cape Industries</i>",
          "<b>注意</b>：此宽松做法后来被限缩 —— Woolfson、Adams v Cape Industries")
)

B["v12"] = (
    lead("v12", 0, "<b>Hotel Jaya Puri Bhd v National Union of Hotel, Bar &amp; Restaurant Workers "
                   "[1980] 1 MLJ 109</b>",
         "<b>Hotel Jaya Puri 案 [1980] 1 MLJ 109</b>", red=True)
    + row("v12", 0, "<b>Facts</b> — the hotel owned a <b>restaurant subsidiary</b> operating on its "
                    "premises",
          "<b>事实</b>：酒店拥有在其场所经营的餐厅子公司")
    + row("v12", 1, "The restaurant <b>closed because of losses</b> → its employees lost their jobs",
          "餐厅因亏损关闭 → 雇员失业")
    + row("v12", 2, "The <b>Industrial Court ordered the hotel to pay compensation</b>; the hotel "
                    "challenged the award",
          "工业法院命令酒店支付补偿；酒店挑战该裁决")
    + case("v12", 3, "<b>Held</b> — the hotel and the Jaya Puri Chinese Garden restaurant (wholly "
                     "owned subsidiary, <b>same managing director</b>) were <b>functionally one</b> → "
                     "treated as a single entity, separate personalities ignored",
           "<b>判决</b>：酒店与 Jaya Puri 中式花园餐厅（全资子公司、同一董事总经理）在功能上是一体 → 视为单一实体，忽略独立人格")
    + note("v12", 5, "<b>Significance</b> — a court may examine the <b>commercial reality</b> of a "
                     "group, not only separate legal identities; not every parent and subsidiary is "
                     "automatically one entity",
           "<b>意义</b>：法院可审视集团的商业实态，而非只依赖分开的法律身份；并非每对母子公司自动成为一个实体")
)

B["v13"] = (
    lead("v13", 0, "<b>Head ④ · Public policy / enemy character</b>",
         "<b>第四类：公共政策与敌方性质</b>", red=True)
    + row("v13", 0, "The court may lift the veil if <b>public policy</b> demands it",
          "公共政策要求时，法院可揭开面纱")
    + warn("v13", 1, "A company assumes an <b>enemy character</b> if the persons in control of its "
                     "affairs are residents of an <b>enemy country</b>",
           "如果控制公司事务的人是敌国居民，公司即具有敌方性质")
    + row("v13", 2, "During wartime a court may examine <b>who actually controls</b> a company, "
                    "despite its local incorporation",
          "战时法院可审查公司的实际控制者，尽管它在本国注册")
    + row("v13", 4, "<b>Daimler Co Ltd v Continental Tyre &amp; Rubber Co (GB) Ltd [1916] 2 AC 307 · "
                    "Facts</b> — Continental Tyre was <b>registered in England</b> but controlled by "
                    "German shareholders and directors",
          "<b>Daimler 诉 Continental Tyre 案 [1916] 2 AC 307 · 事实</b>：Continental Tyre 在英国注册，却由德国股东与董事控制")
    + row("v13", 4, "In WWI it sued Daimler (British) for the price of tyres; Daimler argued payment "
                    "would be unlawful — Germany was the enemy",
          "一战期间它起诉英国公司 Daimler 追讨轮胎货款；Daimler 抗辩付款将属违法，因为德国是敌国")
    + case("v13", 5, "<b>Held</b> — the lawsuit was <b>not properly authorised</b> and could not "
                     "proceed",
           "<b>判决</b>：该诉讼未获适当授权，不能继续")
    + note("v13", 6, "<b>Principle</b> — the veil may be lifted to determine <b>enemy character</b> in "
                     "wartime, even for a company incorporated in Britain",
           "<b>原则</b>：战时可揭开面纱以决定敌方性质，即使在英国注册的公司")
)

B["v14"] = (
    lead("v14", 0, "<b>Exam answer skeleton</b> — three steps for any veil question",
         "<b>答题骨架</b>：任何面纱题的三步", red=True)
    + step("v14", 1, "①", "<b>State the principle</b> — separate legal entity · s.20 · "
                           "<i>Salomon v Salomon</i> [1897]",
           "<b>陈述原则</b>：独立法人格 · 第20条 · 所罗门案")
    + step("v14", 2, "②", "<b>Apply the statute</b> — ss.131–133 · s.540(1) · ss.539(3)+540(2) · "
                           "EPF s.46 · SOCSO s.108A",
           "<b>适用法条</b>：第131–133条 · 第540(1)条 · 第539(3)+540(2)条 · 公积金第46条 · 社会保险第108A条")
    + step("v14", 3, "③", "<b>Cite the case</b> — ① fraud: <i>Lim Kar Bee</i>, <i>Bugle Press</i> · "
                           "② evasion: <i>Jones</i>, <i>Gilford</i> · ③ group: <i>People's Insurance</i> "
                           "(rule), <i>DHN</i>, <i>Jaya Puri</i> (exceptions) · ④ enemy: <i>Daimler</i>",
           "<b>引用案例</b>：① 欺诈 · ② 规避 · ③ 集团（规则与例外）· ④ 敌方性质")
    + row("v14", 4, "Write it as <b>facts → issue → held → principle</b>",
          "按事实 → 争点 → 判决 → 原则书写")
    + bs.el("div", bi("The company is the rule · the veil is the exception",
                      "公司是原则，面纱是例外"),
            "v14", SC["v14"]["_anchors"][5], off=-0.3, kind="pop", dur=0.5,
            cls="final-stamp", track=True)
)

# ---------------------------------------------------------------------------
ORDER = [s["id"] for s in bs.scenes]
html = "".join(bs.scene(sid, B[sid]) for sid in ORDER)

missing = [sid for sid in ORDER if sid not in B]
assert not missing, f"boards missing content: {missing}"

warnings = bs.validate_all(html)
open(os.path.join(HERE, "boards.html"), "w", encoding="utf-8").write(html)
print(f"boards.html written — {len(ORDER)} boards")
for w in warnings:
    print("WARN:", w)
if not warnings:
    print("no tight-spacing warnings")
