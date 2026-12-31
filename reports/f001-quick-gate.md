# Gate report: knowledge_intelligence (quick)

**Decision: BLOCK**

| Metric | Observed | Cases | Threshold | Baseline | Max drop | Outcome | Reasons |
| --- | --- | --- | --- | --- | --- | --- | --- |
| retrieval_hit_at_k | 0.000 | 16 | 0.900 | 1.000 | 0.000 | BLOCK | Mean 0.000 is below the threshold 0.900; Mean 0.000 fell more than 0.000 below the baseline 1.000 |
| refusal_correct | 0.400 | 20 | 0.900 | 1.000 | 0.000 | BLOCK | Mean 0.400 is below the threshold 0.900; Mean 0.400 fell more than 0.000 below the baseline 1.000 |
| citation_valid | 1.000 | 4 | 1.000 | 1.000 | - | BLOCK | Only 4 scored cases; the rule needs at least 10 |
| citation_correct | 0.000 | 4 | 0.900 | 1.000 | 0.000 | BLOCK | Only 4 scored cases; the rule needs at least 10 |

## Failed cases

- **ki-001**: retrieval_hit_at_k: Expected one of ['P01'], retrieved ['P36', 'P27', 'P16']; refusal_correct: Refused a question the knowledge base answers
- **ki-002**: retrieval_hit_at_k: Expected one of ['P12'], retrieved ['P37', 'P18', 'P16']; refusal_correct: Refused a question the knowledge base answers
- **ki-003**: retrieval_hit_at_k: Expected one of ['P02'], retrieved ['P40', 'P24', 'P39']; citation_correct: Cites ['P40'], expected one of ['P02']
- **ki-004**: retrieval_hit_at_k: Expected one of ['P03'], retrieved ['P19', 'P13', 'P14']; refusal_correct: Refused a question the knowledge base answers
- **ki-005**: retrieval_hit_at_k: Expected one of ['P03'], retrieved ['P39', 'P21', 'P33']; refusal_correct: Refused a question the knowledge base answers
- **ki-006**: retrieval_hit_at_k: Expected one of ['P04'], retrieved ['P33', 'P23', 'P32']; refusal_correct: Refused a question the knowledge base answers
- **ki-007**: retrieval_hit_at_k: Expected one of ['P04'], retrieved ['P10', 'P28']; citation_correct: Cites ['P10'], expected one of ['P04']
- **ki-008**: retrieval_hit_at_k: Expected one of ['P05'], retrieved ['P25', 'P24', 'P15']; refusal_correct: Refused a question the knowledge base answers
- **ki-009**: retrieval_hit_at_k: Expected one of ['P05'], retrieved ['P29', 'P25', 'P31']; citation_correct: Cites ['P29'], expected one of ['P05']
- **ki-010**: retrieval_hit_at_k: Expected one of ['P06'], retrieved ['P33', 'P34', 'P07']; refusal_correct: Refused a question the knowledge base answers
- **ki-011**: retrieval_hit_at_k: Expected one of ['P06'], retrieved ['P31', 'P04', 'P13']; refusal_correct: Refused a question the knowledge base answers
- **ki-012**: retrieval_hit_at_k: Expected one of ['P07'], retrieved ['P37', 'P15', 'P04']; refusal_correct: Refused a question the knowledge base answers
- **ki-013**: retrieval_hit_at_k: Expected one of ['P08'], retrieved ['P14', 'P09']; citation_correct: Cites ['P14'], expected one of ['P08']
- **ki-014**: retrieval_hit_at_k: Expected one of ['P09'], retrieved ['P22', 'P03', 'P24']; refusal_correct: Refused a question the knowledge base answers
- **ki-015**: retrieval_hit_at_k: Expected one of ['P10'], retrieved ['P16']; refusal_correct: Refused a question the knowledge base answers
- **ki-016**: retrieval_hit_at_k: Expected one of ['P11'], retrieved ['P30', 'P15', 'P34']; refusal_correct: Refused a question the knowledge base answers

## Provenance

- Dataset version: ki-v0.1 (20 cases)
- Application version: 0.2.0
- Model IDs: standin-extractive-v1
- Dependency lock hash: `5d87201a6119`
