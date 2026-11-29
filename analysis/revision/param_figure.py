#!/usr/bin/env python3
"""11-30 figure-ready table for 집컴 (Excel Parameter_Sensitivity sheet): 승컴 gamma group + C group, both vs bg-v4.
    python3 -I -B analysis/revision/param_figure.py
Reads result/param-20261127-analysis/{c,g}group_{summary,contrasts}.csv (written by param_cgroup.py c|g). 고컴 revF is not used.
The two groups keep separate Holm families (C: 4, gamma: 6); bg-v4 appears once per group as the shared default point."""
import csv
from pathlib import Path

A = Path(__file__).resolve().parents[2] / 'result/param-20261127-analysis'
X = {'bg-v4': ('γ 0.9995, C 0.25 (기본값, bg-v4)', None), 'pf-g99': ('γ 0.99', 0.99), 'pf-g95': ('γ 0.95', 0.95), 'pf-g90': ('γ 0.90', 0.90),
     'pf-c050': ('C 0.50', 0.50), 'pf-c075': ('C 0.75', 0.75)}
rows = []
for g, pfx, x0, fam in (('γ (discount factor), C 0.25 고정', 'ggroup', 0.9995, 6), ('C (UCB 탐색 계수, WAF 단위), γ 0.9995 고정', 'cgroup', 0.25, 4)):
    con = {(r['treatment'].split('(')[-1].rstrip(')'), r['metric']): r for r in csv.DictReader(open(A / f'{pfx}_contrasts.csv'))}
    S = list(csv.DictReader(open(A / f'{pfx}_summary.csv'))); ref = float(S[0]['total_waf_mean']); assert S[0]['policy'] == 'bg-v4'
    for s in S:
        p = s['policy']; t, c = con.get((p, 'total_waf'), {}), con.get((p, 'C_waf'), {})
        lo, hi = s['total_waf_ci95'].strip('[]').split(', ')
        rows.append({'group': g, 'x_value': X[p][1] or x0, 'label': X[p][0], 'policy': p, 'batch': s['batch'], 'host': '승컴', 'n': 3,
                     'waf_reps': s['total_waf_reps'], 'mean_waf': s['total_waf_mean'], 'sd': s['total_waf_sd'], 'ci95_lo': lo, 'ci95_hi': hi,
                     'error_bar': '95 % CI (t, df=2)',
                     **{f'{m}_{k}': s[f'{m}_{k}'] for m in ('A_waf', 'B_waf', 'C_waf', 'C5_waf') for k in ('mean', 'sd')},
                     'normalized_to_default': f"{float(s['total_waf_mean']) / ref:.4f}",
                     'diff_vs_default': t.get('diff', ''), 'diff_ci95': f"[{t['ci95_lo']}, {t['ci95_hi']}]" if t else '',
                     'welch_p': t.get('welch_p', ''), 'paired_p_same_seed': t.get('paired_p', ''), 'holm_p': t.get(f'holm_p_family{fam}', ''),
                     'holm_family': f'{pfx[0]} 그룹 {fam}개 검정 (전체·단계 C), 그룹끼리 합치지 않음',
                     'phaseC_diff_vs_default': c.get('diff', ''), 'phaseC_holm_p': c.get(f'holm_p_family{fam}', ''),
                     'reading': t.get('reading', '기준'), 'control_note': 'bg-v4 = 다른 배치 대조군 (같은 호스트, 같은 V4 모듈, 같은 seed)'})
assert len(rows) == 7 and all(r['holm_p'] for r in rows if r['policy'] != 'bg-v4')
with open(A / 'param_sensitivity_figure.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
for r in rows: print(r['label'], r['mean_waf'], r['sd'], r['ci95_lo'], r['ci95_hi'], r['normalized_to_default'], r['diff_vs_default'], r['holm_p'], r['reading'])
