## SHiFT: Uncovering Semantic Hierarchies in Text-Attributed Graphs via Variational EM-based LLM–GNN Synergy/LLM–GNN 변분 EM 협업 기반 텍스트 속성 그래프 의미 계층 발굴/Tieke He/Nanjing University/

□ 제목 : LLM 분류체계 생성과 GNN 계층 정렬을 EM으로 교대 반복해 라벨 없이 의미 계층 유도, 노드 분류 평균 81.40 달성  
 - 기존 한계 : 기존 GNN·LLM+GNN은 상위–하위 의미를 평면 임베딩으로 뭉개고, hyperbolic 임베딩은 사람이 읽을 수 없는 좌표만 산출함  
 - SHiFT : LLM taxonomist(E-step)와 계층 정렬 GNN(M-step)을 변분 EM 루프로 결합해 해석 가능한 분류체계와 계층 임베딩을 동시 학습함  
   . E-step: core-set 기반 LLM 분류체계 유도 + Split·Merge·Redefine·Reassign 4개 이상 신호에만 LLM 호출 → 후반 LLM 호출 약 80% 절감  
   . M-step: TPA(국소 응집)·TSA(CCC 기반 트리 기하 정렬)·TCA(PLM 개념 앵커) 3중 손실 → TSA 제거 시 평균 1.39 하락  
   . 성능: 노드 분류 평균 81.40(TAPE 대비 +0.93), 사람 평가 Hierarchy Validity 4.10(텍스트 전용 2.87, κ=0.61)  
- 시사점 : 라벨 없는 텍스트·관계 데이터에서 사람이 읽을 수 있는 계층 분류체계를 자동 생성·갱신하는 구조로, 결함·불량 코드 체계 관리 자동화에 활용 가능함  

주요 그림1.  
![E-step(LLM 분류체계 유도)과 M-step(3중 계층 정렬 GNN)의 교대 EM 구조](figs/01_SHiFT_fig1.jpg)  
[E-step(LLM 분류체계 유도)과 M-step(3중 계층 정렬 GNN)의 교대 EM 구조]

주요 그림2.  
![유도 분류체계 사람 평가(1–5 Likert, κ=0.61)와 분류체계 특징 추가 시 MLP 정확도](figs/01_SHiFT_fig2.jpg)  
[유도 분류체계 사람 평가(1–5 Likert, κ=0.61)와 분류체계 특징 추가 시 MLP 정확도]

□ 향후 계획  
- 결함 검사 소견과 lot·설비·공정 step 관계 그래프로 결함 코드 체계 자동 유도·증분 갱신 / 피험자 자유기술 응답에서 화질 속성 계층 도출


## Christoffel-DPS: Optimal sensor placement in diffusion posterior sampling for arbitrary distributions/Christoffel 함수 기반 diffusion 사후 샘플링 최적 센서 배치/미기재/미기재(저자 소속: University of Cambridge, Simon Fraser University)/

□ 제목 : Christoffel 함수로 센서를 배치해 비가우시안 신호를 diffusion 사후 샘플링 복원, 센서 절반으로 동등 성능  
 - 기존 한계 : 고전 Bayesian optimal experimental design은 데이터가 근사 Gaussian이고 선형 부분공간에 있다고 가정해, 가정이 깨지면 최적 배치 보장이 없음  
 - Christoffel-DPS : 무조건부 diffusion 모델을 사전분포로 학습하고 Christoffel 함수에 비례하는 밀도로 센서를 배치해 DPS로 전체 신호를 복원함  
   . Christoffel 함수 K(P,L)(θ): 위치 θ의 측정이 사전분포 내 두 신호를 구분하는 최악 경우 능력 정량 → 분포 가정 없는 최적 배치 dμ*/dρ = K/C 도출  
   . 복원 보장: m ≳ (C(P,L)+1)·[log Cov_η,δ(P) + log(1/δ)]이면 P[‖f*−f̂‖ ≥ 66(η+σ)] ≲ δ 성립  
   . 알고리즘 3종(오프라인 Christoffel-DPS·greedy, 온라인 ensemble) → fluidic pinball 복원에서 센서 절반으로 기존 방법 수준 도달  
- 시사점 : 패널 균일도·공정 계측처럼 측정 비용이 큰 공간장 측정에서 측정점 수를 줄이면서 전면 분포를 복원하는 원리 제공함  

주요 그림1.  
![Random·Offline(greedy)·Online(ensemble) 배치별 ensemble std·Christoffel 추정과 최종 복원](figs/02_Christoffel-DPS_fig1.jpg)  
[Random·Offline(greedy)·Online(ensemble) 배치별 ensemble std·Christoffel 추정과 최종 복원]

주요 그림2.  
![fluidic pinball 센서 수별 상대 오차와 방법별 복원 결과](figs/02_Christoffel-DPS_fig2.jpg)  
[fluidic pinball 센서 수별 상대 오차와 방법별 복원 결과]

□ 향후 계획  
- 패널 휘도·색도 균일도 측정점을 Christoffel 기반으로 재배치해 측정점 축소·전면 재구성 / 공정 계측 site·시야각 측정 각도 선정에 적용


## SCHTs: A Semi-Structured Dynamic Sparse Training Framework for Hardware-Efficient Deep Learning/하드웨어 효율 딥러닝을 위한 반구조 N:M 동적 희소 학습 프레임워크/Hong Chen/Tsinghua University/

□ 제목 : N:M 반구조 제약을 지키며 전역 가지치기·국소 재생성으로 희소 학습, A100에서 dense 대비 1.24배 가속  
 - 기존 한계 : 비구조 DST는 불규칙 인덱싱·PE 부하 불균형으로 실가속이 없고(동일 희소도 CSR latency 333.281µs), 반구조 제약 강제 시 고희소도에서 성능 저하 발생  
 - SCHTs : 상관 기반 희소 위상 초기화와 전역 가지치기·국소 재생성으로 constant fan-in/fan-out N:M 패턴을 유지하는 동적 희소 학습 프레임워크임  
   . SSTI: 입력 특징 상관행렬의 행·열별 상위 N개 유지로 반구조 초기 위상 구성, SWI·SSWI로 ANN·SNN 안정 초기화  
   . 전역 가지치기(Relative Importance) + 노드·블록 제거 → CH3-L3 점수로 국소 재생성해 N:M 패턴 엄수  
   . 성능: 2:4 latency 16.794µs(dense cuBLAS 20.872µs), CSR 대비 19.85배, end-to-end FP32 LLaMA 추론 최대 2.68배 가속  
- 시사점 : 검사 장비·구동 IC 등 연산 자원이 제한된 환경에 신경망을 탑재할 때 정확도 손실을 줄이면서 하드웨어 실가속을 얻는 경량화 방식임  

주요 그림1.  
![N:M 반구조 희소 패턴 4종(fine/coarse-grained × constant fan-in/fan-out)](figs/03_SCHTs_fig1.jpg)  
[N:M 반구조 희소 패턴 4종(fine/coarse-grained × constant fan-in/fan-out)]

주요 그림2.  
![전역 가지치기 → 노드·블록 제거 → CH3-L3 국소 재생성 과정](figs/03_SCHTs_fig2.jpg)  
[전역 가지치기 → 노드·블록 제거 → CH3-L3 국소 재생성 과정]

□ 향후 계획  
- AOI 결함 검출 비전 모델에 N:M 희소 학습 적용해 검사 장비 추론 지연 감소 / DDI·TCON 탑재 화질 보상 NN 경량화 검토


## Generative Recursive Reasoning(제목 일부 판독 불가)/확률적 잠재 궤적 기반 생성형 재귀 추론 모델 GRAM/미기재/미기재(저자 소속: KAIST, Mila 등)/

□ 제목 : 재귀 추론의 잠재 전이에 확률적 guidance를 넣어 다중 궤적·다중 해 추론, Sudoku 정확도 96.1 달성  
 - 기존 한계 : HRM·TRM 등 결정론적 재귀 추론 모델은 같은 입력에 단일 궤적·단일 답만 내어 국소 최적 탈출 불가, 복수 정답 붕괴, depth로만 확장해 느림  
 - GRAM : 상위 잠재 상태에 학습된 확률적 guidance ε_t ~ N(μθ, σ²θ)를 더해 궤적 분포를 만들고 병렬 샘플 다수결로 답하는 재귀 추론 모델임  
   . 학습: 정답을 보는 posterior가 prior를 가르치는 변분 ELBO 학습(prior와 posterior는 noise만 차이)  
   . 추론: prior에서 N개 궤적 병렬 샘플 후 majority vote → width scaling 확보, 같은 FLOPs에서 TRM 대비 15.0배 빠름  
   . 성능: Sudoku 96.1(TRM 83.6, HRM 56.8), 동일 N-Queens 입력에서 서로 다른 정답 2개 도달, 10M 파라미터  
- 시사점 : 같은 조건에 여러 타당한 해가 공존하는 문제(평가자 선호 다봉성, 공정 레시피 복수 해)를 단일 답으로 뭉개지 않고 분포로 다루는 접근임  

주요 그림1.  
![결정론적 RRM(단일 궤적) vs GRAM(다중 궤적): 동일 입력에서 두 정답 도달](figs/04_GRAM_fig1.jpg)  
[결정론적 RRM(단일 궤적) vs GRAM(다중 궤적): 동일 입력에서 두 정답 도달]

주요 그림2.  
![GRAM 구조: 저수준 K회 갱신 + 상위 수준 확률적 guidance, prior·posterior 학습](figs/04_GRAM_fig2.jpg)  
[GRAM 구조: 저수준 K회 갱신 + 상위 수준 확률적 guidance, prior·posterior 학습]

□ 향후 계획  
- 평균 MOS 대신 평가 분포 예측으로 선호 군집과 노이즈 구분, 사용자군별 튜닝 근거 확보 / 동일 광학 스펙 만족 공정 조건 복수 생성 검토


## SkillOS: Learning Skill Curation for Self-Evolving Agents/자기 진화 에이전트를 위한 RL 기반 skill 큐레이션 학습/미기재/미기재(저자 소속: UIUC, Google, MIT)/

□ 제목 : 실행 에이전트 결과를 보상으로 skill 문서 삽입·수정·삭제를 RL 학습, ALFWorld 성공률 47.9→61.2 향상  
 - 기존 한계 : 수작업 메모리 관리는 확장이 어렵고, 프롬프트 기반 관리는 실행 결과 피드백이 없고 backbone 모델 성능에 의존함  
 - SkillOS : 고정된 실행 에이전트의 과제 결과를 보상으로 Markdown skill 저장소를 Insert·Update·Delete하는 curator를 GRPO로 학습함  
   . 지연·간접 피드백 대응: 태그로 묶은 과제 흐름 단위 학습(매 단계 빈 SkillRepo 시작)과 outcome·quality·format·conciseness 복합 보상  
   . skill 형식: Name·Description·Workflow·When NOT to Use·Prerequisite Constraints Markdown, 학습 중 새 섹션 자생  
   . 성능: 학습된 Qwen3-8B curator로 Gemini-2.5-Pro 실행 에이전트 ALFWorld 성공률 66.4→80.2, 평균 step 17.7→14.8  
- 시사점 : 사내 분석 에이전트의 SOP·지침을 결과 피드백으로 자동 관리하는 구조이며, 소형 curator로 대형 모델 성능 향상 가능함  

주요 그림1.  
![Streaming skill curation 구조와 skill Markdown 형식](figs/05_SkillOS_fig1.jpg)  
[Streaming skill curation 구조와 skill Markdown 형식]

주요 그림2.  
![과제 그룹 단위 학습과 복합 보상 GRPO에 따른 curator 정책 진화](figs/05_SkillOS_fig2.jpg)  
[과제 그룹 단위 학습과 복합 보상 GRPO에 따른 curator 정책 진화]

□ 향후 계획  
- skill 형식(Workflow·When NOT to Use·Prerequisite)을 측정·분석 SOP 템플릿에 적용 / 분석 에이전트 지침과 평가 가이드라인을 결과 피드백으로 갱신


## 원문 미기재(포스터 제목 부분 미촬영)/혼동행렬 방향성 비대칭 기반 인간–ANN 오류 구조 비교/미기재/미기재(저자 소속: Windreich Department of AI & Hum…, Imperial College London)/

□ 제목 : 혼동행렬 방향성 비대칭을 breadth·strength·rate-distortion으로 분석, 정답률 독립 일반화 지표 제시  
 - 기존 한계 : 표준 평가는 정답률만 보거나 오인을 무구조·대칭으로 가정해, 정답률이 같아도 다른 오류 구조를 구분하지 못함  
 - 방향성 혼동 비대칭–rate-distortion 분석 : 혼동행렬을 noisy channel로 보고 비대칭 지표와 RD frontier 지표(β, K, AUC)로 오류 조직 방식을 정량화하는 분석 틀임  
   . 비대칭 분해: Frobenius 비대칭 A_F, breadth(비대칭 쌍 비율), strength(평균 |C_ij−C_ji|) → 인간 broad-weak, ANN sparse-strong 구분  
   . 생성 시뮬레이션(각 900회): 비대칭 증가 시 broad-weak는 RD frontier 확장, sink-like는 붕괴, 정답률 제거 후 15/15 조건 유지  
   . 대칭화 ablation: 모든 시스템에서 frontier 효율 저하(specialised < humans < ResNet-152), 비대칭 크기 변화는 곡률 변화의 2% 미만 설명  
- 시사점 : n-AFC 화질 식별 과제나 결함 분류 모델을 정답률 외 오류 구조로 평가하는 저비용 지표이며, 대리지표의 인간 정합성 검증 기준으로 활용 가능함  

주요 그림1.  
![16-way forced-choice 과제와 12종 교란 자극, 인간·DNN 비교 대상](figs/06_Confusion-Asymmetry_fig1.jpg)  
[16-way forced-choice 과제와 12종 교란 자극, 인간·DNN 비교 대상]

주요 그림2.  
![혼동행렬 → 비대칭 지표 → rate-distortion 서명 추출 파이프라인](figs/06_Confusion-Asymmetry_fig2.jpg)  
[혼동행렬 → 비대칭 지표 → rate-distortion 서명 추출 파이프라인]

□ 향후 계획  
- 화질 열화 유형 n-AFC 식별 실험 혼동행렬의 breadth·strength 분석으로 지각 편향 진단 / 결함 분류 모델·IQA 지표 평가에 비대칭·sink 지표 추가
