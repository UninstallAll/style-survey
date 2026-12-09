# 验证集标注

在 `review/human_labels.csv` 的 `human_value` 列填写你的判断，取值和 `llm_value` 用同一套说法。脚本已经算过的数量不用填。

## SYS · CHI 2025 · Toyteller: AI-powered Visual Storytelling Through Toy-Playing with Character Symbols

- **title_form**： 系统名加副标题
  证据：Toyteller: AI-powered Visual Storytelling Through Toy-Playing with Character Symbols
- **abstract_moves**：s1 目标；s2 背景；s3 方法
  证据：We introduce Toyteller, an AI-powered storytelling system
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 研究目标；p4 方法概述；p5 贡献；p6 论文结构；p7 贡献
  证据：Generative AI technologies, such as large language models (LLMs) [12,61], have enabled many new forms of AI-supported storytelling
- **intro_claims**：s1 claim=False;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=False;cited=False；s6 claim=False;cited=False；s7 claim=False;cited=False；s8 claim=True;cited=True
  证据：stories are often expressed through modalities beyond natural language [37]
- **rq_form**：Introduction 目标陈述
  证据：In this work, we introduce Toyteller, an AI-powered visual storytelling system that adopts the movement of character symbols as both an output modality and a steering input.
- **related_organization**： 按主题
  证据：Related Work 2.1 Toy-Playing for Storytelling
- **related_gap**： 有
  证据：We introduce a storytelling system that leverages symbol motions for toy-playing interactions while overcoming technical limitations in previous work.
- **closest_work**： 方法
  证据：We introduce a storytelling system that leverages symbol motions for toy-playing interactions while overcoming technical limitations in previous work.
- **contributions**：1 交互；2 系统
  证据：A novel interaction of toy-playing for AI-powered storytelling, which leverages the motion of character symbols as both a means
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：how the HCI community could drive interactional and technical innovations in human-AI interaction research
- **method_report**：系统架构图 有；实现细节 有；可复现信息 部分；基线 没有；评估指标 没有；评估设置 没有
  证据：we designed Toyteller to have an intermediate translational layer (Figure 7)
- **results_report**：技术评估与用户评估的比重 部分；失败案例或错误分析 部分
  证据：We technically evaluated Toyteller on its capability to 1) recognize action information from symbol motions
- **discussion_moves**：p1 设计启示；p2 与文献对话；p3 结果总结
  证据：How can we best leverage these vague input approaches in the design of future AI-powered storytelling tools?
- **named_framework**： 有：Toyteller
  证据：We present Toyteller, which facilitates human-AI visual storytelling via toy-playing interactions.
- **design_implications**：1 2；2 2；3 1；4 2
  证据：toy-playing interaction would be clearly appropriate in tools aimed purely at supporting ideation
- **game_cases**： missing，0款
- **game_intro**： 背景小节、截图、机制图、术语表、玩法示例
  证据：We introduce Toyteller, an AI-powered storytelling system where users generate a mix of story text and visuals by directly manipulating character symbols like they are toy-playing.
- **ludography**： 没有
- **game_terms**：Toyteller 不解释；toy-playing 整句定义；LLMs 括注；Charades dataset 括注；action embedding 括注；motion2action 不解释；motion2char 不解释；proactive action+char2motion 不解释
  证据：We introduce Toyteller, an AI-powered storytelling system where users generate a mix of story text and visuals
- **claim_strength**： 强0.1 中0.35 保守0.55
  证据：We suggest that toy-playing interaction would be clearly appropriate in tools aimed purely at supporting ideation
- **limitations_impact**： 0条，写了影响0，写了应对0

## THE · CHI 2026 · Game-Based and Gamified Robotics Education: A Comparative Systematic Review and Design Guidelines

- **title_form**： 名词短语
  证据：Game-Based and Gamified Robotics Education: A Comparative Systematic Review and Design Guidelines
- **abstract_moves**：s1 背景；s2 问题或缺口；s3 目标；s4 方法；s5 结果；s6 贡献或意义
  证据：Robotics education fosters computational thinking, creativity, and problem-solving, but remains challenging due to technical complexity.
- **abstract_numbers**： 有
  证据：analyzing 95 studies from 12,485 records across four databases (2014)(2015)(2016)(2017)(2018)(2019)(2020)(2021)(2022)(2023)(2024)(2025)
- **intro_moves**：p1 建立领域；p2 建立领域；p3 指出缺口；p4 研究目标；p5 研究问题；p6 研究问题；p7 方法概述；p8 方法概述
  证据：In recent years, the increased focus on STEM (Science, Technology, Engineering, Mathematics) education has ignited greater interest in robotics as a viable solution to real-world challenges
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=False；s4 claim=True;cited=True；s5 claim=True;cited=False；s6 claim=True;cited=True；s7 claim=True;cited=True；s8 claim=True;cited=True
  证据：[138,181]
- **rq_form**：INTRODUCTION 显式编号
  证据：we investigate the following research questions: • RQ1: What game-based and gamified approaches have been employed
- **related_organization**： 按主题
  证据：2.1 Game-based Learning and Gamification
- **related_gap**： 没有
- **closest_work**： missing
- **contributions**：1 贡献陈述；2 贡献陈述；3 贡献陈述；4 贡献陈述
  证据：Our contribution here offers the first comparative synthesis of GBL and gamification in robotics education.
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：actionable guidance for educators and designers while sharpening theoretical accounts
- **method_report**：理论来源 部分；核心概念的定义 部分；案例的选择理由 没有
  证据：Constructivist learning theory (originally developed by Piaget [130,131]) in robotics education holds that learners build knowledge by making and manipulating programmable artifacts
- **results_report**：论证如何推进 按技能层级分类归纳证据
  证据：The effects of different levels of robotics-related skills on learning outcomes were diverse
- **discussion_moves**：p1 局限；p2 设计启示；p3 未来工作；p4 未来工作；p5 局限；p6 局限；p7 结果总结；p8 向游戏之外推广
  证据：several challenges were also identified
- **named_framework**： 有：three-staged learner progression model
  证据：these guidelines incorporate a threestaged learner progression model, enabling designers to address the continuum from novice to expert learners
- **design_implications**：count 0
- **game_cases**： missing，0款
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：GBL 括注；STEM 括注；PRISMA 不解释；MMAT 括注；ROBINS-I 不解释
  证据：Game-based learning (GBL) and gamification offer engagement benefits
- **claim_strength**： 强0.1 中0.35 保守0.55
  证据：our guidelines should be interpreted as qualitative, designoriented patterns rather than prescriptive recommendations
- **limitations_impact**： 3条，写了影响0，写了应对0
  证据：several challenges were also identified

## DES · CHI 2024 · Tunnel Runner: a Proof-of-principle for the Feasibility and Benefits of Facilitating Players' Sense of Control in Cognitive Assessment Games

- **title_form**： 名词短语
  证据：Tunnel Runner: a Proof-of-principle for the Feasibility and Benefits of Facilitating Players' Sense of Control in Cognitive Assessment Games
- **abstract_moves**：s1 背景；s2 问题或缺口；s3 目标；s4 方法；s5 结果
  证据：Cognitive assessment games attempt to improve cognitive assessment's experience and data quality by implementing game-like features
- **abstract_numbers**： 有
  证据：𝑛 1 =117, 𝑛 2 =121
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 指出缺口；p4 研究目标；p5 方法概述；p6 研究问题；p7 方法概述
  证据：Cognitive functions enable individuals to adapt to the uncertainty and ever-changing demands of the modern world
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=False；s5 claim=True;cited=False；s6 claim=True;cited=True；s7 claim=True;cited=True；s8 claim=True;cited=True
  证据：Cognitive functions enable individuals to adapt to the uncertainty and ever-changing demands of the modern world [26]
- **rq_form**：引言末段，在“我们开展了两个在线研究（𝑛 1 =117 和 𝑛 2 =121）……”之后 目标陈述
  证据：以下研究目标：RG1：评估玩家是否表现出预期的行为模式
- **related_organization**： 没有相关工作
- **related_gap**： missing
- **closest_work**： 没有
- **contributions**：1 contribution
  证据：As such, we contribute a justification and a foundation for, along with a first glimpse into what should be the next step in the evolution of cognitive games
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：we contribute a justification and a foundation for, along with a first glimpse into what should be the next step in the evolution of cognitive games
- **method_report**：设计过程的记录 没有；迭代次数 没有；作品呈现方式 部分；反思方法 没有
  证据：Tunnel Runner, which always preceded the cognitive tasks
- **results_report**：论证如何推进 部分
  证据：The proposed approach is validated through a design science research process, including problem identification, artifact design, and evaluation.
- **discussion_moves**：p1 结果总结；p2 与文献对话；p3 结果总结；p4 与文献对话；p5 结果总结；p6 与文献对话；p7 结果总结；p8 与文献对话
  证据：we compared Tunnel Runner's players' experience against standard flanker and stop signal tasks (RG4). We found substantial improvements to players' experience
- **named_framework**： 有：Tunnel Runner
  证据：we establish Tunnel Runner as a cognitive assessment system that can obtain valid and reliable cognitive measurements
- **design_implications**：1 2；2 3；3 2
  证据：enhanced player control can help cognitive games achieve greater experiential benefits than the modest benefits previously observed
- **game_cases**： 自制游戏，1款
  证据：Tunnel Runner is an infinite runner game built in Unity 3D using the Unity Experimental Framework (UXF)
- **game_intro**： background section、screenshot、mechanism diagram、glossary、gameplay example
  证据：We picked an infinite runner game for its simple yet flexible core gameplay mechanics
- **ludography**： 没有
- **game_terms**：flanker task 括注；stop-signal task 括注；Iowa gambling task 不解释；inhibitory control 整句定义；interference control 括注；response inhibition 括注；decision-making under uncertainty 整句定义；decision-making under risk 整句定义
  证据：such as flanker [33] and stop-signal [58,59] tasks
- **claim_strength**： 强0.3 中0.45 保守0.25
  证据：we establish Tunnel Runner as a cognitive assessment system that can obtain valid and reliable cognitive measurements along with large experiential benefits
- **limitations_impact**： 2条，写了影响2，写了应对1
  证据：the ice challenge may have required cognitive flexibility

## EQL · CHI 2026 · Radical Gender Neutrality: Agender Euphoria in Gaming and Play Experiences

- **title_form**： 名词短语
  证据：Radical Gender Neutrality: Agender Euphoria in Gaming and Play Experiences
- **abstract_moves**：s1 背景；s2 结果；s3 结果；s4 结果；s5 贡献或意义；s6 方法
  证据：## Abstract
- **abstract_numbers**： 有
  证据：Figure 1: Screenshots from Fields of Mistria, a game that elicited agender euphoria experiences. Left: P18 noted that the pixilated, "chibi" art style enables flexible gendering of characters. Right: Three
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 建立领域；p4 建立领域；p5 建立领域；p6 指出缺口；p7 建立领域；p8 指出缺口
  证据：Video games are designed to give rise to positive, pleasurable, and often meaningful experiences.
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=True;cited=True；s7 claim=True;cited=True；s8 claim=True;cited=False
  证据：A diversity of players enjoy games [134].
- **rq_form**：Introduction 目标陈述
  证据：Our overarching research question (RQ) was: Can games enable agender euphoric experiences?
- **related_organization**： 按主题
  证据：We begin with a primer on gender and agender identities, games, and gender euphoria, which heavily informed our approach and analysis. We also cover the emergent literature on gender expression
- **related_gap**： 部分
  证据：which heavily informed our approach and analysis
- **closest_work**： 没有
- **contributions**：1 knowledge；2 design；3 social
  证据：Thick descriptions of agender euphoria contextualized to a range of games and play experiences for a diversity of players who identify within and beyond the agender continuum.
- **contribution_audience**： 游戏研究者、开发者或设计师、HCI研究者
  证据：Guidelines for game designers to enable these experiences, notably how to design the radically gender-neutral player experiences many desire
- **method_report**：招募方式 部分；样本描述 部分；伦理审批 有；数据收集方式 有；分析方法及其引用 有；编码人数与一致性或反思 没有；作者立场 没有
  证据：We conducted an online survey, replicating and expanding on the procedures for eudaimonic UX [94] and maldaimonic game UX [130,131].
- **results_report**：论点引语分析完整 没有；引语后有分析 没有；与其他参与者或文献对照 有；主题如何命名 有；小样本如何定位 部分；论证如何推进 先呈现实质发现与描述统计，再将情感类别与既有欣快感文献对照，最后用定量相关分析佐证
  证据：These affective states map onto the existing euphoria literature beyond agender identities
- **discussion_moves**：p1 与文献对话；p2 局限；p3 其他；p4 未来工作；p5 向游戏之外推广
  证据：Still, the accounts clearly reflect elements of gender euphoric experiences
- **named_framework**： 有：agender euphoria;radical gender neutrality
  证据：We highlight findings of agender euphoria as its own concept next
- **design_implications**：1 1；2 1
  证据：For game designers, design and playtest agender euphoric experiences with players of all genders.
- **game_cases**： 商业游戏，1款
  证据：Figure 1: Screenshots from Fields of Mistria, a game that elicited agender euphoria experiences.
- **game_intro**： background section
  证据：We begin with a primer on gender and agender identities, games, and gender euphoria, which heavily informed our approach and analysis.
- **ludography**： 没有
- **game_terms**：agender 整句定义；gender euphoria 整句定义；Game mechanics 整句定义；player representation 整句定义；Game rules 整句定义；Game play 整句定义；CIT 整句定义；agender euphoria 整句定义
  证据：defines an agender individual as a person who does not find the notion of gender relevant to their self-identity
- **claim_strength**： 强0.15 中0.35 保守0.5
  证据：Our findings show coverage of known agender expressions
- **limitations_impact**： 6条，写了影响0，写了应对0
  证据：Future work should sample outside of Anglocentric and WEIRD contexts.

## TEC · UIST 2024 · MobilePoser: Real-Time Full-Body Pose Estimation and 3D Human Translation from IMUs in Mobile Consumer Devices

- **title_form**： 系统名加副标题
  证据：MobilePoser: Real-Time Full-Body Pose Estimation and 3D Human Translation from IMUs in Mobile Consumer Devices
- **abstract_moves**：s1 背景
  证据：Figure 1: MobilePoser uses any subset of consumer mobile devices (phones, watches, earbuds) available to estimate full-body pose and global translation.
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 研究目标；p4 方法概述
  证据：Full-body motion capture has numerous applications in gaming, fitness, and virtual and augmented reality (VR/AR), enabling immersive experiences and context-aware interactions.
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=False；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=False；s6 claim=True;cited=False；s7 claim=True;cited=True；s8 claim=True;cited=False
  证据：enabling less intrusive and occlusionfree user digitization [3].
- **rq_form**：INTRODUCTION 目标陈述
  证据：In this work, we present MobilePoser, a real-time user digitization technique that tracks both poses and global movement
- **related_organization**： 没有相关工作
  证据：RELATED WORK 2.1 User Digitization with External Sensors
- **related_gap**： 没有
- **closest_work**： 结果
  证据：compared to IMUPoser, which considers the same device-location combinations, we perform significantly better displaying a 12.4% and 18.2% decrease in vertex error
- **contributions**：1 方法/系统
  证据：we present MobilePoser, a real-time user digitization technique that tracks both poses and global movement
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：applications in gaming, fitness, and virtual and augmented reality (VR/AR)
- **method_report**：系统架构图 部分；实现细节 有；可复现信息 部分；基线 没有；评估指标 没有；评估设置 没有
  证据：our model expects IMU data from the five predefined body locations
- **results_report**：技术评估与用户评估的比重 部分；失败案例或错误分析 没有
  证据：We show both qualitative and quantitative results, and also run ablation studies to evaluate our translation estimation design choices.
- **discussion_moves**：p1 局限；p2 局限；p3 局限；p4 其他；p5 结果总结
  证据：there are several limitations and opportunities for future work. First, as a purely inertial-based technique, MobilePoser's translation estimation is still susceptible to drift
- **named_framework**： 有：MobilePoser
  证据：we present MobilePoser, a real-time, on-device system for estimating full-body pose and translation using IMUs in consumer mobile devices
- **design_implications**：count 0
- **game_cases**： 泛指，0款
  证据：Full-body motion capture has numerous applications in gaming, fitness, and virtual and augmented reality (VR/AR)
- **game_intro**： smartphones、smartwatches、earbuds
  证据：any subset of three consumer devices: smartphones, smartwatches, and earbuds.
- **ludography**： 没有
- **game_terms**：IMU 括注；VR/AR 括注；SMPL 不解释；bi-LSTM 不解释；foot skating 不解释；UWB 不解释；AMASS 不解释
  证据：inertial measurement unit (IMU) based techniques
- **claim_strength**： 强0.2 中0.4 保守0.4
  证据：MobilePoser achieves state-of-the-art accuracy while remaining lightweight and efficient. Our extensive evaluation on public datasets demonstrates clear improvements over prior work
- **limitations_impact**： 3条，写了影响2，写了应对3
  证据：there are several limitations and opportunities for future work. First, as a purely inertial-based technique, MobilePoser's translation estimation is still susceptible to drift

## SYS · UIST 2025 · Branch Explorer: Leveraging Branching Narratives to Support Interactive 360° Video Viewing for Blind and Low Vision Users

- **title_form**： 系统名加副标题
  证据：Branch Explorer: Leveraging Branching Narratives to Support Interactive 360° Video Viewing
- **abstract_moves**：s1 目标；s2 方法；s3 背景
  证据：Branch Explorer transforms 360°videos into branching narratives
- **abstract_numbers**： 有
  证据：Figure 1: Branch Explorer transforms 360°videos into branching narratives
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 研究目标；p4 研究问题；p5 方法概述；p6 方法概述；p7 贡献
  证据：360°video has revolutionized storytelling by providing users with an interactive and immersive viewing experience
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=True;cited=True；s7 claim=True;cited=True；s8 claim=True;cited=True
  证据：360°video has revolutionized storytelling by providing users with an interactive and immersive viewing experience [46,67,73].
- **rq_form**：INTRODUCTION 第4段（To address this limitation...） 目标陈述
  证据：To understand BLV viewers' needs and preferences for interacting with 360°videos via branching narratives, we conducted a formative study
- **related_organization**： 按主题
  证据：Our work extends prior research in three areas: (1) 360°video accessibility for BLV users, (2) 360°video viewing techniques, and (3) visual media accessibility for BLV users.
- **related_gap**： 部分
  证据：Our work extends prior research in three areas
- **closest_work**： 没有
- **contributions**：1 需求发现；2 系统；3 评估研究
  证据：We identify the needs and preferences of BLV viewers for interacting with 360°videos through branching narratives, derived from a formative study
- **contribution_audience**： HCI研究者、开发者或设计师
  证据：we highlight implications for supporting accessible exploration of visual media in broader contexts, such as 2D videos and virtual environments
- **method_report**：系统架构图 没有；实现细节 有；可复现信息 部分；基线 有；评估指标 有；评估设置 有
  证据：The system is implemented as an iPhone application, tested on an iPhone 15 with AirPods Pro (second generation). Phone gestures and head movements are detected using the Core-Motion API.
- **results_report**：技术评估与用户评估的比重 部分；失败案例或错误分析 有
  证据：We evaluated Branch Explorer using the 360°video dataset from [86], which contains eighteen videos across five genres
- **discussion_moves**：p1 结果总结；p2 其他；p3 向游戏之外推广；p4 其他；p5 未来工作；p6 未来工作；p7 局限；p8 结果总结
  证据：User evaluations showed that Branch Explorer significantly enhanced user agency, immersion, and engagement
- **named_framework**： 有：Branch Explorer
  证据：Branch Explorer leverages branching narratives to enable interactive and immersive 360°video viewing for BLV users.
- **design_implications**：1 2；2 2；3 2
  证据：future work could explore simple on-screen gestures (e.g., a triple tap) to mitigate this issue
- **game_cases**： missing，0款
- **game_intro**： 背景小节、截图、机制图、术语表、玩法示例
  证据：The figure shows the 360°video HELP (available at: https://youtu.be-G-XZhKqQAHU).
- **ludography**： 没有
- **game_terms**：360°video 不解释；BLV 括注；AD 括注；branching narratives 整句定义；branching points 不解释；picture-in-picture previews 不解释；Coherent Narration Generation 整句定义
  证据：360°video has revolutionized storytelling by providing users with an interactive and immersive viewing experience
- **claim_strength**： 强0.1 中0.3 保守0.6
  证据：Our formative study revealed three key considerations for supporting 360°video interaction through branching narratives
- **limitations_impact**： 3条，写了影响2，写了应对3
  证据：The system uses a fully automated pipeline to generate branch narrations, which introduces errors due to hallucinations, non-ideal viewport composition, or inconsistent object references. These limitations could be mitigated through

## EQN · UIST 2025 · Subthreshold Jitter in VR Can Induce Visual Discomfort

- **title_form**： 名词短语
  证据：Subthreshold Jitter in VR Can Induce Visual Discomfort
- **abstract_moves**： missing
- **abstract_numbers**： missing
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 研究目标；p4 研究问题；p5 贡献
  证据：One of the most critical and complex problems to address in virtual reality (VR) head-mounted displays (HMDs) is mitigating visuallyinduced motion sickness (VIMS) and visual discomfort.
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=False；s6 claim=True;cited=False；s7 claim=True;cited=True；s8 claim=True;cited=True
  证据：a significant body of work has emerged to identify important contributing factors and correlates to visual discomfort that arise from visual-vestibular conflicts (VVCs) [2,11,14,51]
- **rq_form**：INTRODUCTION 目标陈述
  证据：In this work, we demonstrate that sinusoidal jitter error added to an HMD's IMU which does not result in perceptible image quality artifacts can lead to elevated discomfort
- **related_organization**： 按主题
  证据：VIMS in HMDs. ... VIMS Measurement Methods and Study Design. ... Jitter and World-Locked Rendering.
- **related_gap**： 有
  证据：The current study is the first, to our knowledge, that investigates whether small, subthreshold jitter can accumulate to exacerbate VIMS over long durations
- **closest_work**： 没有
- **contributions**：1 contribution；2 contribution；3 contribution
  证据：We present a psychophysical jitter detection experiment in a jitter-free stereoscopic display and identify peak jitter sensitivity of 0.77 arcmin at 12 Hz.
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：These results are used to design an in-HMD comfort study on subthreshold jitter.
- **method_report**：实验设计 有；样本量依据 没有；测量工具及信效度 部分；统计方法 有；效果量和置信区间 没有；预注册 没有
  证据：Participants completed a two-interval forced-choice (2IFC) task after each trial
- **results_report**：结果按研究问题或假设组织 部分；统计报告格式 部分；论证如何推进 先描述心理测量函数与阈值提取方法，再报告参与者敏感性结果及二次多项式拟合，最后转向视觉舒适度多 session 研究并说明统计模型
  证据：Across participants (N =9), sensitivity to jitter was greater in the XY axes compared to Z
- **discussion_moves**：p1 结果总结；p2 设计启示；p3 其他；p4 结果总结
  证据：We measured device-agnostic perceptual thresholds for jitter detection across temporal frequency and orientation (Experiment 1)
- **named_framework**： 没有
- **design_implications**：1 3；2 3；3 3
  证据：The safest and most sound way to study the effects of specific VIMS manipulations is therefore to run repeated-measures studies with an unadulterated HMD baseline.
- **game_cases**： 商业游戏，1款
  证据：Participants played Cubism, a virtual 3D puzzle game in "immersive VR mode."
- **game_intro**： Meta Quest 3 HMD、LG OLED TV、active shutter glasses
  证据：Participants wore a Meta Quest 3 HMD (v72.0) outfitted with aftermarket Quest Elite head straps
- **ludography**： 没有
- **game_terms**：visually induced motion sickness (VIMS) 括注；head-mounted displays (HMDs) 括注；visual-vestibular conflicts (VVCs) 括注；interpupillary distance (IPD) 括注；two-interval forced-choice (2IFC) 括注；visual acuity 不解释；stereoacuity 不解释；psychometric function 不解释
  证据：visuallyinduced motion sickness (VIMS)
- **claim_strength**： 强0.3 中0.4 保守0.3
  证据：The results of Experiment 1 show individuals are most sensitive to jitter at 12 Hz in VR.
- **limitations_impact**： 0条，写了影响0，写了应对0

## SYS · FDG 2025 · The Procedural Content Generation Benchmark: An Open-source Testbed for Generative Challenges in Games

- **title_form**： 名词短语
  证据：The Procedural Content Generation Benchmark: An Open-source Testbed for Generative Challenges in Games
- **abstract_moves**：s1 目标；s2 方法；s3 方法；s4 方法；s5 贡献或意义；s6 方法；s7 结果
  证据：This paper introduces the Procedural Content Generation Benchmark for evaluating generative algorithms
- **abstract_numbers**： 有
  证据：The benchmark comes with 12 game-related problems with multiple variants on each problem.
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 研究目标
  证据：Scientific and technological progress requires reliable means of measuring the performance of methods and machines.
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=False；s3 claim=True;cited=False；s4 claim=False;cited=False；s5 claim=True;cited=True；s6 claim=True;cited=False；s7 claim=True;cited=False；s8 claim=True;cited=True
  证据：were two games-among 100 games in the Arcade Learning Environment [4]-which showcased the problems with deep RL approaches and pushed researchers to innovate [14].
- **rq_form**：Introduction 目标陈述
  证据：In this paper, we introduce the Procedural Content Generation Benchmark (PCG Benchmark) which marks the first step towards standardizing problems in the generative space in games.
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： 没有
- **contributions**：1 contribution
  证据：In this paper, we introduce the Procedural Content Generation Benchmark (PCG Benchmark) which marks the first step towards standardizing problems in the generative space in games.
- **contribution_audience**： 游戏研究者、HCI研究者
  证据：Having quantifiable measures of usefulness allows AI researchers to identify and address limitations in current algorithms. There are currently very few benchmarks in Procedural Content Generation (PCG)
- **method_report**： missing
- **results_report**：技术评估与用户评估的比重 部分；失败案例或错误分析 部分
  证据：The above experiments highlight how different the problems included in the PCG Benchmark are in terms of generating feasible, unique, or controlled individuals.
- **discussion_moves**：p1 结果总结；p2 向游戏之外推广；p3 局限；p4 结果总结
  证据：We tested three different baseline algorithms (random, evolutionary strategy, and genetic algorithm) against all 12 problems
- **named_framework**： 有：PCG Benchmark
  证据：The PCG Benchmark provides an interface that is easy to use and extend, similar to the OpenAI Gym [7]. The framework comes with 12 problems from the get-go that span
- **design_implications**：count 0
- **game_cases**： generic，0款
  证据：The PCG Benchmark includes 12 PCG problems, each with its own representation, control parameters, quality, diversity, and controllability criteria.
- **game_intro**： 截图、机制图、术语表、玩法示例
  证据：comes with 12 game-related problems with multiple variants on each problem. Problems vary from creating levels of different kinds to creating rule sets for simple arcade games. Each problem has
- **ludography**： 没有
- **game_terms**：PCG 不解释；Procedural Content Generation 不解释；generative algorithms 不解释；Reinforcement Learning 括注；RL 括注；PCG Benchmark 脚注；OpenAI Gym 不解释；quality diversity 不解释
  证据：PCG is central to technical games research.
- **claim_strength**： 强0.15 中0.45 保守0.4
  证据：We believe that the PCG Benchmark is a first step towards comparing generative algorithms
- **limitations_impact**： 0条，写了影响0，写了应对0

## THE · FDG 2024 · On the Evaluation of Procedural Level Generation Systems

- **title_form**： 名词短语
  证据：On the Evaluation of Procedural Level Generation Systems
- **abstract_moves**：s1 背景；s2 问题或缺口；s3 目标；s4 目标；s5 方法；s6 结果
  证据：The evaluation of procedural content generation (PCG) systems for generating video game levels is a complex and contested topic.
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 指出缺口；p4 研究目标；p5 贡献；p6 论文结构；p7 论文结构
  证据：Procedural Content Generation (PCG) for game levels and environments has developed into a highly active research over the past two decades
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=True；s3 claim=True;cited=False；s4 claim=False;cited=False；s5 claim=True;cited=False；s6 claim=True;cited=False；s7 claim=True;cited=True；s8 claim=True;cited=True
  证据：ranging from titles from smaller independent studios such as Valheim [25] and Dwarf Fortress [1], to AAA releases
- **rq_form**：INTRODUCTION 目标陈述
  证据：In this paper we provide this by first surveying a large sample of the past 5 years of research in the field
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**：1 taxonomy；2 data/analysis；3 recommendations
  证据：The introduction of a novel taxonomy of evaluative methods used in the field of PCG systems for generating game levels
- **contribution_audience**： 游戏研究者、HCI研究者
  证据：The intention is that this survey will provide several benefits to researchers working within this field.
- **method_report**：理论来源 部分；核心概念的定义 有；案例的选择理由 没有
  证据：overlap almost completely with the three forms of individual level evaluation explained by Togelius et al in their 2011 taxonomy
- **results_report**：论证如何推进 有
  证据：A potential avenue for reducing the impact of this, as well as for making PCG evaluation more robust, is the meta evaluation of PCG search spaces
- **discussion_moves**：p1 结果总结；p2 结果总结；p3 结果总结；p4 结果总结；p5 结果总结；p6 结果总结；p7 其他；p8 局限
  证据：At a high level the results of this survey tell us many things about the practice of PCG research for games
- **named_framework**： 没有
- **design_implications**：1 2；2 2；3 2；4 2；5 2
  证据：the field could be served better in some cases by not using any altogether
- **game_cases**： commercial_and_custom，4款
  证据：Commercial Game, Game Mod or Research Clone-Any systems that produce levels for either a pre-existing commercial game or game mod are included here.
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：PCG 括注；The Gap 整句定义；Generative AI 不解释；LLMs 括注
  证据：Procedural Content Generation (PCG) for game levels and environments has developed
- **claim_strength**： 强0.44 中0.34 保守0.22
  证据：The distribution of features used (Figure 3) is the most challenging category to analyse due to its diversity and scope
- **limitations_impact**： 0条，写了影响0，写了应对0

## DES · FDG 2024 · Climate Club: A Group-based Game to Support Sensemaking of Climate Actions

- **title_form**： 名词短语
  证据：Climate Club: A Group-based Game to Support Sensemaking of Climate Actions
- **abstract_moves**：s1 问题或缺口；s2 目标；s3 方法；s4 方法；s5 贡献或意义
  证据：Although information about addressing the challenge of climate change is widely available, many people struggle in making sense of the actions they can take in the context of their everyday
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 建立领域；p3 指出缺口；p4 研究目标；p5 方法概述
  证据：Climate change is one of the major challenges being faced by the world [31,62].
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=True;cited=True；s7 claim=False;cited=True；s8 claim=True;cited=True
  证据：[31,62]
- **rq_form**：INTRODUCTION 目标陈述
  证据：Therefore, we decided to explore how games can help people to 'think through' their decision-making in the context of their constraints and climate actions.
- **related_organization**： 没有相关工作
  证据：BACKGROUND AND RELATED WORK Climate change has become a universal threat to ecological biodiversity as well as human civilization on Earth [38].
- **related_gap**： 没有
  证据：Our research intends to be a part of these solutions locating itself in the context of climate action and university students.
- **closest_work**： missing
- **contributions**：1 贡献陈述
  证据：Our main contribution is in the form of design considerations derived from the study findings
- **contribution_audience**： HCI研究者、开发者或设计师
  证据：design considerations derived from the study findings that could be useful to researchers, designers and educators working in HCI
- **method_report**：设计过程的记录 有；迭代次数 有；作品呈现方式 部分；反思方法 有
  证据：Climate Club was designed using the Tandem Transformational Game Design Process
- **results_report**：论证如何推进 部分
  证据：The candidate themes were discussed with the second author to develop the final themes that were reapplied to the data to refine and finalise the analysis.
- **discussion_moves**：p1 结果总结；p2 局限；p3 结果总结
  证据：We developed and evaluated the Climate Club game to address it.
- **named_framework**： 有：Climate Club game
  证据：We developed and evaluated the Climate Club game to address it.
- **design_implications**：1 2；2 2；3 2
  证据：recommend using role-plays to foster curiosity, empathy and reflection among players
- **game_cases**： 自制游戏，1款
  证据：We present Climate Club, a group-based role-playing card game designed to help people make sense of the climate actions
- **game_intro**： background section、screenshots、mechanism diagram、glossary、gameplay example
  证据：The Character Card provides the challenge and constraints of the role-play. It has 3 sections: scenario, negotiable and nonnegotiable constraints, and details.
- **ludography**： 没有
- **game_terms**： 没有列出
- **claim_strength**： 强0.1 中0.4 保守0.5
  证据：there is little risk of these biases affecting the analysis
- **limitations_impact**： 3条，写了影响1，写了应对3
  证据：would explore them in our future work

## EQN · FDG 2025 · Lushness in Game Design: The Role of Non-Interactive Visual Embellishments in Player Experience

- **title_form**： 名词短语
  证据：Lushness in Game Design: The Role of Non-Interactive Visual Embellishments in Player Experience
- **abstract_moves**：s1 背景；s2 问题或缺口；s3 目标；s4 方法；s5 结果；s6 结果；s7 贡献或意义；s8 贡献或意义
  证据：The positive effect of visual embellishments such as juiciness on player experience (PX) is well-recognized.
- **abstract_numbers**： 有
  证据：We present results from a study with 31 participants
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 指出缺口；p4 方法概述；p5 研究问题；p6 研究目标；p7 研究问题；p8 研究问题
  证据：The digital game market has grown rapidly, with 14,470 new releases on the Steam platform in 2023 alone
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=False；s3 claim=True;cited=False；s4 claim=True;cited=True；s5 claim=True;cited=False；s6 claim=True;cited=False；s7 claim=True;cited=False；s8 claim=True;cited=True
  证据：14,470 new releases on the Steam platform in 2023 alone, a 16% increase over the previous year [1]
- **rq_form**：INTRODUCTION 末段 显式编号
  证据：We focused on two primary research questions: RQ1 How can lushness be conceptualized in digital game design? RQ2 How does lushness influence the player experience?
- **related_organization**： 按主题
  证据：In the following, some related concepts are introduced in more detail.
- **related_gap**： 没有
  证据：In the following, some related concepts are introduced in more detail.
- **closest_work**： missing
- **contributions**：1 概念贡献；2 实证发现
  证据：establishing lushness as a novel concept that can enrich the visual appeal of games
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：This work contributes to a growing body of research on game design by establishing lushness as a novel concept that can enrich the visual appeal of games.
- **method_report**：实验设计 有；样本量依据 没有；测量工具及信效度 部分；统计方法 没有；效果量和置信区间 没有；预注册 没有
  证据：Each participant played all four versions of the game in varying orders to control for order effects.
- **results_report**：结果按研究问题或假设组织 部分；统计报告格式 部分；论证如何推进 方式：先报告功效分析与数据分析方法，再陈述结果引用表格，未按研究问题或假设逐一推进
  证据：A Friedman test was conducted to assess the main effect of lushness across the four conditions, with pairwise comparisons using Wilcoxon signed-rank tests
- **discussion_moves**：p1 结果总结；p2 其他；p3 设计启示；p4 与文献对话；p5 局限；p6 未来工作；p7 结果总结；p8 设计启示
  证据：The findings highlight that lushness significantly enhances the aesthetic appeal of game environments
- **named_framework**： 有：lushness
  证据：conceptualize and empirically evaluate the role of lushness, a novel term describing non-interactive decorative visual elements in digital games
- **design_implications**：1 2；2 2；3 2；4 2
  证据：lushness can be used strategically to enhance the visual appeal of a game without negative implications for other dimensions of PX
- **game_cases**： 自制游戏，1款
  证据：The 2D platformer game developed for this study is played on a desktop computer
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：juiciness 整句定义；lushness 整句定义；game junk 整句定义；Visual clarity 整句定义；PX 括注；UX 括注
  证据：juiciness, which refers to reinforcing feedback elements triggered by player actions
- **claim_strength**： 强0.2 中0.5 保守0.3
  证据：suggesting that while it does contribute to surface-level visual satisfaction, it does not deepen emotional or psychological engagement
- **limitations_impact**： 4条，写了影响0，写了应对4
  证据：Future studies should explore the effects of lushness across a variety of game genres

## TEC · FDG 2026 · High-quality generation of dynamic game content via small language models: A proof of concept

- **title_form**： 名词短语
  证据：High-quality generation of dynamic game content via small language models: A proof of concept
- **abstract_moves**：s1 背景；s2 问题或缺口；s3 问题或缺口；s4 目标；s5 贡献或意义；s6 方法；s7 贡献或意义；s8 方法
  证据：Large language models (LLMs) offer promise for dynamic game content generation, but they face critical barriers
- **abstract_numbers**： 没有
- **intro_moves**：p1 研究目标；p2 论文结构
  证据：In this paper, we explore an alternative paradigm for narrative AI in games
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=False;cited=False；s4 claim=False;cited=False；s5 claim=False;cited=False；s6 claim=False;cited=False；s7 claim=False;cited=False
  证据：Artificial intelligence has long been integral to the video game industry [34], with a particular emphasis on adaptive narrative elements such as believable NPCs [4,17].
- **rq_form**：Introduction 目标陈述
  证据：In this paper, we explore an alternative paradigm for narrative AI in games
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**：1 贡献陈述
  证据：In this paper, we explore an alternative paradigm for narrative AI in games, which we believe is more suited for the practical reality of integration into video games: aggressively fine-tuned
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：we explore an alternative paradigm for narrative AI in games, which we believe is more suited for the practical reality of integration into video games
- **method_report**：系统架构图 没有；实现细节 部分；可复现信息 没有；基线 部分；评估指标 没有；评估设置 没有
  证据：By 'agentic,' we refer to a DAG organization where each node handles a narrowly defined subtask
- **results_report**： missing
- **discussion_moves**：p1 其他；p2 局限；p3 局限；p4 局限；p5 未来工作；p6 设计启示；p7 未来工作；p8 向游戏之外推广
  证据：We now address key limitations that must be resolved for practical deployment, followed by broader implications for future work.
- **named_framework**： 有：DefameLM
  证据：all 3 quantization levels of DefameLM for 100 prompts
- **design_implications**：count 0
- **game_cases**： 自制游戏，1款
  证据：We consider an RPG interaction loop centered around a reputational conflict between two characters. We present DefameLM
- **game_intro**： 背景小节、玩法示例
  证据：The game loop illustrated in Fig. 1 is designed for a hypothetical RPG focused on building power and reputation
- **ludography**： 没有
- **game_terms**：LLMs 括注；SLMs 不解释；NPCs 不解释；agentic framework 整句定义；'agentic' 整句定义；DAG 不解释；low-rank adaptation (LoRA) 括注；LLM-as-a-judge 不解释
  证据：large language models (LLMs)
- **claim_strength**： 强0.2 中0.5 保守0.3
  证据：We have demonstrated that a single fine-tuned SLM can service a game loop with a challenging generative task under practical constraints.
- **limitations_impact**： 4条，写了影响4，写了应对4
  证据：we address key limitations that must be resolved for practical deployment, followed by broader implications for future work

## EQL · FDG 2026 · Communicating STEM Teaching Careers Through Persuasive Game Design: A Focus Group Study

- **title_form**： 名词短语
  证据：Communicating STEM Teaching Careers Through Persuasive Game Design: A Focus Group Study
- **abstract_moves**：s1 背景；s2 目标；s3 方法；s4 方法；s5 结果
  证据：In the UK there is a national shortage of teachers in STEM disciplines, with recruitment challenges compounded by high attrition rates among early-career teachers.
- **abstract_numbers**： 有
  证据：STEM undergraduates (n=9, aged 18-23)
- **intro_moves**：p1 指出缺口
  证据：the game design literature lacks detailed documentation of how designers identify and respond to end-user needs
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=False；s3 claim=True;cited=True；s4 claim=True;cited=False；s5 claim=True;cited=True
  证据：Persuasive games are designed to inform, change attitudes, or influence behaviour
- **rq_form**：Introduction 目标陈述
  证据：This paper addresses this gap through a transparent account of co-designing TeachQuest, a persuasive narrative game for STEM teacher recruitment.
- **related_organization**： 按主题
  证据：Persuasive Games and Reflection. ... Career Exploration and Person-Vocation Fit. ... Co-Design in Game Development.
- **related_gap**： 部分
  证据：However, existing methods don't provide end-users with a sense of agency to explore the lived experience of a teacher
- **closest_work**： missing
- **contributions**：1 contribution
  证据：This paper addresses this gap through a transparent account of co-designing TeachQuest, a persuasive narrative game for STEM teacher recruitment.
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：the game design literature lacks detailed documentation of how designers identify and respond to end-user needs when creating persuasive games
- **method_report**：招募方式 有；样本描述 部分；伦理审批 没有；数据收集方式 有；分析方法及其引用 部分；编码人数与一致性或反思 没有；作者立场 部分
  证据：Our recruitment period lasters approximately 8 weeks across three different University sites. We would have attempted to recruit longer
- **results_report**：论点引语分析完整 没有；引语后有分析 没有；与其他参与者或文献对照 部分；主题如何命名 部分；小样本如何定位 部分；论证如何推进 先说明主题分析方法的取向与适用性，再叙述编码与主题生成过程，最后以设计张力为框架归纳设计原则并指出设计者假设与用户需求的错位
  证据：themes were reviewed against the dataset and research questions
- **discussion_moves**：p1 设计启示；p2 设计启示；p3 设计启示；p4 局限；p5 未来工作；p6 结果总结；p7 与文献对话；p8 与文献对话
  证据：Our findings generate actionable insights for designing persuasive games for career recruitment games.
- **named_framework**： 有：Design Principles for Persuasive Career Exploration Games
  证据：We contribute to game design knowledge through: • 1. Design Principles for Persuasive Career Exploration Games. We derive five principles that extend beyond teacher recruitment
- **design_implications**：1 2；2 2；3 1；4 1；5 2
  证据：Embed multi-level reflection mechanisms providing feedback at micro and macro scales
- **game_cases**： 自制游戏，1款
  证据：The paper prototype was a card-based game called Teachquest.
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：procedural rhetoric 括注；stealth learning 括注；embedded design model 不解释；thematic analysis 括注
  证据：as vehicles for "procedural rhetoric", making arguments through rule systems rather than explicit messaging
- **claim_strength**： 强0.2 中0.55 保守0.25
  证据：We derive five principles that extend beyond teacher recruitment and address fundamental tensions in persuasive games
- **limitations_impact**： 4条，写了影响0，写了应对1
  证据：Nonetheless, validation with broader STEM samples, particularly those with stronger quantitative orientations such as mathematics, physics, and engineering, is recommended

## EQL · CHI PLAY 2024 · The Jade Gateway to Exergaming: How Socio-Cultural Factors Shape Exergaming Among East Asian Older Adults

- **title_form**： 名词短语
  证据：The Jade Gateway to Exergaming
- **abstract_moves**：s1 背景；s2 问题或缺口；s3 问题或缺口；s4 方法；s5 结果；s6 结果；s7 结果；s8 贡献或意义
  证据：Exergaming, blending exercise and gaming, improves the physical and mental health of older adults.
- **abstract_numbers**： 有
  证据：interviewed 64 older adults from China, Japan, and South Korea
- **intro_moves**：p1 建立领域；p2 建立领域；p3 指出缺口；p4 指出缺口；p5 研究目标；p6 研究问题；p7 研究问题；p8 研究目标
  证据：Physical inactivity, the silent killer, is a major global health concern [46].
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=False;cited=False；s7 claim=True;cited=True；s8 claim=True;cited=True
  证据：Physical inactivity, the silent killer, is a major global health concern [46].
- **rq_form**：INTRODUCTION 段末 显式编号
  证据：focusing on two specific research questions: • RQ1: What are the attitudes and perceptions of East Asian older adults toward exergaming? • RQ2: What socio-cultural factors play an essential role
- **related_organization**： 没有相关工作
- **related_gap**： 部分
  证据：RELATED WORK
- **closest_work**： missing
- **contributions**：1 研究贡献；2 研究贡献；3 研究贡献
  证据：Firstly, it presents a comprehensive qualitative study that sheds light on the diverse attitudes of East Asian older adults towards exergaming.
- **contribution_audience**： HCI研究者、开发者或设计师
  证据：This paper makes three main contributions to the fields of HCI and Game Play.
- **method_report**：招募方式 missing；样本描述 missing；伦理审批 missing；数据收集方式 missing；分析方法及其引用 missing；编码人数与一致性或反思 missing；作者立场 没有
- **results_report**：论点引语分析完整 没有；引语后有分析 没有；与其他参与者或文献对照 有；主题如何命名 通过团队共识并参照原始引语与文献反复讨论确定主题名称；小样本如何定位 没有
  证据：continuous referencing to original quotes and related literature
- **discussion_moves**：p1 结果总结；p2 其他；p3 与文献对话；p4 设计启示；p5 设计启示；p6 设计启示；p7 理论意义；p8 结果总结
  证据：we identified five major attitudes toward exergaming: positive inquisitiveness, apprehension, energized self-efficacy, social-bridging orientation, and dismissive indifference
- **named_framework**： 没有
- **design_implications**：1 2；2 2；3 2；4 1
  证据：A critical aspect of designing exergames for older adults is considering their support networks
- **game_cases**： 泛指，0款
  证据：An exergame (sometimes called an exertion game [80]) is a video game that encourages players to physically move their bodies
- **game_intro**： background section、glossary、screenshot、mechanics diagram、gameplay example
  证据：The kindness, respect, and patien
- **ludography**： 没有
- **game_terms**：Exergaming appositive phrase (parenthetical definition)；exergame full-sentence definition
  证据：Exergaming, blending exercise and gaming, improves the physical and mental health of older adults.
- **claim_strength**： 强0.2 中0.5 保守0.3
  证据：may be limited, warranting careful interpretation
- **limitations_impact**： 5条，写了影响0，写了应对0
  证据：While our study benefits from a relatively large dataset

## TEC · CHI PLAY 2025 · Predicting Quality of Video Gaming Experience using Global-Scale Telemetry Data and Federated Learning

- **title_form**： 陈述句
  证据：Predicting Quality of Video Gaming Experience using Global-Scale Telemetry Data and Federated Learning
- **abstract_moves**：s1 背景；s2 背景；s3 问题或缺口；s4 方法；s5 方法；s6 方法；s7 方法；s8 方法
  证据：Frames Per Second (FPS) significantly affects the gaming experience.
- **abstract_numbers**： 有
  证据：224 countries and regions, 100,000 users, and 835 games
- **intro_moves**：p1 建立领域
  证据：Frames Per Second (FPS) significantly impacts video gaming experiences due to a complex interplay of factors
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=False；s4 claim=True;cited=False；s5 claim=True;cited=False
  证据：Frames Per Second (FPS) significantly impacts video gaming experiences due to a complex interplay of factors [22][23][24]38].
- **rq_form**： 没有
- **related_organization**： 按主题
  证据：Researches into game experience have consistently identified several core factors that influence player satisfaction and engagement
- **related_gap**： 有
  证据：Pioneering works have emphasized FPS as a key factor in the gaming experience, but fundamental influencing factors remain unexplored. Our quantitative analysis can help bridge this gap.
- **closest_work**： 结果
  证据：Liu et al. [38] quantified the impact of frame rate variation on game player's quality of experience, noting that while average FPS is a general QoE predictor, it is not
- **contributions**：count 0
- **contribution_audience**： 开发者或设计师、玩家
  证据：a federated learning-based FPS predictor is proposed for the convenience of players and game makers.
- **method_report**：系统架构图 有；实现细节 部分；可复现信息 没有；基线 没有；评估指标 部分；评估设置 部分
  证据：(see Fig. 7b)
- **results_report**：技术评估与用户评估的比重 没有；失败案例或错误分析 部分
  证据：To fully evaluate the performance of our proposed model and training strategy, we compared the results against several baseline methods and between centralized and federated training strategies.
- **discussion_moves**：p1 结果总结
  证据：This paper designs a targeted large-scale data collection specifically for this factor, filling a gap in the quantitative analysis of big data.
- **named_framework**： 有：federated learning based predictor
  证据：this paper proposes a predictor based on federated learning, which takes into account the unique characteristics of both players and games
- **design_implications**：count 0
- **game_cases**： 泛指，0款
  证据：Given the characteristics of players and games, the goal is to predict the FPS performance of a new player-game pair
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：FPS 括注；FL 括注；MLP 括注；LKK 不解释
  证据：Frames Per Second (FPS) significantly affects the gaming experience.
- **claim_strength**： 强0.5 中0.4 保守0.1
  证据：FPS is a crucial factor in determining the gaming experience.
- **limitations_impact**： 0条，写了影响0，写了应对0

## EQN · CHI PLAY 2026 · When Fun Becomes Exploitation: Player Perceptions of Deceptive Design Patterns in Games

- **title_form**： 陈述句
  证据：When Fun Becomes Exploitation: Player Perceptions of Deceptive Design Patterns in Games
- **abstract_moves**：s1 背景；s2 目标；s3 结果；s4 结果；s5 贡献或意义；s6 贡献或意义
  证据：Deceptive design patterns, which attempt to deliberately influence user behaviour, are widespread in freeto-play games
- **abstract_numbers**： 有
  证据：over 100 UK adult players
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 研究问题；p4 方法概述；p5 贡献
  证据：Deceptive design patterns (also commonly referred to as dark patterns in prior research and industry discourse) are manipulative design strategies
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=False；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=False；s6 claim=True;cited=True；s7 claim=True;cited=False；s8 claim=True;cited=True
  证据：Deceptive design patterns ... are manipulative design strategies that steer users toward actions they might not otherwise take
- **rq_form**：Our research questions are: (1)... (2)... (3)... 显式编号
  证据：Our research questions are: (1) To what extent do players notice and interpret deceptive design pattern elements within 3D gameplay context?
- **related_organization**： 按主题
  证据：Related Work 2.1 Deceptive Design in Games
- **related_gap**： 有
  证据：Building on this work, we extend this paradigm by integrating qualitative thematic analysis with behavioural (loot-box engagement) and gaming addiction measures to examine not only what players notice
- **closest_work**： 没有
- **contributions**：1 taxonomy；2 evidence；3 guidance
  证据：A player-centred taxonomy of game deceptive design patterns: we derive a taxonomy grounded in reflexive thematic analysis of players' free-text responses
- **contribution_audience**： 游戏研究者、开发者或设计师
  证据：A player-centred taxonomy of game deceptive design patterns: we derive a taxonomy grounded in reflexive thematic analysis of players' free-text responses as an empirically grounded vocabulary for researchers and designers
- **method_report**：实验设计 有；样本量依据 没有；测量工具及信效度 部分；统计方法 没有；效果量和置信区间 没有；预注册 没有
  证据：This study used a within-subjects, mixed-methods survey design combining forced-choice detection items, open-ended reflections, and optional psychometric measures.
- **results_report**：结果按研究问题或假设组织 部分；统计报告格式 部分
  证据：The regression model was designed to complement the qualitative findings by testing whether in-context detection (DPA) functioned as a protective factor against gaming-disorder symptoms
- **discussion_moves**：p1 其他；p2 与文献对话；p3 局限；p4 未来工作；p5 结果总结
  证据：This study integrated contextualised, clip-based detection tasks with qualitative reflection and standardised psychometrics
- **named_framework**： 有：player-centred taxonomy of game deceptive design patterns
  证据：we translated themes into practical design and policy considerations (Table 3)
- **design_implications**：1 1；2 1；3 1；4 1
  证据：currency transparency and probability disclosures that balance monetisation with ethical responsibility
- **game_cases**： 商业游戏，2款
  证据：played a commercial digital video game (on a mobile, PC, console, or VR platform)
- **game_intro**： background_section、screenshots、mechanism_diagram、glossary、gameplay_example
  证据：Deceptive design patterns, which attempt to deliberately influence user behaviour, are widespread in freeto-play games
- **ludography**： 没有
- **game_terms**：Deceptive design patterns 括注；dark patterns 括注；grind 括注；Loot boxes 整句定义；gacha 括注；play-by-appointment 括注；dark design 括注；DPA 括注
  证据：Deceptive design patterns (also commonly referred to as dark patterns in prior research and industry discourse) are manipulative design strategies
- **claim_strength**： 强0.2 中0.5 保守0.3
  证据：recognition alone does not reliably protect against harmful gameplay
- **limitations_impact**： 6条，写了影响3，写了应对4
  证据：the regression findings should be interpreted as evidence of association rather than causation, given the self-report and cross-sectional nature of the data

## SYS · CHI PLAY 2026 · Reflection at Design Actualization (RDA): A Tool and Process For Research Through Game Design

- **title_form**： 名词短语
  证据：Reflection at Design Actualization (RDA): A Tool and Process For Research Through Game Design
- **abstract_moves**： missing
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 指出缺口；p4 研究目标；p5 贡献；p6 贡献；p7 贡献；p8 贡献
  证据：Digital games research is a broad and ever-growing field spanning multiple research domains.
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=False；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=True;cited=False；s7 claim=True;cited=True；s8 claim=True;cited=True
  证据：a recent overview of academic games showed that games tend to serve as a means of data collection, test-beds for experiments, case studies, etc [17]
- **rq_form**：Introduction 目标陈述
  证据：To tackle these challenges, this paper proposes and evaluates Reflection at Design Actualization (RDA), a novel tool for game design journaling, reflection, and data capture
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： 没有
- **contributions**：1 contribution statement；2 contribution statement；3 contribution statement；4 contribution statement
  证据：Facilitate the collection of reflections with minimal intrusion to the design process itself.
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：the proposed open source RDA tool allows game designers and researchers to
- **method_report**：系统架构图 部分；实现细节 部分；可复现信息 没有；基线 没有；评估指标 没有；评估设置 没有
  证据：The RDA process can be employed though the following steps: (1) Establish a research goal or direction for the project
- **results_report**：技术评估与用户评估的比重 部分；失败案例或错误分析 部分
  证据：The designers agree that the tool offered the capability to capture micro-design reflections in a well-organized fashion
- **discussion_moves**：p1 局限；p2 未来工作；p3 结果总结
  证据：Yet there are limitations to the outcomes of autobiographical design.
- **named_framework**： 有：Reflection at Design Actualization (RDA)
  证据：to develop and evaluate Reflection at Design Actualization (RDA)
- **design_implications**：1 2
  证据：integrating RDA in academic game jams in game design courses might be suitable
- **game_cases**： missing，0款
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：game feel 整句定义；Design Actualization 整句定义；RDA 不解释；Autobiographical Design (AD) 整句定义；Reflexive Thematic Analysis (RTA) 括注；juicy audio 括注
  证据：game feel that can be understood as the moment-to-moment sensational experience of playing a digital game
- **claim_strength**： 强0.2 中0.4 保守0.4
  证据：RDA proved capable of tackling the aforementioned requirements, while also balancing intrusiveness
- **limitations_impact**： 1条，写了影响0，写了应对1
  证据：Although it may be challenging to recruit external participants with game design and research backgrounds for long-term studies like ours, integrating RDA in academic game jams in game design courses

## THE · CHI PLAY 2026 · Diagnosing Performance in Invasion-Based Esports: The Esports Performance Screening (EPS) Framework

- **title_form**： 名词短语
  证据：Diagnosing Performance in Invasion-Based Esports: The Esports Performance Screening (EPS) Framework
- **abstract_moves**：s1 missing；s2 贡献或意义
  证据：The paper contributes a theoretically grounded, title-agnostic esports framework to support systematic performance analysis and pedagogical development in invasion-based esports.
- **abstract_numbers**： 没有
- **intro_moves**： missing
- **intro_claims**： missing
- **rq_form**： missing
- **related_organization**： 没有相关工作
- **related_gap**： missing
- **closest_work**： 没有
- **contributions**： missing
- **contribution_audience**： missing
- **method_report**：理论来源 有；核心概念的定义 部分；案例的选择理由 部分
  证据：the model draws on four bodies of work: the Principles of Play from soccer [26], the Core Tasks Framework from video gaming [7], the Stability/Instability Exchange Model
- **results_report**： missing
- **discussion_moves**：p1 局限
  证据：these applications remain
- **named_framework**： 有：EPS framework
  证据：The EPS framework has several proposed implications for coaching practice, analytic tool development, and team communication.
- **design_implications**：1 2；2 2；3 2
  证据：For coaching practice, the EPS framework may provide a structure for organising VOD review and avoiding unproductive micro-critique.
- **game_cases**： 泛指，0款
  证据：The paper contributes a theoretically grounded, title-agnostic esports framework to support systematic performance analysis
- **game_intro**： 背景小节、玩法示例
  证据：The Background Story Marcus is the coach of a semi-professional League of Legends team
- **ludography**： 没有
- **game_terms**：invasion-based esports 整句定义；Challenger tier 括注；team-wide buff 括注；skill-shot 不解释
  证据：invasion-based esports framework
- **claim_strength**： 强0.05 中0.35 保守0.6
  证据：These implications should be understood as conceptual and applied possibilities rather than empirically validated outcomes.
- **limitations_impact**： 0条，写了影响0，写了应对0

## THE · IEEE ToG 2024 · Large Language Models and Games: A Survey and Roadmap

- **title_form**： 名词短语
  证据：Large Language Models and Games: A Survey and Roadmap
- **abstract_moves**：s1 背景；s2 背景；s3 方法；s4 问题或缺口；s5 贡献或意义
  证据：Recent years have seen an explosive increase in research on large language models (LLMs)
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 建立领域；p4 研究目标；p5 方法概述
  证据：Five years ago, autoregressive language modeling was a somewhat niche topic within natural language processing.
- **intro_claims**：s1 claim=False;cited=False；s2 claim=False;cited=False；s3 claim=True;cited=True；s4 claim=True;cited=False；s5 claim=True;cited=True；s6 claim=True;cited=True；s7 claim=False;cited=False；s8 claim=False;cited=False
  证据：This changed drastically in 2019 when the Generative Pre-trained Transformer 2 (GPT-2) model was released [1].
- **rq_form**：INTRO 目标陈述
  证据：In this paper, we set out to chart the impact LLMs have had on games and games research
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**：1 explicit；2 explicit；3 explicit
  证据：we set out to chart the impact LLMs have had on games and games research, and the impact they are likely to have
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：both developers and researchers try to figure out how to best make use of recent advances in this field
- **method_report**：理论来源 有；核心概念的定义 部分；案例的选择理由 部分
  证据：which we can explore under the existing Co-Creative Framework for Interaction Design [111]
- **results_report**： missing
- **discussion_moves**：p1 局限；p2 局限；p3 局限；p4 与文献对话；p5 与文献对话；p6 未来工作；p7 局限；p8 局限
  证据：LLMs suffer from hallucinations [50], [151], meaning that they will output plausible but false statements
- **named_framework**： 没有
- **design_implications**：1 2
  证据：this summary may still be too long, or details of increasing significance will be omitted
- **game_cases**： 泛指，0款
  证据：This paper concerns the intersection between games (board games, video games, or other), and large language models.
- **game_intro**： background_section、screenshots、mechanics_diagram、glossary、gameplay_example
  证据：we identify these roles as an agent that produces and narrates a sequence of events, for the benefit of either human players or spectators.
- **ludography**： 没有
- **game_terms**：LLM 整句定义；NPC 整句定义；Game Master 整句定义；TTRPG 括注；PCG 括注；GM 括注
  证据：Broadly speaking, an LLM is a model that is trained on text in order to be able to reproduce text in response to other text.
- **claim_strength**： 强0.2 中0.6 保守0.2
  证据：Large language models have exciting potential for games, but they also come with inherent limitations.
- **limitations_impact**： 6条，写了影响3，写了应对3
  证据：Hallucinations are inevitable, given how the world is described to the machine [152]; LLMs lack grounding

## SYS · IEEE ToG 2024 · MiniZero: Comparative Analysis of AlphaZero and MuZero on Go, Othello, and Atari Games

- **title_form**： 系统名加副标题
  证据：MiniZero: Comparative Analysis of AlphaZero and MuZero on Go, Othello, and Atari Games
- **abstract_moves**：s1 方法；s2 问题或缺口；s3 方法；s4 结果；s5 结果；s6 结果；s7 结果；s8 方法
  证据：This paper presents MiniZero, a zero-knowledge learning framework that supports four state-of-the-art algorithms
- **abstract_numbers**： 有
  证据：9x9 Go and 8x8 Othello, as well as 57 Atari games
- **intro_moves**： missing
- **intro_claims**： missing
- **rq_form**： missing
- **related_organization**： 按主题
  证据：This section reviews four popular zero-knowledge learning algorithms, including the AlphaZero algorithm in Section II-A
- **related_gap**： 没有
- **closest_work**： missing
- **contributions**： missing
- **contribution_audience**： missing
- **method_report**：系统架构图 有；实现细节 有；可复现信息 部分；基线 没有；评估指标 没有；评估设置 没有
  证据：The architecture of MiniZero shown in Fig. 1 comprises four components
- **results_report**： missing
- **discussion_moves**：p1 其他；p2 结果总结；p3 结果总结；p4 局限；p5 其他
  证据：This paper introduces MiniZero, a zero-knowledge learning framework that supports four algorithms
- **named_framework**： 有：MiniZero, progressive simulation
  证据：This paper introduces MiniZero, a zero-knowledge learning framework that supports four algorithms
- **design_implications**：count 0
- **game_cases**： commercial，0款
  证据：9x9 Go and 8x8 Othello, as well as 57 Atari games
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：MCTS 不解释；Elo ratings 不解释；residual blocks 括注；policy head 不解释；value head 不解释；self-play 不解释；Gumbel-Top-k trick 不解释；sequential halving algorithm 不解释
  证据：Self-play performs MCTS [6]- [8]
- **claim_strength**： 强0.2 中0.4 保守0.4
  证据：may not be necessarily optimal for all cases
- **limitations_impact**： 2条，写了影响0，写了应对0
  证据：Currently, our framework only supports four fundamental zero-knowledge learning algorithms. The framework can still be improved with several extensions

## TEC · IEEE ToG 2024 · Will GPT-4 Run DOOM?

- **title_form**： 问句
  证据：Will GPT-4 Run DOOM?
- **abstract_moves**：s1 目标；s2 方法；s3 结果；s4 结果；s5 问题或缺口；s6 贡献或意义；s7 贡献或意义
  证据：We show that GPT-4's reasoning and planning capabilities extend to the 1993 first-person shooter Doom.
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 研究目标；p3 贡献
  证据：This capability has led the community to actively research LLM problem-solving capabilities, Of interest to us are planning and reasoning skills in complex environments, namely, video games.
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=False；s3 claim=True;cited=False；s4 claim=False;cited=False；s5 claim=True;cited=False；s6 claim=True;cited=False；s7 claim=True;cited=True；s8 claim=True;cited=False
  证据：Large language models (LLMs) such as GPT-4 [1] are able to parse input text
- **rq_form**：Introduction 目标陈述
  证据：In this paper, we aim to push and evaluate these capabilities by playing a 1993 first-person shooter (FPS) developed by id Software: Doom.
- **related_organization**： 按方法
  证据：the idea of employing machine learning to play video games, and Doom in particular, is not new
- **related_gap**： 没有
- **closest_work**： missing
- **contributions**：1 首次；2 首次；3 首次
  证据：To our knowledge, our work is the first to deploy LLMs in FPS games
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：This paper adds to the growing body of work informing the application and development of LLM-based intelligent agents in video games
- **method_report**： missing
- **results_report**： missing
  证据：JSONDecodeError
- **discussion_moves**：p1 结果总结；p2 结果总结；p3 与文献对话；p4 与文献对话；p5 局限；p6 局限；p7 局限；p8 局限
  证据：To understand the performance of our system we analysed the call logs
- **named_framework**： 有：PMAT
  证据：Table 1: PMAT and D-PMAT results per room for our prompts when compared with an average human player.
- **design_implications**：1 2；2 2；3 2
  证据：This suggests that the model's planning capabilities are enhanced by as many contextual clues as possible
- **game_cases**： 商业游戏，1款
  证据：Doom is a 2.5Dfoot_2 FPS mostly developed in C.
- **game_intro**： background section
  证据：Doom is a 2.5Dfoot_2 FPS mostly developed in C. The player must traverse a level fighting enemies and avoiding environmental hazards.
- **ludography**： 没有
- **game_terms**：LLM 括注；prompts 括注；shots 括注；RL 括注；FPS 不解释；GPT-4V 整句定义；2.5D 脚注；Power ups 括注
  证据：Large language models (LLMs) such as GPT-4 [1] are able to parse input text
- **claim_strength**： 强0.15 中0.45 保守0.4
  证据：This suggests that this model's reasoning depth is shallow, as it is only reliable within a few frames.
- **limitations_impact**： 4条，写了影响0，写了应对0
  证据：Real-Time Play The Agent-Vision combination, let alone with the addition of Planner or Experts, is not ready for real-time play

## DES · IEEE ToG 2024 · GreenMate: A Serious Game Educating Children About Energy Efficiency

- **title_form**： 系统名加副标题
  证据：GreenMate: A Serious Game Educating Children About Energy Efficiency
- **abstract_moves**：s1 背景；s2 问题或缺口；s3 背景；s4 背景；s5 目标；s6 方法；s7 结果
  证据：Improving the energy efficiency and reducing the CO2 emissions are key strategic objectives for governments on an international level.
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 建立领域；p3 建立领域；p4 指出缺口；p5 研究目标；p6 研究问题
  证据：DECARBONISING the power sector and delivering cost- effective solutions for boosting the economy are key strategies
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=False；s6 claim=True;cited=False；s7 claim=True;cited=False；s8 claim=True;cited=False
  证据：Children, being the future energy consumers and producers (i.e.
- **rq_form**：I. INTRODUCTION 末尾 显式编号
  证据：Our research questions were: • RQ1: How can we design a serious game to effectively raise awareness on energy consumption
- **related_organization**： 按主题
  证据：Serious games have found extensive use in the energy sector [15], identifying key target areas
- **related_gap**： 部分
  证据：While serious games share similarities with simulation-based learning, their defining characteristic lies in the incorporation of competitive and entertainment elements
- **closest_work**： 没有
- **contributions**：1 贡献陈述
  证据：this paper discusses the development of a serious game, the GreenMate game, which was designed based on the Six Facets of Understanding
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师、玩家
  证据：this paper discusses the development of a serious game, the GreenMate game, which was designed based on the Six Facets of Understanding
- **method_report**：设计过程的记录 有；迭代次数 部分；作品呈现方式 部分；反思方法 有
  证据：The design process for GreenMate was a systematic approach that incorporated established educational theories and iterative feedback
- **results_report**：论证如何推进 部分
  证据：Fig. 5: Results before playing and after playing t
- **discussion_moves**：p1 结果总结；p2 结果总结
  证据：The experimental results offer valuable insights into the impact of the GreenMate game on children's energy knowledge, attitudes, and behaviors.
- **named_framework**： 有：GreenMate
  证据：the impact of the GreenMate game on children's energy knowledge, attitudes, and behaviors
- **design_implications**：1 1
  证据：Future iterations of the game can benefit from a nuanced approach to cater to the diverse perspectives and preferences of the target audience.
- **game_cases**： self-made，1款
  证据：GreenMate is a serious game designed to educate children aged 6-12 about the growing concerns of energy wastage and carbon emissions
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：serious games 整句定义；prosumers 括注；GreenMate 整句定义；MDA framework 括注；mini-games 不解释
  证据：Serious games present a highly effective approach to educate and raise children's awareness about energy product
- **claim_strength**： 强0.2 中0.4 保守0.4
  证据：The results indicate improvements in understanding energy-saving concepts, such as checking electrical appliances and taking energy-saving actions at home
- **limitations_impact**： 1条，写了影响0，写了应对0
  证据：The study provides valuable insights for refining and enhancing the game's content to address specific areas of improvement.

## EQN · IEEE ToG 2025 · Exploring Emotional Intelligence Across Job Roles in Video Game Development Teams

- **title_form**： 名词短语
  证据：Exploring Emotional Intelligence Across Job Roles in Video Game Development Teams
- **abstract_moves**：s1 背景；s2 背景；s3 背景；s4 问题或缺口；s5 目标；s6 方法；s7 方法；s8 结果
  证据：The video game industry, an important sector within software development, relies on multidisciplinary teams
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 建立领域；p3 建立领域；p4 指出缺口；p5 研究目标；p6 贡献
  证据：T HE video game industry is one of the most prolific [1], [2], lucrative [2], [3], [4], and intricate sectors within software development [1], [5].
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=False；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=True;cited=False；s7 claim=True;cited=False；s8 claim=True;cited=True
  证据：one of the most prolific [1], [2], lucrative [2], [3], [4], and intricate sectors within software development [1], [5].
- **rq_form**：I. INTRODUCTION 末段 目标陈述
  证据：This study aims to address this gap by characterizing EI across different job roles in video game development
- **related_organization**： 没有相关工作
  证据：This section describes the background and related work that is the foundation for the contribution.
- **related_gap**： 没有
- **closest_work**： 没有
- **contributions**：1 contribution
  证据：This work aims to contribute to the research field by highlighting EI-an often underrated factor in the video game industry
- **contribution_audience**： 游戏研究者、开发者或设计师
  证据：This work aims to contribute to the research field by highlighting EI-an often underrated factor in the video game industry-and by providing practitioners with actionable insights
- **method_report**：实验设计 部分；样本量依据 没有；测量工具及信效度 有；统计方法 部分；效果量和置信区间 没有；预注册 没有
  证据：a survey study was conducted, following these steps. 1) First, the target population was identified and a sample strategy was defined
- **results_report**：结果按研究问题或假设组织 有；统计报告格式 部分
  证据：For the first RQ, a considerable number of participants were expected to report more than one job role
- **discussion_moves**：p1 其他；p2 局限；p3 局限；p4 与文献对话；p5 局限；p6 未来工作；p7 结果总结；p8 理论意义
  证据：This section provides a contextual analysis of the findings and highlights potential implications
- **named_framework**： 没有
- **design_implications**：1 1
  证据：the results suggest the potential benefits of EI across all team levels, fostering a more emotionally resilient workforce
- **game_cases**： 泛指，0款
  证据：The target population was composed of practitioners engaged in video game development.
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：Emotional Intelligence (EI) 括注；crunch culture 不解释；EI 整句定义；video game 整句定义；horizontal 括注；vertical 括注；Prolific Academic platform 脚注；Perceiving Emotion (P) 整句定义
  证据：emotional intelligence (EI)-the ability to recognize, manage, and utilize emotions effectively
- **claim_strength**： 强0.1 中0.4 保守0.5
  证据：results should be interpreted conservatively and strictly within the context outlined in Section IV
- **limitations_impact**： 5条，写了影响0，写了应对0
  证据：with any research, the findings presented in this article should be interpreted with certain limitations in mind

## EQL · IEEE ToG 2026 · Persona-Based Agents for Video Game Playtesting: A Systematic Mapping Study

- **title_form**： 名词短语
  证据：Persona-Based Agents for Video Game Playtesting: A Systematic Mapping Study
- **abstract_moves**： missing
- **abstract_numbers**： missing
- **intro_moves**： missing
- **intro_claims**： missing
- **rq_form**： missing
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**： missing
- **contribution_audience**： missing
- **method_report**： missing
- **results_report**： missing
- **discussion_moves**： missing
- **named_framework**： missing
- **design_implications**： missing
- **game_cases**： missing，0款
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**： 没有列出
- **claim_strength**： missing
- **limitations_impact**： missing

## DES · DiGRA 2024 · Workshopping with the Acculturative Game Design Framework

- **title_form**： 名词短语
  证据：Workshopping with the Acculturative Game Design Framework
- **abstract_moves**：s1 目标；s2 背景；s3 目标；s4 结果；s5 贡献或意义
  证据：This paper explores the use of the Acculturative Game Design (AGD) Framework
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 建立领域；p4 指出缺口；p5 建立领域；p6 建立领域；p7 研究目标
  证据：there are 63.7 million Latine 1 living in the United States
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=False；s6 claim=True;cited=True；s7 claim=True;cited=False；s8 claim=True;cited=True
  证据：As of 2022, there are 63.7 million Latine 1 living in the United States
- **rq_form**：INTRODUCTION 末尾 目标陈述
  证据：This paper explores the application of a novel framework in a workshop with Latine participants that designed game concepts towards addressing acculturative stress
- **related_organization**： 按主题
  证据：## Related Work
- **related_gap**： 部分
  证据：MISSING
- **closest_work**： 没有
- **contributions**：1 方法贡献
  证据：This paper explores the application of a novel framework in a workshop with Latine participants that designed game concepts towards addressing acculturative stress
- **contribution_audience**： 游戏研究者
  证据：This paper primarily contributes to the understanding and principles of game content design
- **method_report**：设计过程的记录 部分；迭代次数 没有；作品呈现方式 部分；反思方法 部分
  证据：The Miro board, our main interactive platform, facilitated content delivery, tasks, and collaborative discussions.
- **results_report**：论证如何推进 部分
  证据：In this section, we present the outcomes of these creative endeavors, offering a glimpse into the diverse and innovative game concepts generated by the participants.
- **discussion_moves**：p1 结果总结；p2 结果总结；p3 结果总结；p4 结果总结；p5 结果总结；p6 结果总结；p7 理论意义；p8 设计启示
  证据：show a trend towards using games for meaningful conversations and learning
- **named_framework**： 有：Acculturative Game Design (AGD) Framework
  证据：The results from employing the Acculturative Game Design (AGD) Framework showcase a variety of Latine participant-led concepts
- **design_implications**：count 0
- **game_cases**： 泛指，0款
  证据：Serious games have increasingly been used to explore complex issues like identity and sexuality.
- **game_intro**： background subsection、game mechanics diagram、glossary、gameplay example
  证据：For instance, Morganti et al. (2017) wrote a systematic review of the use of serious games and gamification
- **ludography**： 没有
- **game_terms**：Acculturative Game Design (AGD) Framework 整句定义；acculturation 整句定义；acculturative stress 括注式简释；Serious games 不解释；Gamification 整句定义；gameflow 不解释；Self-Determination Theory 不解释；medium framing 不解释
  证据：the Acculturative Game Design (AGD) Framework to address acculturative stress and promote understanding
- **claim_strength**： 强0.1 中0.5 保守0.4
  证据：These findings may suggest a promising avenue for further research
- **limitations_impact**： 3条，写了影响1，写了应对1
  证据：The primary constraint was time, which not only affected the depth of collaboration, as seen with Group 1, but also potentially limited the scope of the game designs produced.

## EQN · DiGRA 2025 · Selling Time: Time-Centric Language in Video Game Marketing
on Steam

- **title_form**： 名词短语
  证据：Selling Time: Time-Centric Language in Video Game Marketing on Steam
- **abstract_moves**：s1 背景；s2 方法；s3 结果；s4 贡献或意义；s5 贡献或意义
  证据：When discussing time spent playing video games, concern and media panic often cloud the perspectives of both developers and players.
- **abstract_numbers**： 有
  证据：1,000 popular games on Steam, identifying 315 games
- **intro_moves**：p1 指出缺口；p2 研究问题；p3 贡献；p4 方法概述
  证据：there is a need to better understand how time and temporality in play can serve as a player motivation
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=False；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=True;cited=True；s7 claim=True;cited=False；s8 claim=False;cited=False
  证据：correlating perceived excessive durations of play to internet gaming disorder, pathologic play, and addiction
- **rq_form**：INTRODUCTION 显式编号
  证据：This study was governed by three research questions: What commonalities are present
- **related_organization**： 没有相关工作
- **related_gap**： 部分
  证据：Existing approaches focus on single-turn tasks, while multi-turn reasoning remains largely unexplored.
- **closest_work**： missing
- **contributions**：1 empirical；2 empirical；3 implication
  证据：First, we provide the first empirical, thematic analysis of time-centric language in video game marketing on Steam
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师、玩家
  证据：This study builds on existing research in game studies and HCI
- **method_report**：实验设计 没有；样本量依据 没有；测量工具及信效度 没有；统计方法 没有；效果量和置信区间 没有；预注册 没有
- **results_report**：结果按研究问题或假设组织 有；统计报告格式 部分；论证如何推进 方式：按主题分类质性材料并辅以描述性统计，不使用推断统计
  证据：Thematic analysis resulted in the development of six themes that came to categorise the presentation of time-centric language
- **discussion_moves**：p1 结果总结；p2 结果总结；p3 与文献对话；p4 结果总结；p5 与文献对话；p6 其他；p7 理论意义；p8 与文献对话
  证据：Legacy Engagement language came from established, older games that appeared to use language to evoke both nostalgia and appeal to new players
- **named_framework**： 没有
- **design_implications**：count 0
- **game_cases**： 商业游戏，1000款
  证据：a sample of 1,000 games was collected in a single instance on the 6th of December 2023 based on Steam's 'relevance' filter
- **game_intro**： 背景小节、机制图、术语表、玩法示例
  证据：our analytic approach was based on Fereday and Muir-Cochran's (2006) thematic methodology
- **ludography**： missing
- **game_terms**：player time 整句定义；play time (also playtime) 括注；event time 不解释；Real-World Time 不解释；AAA 括注
  证据：player time, refers to the time players actively manage in the physical world, aligned with real-world time
- **claim_strength**： 强0.1 中0.3 保守0.6
  证据：This suggests that time-centric marketing may be subjective, contextdependent, and influenced by development processes
- **limitations_impact**： 0条，写了影响0，写了应对0

## TEC · DiGRA 2025 · Adaptive Scenario Selection in Serious Games Using Finite
State Machines and Agent-Based Models

- **title_form**： 名词短语
  证据：Adaptive Scenario Selection in Serious Games Using Finite State Machines and Agent-Based Models
- **abstract_moves**：s1 贡献或意义；s2 目标；s3 方法；s4 结果；s5 问题或缺口；s6 贡献或意义
  证据：This study presents a hybrid approach to scenario adaptation in serious games, using Finite State Machines (FSMs) and Agent-Based Models (ABMs).
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 建立领域；p3 指出缺口；p4 建立领域；p5 方法概述；p6 研究目标
  证据：There has long been a quest to facilitate the learning process
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=False；s3 claim=True;cited=True；s4 claim=True;cited=False；s5 claim=True;cited=False；s6 claim=False;cited=False；s7 claim=True;cited=True；s8 claim=True;cited=False
  证据：small but significant positive effects on cognitive, motivational, and behavioral learning outcomes
- **rq_form**：INTRODUCTION 目标陈述
  证据：this article aims to explore how finite-state automata, a basic concept in the theory of computation, remains relevant for use in the field of game computing
- **related_organization**： 按主题
  证据：Several researchers have explored the use of Finite State Machines (FSMs) and Agent-Based Models (ABMs) in games
- **related_gap**： 有
  证据：Our proposed integration model aims to fill this gap by creating a serious educational game where NPCs respond dynamically
- **closest_work**： 对象
  证据：One particularly relevant study that integrates both models is "An Intelligent Agent of Finite State Machine in Educational Game 'Flora the Explorer'" by Pukeng et al. (2019)
- **contributions**：1 methodological
  证据：This study integrates the capabilities of ABM with FSMs to create an adaptive system that automatically adjusts the behavior of characters
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：this article aims to explore how finite-state automata, a basic concept in the theory of computation, remains relevant for use in the field of game computing, especially in serious games
- **method_report**：系统架构图 没有；实现细节 部分；可复现信息 部分；基线 没有；评估指标 没有；评估设置 没有
  证据：a preliminary FSM model was developed using the JFLAP tool to simulate NPC behaviors
- **results_report**：技术评估与用户评估的比重 部分；失败案例或错误分析 没有
  证据：The focus will be on explaining the technical processes, decisions made during development, and the methodologies applied to create the game and design the intelligent agents.
- **discussion_moves**：p1 其他；p2 结果总结；p3 局限；p4 未来工作
  证据：This section will detail the development procedure for the JFLAP project
- **named_framework**： 没有
- **design_implications**：1 2；2 2；3 2
  证据：it would be necessary to program both the state machine and the agent-based models
- **game_cases**： 泛指，0款
  证据：in a serious educational game designed to teach computer theory and software development
- **game_intro**： background section、screenshots、mechanism diagram、glossary、gameplay example
  证据：This study presents a hybrid approach to scenario adaptation in serious games, using Finite State Machines (FSMs) and Agent-Based Models (ABMs).
- **ludography**： 没有
- **game_terms**：serious games 不解释；RPG 不解释；non-playable characters (NPCs) 括注；JFLAP 不解释；gamification 不解释；FSMs 整句定义；states 不解释；events 不解释
  证据：non-playable characters (NPCs)
- **claim_strength**： 强0.15 中0.45 保守0.4
  证据：we explored the possibility of creating a system that offers predictability in the behavior of NPCs without losing flexibility
- **limitations_impact**： 3条，写了影响0，写了应对0
  证据：some limitations were noted, such as the complexity of integrating the two technologies and the need for more advanced tools to fully implement intelligent agents

## THE · DiGRA 2026 · The Infinite Game in the Engine of Control:
Proletarianization, Platform Capitalism, and the Future of
Playful Pleasure

- **title_form**： 名词短语
  证据：The Infinite Game in the Engine of Control
- **abstract_moves**：s1 背景；s2 背景；s3 目标；s4 方法；s5 贡献或意义
  证据：This paper examines how contemporary game production software---specifically game engines and asset stores---systematically transforms the intrinsic pleasure of game development
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域
  证据：The contemporary digital game development landscape is defined by a central paradox
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=False；s3 claim=True;cited=True
  证据：(Anthropy 2012;Westecott 2013;O'Donnell 2014)
- **rq_form**：INTRODUCTION 目标陈述
  证据：This paper contends that this paradox is not accidental but is a direct consequence of the political economy embedded within the software itself.
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**：1 contribution
  证据：This paper contends that this paradox is not accidental but is a direct consequence of the political economy embedded within the software itself.
- **contribution_audience**： 游戏研究者、开发者或设计师
  证据：pervasive creative homogenization and systemic developer burnout
- **method_report**：理论来源 有；核心概念的定义 部分；案例的选择理由 有
  证据：Carse (1986), Stiegler (2010), Adorno and Horkheimer (2002), Srnicek (2017), andZuboff (2019)
- **results_report**： missing
- **discussion_moves**：p1 结果总结；p2 局限；p3 其他
  证据：The analysis presented in this paper reveals a systemic and fundamental reengineering of creative pleasure
- **named_framework**： 没有
- **design_implications**：1 2；2 2；3 2
  证据：It demands that we champion open platforms not merely as technical alternatives but as political acts of resistance against enclosure.
- **game_cases**： 商业游戏，0款
  证据：Unity was chosen over other commercial engines like Un
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：infinite game 整句定义；finite game 整句定义；proletarianization 括注；platform capitalism 整句定义；surveillance capitalism 整句定义；digital infrastructures 括注；Asset Store 不解释；Analytics Suite 不解释
  证据：An infinite game, in contrast, is played for the sole purpose of continuing the play.
- **claim_strength**： 强0.55 中0.35 保守0.1
  证据：a shift that is not a minor trend but a seismic change in the epistemological foundation of game creation
- **limitations_impact**： 1条，写了影响0，写了应对0
  证据：It is important to qualify that this analysis focuses on a dominant, hegemonic trend within commercial and platform-dependent development, rather than claiming it represents the entirety of game-making practice.

## SYS · DiGRA 2026 · Designing Open Dialogue Systems for LLM-Based NPCs

- **title_form**： 名词短语
  证据：Designing Open Dialogue Systems for LLM-Based NPCs
- **abstract_moves**：s1 目标；s2 方法；s3 结果；s4 贡献或意义
  证据：This paper aims to propose a new way of hosting diegetic conversations between a player character and a non-player character (NPC)
- **abstract_numbers**： 没有
- **intro_moves**：p1 指出缺口；p2 方法概述；p3 方法概述；p4 方法概述；p5 方法概述；p6 建立领域；p7 研究目标
  证据：has long been hampered by the limitations of computer technology
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=False;cited=False；s5 claim=False;cited=False；s6 claim=False;cited=False；s7 claim=False;cited=False；s8 claim=False;cited=False
  证据：has long been hampered by the limitations of computer technology (Crawford, 2003)
- **rq_form**：INTRODUCTION 目标陈述
  证据：This paper aims to propose a new way of hosting these player-NPC conversations
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**：1 method_proposal
  证据：This paper presents a method for using large language models (LLMs) to create broader, more dynamic dialogue possibilities for the players
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：This paper presents a method for using large language models (LLMs) to create broader, more dynamic dialogue possibilities for the players while still allowing designers
- **method_report**：系统架构图 有；实现细节 部分；可复现信息 没有；基线 部分；评估指标 没有；评估设置 没有
  证据：the following basic dialogue model (Figure 1)
- **results_report**： missing
- **discussion_moves**：p1 其他；p2 其他；p3 其他
  证据：These systems, which were impossible before the invention of LLMs, can be used to create a whole new genre of games
- **named_framework**： 没有
  证据：However, communicating these concepts to an empty room would not be a game.
- **design_implications**：1 1
  证据：the feeling of these games is determined by the intent of the designers and the context of the larger narrative
- **game_cases**： 自制游戏，1款
  证据：Outbound Sales (Anonymous, 2025), is a small student project (created by the authors of this paper)
- **game_intro**： 背景小节、截图
  证据：To better demonstrate the systems that could be made using qualitative programming, the following section will be dedicated to exposing open dialogue systems
- **ludography**： 没有
- **game_terms**：diegetic conversations 不解释；NPC 括注；context window 整句定义；ordinal 整句定义；dichotomy 整句定义；nominal 整句定义；open dialogue system 不解释
  证据：propose a new way of hosting diegetic conversations between a player character
- **claim_strength**： 强0.25 中0.5 保守0.25
  证据：These systems, which were impossible before the invention of LLMs, can be used to create a whole new genre of games
- **limitations_impact**： 0条，写了影响0，写了应对0

## EQL · DiGRA 2026 · Welcome to My Crib: Player Creativity in Animal Crossing

- **title_form**： 名词短语
  证据：Welcome to My Crib: Player Creativity in Animal Crossing
- **abstract_moves**：s1 问题或缺口；s2 方法；s3 结果；s4 贡献或意义
  证据：Player creativity in commercial games is often framed through external measures rather than players' own accounts
- **abstract_numbers**： 有
  证据：with eight players during "island tours."
- **intro_moves**：p1 建立领域；p2 指出缺口；p3 方法概述；p4 研究问题；p5 贡献
  证据：Nourishing creativity, particularly in young people, is essential for our modern societies and culture
- **intro_claims**：s1 claim=True;cited=True；s2 claim=False;cited=False；s3 claim=True;cited=True；s4 claim=True;cited=False；s5 claim=False;cited=False；s6 claim=True;cited=True；s7 claim=False;cited=False；s8 claim=False;cited=False
  证据：(Y.
- **rq_form**：倒数第二段结尾 目标陈述
  证据：This leads to the guiding research question: how do players conceptualize in-game creativity while playing Animal Crossing: New Horizons?
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**：1 contribution；2 contribution；3 contribution
  证据：Firstly, I articulate how players frame and articulate their own creativity in ACNH, drawing out tensions between agency and constraint and online and offline identities.
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师
  证据：My contribution is threefold. Firstly, I articulate how players frame and articulate their own creativity in ACNH
- **method_report**：招募方式 没有；样本描述 没有；伦理审批 没有；数据收集方式 有；分析方法及其引用 有；编码人数与一致性或反思 没有；作者立场 有
  证据：I conducted in-game interviews in ACNH, combining participant observation and semi-structured interviewing during island tours.
- **results_report**：论点引语分析完整 部分；引语后有分析 没有；与其他参与者或文献对照 部分；主题如何命名 直接写出主题名称加括号编号列举；小样本如何定位 没有；论证如何推进 先声明采用反身性立场，再按Braun和Clarke指南列出四个相互关联的主题
  证据：I identified four interrelated themes through which players conceptualized their ingame creativity
- **discussion_moves**：p1 结果总结；p2 与文献对话；p3 理论意义；p4 设计启示；p5 设计启示；p6 设计启示；p7 向游戏之外推广；p8 局限
  证据：This study explored four core themes regarding creativity in ACNH.
- **named_framework**： 有：Glăveanu's Five A's framework
  证据：Glăveanu's Five A's framework helps make sense of these dynamics. Players (actors) engaged in creative actions
- **design_implications**：1 3；2 3；3 3
  证据：Design for interpretable constraints. Participants often thrived when constraints were understandable and could be creatively exploited
- **game_cases**： commercial，1款
  证据：I explore how Animal Crossing: New Horizons (ACNH) becomes a site of situated, sociocultural creativity
- **game_intro**： 背景小节、术语表、玩法示例
  证据：In ACNH, players move to a deserted island and gradually transform it into a lived-in world.
- **ludography**： 没有
- **game_terms**：island tours 括注；Five A's 整句定义；ACNH 括注；terraforming 不解释；reflexive thematic analysis 整句定义；TA 括注；experience designers 整句定义；users 不解释
  证据：ethnographically-informed interviews with eight players during "island tours."
- **claim_strength**： 强0.15 中0.5 保守0.35
  证据：I cautiously gesture toward a few implications, while acknowledging the small scale of this study
- **limitations_impact**： 4条，写了影响1，写了应对0
  证据：It focuses on eight players from the Anglophone Global North

## DES · ISEA 2024 · Art, Technology and Marginal Communities. "Il giorno in cui tornammo ai campi" as a case study

- **title_form**： 名词短语
  证据：Art, Technology and Marginal Communities. "Il giorno in cui tornammo ai campi" as a case study
- **abstract_moves**：s1 目标；s2 目标；s3 问题或缺口；s4 问题或缺口；s5 问题或缺口；s6 贡献或意义
  证据：This paper presents Il giorno in cui tornammo ai campi (The day we returned to the fields), a research-creation project
- **abstract_numbers**： 有
  证据：between September and December 2022
- **intro_moves**：p1 建立领域
  证据：The panorama defined by recent global events appears as a devastated landscape on multiple fronts, including spatial, social, and cultural dimensions.
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=False；s3 claim=True;cited=True；s4 claim=True;cited=False；s5 claim=True;cited=False；s6 claim=True;cited=True；s7 claim=True;cited=False；s8 claim=True;cited=True
- **rq_form**：Introduction: the research mainframe 目标陈述
  证据：with the aim of rethinking the relationship between urban centers and peripheral regions
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**：1 contribution
  证据：In this milieu of experiences, we find Il giorno in cui tornammo ai campi, an attempt to introduce New Media Art into a rural area in Southern Italy.
- **contribution_audience**： 没有写明
- **method_report**：设计过程的记录 部分；迭代次数 没有；作品呈现方式 有；反思方法 没有
  证据：The development of the installation follows a workflow that employs a variety of software typically utilized in geomatics for geospatial information analysis.
- **results_report**： missing
- **discussion_moves**：p1 理论意义；p2 结果总结
  证据：Connecting art to places today implies a deep immersion in the actual territory to extract
- **named_framework**： 有：Il giorno in cui tornammo ai campi
  证据：Il giorno in cui tornammo ai campi aims to be an "operation" aimed at stimulating a profound dialogue among different elements.
- **design_implications**：count 0
- **game_cases**： 自制游戏，1款
  证据：research-creation project carried out, self-produced and self-financed between September and December 2022
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**： 没有列出
- **claim_strength**： 强0.1 中0.6 保守0.3
  证据：The research has emphasized the perspective that sees small villages in inland areas as places of innovative potential
- **limitations_impact**： 0条，写了影响0，写了应对0

## EQN · ISEA 2024 · Exhibition Spaces for Human-Robot Interaction Tactile Data Collection

- **title_form**： 名词短语
  证据：Exhibition Spaces for Human-Robot Interaction Tactile Data Collection
- **abstract_moves**：s1 背景；s2 目标；s3 方法；s4 结果；s5 贡献或意义；s6 贡献或意义
  证据：Exhibition spaces are spaces to provoke visitors with new experiences
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域；p2 研究目标
  证据：Exhibitions are a place where visitors come alone or in small groups [1] to be both educated and entertained [2] .
- **intro_claims**：s1 claim=True;cited=True；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=True;cited=False；s7 claim=False;cited=False；s8 claim=False;cited=False
  证据：visitors come alone or in small groups [1] to be both educated and entertained [2]
- **rq_form**：Introduction 目标陈述
  证据：This paper explores the social dynamics among the people interacting with a tactile emotive robot.
- **related_organization**： 按主题
  证据：More contemporary works like Cybersqueeks (1988) by Ken Rinaldo [11], Echidna (2002) by Tine Bech [12] and Trou Mireia (2017) by Donat Melús [13] explore different interfaces and interactions for
- **related_gap**： 部分
  证据：While a reasonable solution for some work, medical gloves do not align with the intended comforting atmosphere in Touching Affectivity.
- **closest_work**： 没有
- **contributions**：1 contribution
  证据：This paper explores the social dynamics among the people interacting with a tactile emotive robot. It also examines how the emotional expression of a robot can be perceived as completely
- **contribution_audience**： HCI研究者、开发者或设计师、游戏研究者
  证据：There is a precedent of using art events as a place to conduct human computer interaction research [5].
- **method_report**：实验设计 没有；样本量依据 没有；测量工具及信效度 部分；统计方法 没有；效果量和置信区间 没有；预注册 没有
  证据：Because there was no interview process or survey the demographic information including age group is unknown.
- **results_report**：结果按研究问题或假设组织 部分；统计报告格式 有
  证据：For each annotation, all six signals were used to calculate one summary value.
- **discussion_moves**：p1 结果总结；p2 设计启示；p3 结果总结；p4 未来工作；p5 结果总结；p6 向游戏之外推广
  证据：The videos from the "Invisible Machine" exhibition produced interesting results
- **named_framework**： 有：Touching Affectivity
  证据：Touching Affectivity explored the conflict between haptic and sonic response.
- **design_implications**：1 2；2 2；3 1；4 1
  证据：The results of the exhibition express the importance of aligning the sonic and tactile emotive responses when designing multi-modal interactions.
- **game_cases**： 自制游戏，1款
  证据：In Touching Affectivity, the creature expresses emotion through sound in response to different types of stimuli.
- **game_intro**： 背景小节、截图、术语表
  证据：This paper explores the data collected about how a robot was touched at an exhibition. The robot experiences its world through pressure sensors, responds to touch through haptic feedback and
- **ludography**： 没有
- **game_terms**：haptic feedback 不解释；haptic purring sensation 不解释；honeypot effect 整句定义；taxonomy 整句定义；Touching Affectivity 不解释；idle state 不解释；pressure sensor 不解释；enveloped sine wave 不解释
  证据：responds to touch through haptic feedback and sound
- **claim_strength**： 强0.1 中0.5 保守0.4
  证据：This work shows that sonic and haptic responses need to be aligned
- **limitations_impact**： 1条，写了影响0，写了应对0
  证据：There are many directions this work can be taken in the future.

## TEC · ISEA 2025 · Enhancing Al Prompt Engineering for Korean Folk Guardia Art- With Jangseung and Dolharbang at the center

- **title_form**： 名词短语
  证据：Enhancing Al Prompt Engineering for Korean Folk Guardia Art- With Jangseung and Dolharbang at the center
- **abstract_moves**：s1 目标；s2 方法；s3 贡献或意义
  证据：This research develops a systematic framework for digitally preserving Korean traditional guardian figures
- **abstract_numbers**： 没有
- **intro_moves**：p1 建立领域
  证据：Generative AI's rapid integration into multimedia creation offers new opportunities for preserving traditional cultural heritage.
- **intro_claims**：s1 claim=True;cited=False；s2 claim=True;cited=False；s3 claim=True;cited=False；s4 claim=False;cited=False；s5 claim=False;cited=False；s6 claim=False;cited=False；s7 claim=False;cited=False
- **rq_form**：1.1 Purpose of the study 目标陈述
  证据：This study aims to utilize generative AI to create digital artworks of Jangseung, reviving this symbol of communal guardianship in a modern context.
- **related_organization**： 按主题
  证据：1.Cultural and Historical Foundations Honam region Jangseung represents a 7,000-year evolution
- **related_gap**： missing
- **closest_work**： 没有
- **contributions**：1 contribution
  证据：establishing preservation methodologies that bridge traditional craftsmanship with contemporary digital expression
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师、艺术家
  证据：establishing preservation methodologies that bridge traditional craftsmanship with contemporary digital expression
- **method_report**：系统架构图 有；实现细节 部分；可复现信息 部分；基线 部分；评估指标 没有；评估设置 部分
  证据：Figure 4 Multi-layered Structure for Jangseung Generation Ai Prompts
- **results_report**： missing
- **discussion_moves**：p1 结果总结
  证据：This research establishes a comprehensive AI Prompt Master Framework that systematically structures both tangible and intangible attributes
- **named_framework**： 有：AI Prompt Master Framework
  证据：This research establishes a comprehensive AI Prompt Master Framework that systematically structures both tangible and intangible attributes
- **design_implications**：1 1
  证据：The practical applications-spanning smart city integration, immersive AR/VR experiences, and educational
- **game_cases**： missing，0款
- **game_intro**： background section、screenshots、mechanism diagram、glossary、gameplay examples
  证据：This diagram outlines the iterative AI prompt engineering process-from initial cultural research through multiplatform testing and refinement
- **ludography**： 没有
- **game_terms**：Jangseung 括注；Dolharubang 括注；yin-yang symbolism 不解释；digital avatars 整句定义
  证据：Korean traditional guardian figures (Jangseung and Dolharubang)
- **claim_strength**： 强0.45 中0.35 保守0.2
  证据：This research establishes a comprehensive AI Prompt Master Framework that systematically structures both tangible and intangible attributes
- **limitations_impact**： 0条，写了影响0，写了应对0

## DES · ISEA 2025 · Dancing Bear: Social Ties in Performance with Mobile Media

- **title_form**： 系统名加副标题
  证据：Dancing Bear: Social Ties in Performance with Mobile Media
- **abstract_moves**： missing
- **abstract_numbers**： missing
- **intro_moves**： missing
- **intro_claims**： missing
- **rq_form**： missing
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**： missing
- **contribution_audience**： missing
- **method_report**： missing
- **results_report**： missing
- **discussion_moves**： missing
- **named_framework**： missing
- **design_implications**： missing
- **game_cases**： missing，0款
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：MISSING missing
- **claim_strength**： missing
- **limitations_impact**： missing

## THE · ISEA 2025 · Disambiguation: Ambivalence and Desire as Dynamic Polar Affects in the Creative Process

- **title_form**： 名词短语
  证据：Disambiguation: Ambivalence and Desire as Dynamic Polar Affects in the Creative Process
- **abstract_moves**： missing
- **abstract_numbers**： missing
- **intro_moves**： missing
- **intro_claims**： missing
- **rq_form**： missing
- **related_organization**： missing
- **related_gap**： missing
- **closest_work**： missing
- **contributions**： missing
- **contribution_audience**： missing
- **method_report**： missing
- **results_report**： missing
- **discussion_moves**： missing
- **named_framework**： missing
- **design_implications**： missing
- **game_cases**： missing，0款
- **game_intro**： background section、screenshots、mechanics diagram、glossary、gameplay example
  证据：背景小节、截图、机制图、术语表、玩法示例
- **ludography**： missing
- **game_terms**：rhizomatic 整句定义；ambivalence 整句定义；band practice 不解释；vague 括注；ambiguity 括注；Beats 不解释；outsiders 不解释；Nietzsche 不解释
  证据：off to the world that which occurs inside of these spaces is often characterised in negative terms such as mundanity and tedium
- **claim_strength**： missing
- **limitations_impact**： missing

## EQL · ISEA 2025 · Live Performance and XR Lab: A Collaborative Learning Space for Interdisciplinary Storytelling in Live and Virtual Worlds

- **title_form**： 名词短语
  证据：Live Performance and XR Lab: A Collaborative Learning Space for Interdisciplinary Storytelling in Live and Virtual Worlds
- **abstract_moves**：s1 目标；s2 方法；s3 方法；s4 结果；s5 贡献或意义；s6 目标
  证据：This paper explores the Live Performance and XR (LPXR) Lab's workshop program
- **abstract_numbers**： 有
  证据：Over six weeks, students from diverse academic backgrounds collaboratively devised Ice-Nine
- **intro_moves**：p1 建立领域；p2 建立领域；p3 研究目标；p4 方法概述
  证据：The integration of technology into live performance has a long and dynamic history
- **intro_claims**：s1 claim=False;cited=False；s2 claim=True;cited=True；s3 claim=True;cited=True；s4 claim=True;cited=True；s5 claim=True;cited=True；s6 claim=True;cited=True；s7 claim=True;cited=False；s8 claim=True;cited=True
  证据：has gained significant recognition at prestigious art festivals and conferences worldwide, marking a new era for performance art [1].
- **rq_form**： 没有
- **related_organization**： 按主题
  证据：The LPXR Lab drew inspiration from in-person and remote theatrical productions utilizing 3D rendering and VR technology
- **related_gap**： 没有
- **closest_work**： missing
- **contributions**：1 方法贡献
  证据：This paper provides a detailed examination of the LPXR Lab workshop program, including the creative process, the development of an immersive, devised theater production, and the outcomes of this novel
- **contribution_audience**： 游戏研究者、HCI研究者、开发者或设计师、玩家、艺术家
  证据：students from a wide array of technical and artistic backgrounds, including Theater, Dance, Performance Studies, Media Studies, Computer Animation, Game Design, Film, and Music
- **method_report**： missing
- **results_report**： missing
- **discussion_moves**：p1 结果总结；p2 结果总结；p3 结果总结；p4 未来工作
  证据：Participants from the LPXR Lab provided overwhelmingly positive feedback through a post-workshop survey.
- **named_framework**： 有：LPXR Lab
  证据：The teaching team views the LPXR Lab's success as rooted in fostering a supportive, interdisciplinary community
- **design_implications**：count 0
- **game_cases**： custom-made game，1款
  证据：students from diverse academic backgrounds collaboratively devised Ice-Nine, an interactive theater production
- **game_intro**： 没有写明
- **ludography**： 没有
- **game_terms**：LPXR 整句定义；Igloo 整句定义；Igloo Core Engine 整句定义；Non-Player Character 整句定义；BBITL 括注；Ice-Nine 整句定义
  证据：This fusion of live performance with Extended Reality (LPXR) technology has gained significant recognition
- **claim_strength**： 强0.2 中0.5 保守0.3
  证据：could include additional workshops focused on technical skill development
- **limitations_impact**： 3条，写了影响3，写了应对3
  证据：time constraints imposed by the final showcase limited the lab's ability to fully achieve its goal
