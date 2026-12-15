"""Directions taken from the two bibliometric papers, as sport-anchored PubMed checks.
L = Ling & Yin 2026 (AI in sports medicine, WoSCC 2019-2026); Z = Zwack et al. 2025 (36 sport-science journals).
Each item: base blocks (for counts, trend and journals) plus angle blocks (narrower topics to test for novelty)."""
from wb_defs import M, T, AI4, LLM4

INJ = [M('Athletic Injuries'), T('injury prediction'), T('injury risk'), T('sports injury'), T('sports injuries')]
WEAR = [M('Wearable Electronic Devices'), T('wearable'), T('wearables'), T('inertial measurement unit'), T('GPS')]
ACL = [T('anterior cruciate ligament'), M('Anterior Cruciate Ligament Injuries'), T('ACL injury'), T('ACL injuries')]
ACLR = [M('Anterior Cruciate Ligament Reconstruction'), T('ACL reconstruction'), T('anterior cruciate ligament reconstruction')]
FEM = [T('female athletes'), T('female athlete'), T('women athletes'), T('sportswomen')]
ATHL = [M('Athletes'), T('athletes'), T('athlete')]
SPORTMED = [M('Sports Medicine'), T('sports medicine'), M('Athletic Injuries'), T('sports injury'), T('sports injuries')]
MH = [M('Mental Health'), T('mental health'), T('depression'), T('anxiety'), T('burnout')]
CONC = [M('Brain Concussion'), T('concussion'), T('concussions')]
SPCTX = [M('Athletic Injuries'), M('Athletes'), T('athletes'), T('sport'), T('sports')]
HAM = [T('hamstring injury'), T('hamstring injuries'), T('hamstring strain'), T('hamstring strain injury')]
TEND = [M('Tendinopathy'), T('tendinopathy'), T('tendinopathies')]
RT = [M('Resistance Training'), T('resistance training'), T('strength training')]
HIIT = [T('high-intensity interval training'), T('high intensity interval training'), T('HIIT'), T('sprint interval training')]
PAM = [M('Accelerometry'), T('accelerometer'), T('accelerometry'), T('activity tracker'), T('wearable')]
VALID = [T('validity'), T('validation'), T('reliability'), T('agreement'), T('accuracy')]
PA = [T('physical activity'), T('step count')]

ITEMS = [
 # ---------------- Ling & Yin 2026: AI in sports medicine ----------------
 dict(id='L1', src='L', zh='运动损伤 AI 预测模型', en='AI models for sports-injury prediction', base=[AI4, INJ], design='pred', topic=42,
      angles=[('a', '外部/时间验证、校准与偏倚风险（PROBAST+AI）', 'External/temporal validation, calibration and risk of bias (PROBAST+AI)',
               [AI4, INJ, [T('external validation'), T('temporal validation'), T('calibration'), T('risk of bias'), T('PROBAST')]]),
              ('b', '前瞻性评估与临床效用', 'Prospective evaluation and clinical utility',
               [AI4, INJ, [T('prospective'), T('implementation'), T('clinical utility'), T('decision curve')]])]),
 dict(id='L2', src='L', zh='可穿戴传感器与损伤预防/负荷监测', en='Wearable sensors for injury prevention and load monitoring',
      base=[WEAR, [M('Athletic Injuries'), T('injury prevention'), T('injury risk'), T('training load'), T('workload')]], design='pred', topic=41,
      angles=[('a', '可穿戴负荷指标的效度、信度与反应度', 'Validity, reliability and responsiveness of wearable load metrics',
               [WEAR, [T('training load'), T('workload'), T('external load')], [T('validity'), T('reliability'), T('responsiveness')]]),
              ('b', '可穿戴设备与跑步相关损伤', 'Wearables and running-related injury',
               [WEAR, [T('running-related injury'), T('running-related injuries'), T('running injuries'), T('runners')]])]),
 dict(id='L3', src='L', zh='AI 与前交叉韧带（ACL）', en='AI and the anterior cruciate ligament', base=[AI4, ACL], design='pred', topic=0,
      angles=[('a', '基于动作筛查/落地生物力学的 ACL 风险识别', 'ACL risk screening from movement or landing biomechanics',
               [AI4, ACL, [T('landing'), T('drop vertical jump'), T('movement screening'), T('biomechanics'), T('cutting')]])]),
 dict(id='L4', src='L', zh='AI 与运动生物力学（关节力矩/地面反作用力估计）', en='AI for sports biomechanics (joint moments, ground reaction forces)',
      base=[AI4, [T('biomechanics'), T('joint moment'), T('joint moments'), T('ground reaction force'), T('ground reaction forces')]], design='pred', topic=44,
      angles=[('a', '用可穿戴/IMU 数据估计动力学指标', 'Estimating kinetics from wearable/IMU data',
               [AI4, [T('joint moment'), T('joint moments'), T('ground reaction force'), T('ground reaction forces'), T('kinetics')],
                [T('inertial measurement unit'), T('IMU'), T('wearable'), T('wearables')]])]),
 dict(id='L5', src='L', zh='大语言模型/生成式 AI 与运动医学', en='Large language models / generative AI in sports medicine',
      base=[LLM4, [M('Sports Medicine'), T('sports medicine'), M('Athletic Injuries'), T('sports injury'), T('exercise')]], design='map', topic=42,
      angles=[('a', 'LLM 生成运动处方的质量与安全性', 'Quality and safety of LLM-generated exercise prescriptions',
               [LLM4, [T('exercise prescription'), T('exercise program'), T('exercise programme'), T('training program'), T('training plan')]]),
              ('b', 'LLM 运动营养建议的准确性', 'Accuracy of LLM sports-nutrition advice',
               [LLM4, [T('nutrition'), T('dietary'), T('diet')], [T('sport'), T('sports'), T('athletes'), T('exercise')]])]),
 dict(id='L6', src='L', zh='运动医学 AI 研究的报告质量与偏倚（元研究）', en='Reporting quality and bias of AI studies in sports medicine (meta-research)',
      base=[AI4, [M('Sports Medicine'), T('sports medicine'), T('sports science'), T('sport science'), M('Athletic Injuries')],
            [T('risk of bias'), T('reporting quality'), T('TRIPOD'), T('PROBAST'), T('reporting guideline')]], design='map', topic=42, angles=[]),
 dict(id='L7', src='L', zh='数字孪生与运动/体育', en='Digital twins in sport and exercise', base=[[T('digital twin'), T('digital twins')]], design='map', topic=42, angles=[]),
 dict(id='L8', src='L', zh='运动员数据隐私、伦理与 AI 治理', en='Athlete data privacy, ethics and AI governance',
      base=[[T('privacy'), T('ethics'), T('ethical'), T('data protection'), T('data governance')],
            [M('Wearable Electronic Devices'), T('wearable'), T('artificial intelligence'), T('machine learning'), T('athlete monitoring')], ATHL + [T('sport')]],
      design='map', topic=41, angles=[]),
 # ---------------- Zwack et al. 2025: 36 sport-science journals ----------------
 dict(id='Z1', src='Z', zh='身体活动的设备测量（加速度计/可穿戴）', en='Device-based measurement of physical activity', base=[PAM, VALID, PA], design='pred', topic=41,
      angles=[('a', '轮椅使用者/残障人群的身体活动测量', 'Measuring physical activity in wheelchair users and people with disabilities',
               [PAM, PA, [T('wheelchair'), T('wheelchair users'), T('spinal cord injury'), T('disability'), T('disabilities')]]),
              ('b', '智能戒指/新一代消费级设备的效度', 'Validity of smart rings and new consumer wearables',
               [[T('smart ring'), T('Oura'), T('smartwatch'), T('smartwatches')], VALID, PA + [T('sleep'), T('heart rate')]])]),
 dict(id='Z2', src='Z', zh='ACL 重建与术后', en='ACL reconstruction and the post-operative period', base=[ACLR], design='int', topic=0,
      angles=[('a', '女性运动员 ACL 重建后的重返运动与再损伤', 'Return to sport and re-injury after ACLR in female athletes',
               [ACLR, [T('female'), T('women'), T('sex differences'), T('sex-specific')], [T('return to sport'), T('return to play'), T('reinjury'), T('second injury')]]),
              ('b', '心理准备度（ACL-RSI/恐惧再伤）', 'Psychological readiness (ACL-RSI, fear of re-injury)',
               [ACLR, [T('psychological readiness'), T('ACL-RSI'), T('kinesiophobia'), T('fear of reinjury'), T('fear of re-injury')]]),
              ('c', 'ACL 重建后的血流限制训练', 'Blood flow restriction training after ACLR',
               [ACLR, [M('Blood Flow Restriction Therapy'), T('blood flow restriction')]])]),
 dict(id='Z3', src='Z', zh='女性运动员', en='Female athletes', base=[FEM], design='assoc', topic=36,
      angles=[('a', '月经周期与运动损伤风险', 'Menstrual cycle and injury risk',
               [[M('Menstrual Cycle'), T('menstrual cycle'), T('menstrual phase')], [T('injury'), T('injuries'), T('injury risk')], ATHL + [T('sport'), T('sports')]]),
              ('b', '产后重返运动（运动员）', 'Postpartum return to sport in athletes',
               [[M('Postpartum Period'), T('postpartum'), T('postnatal'), T('post-partum')], [T('return to sport'), T('return to running'), T('athletes'), T('elite')]]),
              ('c', '围绝经期/绝经与女性运动员（含大师级运动员）', 'Perimenopause/menopause in female (incl. masters) athletes',
               [[M('Menopause'), T('menopause'), T('perimenopause'), T('menopausal')], [T('athletes'), T('masters athletes'), T('female athletes'), T('sportswomen')]]),
              ('d', '女性运动员的盆底功能障碍/尿失禁', 'Pelvic floor dysfunction / urinary incontinence in female athletes',
               [[M('Urinary Incontinence'), T('urinary incontinence'), T('pelvic floor')], [T('athletes'), T('female athletes'), T('sportswomen'), T('high-impact')]])]),
 dict(id='Z4', src='Z', zh='抗阻训练', en='Resistance training', base=[RT], design='int', topic=5,
      angles=[('a', '速度控制训练（VBT）', 'Velocity-based training (VBT)',
               [[T('velocity-based training'), T('velocity based training'), T('velocity-based resistance training')]]),
              ('b', '抗阻训练与睡眠', 'Resistance training and sleep', [RT, [M('Sleep'), T('sleep quality'), T('insomnia'), T('sleep')]]),
              ('c', '围绝经期/绝经女性的抗阻训练', 'Resistance training in peri-/postmenopausal women',
               [RT, [M('Menopause'), T('menopause'), T('perimenopause'), T('postmenopausal'), T('menopausal')]])]),
 dict(id='Z5', src='Z', zh='间歇训练（HIIT/SIT）', en='Interval training (HIIT/SIT)', base=[HIIT], design='int', topic=6,
      angles=[('a', '"运动零食"/极低量高强度活动（VILPA）', 'Exercise snacks / vigorous intermittent lifestyle physical activity (VILPA)',
               [[T('exercise snacks'), T('exercise snack'), T('exercise snacking'), T('vigorous intermittent lifestyle physical activity'), T('VILPA')]]),
              ('b', 'HIIT 与儿童青少年认知/执行功能', 'HIIT and cognition/executive function in children and adolescents',
               [HIIT, [T('cognitive'), T('cognition'), T('executive function')], [T('children'), T('adolescents'), T('students')]])]),
 dict(id='Z6', src='Z', zh='腘绳肌损伤', en='Hamstring injury', base=[HAM], design='assoc', topic=3,
      angles=[('a', '女性运动员的腘绳肌损伤', 'Hamstring injury in female athletes', [HAM, [T('female'), T('women'), T('female athletes')]]),
              ('b', '高速跑/冲刺暴露与腘绳肌损伤', 'High-speed running / sprint exposure and hamstring injury',
               [HAM, [T('high-speed running'), T('sprint exposure'), T('sprinting'), T('GPS')]]),
              ('c', '重返赛场标准与再损伤', 'Return-to-play criteria and re-injury',
               [HAM, [T('return to play'), T('return to sport'), T('reinjury'), T('re-injury')]])]),
 dict(id='Z7', src='Z', zh='肌腱病', en='Tendinopathy', base=[TEND], design='int', topic=2,
      angles=[('a', '等长训练的镇痛效果', 'Isometric exercise for pain relief', [TEND, [T('isometric'), T('isometric exercise'), T('isometric contraction')]]),
              ('b', '绝经/性激素与肌腱病', 'Menopause, sex hormones and tendinopathy',
               [TEND, [T('menopause'), T('postmenopausal'), T('estrogen'), T('oestrogen'), T('sex hormones')]])]),
 dict(id='Z8', src='Z', zh='运动员心理健康（从表现心理转向行为心理）', en='Athlete mental health (from performance to behavioural psychology)',
      base=[ATHL, MH], design='assoc', topic=46,
      angles=[('a', '残奥/残疾运动员的心理健康', 'Mental health of para-athletes',
               [[T('para athletes'), T('para-athletes'), T('Paralympic'), T('athletes with disabilities'), T('para sport')], MH]),
              ('b', '教练员的心理健康与倦怠', 'Mental health and burnout of coaches',
               [[T('coaches'), T('coach'), T('coaching')], MH, [T('sport'), T('sports'), T('athletes')]]),
              ('c', '运动员心理健康素养与求助干预', 'Mental-health literacy and help-seeking interventions for athletes',
               [ATHL, [T('mental health literacy'), T('help-seeking'), T('help seeking')]])]),
 dict(id='Z9', src='Z', zh='运动相关脑震荡', en='Sport-related concussion', base=[CONC, SPCTX], design='assoc', topic=1,
      angles=[('a', '残奥/残疾运动员的脑震荡', 'Concussion in para-athletes',
               [CONC, [T('para athletes'), T('para-athletes'), T('Paralympic'), T('athletes with disabilities'), T('para sport')]]),
              ('b', '有氧运动作为脑震荡治疗', 'Aerobic exercise as concussion treatment',
               [CONC, [T('aerobic exercise'), T('exercise treatment'), T('subsymptom'), T('sub-symptom')]]),
              ('c', '血液生物标志物（GFAP/UCH-L1/NfL）', 'Blood biomarkers (GFAP, UCH-L1, NfL)',
               [CONC, SPCTX, [T('GFAP'), T('UCH-L1'), T('neurofilament'), T('blood biomarkers'), T('serum biomarkers')]])]),
 dict(id='Z10', src='Z', zh='投掷类损伤（棒球/肘内侧副韧带等）', en='Throwing injuries (baseball, UCL)',
      base=[[T('throwing'), T('pitchers'), T('pitching'), T('baseball')], [M('Athletic Injuries'), T('injury'), T('injuries'), T('ulnar collateral ligament')]], design='assoc', topic=4, angles=[]),
 # ---------------- "faded" streams in Zwack et al.: check publication trends ----------------
 dict(id='F1', src='Z', zh='无氧能力', en='Anaerobic capacity', base=[[T('anaerobic capacity'), T('anaerobic power'), T('Wingate'), T('anaerobic performance')]], design='int', topic=9, angles=[]),
 dict(id='F2', src='Z', zh='离心训练', en='Eccentric training', base=[[T('eccentric training'), T('eccentric exercise'), T('eccentric exercises'), T('flywheel'), T('Nordic hamstring')]], design='int', topic=5, angles=[]),
 dict(id='F3', src='Z', zh='过度训练', en='Overtraining', base=[[T('overtraining'), T('overreaching'), T('overtraining syndrome')]], design='assoc', topic=10, angles=[]),
 dict(id='F4', src='Z', zh='热应激', en='Heat stress', base=[[T('heat stress'), T('heat illness'), T('exertional heat'), T('heat acclimation'), T('heat acclimatization'), T('hyperthermia')]], design='int', topic=53, angles=[]),
 dict(id='F5', src='Z', zh='运动代谢（底物氧化/乳酸/糖原）', en='Exercise metabolism (substrate oxidation, lactate, glycogen)',
      base=[[T('substrate oxidation'), T('fat oxidation'), T('lactate'), T('glycogen')]], design='int', topic=39, angles=[]),
]
