"""Shared workbench definitions (Python mirror of the page logic): PubMed term dictionary, populations,
sport block (SPB), sport-anchor test, operator fitting, AI case-study blocks and AI application areas."""
import re

M = lambda s: f'"{s}"[Mesh]'
T = lambda s: (f'"{s}"[tiab]' if (' ' in s or '-' in s or "'" in s) else f'{s}[tiab]')

# Compact broad sport block, appended when no concept block is itself a sport concept.
SPB = [M('Sports'), M('Exercise'), 'sport[tw]', 'sports[tw]', 'athletes[tw]', 'exercise[tw]', '"physical activity"[tw]']

SP_ANCHOR = re.compile(r"sport|athlet|exercis|physical activit|physical education|physical fitness|training load|overtrain|"
                       r"resistance training|strength training|endurance training|aerobic training|interval training|\bHIIT\b|"
                       r"sprint interval|high-intensity interval|blood flow restriction|KAATSU|VO2|maximal oxygen|"
                       r"cardiorespiratory fitness|aerobic capacity|soccer|football|basketball|volleyball|tennis|badminton|"
                       r"rugby|marathon|\brunners?\b|running\"\[mesh\]|swimmer|yoga|tai chi|tai ji|taiji|qigong|baduanjin|pilates|"
                       r"martial art|esport|electronic sports|doping|performance-enhancing|concussion|\bACL (?:tear|injur|reconstruct|rupture)|"
                       r"anterior cruciate|hamstring|return to sport|return to play|exergam|athlete's heart|olympi|"
                       r"paralympi|para athlete|squat|plyometric|physical conditioning|energy availability|RED-S|step count|pedometer", re.I)


def anchored(block):
    return bool(block) and all(SP_ANCHOR.search(t) for t in block)


def ops_of(bl):
    return sum(len(b) - 1 for b in bl) + max(0, len(bl) - 1)


def fit_blocks(bl, extra):
    bl = [list(b) for b in bl]
    while ops_of(bl) + extra > 20:
        k, m = -1, 1
        for i, b in enumerate(bl):
            if len(b) > m:
                m, k = len(b), i
        if k < 0:
            return None
        bl[k].pop()
    return bl


def q_of(bl):
    return ' AND '.join('(' + ' OR '.join(b) + ')' if len(b) > 1 else b[0] for b in bl)


def build_query(blocks, mode='auto', filt_ops=3):
    """blocks: list of term lists (empty ones ignored). Returns (query, anchored_index, used_spb)."""
    raw = [b for b in blocks if b]
    anc = next((i for i, b in enumerate(raw) if anchored(b)), -1)
    use = mode == 'always' or anc < 0
    fitted = fit_blocks(raw, filt_ops + (len(SPB) if use else 0))
    if fitted is None:
        return None, anc, use
    return q_of(fitted + ([SPB] if use else [])), anc, use


AI4 = [M('Artificial Intelligence'), T('artificial intelligence'), T('machine learning'), T('deep learning')]
LLM4 = [T('large language model'), T('large language models'), T('ChatGPT'), T('generative artificial intelligence')]
ATH4 = [M('Athletic Injuries'), T('athletes'), T('sport'), T('sports')]

# AI case-study candidates: blocks follow the page's A/B/C/D layout. Sport context = auto.
CASE_BLOCKS = {
 'C7': {'A': [T('computer vision'), T('pose estimation'), T('markerless'), T('deep learning')], 'B': [T('feedback'), T('exercise technique'), T('exercise form')], 'C': [], 'D': [T('exercise'), T('resistance training'), T('squat')], 'design': 'pred'},
 'C2': {'A': LLM4, 'B': [M('Sports Medicine'), T('sports medicine'), M('Athletic Injuries'), T('anterior cruciate ligament'), T('sports injuries')], 'C': [], 'D': [T('accuracy'), T('readability'), T('reliability')], 'design': 'map'},
 'C6': {'A': AI4, 'B': [M('Brain Concussion'), T('concussion'), T('concussions')], 'C': ATH4, 'D': [], 'design': 'pred'},
 'C10': {'A': AI4, 'B': [T('heart rate variability'), T('training load'), T('workload')], 'C': [M('Athletes'), T('athletes'), T('athlete')], 'D': [T('fatigue'), T('overtraining'), T('readiness'), T('recovery')], 'design': 'pred'},
 'C1': {'A': AI4, 'B': [T('exercise'), T('exergame'), M('Exercise Therapy')], 'C': [M('Aged'), T('older adults'), T('elderly')], 'D': [M('Accidental Falls'), T('falls'), T('balance')], 'design': 'int'},
 'C3': {'A': LLM4, 'B': [T('exercise prescription'), T('exercise program'), T('exercise programme'), T('exercise plan')], 'C': [], 'D': [], 'design': 'map'},
 'C8': {'A': AI4, 'B': [T('physical education'), M('Physical Education and Training')], 'C': [T('students'), T('school'), T('university')], 'D': [], 'design': 'int'},
 'C14': {'A': AI4, 'B': [T('talent identification'), T('talent selection'), T('talent development'), T('scouting')], 'C': [], 'D': [], 'design': 'pred'},
 'C4': {'A': AI4, 'B': [M('Magnetic Resonance Imaging'), T('MRI'), T('magnetic resonance')], 'C': [T('anterior cruciate ligament'), T('ACL tear'), T('ACL tears'), M('Anterior Cruciate Ligament Injuries')], 'D': [], 'design': 'pred'},
 'C5': {'A': AI4, 'B': [T('anterior cruciate ligament'), T('ACL reconstruction'), T('ACL injury')], 'C': [T('return to sport'), T('outcomes'), T('reinjury')], 'D': [], 'design': 'pred'},
 'C12': {'A': [T('markerless'), T('pose estimation'), T('OpenPose'), T('OpenCap')], 'B': [T('validity'), T('accuracy'), T('reliability')], 'C': [], 'D': [T('sport'), T('sports'), T('running'), T('athletes')], 'design': 'pred'},
 'C13': {'A': AI4, 'B': [T('VO2max'), T('cardiorespiratory fitness'), T('maximal oxygen uptake')], 'C': [], 'D': [], 'design': 'pred'},
 'C16': {'A': AI4, 'B': [T('wearable'), T('accelerometer'), T('inertial measurement unit'), T('gait')], 'C': [T('sarcopenia'), T('frailty')], 'D': [], 'design': 'pred'},
 'C11': {'A': AI4, 'B': [T('electrocardiogram'), T('ECG'), T('echocardiography')], 'C': [M('Athletes'), T('athletes'), T("athlete's heart")], 'D': [], 'design': 'pred'},
 'C9': {'A': LLM4, 'B': [T('physical activity'), T('step count'), M('Exercise')], 'C': [], 'D': [], 'design': 'int'},
 'C15': {'A': AI4, 'B': [M('Stroke'), T('stroke')], 'C': [T('rehabilitation'), T('training')], 'D': [], 'design': 'int'},
}

# AI x application areas (layer 1): zh, en, blocks (AI block first unless the area is itself an AI type)
AREAS = [
 ('运动损伤预测与风险评估', 'Sports injury prediction & risk', [AI4, [M('Athletic Injuries'), T('injury prediction'), T('injury risk'), T('sports injury'), T('sports injuries')]]),
 ('运动表现与比赛分析', 'Performance & match analysis', [AI4, [M('Athletic Performance'), T('performance analysis'), T('match analysis'), T('sports performance'), T('game analysis')]]),
 ('可穿戴传感与活动识别', 'Wearable sensing & activity recognition', [AI4, [M('Wearable Electronic Devices'), T('wearable'), T('accelerometer'), T('activity recognition'), T('inertial measurement unit')]]),
 ('计算机视觉、姿态估计与动作分析', 'Computer vision, pose estimation & motion analysis', [AI4, [T('computer vision'), T('pose estimation'), T('markerless'), T('motion capture'), T('video analysis')]]),
 ('训练负荷、疲劳与恢复监测', 'Training load, fatigue & recovery monitoring', [AI4, [T('training load'), T('fatigue'), T('recovery'), T('heart rate variability'), T('overtraining')]]),
 ('运动康复与物理治疗', 'Exercise rehabilitation & physiotherapy', [AI4, [M('Rehabilitation'), T('rehabilitation'), T('physiotherapy'), T('physical therapy')]]),
 ('老年人跌倒、平衡与衰弱', 'Falls, balance & frailty in older adults', [AI4, [M('Accidental Falls'), T('falls'), T('fall risk'), T('balance'), T('frailty')]]),
 ('个性化运动处方与数字干预', 'Personalised exercise prescription & digital interventions', [AI4, [T('exercise prescription'), T('personalized'), T('personalised'), T('recommender'), T('digital intervention')]]),
 ('大语言模型与生成式 AI', 'Large language models & generative AI', [LLM4]),
 ('运动营养与饮食评估', 'Sports nutrition & dietary assessment', [AI4, [M('Diet'), T('nutrition'), T('dietary assessment'), T('food recognition'), T('dietary intake')]]),
 ('脑震荡识别与管理', 'Concussion detection & management', [AI4, [M('Brain Concussion'), T('concussion'), T('concussions')]]),
 ('运动员选材与人才识别', 'Talent identification', [AI4, [T('talent identification'), T('talent selection'), T('talent development'), T('scouting')]]),
 ('运动员心脏筛查与心电分析', 'Athlete cardiac screening & ECG', [AI4, [T('electrocardiogram'), T('ECG'), T('cardiac screening'), T('echocardiography')]]),
 ('心肺适能与最大摄氧量估计', 'Cardiorespiratory fitness & VO2max estimation', [AI4, [T('VO2max'), T('cardiorespiratory fitness'), T('maximal oxygen uptake'), T('aerobic capacity')]]),
 ('运动损伤影像智能诊断', 'AI imaging diagnosis of sports injuries', [AI4, [M('Magnetic Resonance Imaging'), T('MRI'), T('ultrasound'), T('radiograph')], [M('Athletic Injuries'), T('anterior cruciate ligament'), T('sports injury'), T('sports injuries')]]),
 ('步态分析', 'Gait analysis', [AI4, [M('Gait'), T('gait'), T('gait analysis'), T('walking')]]),
 ('儿童青少年身体活动与体育教育', 'Youth physical activity & PE', [AI4, [M('Child'), M('Adolescent'), T('children'), T('adolescents'), T('physical education')]]),
 ('慢病运动干预（糖尿病/肥胖/心血管）', 'Exercise for chronic disease (diabetes, obesity, CVD)', [AI4, [M('Diabetes Mellitus'), M('Obesity'), M('Cardiovascular Diseases'), T('diabetes'), T('obesity')]]),
 ('睡眠与心理健康', 'Sleep & mental health', [AI4, [M('Sleep'), T('sleep'), T('mental health'), T('depression'), T('anxiety')]]),
]
AIBASE_BLOCKS = [AI4 + [T('large language model')]]
