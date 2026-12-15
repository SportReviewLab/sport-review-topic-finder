"""Build site/data/lit.json: literature-based topic guidance from Ling & Yin (2026) and Zwack et al. (2025),
cross-checked against sport-anchored PubMed searches (lit_fetch.py, lit_picks.py). Paper content is summarised
in our own words (both papers are CC BY-NC-ND 4.0); no figures or tables are reproduced."""
import json
from eu import esummary
from lit_defs import ITEMS
from lit_picks_defs import PICKS

RES = '2026-12-13'
RAW = json.load(open('cache/lit_raw.json'))
PK = json.load(open('cache/lit_picks_raw.json'))
J = json.load(open('../data/journals.json'))
TOP = json.load(open('../data/topics.json'))
JA = {j['abbr']: j['id'] for j in J}
JID = {j['id'] for j in J}
YEARS = list(range(2016, 2026))
TOT = dict(zip(TOP['totYears'], TOP['TOT']))
BASE_G = round(sum(TOT[y] for y in range(2021, 2026)) / sum(TOT[y] for y in range(2016, 2021)), 2)

# ---------- references: titles, journals, years and DOIs come from PubMed ----------
ZH = {
 '43151213': '预测运动损伤的人工智能模型的落地就绪度：系统综述与元研究审计',
 '43094659': '集体项目多模态负荷-反应建模中的可信 AI：范围综述与全文验证审计',
 '43178162': '运动员机器学习损伤预测模型：预测性能与损伤相关结局的系统综述',
 '43137929': '大语言模型给出的治疗性运动建议与方案的准确性和安全性：系统综述',
 '43129713': '大语言模型生成的运动处方与训练计划：内容评价与实施证据的系统综述',
 '35689749': '我们对预测运动损伤有多大把握？现有运动肌骨损伤预测模型方法学与性能的系统综述',
 '41747825': '骨科运动医学中机器学习与逻辑回归的比较受方法学异质性干扰：系统综述',
 '40316133': '人工智能在体育中的伦理影响：系统性范围综述',
 '36242762': '用于跑步步态分析的可穿戴设备：系统综述',
 '35759130': '惯性测量单元测量跑步下肢运动学的效度与信度：系统综述与 Meta 分析',
 '39997986': '跑步变异性与损伤易感性的关系：范围综述',
 '33560776': '精英运动员妊娠后的健康结局：系统综述与 Meta 分析',
 '41801540': '精英与次精英运动员与妊娠：孕前、围产期与产后的训练、表现、健康与心理',
 '40853526': '开启母亲之路：足球运动员产后重返赛场的考量',
 '42072980': '衰老对女性大师级运动员耐力表现决定因素的影响：范围综述',
 '42366521': '全生命周期的女性运动员：临床考量与全面运动医学保健的呼吁',
 '42554117': '积极运动的绝经后女性的肌腱病：简要综述',
 '42521459': '是时候行动了：为什么绝经应成为运动与锻炼医学的优先议题（述评）',
 '41406071': '女性耐力运动员绝经症状的发生频率及其对训练与表现的感知影响',
 '31097461': '残奥运动员的心理健康症状与障碍：叙述性综述',
 '41207724': '适应性运动与残疾人运动员的心理健康',
 '39336037': '肢体残疾青少年运动员的心理幸福感：系统综述',
 '43105456': '残疾运动员的心理健康服务：叙述性综述',
 '42211805': '精英残奥与奥运运动员心理健康症状的患病率（SMHAT-1 队列）',
 '42580854': '精英运动员心理健康：国际奥委会共识声明（2026）',
 '42278988': '骨科与创伤中的数字孪生：概念、新证据与临床转化障碍',
 '42643759': '运动科学中的数字孪生：用于提升表现、预防损伤与康复的应用（叙述性综述）',
 '41200887': '卒中康复中的数字孪生：范围综述',
 '41565752': '月经周期对肌肉损伤的影响：系统综述与 Meta 分析',
 '41989514': '女性运动员尿失禁：运动相关因素的伞状综述与 Meta 分析',
 '38363715': '残疾人运动员的运动相关脑震荡：发生率、评估与管理的范围综述',
 '43083346': '轮椅橄榄球、轮椅篮球、坐式排球与盲人门球脑震荡指南的范围综述',
 '42203537': '等长训练治疗肌腱病：系统文献综述',
 '42240930': '体育相关职业的倦怠综合征：近期证据的 Meta 分析',
 '41181671': '精英教练员心理困扰的系统综述',
 '42358080': '运动相关脑震荡的物理治疗：网状 Meta 分析与系统综述',
 '42607816': '"运动零食"对身体活动不足成人神经肌肉表现的影响：系统综述与 Meta 分析',
 '41706728': '评估长期速度控制抗阻训练效果的系统综述的批判性评价',
 '43099729': 'HIIT 对儿童青少年认知功能的影响：三水平 Meta 分析',
 '43094601': 'ACL 重建后重返运动心理准备度的性别差异：系统综述与 Meta 分析',
 '42252835': 'ACL 重建后重返运动是否存在性别差异？系统综述与探索性 Meta 分析',
 '42614315': 'ACL 重建术后血流限制训练的最佳证据总结',
 '42377343': 'AI 在 MRI 诊断 ACL 撕裂中的准确性与放射科医生相当：系统综述与 Meta 分析',
 '42531926': '预测运动员 ACL 损伤风险：基于机器学习模型的系统综述',
 '39167371': '评估 GFAP 与 UCH-L1 的观察性研究的系统综述与 Meta 分析',
 '41737590': '运动相关脑震荡急性期症状、认知与血液标志物变化轨迹的梳理',
 '38128709': '运动员心理健康求助：求助率、障碍与促进因素的系统综述与 Meta 分析',
 '35590425': '提高运动员、教练、裁判和家长心理健康意识干预的更新版系统综述',
 '35930061': '场地项目女性运动员腘绳肌损伤的发生率与严重程度：前瞻性研究的系统综述与 Meta 分析',
 '42815516': '机器学习利用 IMU 测量地面反作用力波形的应用：系统综述',
 '42076611': '用机器学习估计跑步地面反作用力：现有做法的范围综述',
 '35408121': '基于惯性动作捕捉的可穿戴系统估计关节动力学：系统综述',
 '42591395': '运动医学中的生成式 AI 与大语言模型：应用、准确性与伦理影响的范围综述',
 '31606452': '测量轮椅使用者身体活动的工具：测量属性的系统综述',
 '37849605': '健身手表测量轮椅推动次数的准确性：系统综述',
 '39409401': '轮椅运动中传感器技术的应用：系统综述',
 '42965733': '从信号到生物学意义：体育外部训练负荷指标结构效度证据的系统综述',
 # reporting guidelines and method papers
 '38626948': 'TRIPOD+AI 声明：使用回归或机器学习的临床预测模型报告指南（更新版）',
 '40127903': 'PROBAST+AI：使用回归或机器学习的预测模型的质量、偏倚风险与适用性评价工具（更新版）',
 '38809149': '医学影像人工智能核查清单（CLAIM）：2024 年更新',
 '32908283': '涉及人工智能干预的临床试验报告指南：CONSORT-AI 扩展',
 '32908284': '涉及人工智能干预的临床试验方案指南：SPIRIT-AI 扩展',
 '35585198': '人工智能驱动的决策支持系统早期临床评价报告指南：DECIDE-AI',
 '39779929': '使用大语言模型的研究报告指南：TRIPOD-LLM',
 '34625401': '在运动医学、肌骨康复与运动科学领域实施 PRISMA 2020 的 27 个条目：PERSiST 指南',
 '30178033': 'PRISMA 范围综述扩展版（PRISMA-ScR）：清单与说明',
 '23420236': '预后因素研究的偏倚评价（QUIPS）',
 '41091341': '运动与锻炼医学期刊研究的演变：全球趋势的定量分析',
}
meta = {s['p']: s for s in esummary(list(ZH))}
missing = [p for p in ZH if p not in meta]
assert not missing, missing


def ref(p):
    s = meta[p]
    return [p, s['dt'][:4], s['ja'], s['t'].rstrip('.'), ZH[p], s['doi']]


def jlist(abbrs, k=None, n=8):
    ids = [JA[a] for a in abbrs if a in JA]
    if k and k in PK:
        extra = [i for i, c in sorted(PK[k]['jc'].items(), key=lambda x: -x[1]) if i in JID and i not in ids]
        ids += extra[:3]
    return ids[:n]


def m(k):
    r = PK[k]
    return {x: r.get(x) for x in ('srAll', 'sr3', 'p5', 'pp', 'rct', 'lastSR', 'since', 'rev5')}


def case(k, **kw):
    d = PICKS[k]
    out = dict(id=k, topic=d['topic'], design=d['design'], blocks=d['blocks'], m=m(k))
    out.update(kw)
    out['titles'] = [t[0] for t in kw.get('tt', [])]
    out['titlesZh'] = [t[1] for t in kw.get('tt', [])]
    out.pop('tt', None)
    return out

# ---------- the two papers ----------
PAPERS = [
 dict(id='L', cite='Ling X, Yin H. Discover Artificial Intelligence 2026;6:1887', doi='10.1007/s44163-026-02772-1', pmid='',
      title='Artificial intelligence in sports medicine: a bibliometric analysis of a Web of Science Core Collection corpus (2019–2026)',
      titleZh='运动医学中的人工智能：基于 Web of Science 核心合集文献（2019–2026）的文献计量分析',
      scope=['Web of Science 核心合集；284 篇运动医学/运动损伤 × 人工智能的英文论文与综述（2019 年至 2026 年 10 月）。',
             'Web of Science Core Collection; 284 English articles and reviews on AI in sports medicine or sports injury (2019 to October 2026).'],
      facts=[['年发文量从 2019 年的 5 篇增至 2025 年的 81 篇，估计年增长约 49%。', 'Annual output rose from 5 papers (2019) to 81 (2025), an estimated growth of about 49% a year.'],
             ['去掉检索词后，最常见的作者关键词是可穿戴传感器（20 篇）、损伤预防（12）、损伤预测（12）、前交叉韧带（10）和生物力学（8）。', 'After removing the search terms, the most frequent author keywords were wearable sensors (20 papers), injury prevention (12), injury prediction (12), anterior cruciate ligament (10) and biomechanics (8).'],
             ['作者把文献归纳为几条主线：损伤风险建模与可解释算法、可穿戴/负荷监测与活动识别、骨科与影像 AI，以及刚起步的生成式 AI/大语言模型；关键词网络太稀疏，没有形成稳定的聚类。', 'The authors describe several strands: injury-risk modelling and explainable algorithms, wearable/load monitoring and activity recognition, orthopaedic and imaging AI, and early generative-AI/LLM work; the keyword network was too sparse to form stable clusters.'],
             ['计算机视觉只有 16 篇、大语言模型 28 篇、数字孪生仅 3 篇，属于很小的分支。', 'Computer vision (16 papers), large language models (28) and digital twins (3) are small branches.'],
             ['中国发文量第一，美国的合作强度最高：多国合作论文占美国发文的 46.8%，占中国的 23.3%。', 'China ranked first in output, while the USA had the strongest collaboration links: multi-country papers were 46.8% of US output and 23.3% of China\'s.'],
             ['作者的核心判断：技术产出增长很快，但外部验证、时间验证、前瞻性临床评价和有临床意义的结局仍然缺乏；大语言模型用于运动处方的证据还不足以在无人监督下使用。', 'Their core judgement: technical output is growing fast, but external and temporal validation, prospective clinical evaluation and clinically meaningful outcomes are lacking; evidence for unsupervised LLM exercise prescription is insufficient.']],
      limits=['只检索 WoS 英文文献，检索锚点偏运动医学/损伤，工程和运动表现方向（如 Sensors、IEEE Access 上的研究）可能被低估。', 'WoS and English only; the sports-medicine/injury anchor probably under-represents engineering and performance research (e.g. in Sensors or IEEE Access).'],
      means=[['"AI 损伤预测"的综述已经饱和：我们在 PubMed 查到 2024–26 年已有 18 篇系统综述/Meta 分析，论文建议的"验证"角度也在 2026 年 11 月被元研究审计写过。真正的空白在原始研究：用自己的运动员数据对已发表模型做外部验证。', 'Reviews of AI injury prediction are saturated: we found 18 systematic reviews or meta-analyses in 2024–26, and the validation angle the paper recommends was taken by a meta-research audit in November 2026. The real gap is primary research: externally validate a published model in your own athletes.'],
             ['可穿戴传感是最大的一支，但宽泛题目已写满；更窄的现场问题还有空间，例如"可穿戴设备测得的跑步生物力学与跑步损伤"。', 'Wearable sensing is the largest strand, but broad topics are taken; narrower field questions remain, e.g. wearable-measured running biomechanics and running injuries.'],
             ['小分支（数字孪生、计算机视觉反馈）还处在早期，适合做范围综述，但要先确认概念定义和证据量。', 'Small branches (digital twins, computer-vision feedback) are early; scoping reviews fit, after checking definitions and evidence volume.'],
             ['大语言模型方向更新极快：2026 年 12 月刚出现两篇 LLM 运动处方系统综述。动笔前一周内要再查一次，或者改做原始评价研究。', 'LLM topics move very fast: two systematic reviews of LLM exercise prescriptions appeared in December 2026. Re-check within a week of starting, or do an original evaluation study instead.']]),
 dict(id='Z', cite='Zwack CC, Haghani M, Benson AC. Sports Medicine – Open 2025;11:118', doi='10.1186/s40798-025-00839-4', pmid='41091341',
      title='Evolution of Research Published in Sports and Exercise Medicine Journals: A Quantitative Analysis of Global Trends',
      titleZh='运动与锻炼医学期刊研究的演变：全球趋势的定量分析',
      scope=['Web of Science；36 本运动与锻炼医学期刊截至 2022 年 11 月的 150,380 篇文献；文献共被引与关键词分析。',
             'Web of Science; 150,380 documents in 36 sports and exercise medicine journals up to November 2022; document co-citation and keyword analysis.'],
      facts=[['2000 年后发文量快速增长，2020 年达到约 9,000 篇的高峰。', 'Output grew rapidly after 2000 and peaked at about 9,000 documents in 2020.'],
             ['美国贡献了约 55% 的文献；中国虽然在其他学科很突出，但不是这批期刊的主要贡献国。', 'The USA contributed about 55% of documents; China, though prominent in other fields, was not a major contributor to these journals.'],
             ['共识别出 26 个研究流。持续活跃的有：间歇训练、腘绳肌损伤、身体活动、投掷类损伤、肌腱病、运动心理、前外侧韧带损伤与膝关节损伤。', 'It identified 26 research streams. Consistently active: interval training, hamstring injury, physical activity, throwing injury, tendinopathy, sport psychology, anterolateral ligament injury and knee injury.'],
             ['当前热点：身体活动测量、ACL 重建手术与术后、女性运动员、抗阻训练。', 'Current hot streams: measuring physical activity, ACL reconstruction surgery and the post-operative period, female athletes, resistance training.'],
             ['热度下降的：无氧能力、代谢、离心训练、过度训练、热应激。', 'Fading streams: anaerobic capacity, metabolism, eccentric exercise, overtraining, heat stress.'],
             ['脑震荡研究主要围绕共识声明增长；运动心理正从"提升表现"转向行为心理（如身体活动行为）；技术/数字健康在这批期刊中还没有形成独立研究流，作者预计会增长。', 'Concussion research grew around consensus statements; sport psychology is shifting from performance towards behavioural psychology (e.g. physical-activity behaviour); technology/digital health is not yet a standalone stream in these journals, and the authors expect it to grow.']],
      limits=['只覆盖 36 本顶级期刊、数据截至 2022 年，有时间滞后；"热点/降温"来自共被引，不等于综述数量的变化。', 'Only 36 top journals and data to 2022, so there is a time lag; "hot/fading" comes from co-citation, not from changes in the number of reviews.'],
      means=[['"热点"不等于还有写综述的空间：ACL 重建是热点，但 PubMed 已有 1,039 篇相关系统综述/Meta 分析，女性重返运动、心理准备度、血流限制训练等细分角度在 2025–26 年都已有人写。', 'Hot does not mean room for a review: ACL reconstruction is hot but has 1,039 systematic reviews or meta-analyses in PubMed, and sub-angles (sex differences in return to sport, psychological readiness, BFR) were covered in 2025–26.'],
             ['我们用 PubMed 综述数量复核（2021–25 年对比 2016–20 年，全部体育综述增长 {g} 倍）：女性运动员、抗阻训练、间歇训练和运动员心理健康增长更快，与论文一致；脑震荡、热应激、离心训练和过度训练低于平均；无氧能力与平均持平，按综述数量看并没有"降温"。'.replace('{g}', str(BASE_G)),
              'Our PubMed check (reviews in 2021–25 vs 2016–20; all sport reviews grew {g}×): female athletes, resistance training, interval training and athlete mental health grew faster, matching the paper; concussion, heat stress, eccentric training and overtraining lag behind; anaerobic capacity grew on par, so by review counts it has not faded.'.replace('{g}', str(BASE_G))],
             ['热门大方向里的空白多在"被忽视的人群"：残疾人运动员、绝经期/大师级女性运动员、产后运动员。', 'Gaps inside hot areas sit in under-served groups: para athletes, menopausal or masters female athletes, and postpartum athletes.'],
             ['中国作者在这批顶刊中占比低：投稿要靠方法学规范（PRISMA 2020/PERSiST、预注册）和国际合作来弥补。', 'Chinese authors are under-represented in these journals: compensate with rigorous methods (PRISMA 2020/PERSiST, registration) and international collaboration.']]),
]

BOTTOM = [
 ['优先写"热门大方向 × 被忽视人群/场景"，例如残疾人运动员心理健康、绝经期女性运动员、可穿戴设备测得的跑步损伤风险。', 'Prefer "hot area × under-served group or setting": para-athlete mental health, menopause in female athletes, wearable-measured running injury risk.'],
 ['AI 方向不要再写泛泛的"AI + 损伤预测"综述；要么切到小而新的应用（计算机视觉反馈、HRV/负荷疲劳预测），要么做外部验证的原始研究。', 'For AI, avoid another broad "AI + injury prediction" review; either cut to small new applications (computer-vision feedback, HRV/load-based fatigue prediction) or do an original external-validation study.'],
 ['论文里的"热点"大多已被综述写满（ACL 重建、抗阻训练、间歇训练）；"降温"方向也不一定没价值，但很难投高分期刊。', 'Most "hot" streams in the papers are already saturated with reviews (ACL reconstruction, resistance training, interval training); "fading" streams are not worthless but hard to place in top journals.'],
 ['每个题目都先点"实时复查"：这个领域几周内就可能出现同题综述（本页有好几个题目在 2026 年 11–12 月刚被写过）。', 'Click "Re-check live" for every topic first: same-question reviews can appear within weeks (several topics on this page were covered in November–December 2026).'],
]

# ---------- recommended picks ----------
PICK_OUT = [
 case('P1', level='g', src='L+Z', zh='可穿戴设备测得的跑步生物力学与跑步相关损伤', en='Wearable-measured running biomechanics and running-related injury',
      basis=['Ling & Yin：可穿戴传感器是 AI 运动医学文献的第一关键词；Zwack 等：身体活动测量是当前热点。两者交叉、落到具体的现场问题。', 'Ling & Yin: wearable sensors are the top keyword in AI sports-medicine papers; Zwack et al.: measuring physical activity is a hot stream. This sits where both meet, as a concrete field question.'],
      verdict=['可写、新颖：唯一相近的系统综述是 2023 年 Sports Med 的"跑步步态分析可穿戴设备"（讲测量方法，不讲损伤关联），此后又有约 33 篇原始研究；美军、大学田径和业余跑者的前瞻性研究已经出现。', 'Writable and novel: the only close systematic review is a 2023 Sports Medicine review of wearables for running gait analysis (measurement methods, not injury links); about 33 primary studies have appeared since, including prospective studies in soldiers, collegiate track athletes and recreational runners.'],
      type=['系统综述（预后因素），前瞻性研究足够时做 Meta 分析', 'Systematic review of prognostic factors, with meta-analysis if enough prospective studies'],
      tools='PRISMA 2020/PERSiST, QUIPS, GRADE (prognostic factors), PROSPERO',
      tt=[['Wearable-Measured Running Biomechanics and Running-Related Injury: A Systematic Review and Meta-Analysis of Prospective Studies', '可穿戴设备测得的跑步生物力学指标与跑步相关损伤：前瞻性研究的系统综述与 Meta 分析'],
          ['Tibial Acceleration, Cadence and Ground Contact Time Measured in the Field as Risk Factors for Running-Related Injury: A Systematic Review', '现场测得的胫骨加速度、步频与触地时间作为跑步相关损伤风险因素：系统综述']],
      refs=[ref('36242762'), ref('35759130'), ref('39997986')],
      journals=jlist(['Sports Med', 'Br J Sports Med', 'J Orthop Sports Phys Ther', 'Scand J Med Sci Sports', 'Sports Med Open', 'J Sci Med Sport', 'Med Sci Sports Exerc', 'Gait Posture', 'Sensors (Basel)'], 'P1')),
 case('P3', level='g', src='Z', zh='残疾人（残奥）运动员心理健康症状与障碍的患病率', en='Prevalence of mental health symptoms and disorders in para athletes',
      basis=['Zwack 等：运动心理正从"提升表现"转向行为心理与心理健康；运动员心理健康本身已很拥挤，空白在残疾人运动员。', 'Zwack et al.: sport psychology is shifting from performance towards behavioural psychology and mental health; athlete mental health is crowded, but para athletes are a gap.'],
      verdict=['可写、新颖：目前只有 2019 年 BJSM 的叙述性综述、2024 年青少年残疾运动员幸福感的系统综述和若干叙述性综述，还没有成年残疾人运动员患病率的系统综述/Meta 分析；近 5 年约 54 篇原始研究，包括 SMHAT-1 等标准化筛查队列。', 'Writable and novel: there is a 2019 BJSM narrative review, a 2024 systematic review of well-being in young athletes with physical disabilities and several narrative reviews, but no systematic review or meta-analysis of prevalence in adult para athletes; about 54 primary studies in 5 years, including standardised screening cohorts (SMHAT-1).'],
      type=['患病率系统综述与 Meta 分析（异质性大时改为不做合并的系统综述）', 'Systematic review and meta-analysis of prevalence (a narrative synthesis if heterogeneity is large)'],
      tools='PRISMA 2020/PERSiST, JBI prevalence checklist, GRADE, PROSPERO',
      tt=[['Prevalence of Mental Health Symptoms and Disorders in Para Athletes: A Systematic Review and Meta-Analysis', '残疾人运动员心理健康症状与障碍的患病率：系统综述与 Meta 分析'],
          ['Mental Health of Para Athletes Compared with Olympic Athletes: A Systematic Review and Meta-Analysis', '残疾人运动员与奥运运动员心理健康的比较：系统综述与 Meta 分析']],
      refs=[ref('31097461'), ref('39336037'), ref('42211805')],
      journals=jlist(['Br J Sports Med', 'Sports Med', 'J Sport Health Sci', 'Psychol Sport Exerc', 'Scand J Med Sci Sports', 'Sports Med Open', 'Disabil Health J', 'Arch Phys Med Rehabil', 'Front Psychol'], 'P3')),
 case('P4', level='g', src='Z', zh='女性运动员的绝经与围绝经期', en='Menopause and perimenopause in female athletes',
      basis=['Zwack 等：女性运动员是当前热点；我们复核发现女性运动员综述 2021–25 年是 2016–20 年的 2.4 倍，但绝经期运动员几乎没人系统梳理。', 'Zwack et al.: female athletes are a hot stream; our check shows reviews on female athletes grew 2.4× (2021–25 vs 2016–20), yet menopausal athletes are barely mapped.'],
      verdict=['可写、适合范围综述：BJSM 2026 年 10 月刚发述评呼吁重视绝经，但还没有专门的系统/范围综述；相近的是 2026 年女性大师级耐力运动员衰老的范围综述（不聚焦绝经）。证据量小（近 5 年约 23 篇原始研究），适合做"证据地图"，不适合 Meta 分析。', 'Writable as a scoping review: BJSM published an editorial in October 2026 calling for priority on menopause, but there is no dedicated systematic or scoping review; the closest is a 2026 scoping review of ageing in female masters endurance athletes (not menopause-focused). The evidence is thin (about 23 primary studies in 5 years): map it, do not meta-analyse it.'],
      type=['范围综述（JBI 方法）', 'Scoping review (JBI method)'],
      tools='PRISMA-ScR, JBI scoping-review guidance, OSF registration',
      tt=[['Menopause in Female Athletes: A Scoping Review of Symptoms, Training, Performance, Injury and Management', '女性运动员的绝经：症状、训练、运动表现、损伤与管理的范围综述'],
          ['The Menopause Transition in Masters and Recreational Sportswomen: A Scoping Review', '大师级与业余女性运动员的绝经过渡期：范围综述']],
      refs=[ref('42521459'), ref('41406071'), ref('42072980')],
      journals=jlist(['Br J Sports Med', 'Sports Med', 'J Sport Health Sci', 'Maturitas', 'Menopause', 'Med Sci Sports Exerc', 'J Sci Med Sport', 'Sports Med Open', 'Scand J Med Sci Sports'], 'P4')),
]
AI_PICKS = [
 dict(id='C7', src='L', basis=['Ling & Yin：计算机视觉只有 16 篇，属于早期分支；工作台案例已查新。', 'Ling & Yin: computer vision is a small early branch (16 papers); checked in the workbench case study.']),
 dict(id='C10', src='L', basis=['Ling & Yin：可穿戴/负荷监测是主线之一，但验证不足；工作台案例已查新。', 'Ling & Yin: wearable/load monitoring is a main strand but under-validated; checked in the workbench case study.']),
]

# ---------- writable with a sharper angle ----------
ANGLES = [
 case('P2', level='a', src='L', zh='数字孪生与体育/运动科学', en='Digital twins in sport and exercise science',
      verdict=['可写但要换角度：Ling & Yin 只找到 3 篇，PubMed 也没有体育领域的系统/范围综述，但 2026 年已有 Biol Sport 的叙述性综述，而且很多原始研究只是借用"数字孪生"的名字，还有撤稿论文。建议做"批判性范围综述"：按严格定义（实时双向数据流）逐篇核对，看有多少真正算得上数字孪生、做了怎样的验证。', 'Writable with a sharper angle: Ling & Yin found only 3 papers and PubMed has no systematic or scoping review in sport, but a 2026 narrative review exists (Biol Sport) and many primary studies use the label loosely, some are retracted. Do a critical scoping review: apply a strict definition (live two-way data flow) and code how many "sport digital twins" really qualify and how they were validated.'],
      type=['批判性范围综述', 'Critical scoping review'], tools='PRISMA-ScR, OSF registration',
      tt=[['Digital Twins in Sport and Exercise Science: A Critical Scoping Review of Definitions, Data Flows and Validation', '体育与运动科学中的数字孪生：定义、数据流与验证的批判性范围综述']],
      refs=[ref('42643759'), ref('42278988'), ref('41200887')],
      journals=jlist(['Sports Med Open', 'NPJ Digit Med', 'J Med Internet Res', 'Sensors (Basel)', 'J Sports Sci', 'Int J Sports Physiol Perform', 'Digit Health'], 'P2')),
 case('A1', level='a', src='Z', zh='运动员产后重返运动', en='Return to sport after childbirth in athletes',
      verdict=['可写但要换角度：2021 年已有精英运动员妊娠后健康结局的 Meta 分析，2025–26 年又有多篇叙述性综述。可以聚焦"重返比赛的时间与成绩变化"做系统综述，或直接用比赛成绩数据做原始研究。', 'Writable with a new angle: a 2021 meta-analysis covers health outcomes after pregnancy in elite athletes, and several narrative reviews appeared in 2025–26. Focus a systematic review on time to return and performance change, or do an original study using competition results.'],
      type=['系统综述（叙述性合成为主）', 'Systematic review (mainly narrative synthesis)'], tools='PRISMA 2020/PERSiST, PROSPERO',
      tt=[['Return to Competition and Performance After Childbirth in Elite Athletes: A Systematic Review', '精英运动员产后重返比赛与运动表现：系统综述']],
      refs=[ref('33560776'), ref('41801540'), ref('40853526')],
      journals=jlist(['Br J Sports Med', 'Sports Med', 'Med Sci Sports Exerc', 'Sports Med Open', 'Int J Sports Physiol Perform', 'J Sci Med Sport'], 'A1')),
 case('A2', level='a', src='Z', zh='运动相关脑震荡后的血液标志物', en='Blood biomarkers after sport-related concussion',
      verdict=['可写但要换角度：已有轻度脑外伤（不限运动员）的 GFAP/UCH-L1 Meta 分析（2024）和 2025 年的轨迹梳理；只纳入运动员、汇总标志物随时间变化的 Meta 分析还有空间，2024 年 8 月以来新增约 36 篇原始研究。', 'Writable with a new angle: there is a 2024 GFAP/UCH-L1 meta-analysis in mild TBI (not athlete-only) and a 2025 trajectory mapping; an athlete-only meta-analysis of biomarker time courses still has room, with about 36 primary studies since August 2024.'],
      type=['诊断准确性/时间进程系统综述与 Meta 分析', 'Systematic review and meta-analysis of diagnostic accuracy and time course'], tools='PRISMA-DTA, QUADAS-2, PROSPERO',
      tt=[['Time Course of Blood Biomarkers (GFAP, UCH-L1, NfL) After Sport-Related Concussion in Athletes: A Systematic Review and Meta-Analysis', '运动员运动相关脑震荡后血液标志物（GFAP、UCH-L1、NfL）的时间变化：系统综述与 Meta 分析']],
      refs=[ref('39167371'), ref('41737590')],
      journals=jlist(['Br J Sports Med', 'Sports Med', 'J Neurotrauma', 'Neurology', 'J Sci Med Sport', 'Sports Med Open'], 'A2')),
 case('A3', level='a', src='Z', zh='运动员心理健康素养与求助干预', en='Mental-health literacy and help-seeking interventions for athletes',
      verdict=['可做更新：2022 年有干预的更新版系统综述，2024 年有求助率 Meta 分析；此后新增不少原始研究，但 RCT 很少（约 5 项），Meta 分析要谨慎。', 'An update is possible: a 2022 updated review of interventions and a 2024 meta-analysis of help-seeking rates exist; many primary studies have appeared since, but few RCTs (about 5), so be cautious with meta-analysis.'],
      type=['干预效果系统综述（更新）', 'Systematic review of intervention effects (update)'], tools='PRISMA 2020/PERSiST, RoB 2, ROBINS-I, PROSPERO',
      tt=[['Interventions to Improve Mental Health Literacy and Help-Seeking in Athletes: An Updated Systematic Review and Meta-Analysis', '提升运动员心理健康素养与求助行为的干预：更新的系统综述与 Meta 分析']],
      refs=[ref('35590425'), ref('38128709')],
      journals=jlist(['Br J Sports Med', 'Psychol Sport Exerc', 'Sports Med', 'Sports Med Open', 'Scand J Med Sci Sports', 'Front Psychol'], 'A3')),
 case('A4', level='a', src='Z', zh='女性运动员的腘绳肌损伤', en='Hamstring injury in female athletes',
      verdict=['可做更新：2022 年 JOSPT 已有场地项目女性运动员发生率的 Meta 分析；可扩展到风险因素与预防，并纳入此后新增研究，但新增量不大。', 'An update is possible: a 2022 JOSPT meta-analysis covers incidence in female field-sport athletes; extend it to risk factors and prevention with the newer studies, though the increase is modest.'],
      type=['系统综述与 Meta 分析（更新）', 'Systematic review and meta-analysis (update)'], tools='PRISMA 2020/PERSiST, QUIPS, PROSPERO',
      tt=[['Hamstring Injury Incidence, Risk Factors and Prevention in Female Athletes: An Updated Systematic Review and Meta-Analysis', '女性运动员腘绳肌损伤的发生率、风险因素与预防：更新的系统综述与 Meta 分析']],
      refs=[ref('35930061')],
      journals=jlist(['Br J Sports Med', 'J Orthop Sports Phys Ther', 'Sports Med', 'Scand J Med Sci Sports', 'Sports Health', 'J Sci Med Sport'], 'A4')),
 case('A5', level='a', src='L', zh='用可穿戴传感器 + 机器学习估计关节力矩', en='Machine-learning estimation of joint moments from wearable sensors',
      verdict=['要换角度：地面反作用力方向 2026 年已有两篇综述，2022 年也有惯性动捕估计关节动力学的系统综述；可缩小到"运动专项动作（变向、落地）中的膝关节力矩估计"，但原始研究不多（体育语境下近 5 年约 16 篇）。', 'Needs a narrower angle: two 2026 reviews cover ground reaction forces and a 2022 review covers joint kinetics from inertial motion capture; narrow to knee moments in sport tasks (cutting, landing), but primary studies are few (about 16 sport-related in 5 years).'],
      type=['系统综述（模型准确性）', 'Systematic review of model accuracy'], tools='PRISMA 2020, PROBAST+AI (adapted), TRIPOD+AI items',
      tt=[['Machine Learning Estimation of Lower-Limb Joint Moments from Wearable Sensors During Sport-Specific Tasks: A Systematic Review', '运动专项动作中用可穿戴传感器和机器学习估计下肢关节力矩：系统综述']],
      refs=[ref('42815516'), ref('42076611'), ref('35408121')],
      journals=jlist(['Sports Med Open', 'J Biomech', 'Gait Posture', 'Sports Biomech', 'Sensors (Basel)', 'Front Bioeng Biotechnol'], 'A5')),
 case('A6', level='a', src='L', zh='大语言模型的运动营养建议', en='Large-language-model advice on sports nutrition',
      verdict=['不适合写综述，适合做原始研究：相关原始研究只有约 15 篇，2026 年已有运动医学生成式 AI 的范围综述。更好的做法是以 ISSN/IOC 共识为标准，评价主流中英文大模型回答运动营养问题的准确性与安全性。', 'Better as an original study than a review: only about 15 primary studies exist and a 2026 scoping review covers generative AI in sports medicine. Evaluate how accurately and safely major Chinese and English LLMs answer sports-nutrition questions against ISSN/IOC consensus statements.'],
      type=['原始研究：横断面评价（按 TRIPOD-LLM 报告）', 'Original cross-sectional evaluation study (report with TRIPOD-LLM)'], tools='TRIPOD-LLM',
      tt=[['Accuracy of Large Language Model Answers to Sports Nutrition Questions Against International Consensus Statements: A Cross-Sectional Evaluation', '大语言模型回答运动营养问题的准确性（以国际共识为标准）：横断面评价研究']],
      refs=[ref('42591395')],
      journals=jlist(['J Med Internet Res', 'Digit Health', 'Sports Med Open', 'Front Physiol'], 'A6')),
 case('A7', level='a', src='Z', zh='轮椅使用者身体活动的设备测量', en='Device-based physical activity measurement in wheelchair users',
      verdict=['可做更新：2020 年有测量属性系统综述，2023 年有推动次数准确性综述，2024 年有轮椅运动传感器综述；可聚焦"日常生活中能量消耗估计的效度"做更新。', 'An update is possible: a 2020 review of measurement properties, a 2023 review of push-count accuracy and a 2024 review of sensors in wheelchair sports exist; focus an update on the validity of free-living energy-expenditure estimates.'],
      type=['测量属性系统综述（更新）', 'Systematic review of measurement properties (update)'], tools='COSMIN, PRISMA 2020',
      tt=[['Validity of Wearable Devices for Measuring Physical Activity and Energy Expenditure in Manual Wheelchair Users: An Updated Systematic Review', '可穿戴设备测量手动轮椅使用者身体活动与能量消耗的效度：更新的系统综述']],
      refs=[ref('31606452'), ref('37849605'), ref('39409401')],
      journals=jlist(['Arch Phys Med Rehabil', 'Disabil Health J', 'Med Sci Sports Exerc', 'JMIR Mhealth Uhealth', 'Sensors (Basel)'], 'A7')),
]

# ---------- saturated: do not write another review ----------
def avoid(k, zh, en, why, instead, refs, src):
    d = PICKS[k]
    return dict(id=k, level='r', src=src, zh=zh, en=en, why=why, instead=instead, refs=refs, m=m(k), topic=d['topic'], design=d['design'], blocks=d['blocks'], titles=[], titlesZh=[])

AVOID = [
 avoid('R1', 'AI 损伤预测模型的验证与偏倚（论文建议的角度）', 'Validation and bias of AI injury-prediction models (the angle the paper recommends)',
       ['AI 损伤预测在 2024–26 年已有 18 篇系统综述/Meta 分析；验证/校准角度有 9 篇，2026 年 11 月还出现了"落地就绪度"元研究审计和"全文验证审计"。', '18 systematic reviews or meta-analyses on AI injury prediction in 2024–26; 9 on the validation/calibration angle, including a November 2026 meta-research audit of implementation readiness and a full-text validation audit.'],
       ['做原始研究：用自己的运动员数据对已发表模型做外部验证或跨赛季时间验证，按 TRIPOD+AI 报告。', 'Do primary research: externally or temporally validate a published model in your own athletes, reported with TRIPOD+AI.'],
       [ref('43151213'), ref('43094659'), ref('43178162')], 'L'),
 avoid('R2', 'AI 与 ACL（影像诊断、风险预测、术后结局）', 'AI and the ACL (imaging diagnosis, risk prediction, post-operative outcomes)',
       ['2024–26 年已有 14 篇系统综述/Meta 分析，覆盖 MRI 诊断、机器学习风险预测和 ACL 重建结局。', '14 systematic reviews or meta-analyses in 2024–26 cover MRI diagnosis, machine-learning risk prediction and ACL-reconstruction outcomes.'],
       ['跳过，或用中国运动员队列做外部验证的原始研究。', 'Skip, or run an original external-validation study in Chinese athletes.'],
       [ref('42377343'), ref('42531926')], 'L'),
 avoid('R3', '大语言模型生成运动处方', 'LLM-generated exercise prescriptions',
       ['2026 年 12 月刚发表两篇系统综述（JMIR 和 J Sports Sci Med）。', 'Two systematic reviews were published in December 2026 (JMIR and J Sports Sci Med).'],
       ['改做原始评价研究，例如针对特定人群（膝骨关节炎老人）或中文提示词，按 TRIPOD-LLM 报告。', 'Do an original evaluation instead, e.g. for a specific population (older adults with knee OA) or Chinese-language prompts, reported with TRIPOD-LLM.'],
       [ref('43137929'), ref('43129713')], 'L'),
 avoid('R4', '运动医学 AI 研究的报告质量/偏倚（元研究）', 'Reporting quality and bias of AI studies in sports medicine (meta-research)',
       ['Sports Med 2022、J ISAKOS 2026 和 2026 年 11 月的元研究审计已覆盖。', 'Covered by Sports Medicine (2022), J ISAKOS (2026) and the November 2026 meta-research audit.'],
       ['把 PROBAST+AI 评价放进具体主题的系统综述里，不要单独做元研究。', 'Use PROBAST+AI inside a topic-specific systematic review rather than a standalone meta-research review.'],
       [ref('35689749'), ref('41747825')], 'L'),
 avoid('R5', '体育 AI 的伦理与隐私', 'Ethics and privacy of AI in sport',
       ['J Sport Health Sci 2025 年已发表"体育中 AI 伦理影响"的系统性范围综述。', 'A systematic scoping review of the ethical implications of AI in sport appeared in J Sport Health Sci (2025).'],
       ['做实证研究：调查中国运动员、教练对数据隐私和 AI 监测的看法（问卷或质性研究）。', 'Do empirical work: survey or interview Chinese athletes and coaches about data privacy and AI monitoring.'],
       [ref('40316133')], 'L'),
 avoid('R6', 'ACL 重建的热门细分角度（性别差异、心理准备度、血流限制训练）', 'Popular ACL-reconstruction sub-angles (sex differences, psychological readiness, BFR)',
       ['ACL 重建在 PubMed 共有 1,039 篇系统综述/Meta 分析（2024–26 年 328 篇）；这三个角度 2025–26 年都有新综述。', 'ACL reconstruction has 1,039 systematic reviews or meta-analyses in PubMed (328 in 2024–26); each of these angles had new reviews in 2025–26.'],
       ['除非你有独特数据，否则换方向。', 'Change area unless you have unique data.'],
       [ref('42252835'), ref('43094601'), ref('42614315')], 'Z'),
 avoid('R7', '"运动零食"/极低量高强度活动', 'Exercise snacks / VILPA',
       ['16 篇系统综述/Meta 分析，全部发表于 2024–26 年。', '16 systematic reviews or meta-analyses, all from 2024–26.'],
       ['短期内不建议再写综述。', 'Do not add another review for now.'], [ref('42607816')], 'Z'),
 avoid('R8', 'HIIT 与儿童青少年认知', 'HIIT and cognition in children and adolescents',
       ['11 篇系统综述/Meta 分析，2026 年就有 3 篇。', '11 systematic reviews or meta-analyses, 3 of them in 2026.'],
       ['换人群或结局，或者等新 RCT 积累。', 'Change population or outcome, or wait for more RCTs.'], [ref('43099729')], 'Z'),
 avoid('R9', '速度控制训练（VBT）', 'Velocity-based training (VBT)',
       ['18 篇系统综述/Meta 分析，2026 年已出现"对已有系统综述的批判性评价"，说明已饱和。', '18 systematic reviews or meta-analyses; a 2026 critical appraisal of existing reviews signals saturation.'],
       ['不建议。', 'Not recommended.'], [ref('41706728')], 'Z'),
 avoid('R10', '月经周期与运动损伤', 'Menstrual cycle and injury risk',
       ['2026 年 Sci Rep 有肌肉损伤的 Meta 分析，2023 年有系统综述，2025 年还有性激素与韧带特性的 Meta 分析。', 'A 2026 Sci Rep meta-analysis on muscle injuries, a 2023 systematic review and a 2025 meta-analysis of sex hormones and ligament properties exist.'],
       ['不建议。', 'Not recommended.'], [ref('41565752')], 'Z'),
 avoid('R11', '女性运动员盆底功能障碍/尿失禁', 'Pelvic-floor dysfunction / urinary incontinence in female athletes',
       ['2026 年 Sports Med 已有伞状综述与 Meta 分析。', 'An umbrella review and meta-analysis appeared in Sports Medicine (2026).'],
       ['不建议。', 'Not recommended.'], [ref('41989514')], 'Z'),
 avoid('R12', '残疾人运动员的脑震荡', 'Concussion in para athletes',
       ['2024 年已有范围综述（发生率、评估、管理），2026 年又有轮椅项目指南的范围综述；近 5 年原始研究约 17 篇。', 'A 2024 scoping review (incidence, assessment, management) and a 2026 scoping review of guidelines in wheelchair sports exist; about 17 primary studies in 5 years.'],
       ['做原始研究（发生率监测），不要再写综述。', 'Do primary research (incidence surveillance) instead of another review.'], [ref('38363715'), ref('43083346')], 'Z'),
 avoid('R13', '等长训练治疗肌腱病', 'Isometric exercise for tendinopathy',
       ['2026 年 Clin Ther 有系统综述，2020 年有 Meta 分析。', 'A 2026 Clin Ther systematic review and a 2020 meta-analysis exist.'],
       ['不建议。', 'Not recommended.'], [ref('42203537')], 'Z'),
 avoid('R14', '教练员心理健康与倦怠', 'Coaches\' mental health and burnout',
       ['2025 年有精英教练心理困扰的系统综述，2026 年 Sports Med 有体育职业倦怠的 Meta 分析。', 'A 2025 systematic review of psychological difficulties in elite coaches and a 2026 Sports Medicine meta-analysis of burnout in sport jobs exist.'],
       ['不建议。', 'Not recommended.'], [ref('41181671'), ref('42240930')], 'Z'),
 avoid('R15', '有氧运动治疗脑震荡', 'Aerobic exercise as concussion treatment',
       ['18 篇系统综述/Meta 分析，包括 2026 年的网状 Meta 分析。', '18 systematic reviews or meta-analyses, including a 2026 network meta-analysis.'],
       ['不建议。', 'Not recommended.'], [ref('42358080')], 'Z'),
]

# ---------- paper streams × PubMed cross-check ----------
CAT = {'Z1': 'hot', 'Z2': 'hot', 'Z3': 'hot', 'Z4': 'hot', 'Z5': 'core', 'Z6': 'core', 'Z7': 'core', 'Z8': 'shift', 'Z9': 'core', 'Z10': 'core',
       'F1': 'faded', 'F2': 'faded', 'F3': 'faded', 'F4': 'faded', 'F5': 'faded', 'L1': 'kw', 'L2': 'kw', 'L3': 'kw', 'L4': 'kw', 'L5': 'emerg', 'L7': 'emerg', 'L8': 'gap', 'L6': 'gap'}
READ = {
 'Z1': ['热点，但综述已多；只剩细分人群或新设备', 'Hot but many reviews; only niche groups or new devices remain'],
 'Z2': ['极度拥挤', 'Extremely crowded'],
 'Z3': ['快速上升；空白在绝经期、产后等细分人群', 'Rising fast; gaps in menopause and postpartum athletes'],
 'Z4': ['体量巨大，几乎各种组合都有人写', 'Huge volume; almost every combination is taken'],
 'Z5': ['增长最快之一，也最拥挤', 'Among the fastest growing, and crowded'],
 'Z6': ['平稳；更新型综述可行', 'Stable; update reviews are feasible'],
 'Z7': ['平稳，增长略低于平均', 'Stable, slightly below average growth'],
 'Z8': ['上升；残疾人运动员仍有空白', 'Rising; para athletes remain a gap'],
 'Z9': ['综述产出已停滞，占比下降', 'Review output has stalled; its share is falling'],
 'Z10': ['以美国棒球为主，增长低于平均', 'Mostly US baseball; below-average growth'],
 'F1': ['按综述数量看并未降温（与平均持平）', 'Not fading by review counts (on par with average)'],
 'F2': ['低于平均，与论文一致', 'Below average, consistent with the paper'],
 'F3': ['低于平均，与论文一致', 'Below average, consistent with the paper'],
 'F4': ['低于平均，与论文一致', 'Below average, consistent with the paper'],
 'F5': ['接近平均', 'Close to average'],
 'L1': ['爆发式增长，综述已饱和', 'Explosive growth; reviews saturated'],
 'L2': ['增长快；宽泛题目已写满，窄题仍有空间', 'Fast growth; broad topics taken, narrow ones open'],
 'L3': ['综述已饱和', 'Reviews saturated'],
 'L4': ['增长快；地面反作用力方向已有综述', 'Fast growth; GRF estimation already reviewed'],
 'L5': ['2023 年才出现，更新极快', 'Appeared in 2023 and moves very fast'],
 'L6': ['已有多篇元研究', 'Several meta-research reviews exist'],
 'L7': ['体育领域证据很少，概念使用混乱', 'Very little sport evidence; the term is used loosely'],
 'L8': ['已有体育 AI 伦理的范围综述', 'A scoping review on AI ethics in sport exists'],
}
STREAMS = []
for it in ITEMS:
    r = RAW[it['id']]
    tr = r['trend']
    a, b = sum(tr[:5]), sum(tr[5:])
    g = round(b / a, 2) if a >= 10 else None
    STREAMS.append(dict(id=it['id'], src=it['src'], cat=CAT.get(it['id'], 'core'), zh=it['zh'], en=it['en'], trend=tr, a=a, b=b, g=g,
                        rel=round(g / BASE_G, 2) if g else None, srAll=r['srAll'], sr3=r['sr3'], p5=r['p5'], rct=r['rct'], lastSR=(r['lastSR'] or '')[:7],
                        read=READ.get(it['id'], ['', '']), topic=it['topic']))

CHECK = [
 ['验证层级：纳入研究是内部验证、外部验证还是时间验证？分开汇总，不要混在一起报告准确率。', 'Validation level: internal, external or temporal? Summarise them separately instead of pooling accuracy.'],
 ['不只看 AUC/准确率：是否报告校准（校准斜率/截距）和临床效用（如决策曲线）。', 'Look beyond AUC/accuracy: is calibration (slope/intercept) and clinical utility (e.g. decision curves) reported?'],
 ['样本与人群：事件数是否足够、项目和水平、性别构成，数据能否获得。', 'Sample and population: enough events, sport and level, sex balance, data availability.'],
 ['结局要有临床意义：损伤定义是否与时间损失或就医相关。', 'Clinically meaningful outcomes: is the injury definition tied to time loss or medical attention?'],
 ['偏倚风险工具要对：预测模型用 PROBAST+AI，诊断用 QUADAS-2，AI 干预试验用 RoB 2。', 'Use the right risk-of-bias tool: PROBAST+AI for prediction models, QUADAS-2 for diagnosis, RoB 2 for AI intervention trials.'],
 ['报告规范：TRIPOD+AI、CLAIM 2024（影像）、CONSORT-AI/SPIRIT-AI（试验）、DECIDE-AI（早期临床评价）、TRIPOD-LLM（大语言模型）。', 'Reporting: TRIPOD+AI, CLAIM 2024 (imaging), CONSORT-AI/SPIRIT-AI (trials), DECIDE-AI (early clinical evaluation), TRIPOD-LLM (LLMs).'],
 ['落地与治理：隐私、数据所有权和人工监督中的责任归属。', 'Deployment and governance: privacy, data ownership and accountability under human oversight.'],
]
GUIDES = [ref(p) for p in ('38626948', '40127903', '38809149', '32908283', '32908284', '35585198', '39779929', '34625401', '30178033', '23420236')]
CHINA = [
 ['两篇论文的国别结论可以对照看：中国在 AI 运动医学文献中发文量第一，但在 36 本运动医学顶刊中不是主要贡献国；美国合作强度最高（多国合作论文占美国发文的 46.8%，中国为 23.3%）。', 'Read the two papers together: China leads AI sports-medicine output but is not a major contributor to the 36 top sports-medicine journals; the USA has the strongest collaboration (multi-country papers: 46.8% of US output vs 23.3% of China\'s).'],
 ['AI/技术方向是你的比较优势，但审稿人看重的是外部验证、校准和临床意义，不是"用了 AI"；综述要用 PROBAST+AI/TRIPOD+AI 评价纳入研究。', 'AI and technology are your comparative advantage, but reviewers look for external validation, calibration and clinical relevance, not "using AI"; appraise included studies with PROBAST+AI/TRIPOD+AI.'],
 ['想投 1–2 区运动医学期刊，最好有国际合作者，并严格按 PRISMA 2020/PERSiST 写作、提前在 PROSPERO 或 OSF 注册。', 'For zone 1–2 sports-medicine journals, add international co-authors, follow PRISMA 2020/PERSiST strictly and register in PROSPERO or OSF beforehand.'],
 ['用好中国特有的数据与人群：中文大模型评价、中国运动员队列的外部验证、太极/八段锦等身心运动（见"热点方向"）。', 'Use data and groups unique to China: Chinese-language LLM evaluations, external validation in Chinese athlete cohorts, mind–body exercise such as tai chi or Baduanjin (see Hot topics).'],
]
NOTES = [
 ['两篇论文都用 Web of Science，我们用 PubMed 复核；"热点/降温"在论文里来自共被引，我们比较的是综述篇数：2021–25 年对比 2016–20 年，并与全部体育综述的增长（{g} 倍）比较。'.replace('{g}', str(BASE_G)),
  'Both papers use Web of Science; we re-checked in PubMed. Their "hot/fading" labels come from co-citation; we compare review counts (2021–25 vs 2016–20) against the growth of all sport reviews ({g}×).'.replace('{g}', str(BASE_G))],
 ['所有数字都是 PubMed 检索命中数（检索于 {d}，未经人工筛选），检索式自动加了体育语境；"结论"是我们逐篇看已有综述标题后的判断。'.replace('{d}', RES),
  'All numbers are unscreened PubMed hits (searched on {d}) with sport context added; verdicts are our judgement after reading the titles of existing reviews.'.replace('{d}', RES)],
 ['两篇论文均以 CC BY-NC-ND 4.0 许可发表；本页只用我们自己的话概括其结论，没有复制图表或原文段落。请阅读原文并引用。', 'Both papers are published under CC BY-NC-ND 4.0; this page summarises their findings in our own words and reproduces no figures, tables or passages. Read and cite the originals.'],
]
TOPICMAP = {
 0: [['hot', 'Z'], ['kw', 'L']], 1: [['core', 'Z']], 2: [['core', 'Z']], 3: [['core', 'Z']], 4: [['core', 'Z'], ['kw', 'L']], 5: [['hot', 'Z']], 6: [['core', 'Z']],
 9: [['faded', 'Z']], 10: [['faded', 'Z'], ['kw', 'L']], 31: [['core', 'Z']], 33: [['hot', 'Z']], 34: [['core', 'Z']], 35: [['pick', 'A1']], 36: [['hot', 'Z']],
 37: [['pick', 'P4']], 39: [['faded', 'Z']], 41: [['hot', 'Z'], ['kw', 'L']], 42: [['emerg', 'L'], ['emerg', 'Z']], 44: [['core', 'Z'], ['kw', 'L']], 45: [['shift', 'Z']],
 46: [['shift', 'Z'], ['pick', 'P3']], 49: [['pick', 'P1']], 53: [['faded', 'Z']], 54: [['pick', 'P3']],
}
out = dict(researched=RES, baseG=BASE_G, years=YEARS, papers=PAPERS, bottom=BOTTOM, picks=PICK_OUT, aiPicks=AI_PICKS, angles=ANGLES, avoid=AVOID,
           streams=STREAMS, checklist=CHECK, guides=GUIDES, china=CHINA, notes=NOTES, topicMap=TOPICMAP)
json.dump(out, open('../data/lit.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('lit.json', len(json.dumps(out, ensure_ascii=False)) // 1024, 'KB; baseG', BASE_G, '; picks', len(PICK_OUT), 'angles', len(ANGLES), 'avoid', len(AVOID))
