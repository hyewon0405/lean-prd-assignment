# 신규 검증 규칙 테스트

## 테스트 범위

2026-12-12, 임시 Markdown 문서로 추가 규칙 3개의 정상 및 오류 검출을 테스트했다. 실제 사용자 데이터나 완성된 PRD가 아닌 테스트용 데이터이다. 실제 PRD 전체 검증은 생성 이후 별도로 실행한다.

실행 명령 (저장소 루트):

```bash
python .claude/skills/lean-prd/scripts/test_custom_rules.py
```

## 실행 결과 (제공 환경에서 실행)

```text
[PASS] 정상 데이터: rule_hypothesis_risk_range
  [custom-risk] 가설 3개의 불확실성·치명도 범위 정상
[PASS] 정상 데이터: rule_ms0_highest_risk
  [custom-ms0] MS0 최고 위험도 가설 연결 정상 (25점)
[PASS] 정상 데이터: rule_nogo_explicit_pivot
  [custom-nogo] MS0~MS3 No-Go 분기의 Pivot ID 연결 정상
[PASS] 오류 검출: 불확실성 6점
  [custom-risk] H2: 불확실성=6, 치명도=5 (각각 정수 1~5 필요)
[PASS] 오류 검출: MS0에 낮은 위험도 가설 배정
  [custom-ms0] MS0는 최고 위험도 가설 H2 (25점)을 검증해야 함. 현재: H1
[PASS] 정상 데이터: 최고점 동점 허용
  [custom-ms0] MS0 최고 위험도 가설 연결 정상 (25점)
[PASS] 오류 검출: No-Go에 Pivot ID 누락
  [custom-nogo] MS0: No-Go 줄에 Pivot 옵션 P# 누락
[PASS] 오류 검출: 존재하지 않는 P99 참조
  [custom-nogo] MS3: 정의되지 않은 Pivot 옵션 P99

결과: 8개 테스트 모두 통과 (정상 4개, 오류 검출 4개)
임시 테스트 문서로 추가 규칙만 검사함. 실제 PRD 12개 전체 검증은 별도 실행 필요.
```

## 직접 확인

본인 PC에서 재실행 후 결과 및 검토 내용을 추가한다.
