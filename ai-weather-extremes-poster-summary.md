# AI 기상예보 극한 평가 포스터 요약

**Can We Trust Evaluations of AI Weather Forecasts for Extremes? — How Evaluation Protocols Shape Model Rankings**
Tobias Biegert, Sam Allen, Zhongwei Zhang (KIT), Sebastian Lerch (Marburg University)

## 핵심

극한 기상 예보에서 "물리 모델(HRES)이 나은가, AI 모델이 나은가"는 **평가 지표에 따라 순위가 뒤집힙니다.** 실험 설계를 똑같이 맞춰도 마찬가지입니다. 모델들의 정보량(판별력)은 비슷합니다. 순위 차이는 대부분 **보정 오류(miscalibration)**와 지표가 이를 벌하는 방식에서 생깁니다.

## 동기
- 극한 기상 예보는 의사결정에 특히 가치가 큼
- 선행 연구의 결론이 엇갈림: 기록적 극한에는 물리 모델이 낫다는 연구 [1]와 AI 모델이 대등하거나 더 낫다는 연구 [2, 3]가 있음
- 연구마다 모델, 검증 데이터, 극한 정의, 평가 지표가 달라 비교가 어려움
- 연구 질문: 공통 실험 설계에서 지표 선택이 모델 순위를 어떻게 바꾸는가

## 공통 실험 설계
- **모델**: HRES(물리 기반), Pangu-Weather, GraphCast, Aurora(AI). 모두 운영용 결정론적 예보
- **평가 데이터**: 2022년 초기화 708회. AI 모델의 학습·미세조정에 쓰이지 않은 연도이며, 공통 IFS 분석장으로 검증
- **해상도·리드타임**: 공통 0.25° 격자, 리드타임 1·3·5·7·10일
- **극한**: 2m 기온 기준 기록적 폭염·한파, 10m 풍속 기준 강풍. 임계값은 격자점·월별로 ERA5(1979–2017)에서 산출
- **집계**: 남극을 제외한 육지의 면적 가중 평균

## 평가 지표
- **owMSE(결과 가중 MSE)**: 관측이 기록 임계값을 넘은 경우만 제곱오차를 계산. 오경보는 무시하므로 "forecaster's dilemma" [4]에 해당함
- **twPCRPS(임계 가중 잠재 CRPS)**: 등위(isotonic) 분포 회귀로 예측 CDF를 맞춘 뒤 평가. 극한에 대한 **잠재적** 예측력을 봄 [3]
- **twMSE(임계 가중 MSE)**: 기록 임계값 너머 꼬리를 강조하는 제곱오차 성분. 평균에 대해 일관적(consistent)인 점수 [5]

## 지표별 성능
- **순위 역전**: owMSE에서는 대체로 HRES가 앞서고, twMSE에서는 대체로 AI 모델이 앞섬
- **잠재 성능**: twPCRPS에서는 기록 유형과 리드타임에 따라 최고 모델이 달라지며, HRES가 일관되게 우세하지 않음

## 기록 발생과 점수 기여

| 기록 | 모델 | MR[%] | FAR[%] | FB | 적중 기여[%] | 미탐 기여[%] | 오경보 기여[%] |
|---|---|---|---|---|---|---|---|
| 폭염 | HRES | 46.9 | 65.1 | 1.52 | 7.8 | 6.5 | **85.7** |
| 폭염 | Pangu-Weather | 81.6 | 49.8 | 0.37 | 9.1 | **59.9** | 31.1 |
| 폭염 | GraphCast | 69.9 | 49.8 | 0.60 | 13.3 | 28.0 | **58.8** |
| 폭염 | Aurora | 73.2 | 29.4 | 0.38 | 22.3 | **58.4** | 19.3 |
| 한파 | HRES | 48.7 | 45.7 | 0.95 | 16.3 | 18.6 | **65.1** |
| 한파 | Pangu-Weather | 94.5 | 42.6 | 0.10 | 8.9 | **82.5** | 8.6 |
| 한파 | GraphCast | 69.7 | 37.1 | 0.48 | 24.9 | **39.9** | 35.2 |
| 한파 | Aurora | 64.7 | 22.3 | 0.45 | 33.2 | **56.8** | 10.0 |
| 강풍 | HRES | 62.3 | 62.1 | 0.99 | 7.2 | 15.4 | **77.4** |
| 강풍 | Pangu-Weather | 95.8 | 76.5 | 0.18 | 3.5 | **68.3** | 28.2 |
| 강풍 | GraphCast | 91.3 | 68.1 | 0.27 | 7.9 | **59.0** | 33.1 |
| 강풍 | Aurora | 90.2 | 36.0 | 0.15 | 12.2 | **82.2** | 5.7 |

MR은 미탐률, FAR은 오경보율, FB는 빈도 편향입니다. 기여도는 twMSE를 적중·미탐·오경보로 나눈 비율입니다.

- HRES의 미탐률이 가장 낮음. AI 모델은 모두 기록 발생을 과소 예측함(FB < 1)
- HRES의 twMSE는 오경보가 대부분(65–86%)을 차지하고, AI 모델의 twMSE는 대체로 미탐이 주된 원인

## 보정 오류 vs 판별력
- 등위 평균 회귀로 점수를 **UNC − DSC + MCB**로 분해 [6]
  - MCB: 보정 오류(낮을수록 좋음)
  - DSC: 판별력, 즉 정보량(높을수록 좋음)
  - UNC: 관측값에만 의존
- **판별력은 비슷하고 보정이 다름**: 리드타임이 길수록 HRES의 MCB가 AI 모델보다 훨씬 커지며, twMSE에서 HRES가 뒤처지는 이유의 대부분이 이것으로 설명됨
- **twPCRPS와의 연결**: twPCRPS는 잠재 성능을 평가하므로 순위가 DSC와 대체로 일치함. 그래서 twPCRPS에서는 HRES의 순위가 twMSE보다 좋음

## 결론
- 공통 실험 설계에서도 모델 순위는 평가 지표에 따라 달라짐
- 모델들의 정보량은 대체로 비슷하며, 순위 차이는 주로 보정 오류와 지표가 이를 벌하는 방식에서 비롯됨
- 평가 결과를 해석할 때 미탐과 오경보의 상대적 비용을 고려해야 함

## 참고문헌
1. Zhang et al., Physics-based models outperform AI weather forecasts of record-breaking extremes. *Science Advances*, 2026.
2. Olivetti & Messori, Do data-driven models beat numerical models in forecasting weather extremes? *Geoscientific Model Development*, 2024.
3. Biegert et al., Towards fair comparisons of AI- and physics-based weather models for extreme events via the weighted potential CRPS. arXiv:2606.21170, 2026.
4. Lerch et al., Forecaster's dilemma: Extreme events and forecast evaluation. *Statistical Science*, 2017.
5. Taggart, Evaluation of point forecasts for extreme events using consistent scoring functions. *QJRMS*, 2022.
6. Gneiting & Resin, Regression diagnostics meets forecast evaluation. *Electronic Journal of Statistics*, 2023.
