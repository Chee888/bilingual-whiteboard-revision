# -*- coding: utf-8 -*-
"""Topic 3 - Lifting the Corporate Veil (14 boards, ~22 min cut).
All 9 statutory provisions narrated. Lai Fee, Lembaga KWSP, Bugle Press, People's Insurance =
ONE-LINE on-screen cases. Lim Kar Bee, Jones, Gilford, DHN, Jaya Puri, Daimler = narrated.
"""

SCENES = [
{
  "id": "v1", "group": "VEIL", "chip": "揭开", "pill": "18 · Concept", "hot": True,
  "head_en": "Lifting the Corporate Veil",
  "head_zh": "揭开公司面纱：概念与两条路径",
  "parts": [
    "Lifting the corporate veil 揭开公司面纱, also piercing the veil. In exceptional circumstances the court may ignore separate legal entity and make the company's members personally liable for debts incurred in the company's name. That is lifting the veil of incorporation. Direction 方向: separate legal entity is the rule, lifting the veil is the exception. Two routes 两条路径: statutory exceptions 法定例外 written into statute, and judicial exceptions 司法例外 developed by case law.",
  ],
  "_anchors": [
    "In exceptional circumstances the court may ignore separate legal entity",
    "That is lifting the veil of incorporation", "separate legal entity is the rule",
    "statutory exceptions 法定例外", "judicial exceptions 司法例外",
  ],
  "cues": [
    ["In exceptional circumstances the court may ignore separate legal entity", "Exceptional cases → the court ignores separate legal entity", "例外情况：法院忽略独立法人格"],
    ["That is lifting the veil of incorporation", "Rule = separate entity · Exception = lifting the veil", "原则是独立法人格，例外是揭开面纱"],
    ["statutory exceptions 法定例外", "Route 1 statutory · Route 2 judicial case law", "路径一法定 · 路径二司法判例"],
  ],
},
{
  "id": "v2", "group": "VEIL", "chip": "法定5", "pill": "19 · Statutory map", "hot": True,
  "head_en": "Statutory Exceptions · 5 Routes",
  "head_zh": "法定例外：五条通道",
  "parts": [
    "Statutory exceptions 法定例外: in situations provided by statute, the individuals behind a company may be held personally liable despite separate legal personality. Five routes 五条. One, distribution of dividends out of the company's profits 从利润分派股息. Two, fraudulent trading 欺诈性交易. Three, liability for debts 债务责任. Four, default in E P F contributions 拖欠公积金. Five, default in S O C S O contributions 拖欠社会保险. Note 注意: these are statutory liability mechanisms, not judicial veil lifting.",
  ],
  "_anchors": [
    "Statutory exceptions 法定例外", "distribution of dividends out of the company's profits",
    "fraudulent trading 欺诈性交易", "liability for debts 债务责任",
    "default in E P F contributions", "default in S O C S O contributions",
    "these are statutory liability mechanisms",
  ],
  "cues": [
    ["Statutory exceptions 法定例外", "Statute can impose personal liability despite separate personality", "法条可在独立人格下课以个人责任"],
    ["distribution of dividends out of the company's profits", "1 dividends · 2 fraudulent trading · 3 debts", "一 股息 · 二 欺诈交易 · 三 债务"],
    ["default in E P F contributions", "4 EPF · 5 SOCSO · statutory, not judicial lifting", "四 公积金 · 五 社会保险"],
  ],
},
{
  "id": "v3", "group": "VEIL", "chip": "股息", "pill": "20 · Dividends", "hot": True,
  "head_en": "Unlawful Dividends ss.131–133",
  "head_zh": "非法股息与分派：第131至133条",
  "parts": [
    "Route one, unlawful dividends and distributions, Companies Act 2016, Sections 131 to 133. Under Section 131(1), distributions may be made only out of available profits and where the company is solvent. Section 132 requires the directors' authorisation and their assessment of solvency. Section 133(2): a director or manager who wilfully pays an unlawful dividend, knowing it is not from profits, may be liable to the company for the improper excess. Example 例子: available profits one hundred thousand ringgit, but dividends of one hundred and fifty thousand are paid, so the excess fifty thousand is unlawful. Important 重要: Section 133 governs recovery, not liability for all company debts.",
  ],
  "_anchors": [
    "Under Section 131(1)", "Section 132 requires", "Section 133(2)",
    "available profits one hundred thousand ringgit",
    "dividends of one hundred and fifty thousand are paid", "the excess fifty thousand",
    "Section 133 governs recovery",
  ],
  "cues": [
    ["Under Section 131(1)", "s.131(1): only out of available profits, and only if solvent", "第131(1)条：仅可用利润且具偿债力"],
    ["Section 133(2)", "s.132 authorisation · s.133(2) wilful unlawful dividend", "第132条授权 · 第133(2)条故意非法股息"],
    ["the excess fifty thousand", "RM100,000 profits − RM150,000 paid = RM50,000 unlawful", "利润十万，付十五万，超额五万"],
    ["Section 133 governs recovery", "s.133 = recovery, not liability for all debts", "第133条管追回，非全部债务"],
  ],
},
{
  "id": "v4", "group": "VEIL", "chip": "欺诈交易", "pill": "21 · s.540(1)", "hot": True,
  "head_en": "Fraudulent Trading · s.540(1)",
  "head_zh": "欺诈性交易：第540(1)条 + Lai Fee 案",
  "parts": [
    "Route two, fraudulent trading, Section 540(1). Where a company carries on business with intent to defraud creditors, or for a fraudulent purpose, the court may declare a person who knowingly participated personally liable for all or some of the company's debts. Illustration 说明: knowingly continuing fraudulent sales while deliberately deceiving suppliers about payment. Evidence of fraudulent intent and knowing participation is required; business failure alone is not fraudulent trading. Malaysian case 大马案例: Lai Fee v Wong Yu Vee, 2023, 3 M L J 503, where the Federal Court inferred fraudulent intent from the circumstances and held the directors personally liable.",
  ],
  "_anchors": [
    "Route two, fraudulent trading, Section 540(1)", "Illustration 说明",
    "Evidence of fraudulent intent and knowing participation is required",
    "business failure alone is not fraudulent trading", "Lai Fee v Wong Yu Vee",
  ],
  "cues": [
    ["Route two, fraudulent trading, Section 540(1)", "s.540(1): business carried on with intent to defraud creditors", "第540(1)条：意图欺诈债权人经营"],
    ["Illustration 说明", "Knowingly continues fraudulent sales · deceives suppliers", "明知持续欺诈销售并欺骗供应商"],
    ["business failure alone is not fraudulent trading", "Business failure alone ≠ fraudulent trading", "单纯生意失败不等于欺诈交易"],
    ["Lai Fee v Wong Yu Vee", "Lai Fee [2023] 3 MLJ 503: intent inferred · directors liable", "Lai Fee 案：意图可推断，董事负责"],
  ],
},
{
  "id": "v5", "group": "VEIL", "chip": "举债", "pill": "22 · s.539(3)", "hot": True,
  "head_en": "Debts · ss.539(3) & 540(2)",
  "head_zh": "无偿付预期而举债：第539(3)与540(2)条",
  "parts": [
    "Route three, contracting debts without reasonable expectation of payment. Section 539(3): an officer who knowingly contracts a debt, without reasonable or probable grounds to expect that the company can pay it, taking its existing liabilities into account, commits an offence. For example, contracting a debt while the company is being wound up. Section 540(2): following a conviction under Section 539(3), the court may declare that person personally responsible for the whole or part of that debt. Two steps 两步: conviction first, then declaration. Key distinction 关键区别: Section 539(3) is no reasonable expectation of repayment; fraudulent trading is an intention to defraud. Mere insolvency is not enough.",
  ],
  "_anchors": [
    "Route three, contracting debts without reasonable expectation of payment", "Section 539(3)",
    "contracting a debt while the company is being wound up", "Section 540(2)",
    "Two steps 两步", "Key distinction 关键区别", "Mere insolvency is not enough",
  ],
  "cues": [
    ["Section 539(3)", "s.539(3): an officer knowingly contracts a debt = an offence", "第539(3)条：明知举债即属犯罪"],
    ["Section 540(2)", "s.540(2): after conviction → personally responsible", "第540(2)条：定罪后宣告个人责任"],
    ["Key distinction 关键区别", "No expectation of repayment ≠ an intention to defraud", "无偿付预期 ≠ 欺诈意图"],
  ],
},
{
  "id": "v6", "group": "VEIL", "chip": "EPF", "pill": "23 · EPF/SOCSO", "hot": True,
  "head_en": "EPF s.46 & SOCSO s.108A",
  "head_zh": "拖欠公积金与社会保险：连带责任",
  "parts": [
    "Route four, default in E P F contributions. Employees Provident Fund Act 1991, Section 46: directors, including those in office while the contributions were payable, can be jointly and severally liable with the company for unpaid contributions. E P F may claim from the company or from a liable director personally. Route five, default in S O C S O contributions: Section 108A of the Employees Social Security Act 1969 makes the company and covered directors jointly and severally liable for unpaid contributions and interest. Jointly and severally 连带责任: each may be required to pay the full sum, but the same debt cannot be recovered twice. Malaysian case 大马案例: Lembaga K W S P v Edwin Cassian, Federal Court 2021, holding that Section 46 itself imposes joint and several liability.",
  ],
  "_anchors": [
    "Route four, default in E P F contributions", "Section 46", "Route five",
    "Section 108A", "Jointly and severally 连带责任", "Lembaga K W S P v Edwin Cassian",
  ],
  "cues": [
    ["Section 46", "EPF Act 1991 s.46: directors jointly and severally liable", "公积金法令第46条：董事连带责任"],
    ["Section 108A", "SOCSO Act 1969 s.108A: unpaid contributions plus interest", "社会保险法令第108A条：欠款加利息"],
    ["Jointly and severally 连带责任", "Each may pay the full sum · the same debt not recovered twice", "每方可被追全额，不重复追讨"],
    ["Lembaga K W S P v Edwin Cassian", "Lembaga KWSP (FC 2021): s.46 itself imposes joint liability", "联邦法院：第46条本身即课连带责任"],
  ],
},
{
  "id": "v7", "group": "VEIL", "chip": "司法4", "pill": "24 · Judicial map", "hot": True,
  "head_en": "Judicial Exceptions · 4 Heads",
  "head_zh": "司法例外：四种情形 + Lim Kar Bee + Bugle Press",
  "parts": [
    "Judicial exceptions 司法例外: the court will lift the veil where there has been serious misconduct. Four heads 四类. One, fraud or improper purpose 欺诈或不当目的. Two, avoidance of contractual obligations and sham companies 规避合同义务与空壳公司. Three, group of companies 集团公司. Four, public policy or enemy character 公共政策或敌方性质. Head one in principle: where a company is used as a device to perpetrate fraud or achieve an illegal purpose, the court may look beyond its separate legal personality. Malaysian authority 权威: Lim Kar Bee v Duofortis Properties, 1992, where the Supreme Court held that courts have a discretion to lift the veil to discover an illegal or improper purpose. English case: Re Bugle Press, 1961, where a new company was formed as a device to force minority shareholder T to sell, and the compulsory acquisition was refused.",
  ],
  "_anchors": [
    "Judicial exceptions 司法例外", "fraud or improper purpose 欺诈或不当目的",
    "avoidance of contractual obligations and sham companies", "group of companies 集团公司",
    "public policy or enemy character", "a device to perpetrate fraud",
    "Lim Kar Bee v Duofortis Properties", "Re Bugle Press",
  ],
  "cues": [
    ["Judicial exceptions 司法例外", "4 heads: fraud · evasion · group · public policy", "四类：欺诈、规避、集团、公共政策"],
    ["a device to perpetrate fraud", "Company used as a device → the court looks beyond", "公司被用作工具 → 法院越过人格"],
    ["Lim Kar Bee v Duofortis Properties", "Lim Kar Bee (1992): discretion to lift the veil", "Lim Kar Bee 案：有揭开面纱的酌情权"],
    ["Re Bugle Press", "Re Bugle Press: new company a device → acquisition refused", "号角出版社案：新公司是工具，收购被拒"],
  ],
},
{
  "id": "v8", "group": "VEIL", "chip": "Jones", "pill": "25 · Jones v Lipman", "hot": True,
  "head_en": "Avoiding Obligations · Jones",
  "head_zh": "规避合同义务：三步模式 + Jones v Lipman",
  "parts": [
    "Head two, avoidance of contractual obligations and sham companies. A court may look beyond separate legal personality where the company is used as a device to evade an existing contractual obligation. Pattern 模式三步: an existing obligation binds the individual; a company is interposed to distance him from it; and the court intervenes so the corporate form cannot frustrate enforcement. Jones v Lipman, 1962. Facts 事实: Mr Lipman agreed to sell his house to Mr Jones, then incorporated a company and transferred the house to it. Jones sought specific performance against both, and the company argued it was not a party to the original contract. Held 判决: the company was a device to avoid the sale agreement, and specific performance was ordered against both. Principle 原则: a company cannot be used as a sham to evade an existing contractual obligation.",
  ],
  "_anchors": [
    "Head two, avoidance of contractual obligations", "Pattern 模式三步",
    "a company is interposed", "Jones v Lipman, 1962",
    "Mr Lipman agreed to sell his house", "the company argued it was not a party",
    "Held 判决", "Principle 原则",
  ],
  "cues": [
    ["Head two, avoidance of contractual obligations", "Company used as a device to evade an existing obligation", "公司被用作规避既有义务的工具"],
    ["Pattern 模式三步", "3 steps: obligation → company interposed → court intervenes", "三步：义务 → 插入公司 → 法院介入"],
    ["Mr Lipman agreed to sell his house", "Agreed to sell → formed a company → transferred the house", "同意卖房 → 设公司 → 转让房屋"],
    ["Principle 原则", "A company cannot be a sham to evade an obligation", "公司不得作为空壳规避义务"],
  ],
},
{
  "id": "v9", "group": "VEIL", "chip": "Gilford", "pill": "26 · Gilford v Horne", "hot": True,
  "head_en": "Gilford Motor v Horne [1933]",
  "head_zh": "吉尔福德汽车诉霍恩案：禁止招揽",
  "parts": [
    "Gilford Motor Company Limited v Horne, 1933, on non solicitation 禁止招揽. Facts 事实: Mr Horne's employment contract prohibited him from soliciting his former employer's customers. After leaving Gilford Motor he established J M Horne and Company Limited, which was used to approach those customers despite the restriction, and Gilford Motor sought an injunction. Held 判决: the court treated the company as a cloak used to circumvent the contractual restriction and granted the injunction. Principle 原则: corporate personality cannot be used to circumvent a binding restrictive covenant.",
  ],
  "_anchors": [
    "on non solicitation 禁止招揽", "Mr Horne's employment contract prohibited him",
    "he established J M Horne and Company Limited", "Gilford Motor sought an injunction",
    "Held 判决", "Principle 原则",
  ],
  "cues": [
    ["Mr Horne's employment contract prohibited him", "The contract barred soliciting the former employer's customers", "合同禁止招揽前雇主客户"],
    ["he established J M Horne and Company Limited", "Formed J.M. Horne & Co Ltd to approach them anyway", "另设公司照样接触客户"],
    ["Principle 原则", "The company was a cloak; the injunction was granted", "公司只是外衣，法院发出禁令"],
  ],
},
{
  "id": "v10", "group": "VEIL", "chip": "集团", "pill": "27 · Group rule", "hot": True,
  "head_en": "Group of Companies · The Rule",
  "head_zh": "集团公司：一般规则与 People's Insurance",
  "parts": [
    "Head three, group of companies. General rule 一般规则: companies in the same group remain separate legal persons. A parent and its subsidiary are distinct legal entities, even where the parent owns all the shares. Malaysian authority 权威: People's Insurance (M) Sdn Bhd v People's Insurance Co Ltd, 1986, 1 M L J 68, where the court affirmed that the holding company and the subsidiary were separate, and the subsidiary's board resolution did not bind the parent. Teaching point 要点: common ownership or management alone does not merge two companies; D H N and Hotel Jaya Puri are the exceptions.",
  ],
  "_anchors": [
    "Head three, group of companies", "companies in the same group remain separate legal persons",
    "A parent and its subsidiary are distinct legal entities", "People's Insurance (M) Sdn Bhd",
    "the subsidiary's board resolution did not bind the parent", "Teaching point 要点",
  ],
  "cues": [
    ["companies in the same group remain separate legal persons", "Group companies remain separate legal persons", "集团内公司仍是分开主体"],
    ["People's Insurance (M) Sdn Bhd", "People's Insurance [1986] 1 MLJ 68", "一九八六年第一册第六十八页"],
    ["Teaching point 要点", "Common ownership or management alone does not merge two companies", "共同持股或管理本身不合并两间公司"],
  ],
},
{
  "id": "v11", "group": "VEIL", "chip": "DHN", "pill": "28 · DHN", "hot": True,
  "head_en": "DHN v Tower Hamlets [1976]",
  "head_zh": "DHN 案：单一经济实体例外",
  "parts": [
    "D H N Food Distributors Limited v Tower Hamlets, 1976. Facts 事实: D H N ran a grocery business on land owned by its wholly owned subsidiary Bronze Investments Limited, while another subsidiary, D H N Food Transport, owned the vehicles. The local authority compulsorily acquired the land, forcing D H N to close. The problem 问题: Bronze was compensated for the land, but D H N was refused compensation for business disturbance because it did not legally own the land. Held 判决: the Court of Appeal treated the three companies as a single economic entity, given common ownership and control and one integrated business, so D H N was entitled to compensation. Principle 原则: a court may treat group companies as a single economic entity where the circumstances justify it. Note 注意: this broad approach was later restricted, in Woolfson and Adams v Cape Industries.",
  ],
  "_anchors": [
    "D H N ran a grocery business", "another subsidiary, D H N Food Transport",
    "The local authority compulsorily acquired the land", "The problem 问题",
    "Held 判决", "Principle 原则", "this broad approach was later restricted",
  ],
  "cues": [
    ["D H N ran a grocery business", "DHN traded on land owned by its subsidiary Bronze", "DHN 在子公司 Bronze 的土地上营业"],
    ["The local authority compulsorily acquired the land", "Compulsory acquisition forced DHN to close", "强制征收迫使 DHN 停业"],
    ["Held 判决", "Court of Appeal: three companies = a single economic entity", "上诉法院：三公司为单一经济实体"],
    ["this broad approach was later restricted", "Later restricted: Woolfson · Adams v Cape Industries", "后被限缩：Woolfson、Adams 案"],
  ],
},
{
  "id": "v12", "group": "VEIL", "chip": "Jaya Puri", "pill": "29 · Jaya Puri", "hot": True,
  "head_en": "Hotel Jaya Puri Bhd [1980]",
  "head_zh": "马来西亚集团例外：Hotel Jaya Puri 案",
  "parts": [
    "Hotel Jaya Puri Bhd v National Union of Hotel, Bar and Restaurant Workers, 1980, 1 M L J 109. Facts 事实: the hotel owned a restaurant subsidiary operating on its premises. When the restaurant closed because of losses, its employees lost their jobs. The Industrial Court ordered the hotel to pay compensation, and the hotel challenged the award. Held 判决: the hotel and the Jaya Puri Chinese Garden restaurant, a wholly owned subsidiary with the same managing director, were functionally one, and were treated as a single entity, so their separate legal personalities were ignored. Significance 意义: a court may examine the commercial reality of a corporate group rather than rely only on separate legal identities; not every parent and subsidiary is automatically one entity.",
  ],
  "_anchors": [
    "the hotel owned a restaurant subsidiary", "When the restaurant closed because of losses",
    "The Industrial Court ordered the hotel to pay compensation", "Held 判决",
    "were functionally one", "Significance 意义",
  ],
  "cues": [
    ["the hotel owned a restaurant subsidiary", "The restaurant subsidiary closed at a loss · staff lost jobs", "餐厅子公司亏损关闭，员工失业"],
    ["Held 判决", "Same managing director → functionally one → a single entity", "同一董事总经理 → 功能一体"],
    ["Significance 意义", "The court may examine the commercial reality of the group", "法院可审视集团的商业实态"],
  ],
},
{
  "id": "v13", "group": "VEIL", "chip": "Daimler", "pill": "30 · Daimler", "hot": True,
  "head_en": "Enemy Character · Daimler",
  "head_zh": "第四类：公共政策与敌方性质",
  "parts": [
    "Head four, public policy or enemy character. The court may lift the veil if public policy demands it. A company assumes an enemy character if the persons in control of its affairs are residents of an enemy country; during wartime a court may examine who actually controls a company, despite its incorporation in that country. Daimler Company Limited v Continental Tyre and Rubber Company Great Britain Limited, 1916, 2 A C 307. Facts 事实: Continental Tyre was registered in England but controlled by German shareholders and directors. During the First World War it sued Daimler, a British company, for the price of tyres supplied, and Daimler argued that paying it would be unlawful because Germany was the enemy. Held 判决: the lawsuit was not properly authorised and could not proceed. Principle 原则: the veil may be lifted to determine enemy character during wartime, even for a company incorporated in Britain.",
  ],
  "_anchors": [
    "Head four, public policy or enemy character", "A company assumes an enemy character",
    "during wartime a court may examine who actually controls", "Daimler Company Limited",
    "Continental Tyre was registered in England", "Held 判决", "Principle 原则",
  ],
  "cues": [
    ["A company assumes an enemy character", "Enemy character if the controllers reside in an enemy country", "控制人居住敌国即具敌方性质"],
    ["Daimler Company Limited", "Daimler v Continental Tyre [1916] 2 AC 307", "一九一六年第二册第三百零七页"],
    ["Continental Tyre was registered in England", "Registered in England but controlled by Germans", "英国注册，却由德国人控制"],
    ["Principle 原则", "The veil may be lifted to test enemy character in wartime", "战时可揭开面纱审查敌方性质"],
  ],
},
{
  "id": "v14", "group": "VEIL", "chip": "骨架", "pill": "31 · Exam skeleton", "hot": True,
  "head_en": "Exam Answer Skeleton",
  "head_zh": "答题骨架：三步写完一条 veil 题",
  "parts": [
    "Exam skeleton 答题骨架三步. Step one, state the principle 陈述原则: separate legal entity, Section 20, Salomon v Salomon, 1897. Step two, apply the statute 适用法条: Sections 131 to 133 unlawful dividends; Section 540(1) fraudulent trading; Sections 539(3) plus 540(2) contracting debts; E P F Act Section 46; S O C S O Act Section 108A. Step three, cite the case 引用案例: fraud or improper purpose, Lim Kar Bee and Re Bugle Press; avoidance of obligations and sham companies, Jones v Lipman and Gilford v Horne; group of companies, People's Insurance is the rule, D H N and Hotel Jaya Puri are the exceptions; public policy or enemy character, Daimler. Write facts, issue, held, principle. Remember: the company is the rule, the veil is the exception.",
  ],
  "_anchors": [
    "Exam skeleton 答题骨架三步", "Step one", "Step two", "Step three",
    "Write facts, issue, held, principle", "the company is the rule, the veil is the exception",
  ],
  "cues": [
    ["Exam skeleton 答题骨架三步", "3 steps: state the principle → apply the statute → cite the case", "三步：陈述原则 → 适用法条 → 引用案例"],
    ["Step two", "Statutory 5: ss.131-133 · s.540(1) · ss.539(3)+540(2) · EPF s.46 · SOCSO s.108A", "法定五条通道"],
    ["Step three", "Judicial 4: fraud · evasion · group · enemy character", "司法四类情形"],
    ["the company is the rule, the veil is the exception", "The company is the rule · the veil is the exception", "公司是原则，面纱是例外"],
  ],
},
]
