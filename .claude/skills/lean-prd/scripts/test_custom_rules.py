#!/usr/bin/env python3
"""추가한 검사 규칙의 단위 테스트. 실제 PRD를 수정하지 않는다."""
from pathlib import Path
from tempfile import TemporaryDirectory
import importlib.util

# 이 파일을 validate_prd.py와 같은 scripts/ 폴더에 둔다.
path = Path(__file__).with_name('validate_prd.py')
spec = importlib.util.spec_from_file_location('validator', path)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

HYPOTHESES = '''## 3. 가설 목록
| ID | 유형 | 가설 문장 | 검증 지표 | 불확실성 | 치명도 | 우선순위 |
|---|---|---|---|---|---|---|
| H1 | 가치 | 문제 존재 | M1 | 3 | 4 | 2 |
| H2 | 가치 | 기록 행동 | M2 | 5 | 5 | 1 |
| H3 | 성장 | 추천 행동 | M3 | 2 | 3 | 3 |
'''
MILESTONES = '''## 2. 마일스톤 상세
### MS0 — 가치 검증
- 검증 가설: H2
- No-Go: P1 검토
### MS1 — 문제 검증
- 검증 가설: H1
- No-Go: P1 검토
### MS2 — 재사용 검증
- 검증 가설: H2
- No-Go: P1 검토
### MS3 — 성장 검증
- 검증 가설: H3
- No-Go: P2 검토
'''
PIVOTS = '''## 3. 사전 정의된 Pivot 옵션
| ID | 변경 방향 |
|---|---|
| P1 | 기능 축소 |
| P2 | 채널 변경 |
'''


def run_case(label, rule, expected_failure=False, hypotheses=HYPOTHESES,
             milestones=MILESTONES, pivots=PIVOTS):
    with TemporaryDirectory() as tmp:
        prd = Path(tmp)
        for name, contents in [
            ('01-problem-and-hypotheses.md', hypotheses),
            ('09-milestones.md', milestones),
            ('10-risks-and-pivot.md', pivots),
        ]:
            (prd / name).write_text(contents, encoding='utf-8')
        report = validator.Report()
        rule(prd, report)
        assert bool(report.fails) == expected_failure, (label, report.fails)
        if not expected_failure:
            assert report.passes, (label, '정상 통과 메시지 없음')
        print(f'[PASS] {label}')
        for message in report.fails + report.passes:
            print(f'  {message}')


if __name__ == '__main__':
    for rule in validator.CUSTOM_RULES:
        run_case('정상 데이터: ' + rule.__name__, rule)
    run_case('오류 검출: 불확실성 6점', validator.rule_hypothesis_risk_range, True,
             hypotheses=HYPOTHESES.replace('| M2 | 5 | 5 |', '| M2 | 6 | 5 |'))
    run_case('오류 검출: MS0에 낮은 위험도 가설 배정', validator.rule_ms0_highest_risk, True,
             milestones=MILESTONES.replace('검증 가설: H2', '검증 가설: H1', 1))
    run_case('정상 데이터: 최고점 동점 허용', validator.rule_ms0_highest_risk,
             hypotheses=HYPOTHESES.replace('| M1 | 3 | 4 |', '| M1 | 5 | 5 |'),
             milestones=MILESTONES.replace('검증 가설: H2', '검증 가설: H1', 1))
    run_case('오류 검출: No-Go에 Pivot ID 누락', validator.rule_nogo_explicit_pivot, True,
             milestones=MILESTONES.replace('- No-Go: P1 검토', '- No-Go: 방향 재검토\n- 참고: P1', 1))
    run_case('오류 검출: 존재하지 않는 P99 참조', validator.rule_nogo_explicit_pivot, True,
             milestones=MILESTONES.replace('P2 검토', 'P99 검토'))
    print('\n결과: 8개 테스트 모두 통과 (정상 4개, 오류 검출 4개)')
    print('임시 테스트 문서로 추가 규칙만 검사함. 실제 PRD 12개 전체 검증은 별도 실행 필요.')
