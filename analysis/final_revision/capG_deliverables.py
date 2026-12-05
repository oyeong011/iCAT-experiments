#!/usr/bin/env python3
"""revG-20261128 deliverables (GoCom, 2026-12-05): random_vs_icat.csv, figure A/B, integrity_check.csv, manifest.json.

Reads only raw counters of the 12 runs (revA 8 GiB existing, revG 16 GiB new) and recomputes WAF independently of capG_analyze.py
(host_pages / gc_pages from summary.txt 'total' line and from the 4 per-partition lines of final-control.txt). Nothing is
interpolated or corrected; a missing value stays empty. Writes only new files into result/revG-20261128-analysis/.
usage: python3 -I analysis/final_revision/capG_deliverables.py
"""
import csv, hashlib, json, math, re, statistics as st, sys
from pathlib import Path
from scipy import stats as ss
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

W = Path('/home/oy/iCAT-final'); OUT = W / 'result/revG-20261128-analysis'; FIG = OUT / 'figures'; FIG.mkdir(parents=True, exist_ok=True)
G = Path('/home/oy/iCAT/result/revG-20261128'); A = Path('/home/oy/iCAT/result/revA-20261114/raw')
JOURNAL = (G / 'journal.md').read_text()
GROUPS = [('8 GiB', 'iCAT-v4', A, 'revA-v4'), ('8 GiB', 'Random Selection', A, 'revA-random'),
          ('16 GiB', 'iCAT-v4', G / 'raw', 'revG-v4'), ('16 GiB', 'Random Selection', G / 'raw', 'revG-random')]


def counters(d):
    s = (d / 'summary.txt').read_text(); fc = (d / 'final-control.txt').read_text()
    m = re.search(r'^total .*host_pages=(\d+) gc_pages=(\d+)', s, re.M); h, g = int(m[1]), int(m[2])
    ps = re.findall(r'^part=\d host_pages=(\d+) gc_pages=(\d+)', fc, re.M)
    h2, g2 = sum(int(a) for a, _ in ps), sum(int(b) for _, b in ps)
    return h, g, h2, g2, len(ps)


def seeds(tag):
    m = re.search(rf'mixFYF {re.escape(tag)} — started[^\n]*?\n[^\n]*?seeds hot/warm/cold=(\d+)/(\d+)/(\d+); icat_seed=(\d+)', JOURNAL)
    return m.groups() if m else None


runs, integ = [], []
for cap, pol, base, grp in GROUPS:
    for d in sorted(base.glob(f'mixFYF-{grp}-rep[0-9]')):
        h, g, h2, g2, n = counters(d); waf = 1 + g / h
        ec = (d / 'exit-code.txt').read_text().strip()
        sd = seeds(f'{grp.replace("revA", "revA")} rep{d.name[-1]}') if cap == '16 GiB' else None
        runs.append(dict(capacity=cap, policy=pol, rep=int(d.name[-1]), waf=waf, host_pages=h, gc_pages=g, exit=ec, seeds=sd))
        integ.append(dict(capacity=cap, policy=pol, rep=d.name[-1], run_dir=d.name, exit_code=ec, partitions=n,
                          waf_recomputed=f'{waf:.6f}', summary_equals_partition_sum=(h, g) == (h2, g2),
                          fio_hot_warm_cold_seed=('/'.join(sd[:3]) if sd else ''), icat_seed=(sd[3] if sd else '')))

# --- stats per group
def stats(vals):
    n = len(vals); m = st.mean(vals); s = st.stdev(vals); h = ss.t.ppf(0.975, n - 1) * s / math.sqrt(n)
    return n, m, s, m - h, m + h
S = {}
for cap in ('8 GiB', '16 GiB'):
    for pol in ('iCAT-v4', 'Random Selection'):
        v = [r['waf'] for r in runs if r['capacity'] == cap and r['policy'] == pol]
        S[cap, pol] = (v,) + stats(v)

rows = []
for cap in ('8 GiB', '16 GiB'):
    vi, ni, mi, si, li, hi = S[cap, 'iCAT-v4']; vr, nr, mr, sr, lr, hr = S[cap, 'Random Selection']
    d = mr - mi; se = math.sqrt(si ** 2 / ni + sr ** 2 / nr)
    df = (si ** 2 / ni + sr ** 2 / nr) ** 2 / ((si ** 2 / ni) ** 2 / (ni - 1) + (sr ** 2 / nr) ** 2 / (nr - 1))
    t = d / se; p = 2 * ss.t.sf(abs(t), df); half = ss.t.ppf(0.975, df) * se
    rows.append({'capacity': cap, 'n_icat': ni, 'n_random': nr, 'icat_mean_waf': f'{mi:.5f}', 'icat_sd': f'{si:.5f}', 'icat_ci95_lo': f'{li:.5f}', 'icat_ci95_hi': f'{hi:.5f}',
                 'random_mean_waf': f'{mr:.5f}', 'random_sd': f'{sr:.5f}', 'random_ci95_lo': f'{lr:.5f}', 'random_ci95_hi': f'{hr:.5f}',
                 'delta_waf_random_minus_icat': f'{d:.5f}', 'delta_ci95_lo_welch': f'{d - half:.5f}', 'delta_ci95_hi_welch': f'{d + half:.5f}',
                 'improvement_pct_(random-icat)/random': f'{d / mr * 100:.3f}', 'welch_t': f'{t:.3f}', 'welch_df': f'{df:.2f}', 'welch_p_two_sided': f'{p:.5f}'})
with open(OUT / 'random_vs_icat.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

cap_rows = []
for pol in ('iCAT-v4', 'Random Selection'):
    a, b = S['8 GiB', pol][2], S['16 GiB', pol][2]
    cap_rows.append({'policy': pol, 'mean_waf_8GiB': f'{a:.5f}', 'mean_waf_16GiB': f'{b:.5f}', 'change_pct_(16-8)/8': f'{(b - a) / a * 100:.3f}',
                     'note': 'different batches (revA 2026-11-14 vs revG 2026-12-05 after reboot with memmap=16G$4G); capacity effect is not separable from batch effect'})
with open(OUT / 'capacity_change_by_policy.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(cap_rows[0])); w.writeheader(); w.writerows(cap_rows)
with open(OUT / 'integrity_check.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(integ[0])); w.writeheader(); w.writerows(integ)

# --- figures
C_I, C_R = '#1f6f8b', '#c8553d'
def style(ax):
    ax.spines[['top', 'right']].set_visible(False); ax.grid(axis='y', alpha=.25); ax.set_axisbelow(True)

fig, ax = plt.subplots(figsize=(4.6, 4.0))
for i, (pol, c) in enumerate((('iCAT-v4', C_I), ('Random Selection', C_R))):
    v, n, m, s, lo, hi = S['16 GiB', pol]
    ax.bar(i, m, 0.55, color=c, yerr=[[m - lo], [hi - m]], capsize=6, label=f'{pol} (n={n})')
    ax.scatter([i + (k - 1) * 0.1 for k in range(n)], v, color='k', s=14, zorder=3)
    ax.text(i, hi + 0.004, f'{m:.3f}\nSD {s:.3f}', ha='center', va='bottom', fontsize=8)
ax.set_xticks([0, 1], ['iCAT-v4', 'Random Selection']); ax.set_ylim(1.80, 1.99); ax.set_ylabel('WAF (lower is better)')
ax.set_title('Figure A. 16 GiB SSD, mixFYF\nmean, 95% CI (t, n=3), points = runs', fontsize=9); style(ax)
fig.tight_layout(); fig.savefig(FIG / 'figA_16gib_policy_comparison.png', dpi=200); fig.savefig(FIG / 'figA_16gib_policy_comparison.pdf'); plt.close(fig)

fig, ax = plt.subplots(figsize=(5.4, 4.0)); wd = 0.36
for j, (cap, ofs) in enumerate((('8 GiB', -wd / 2), ('16 GiB', wd / 2))):
    for i, (pol, c) in enumerate((('iCAT-v4', C_I), ('Random Selection', C_R))):
        v, n, m, s, lo, hi = S[cap, pol]; x = j + (i - .5) * wd
        ax.bar(x, m, wd * .92, color=c, alpha=1.0 if True else .5, yerr=[[m - lo], [hi - m]], capsize=4, label=pol if j == 0 else None)
        ax.scatter([x + (k - 1) * 0.05 for k in range(n)], v, color='k', s=10, zorder=3); ax.text(x, hi + 0.01, f'{m:.3f}', ha='center', fontsize=8)
ax.set_xticks([0, 1], ['8 GiB (revA, n=3 each)', '16 GiB (revG, n=3 each)']); ax.set_ylim(1.7, 2.45); ax.set_ylabel('WAF (lower is better)')
ax.set_title('Figure B. Policy x SSD capacity, mixFYF\n95% CI (t, n=3); different batches per capacity', fontsize=9); ax.legend(frameon=False, fontsize=8); style(ax)
fig.tight_layout(); fig.savefig(FIG / 'figB_capacity_policy_comparison.png', dpi=200); fig.savefig(FIG / 'figB_capacity_policy_comparison.pdf'); plt.close(fig)

# --- manifest
files = {}
for p in sorted(list(OUT.glob('*.csv')) + list(OUT.glob('*.md')) + list(FIG.glob('*'))):
    files[str(p.relative_to(W))] = hashlib.sha256(p.read_bytes()).hexdigest()
raw = {f'{r["capacity"]}/{r["policy"]}/rep{r["rep"]}': dict(host_pages=r['host_pages'], gc_pages=r['gc_pages'], waf=round(r['waf'], 6), exit=r['exit']) for r in runs}
json.dump(dict(generated_by='analysis/final_revision/capG_deliverables.py', host='GoCom (AMD Ryzen 5 3600XT, 32 GiB RAM)', kernel='7.0.0-31-generic',
               kernel_cmdline_16g='memmap=16G$4G', namespace_mib=15311, workload='FIO-Fast -> YCSB-A -> FIO-Fast (mixFYF), phases 1800 s',
               checker='check-run.py v2-20261205 (kernel_log_classify.py)', modules_sha256=(G / 'modules.sha256').read_text().split('\n')[:2],
               new_runs_16gib=12 // 2, reused_8gib_runs=6, runs=raw, files_sha256=files), open(OUT / 'manifest.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(rows, indent=1)); print(json.dumps(cap_rows, indent=1))
bad = [i for i in integ if i['exit_code'] != '0' or not i['summary_equals_partition_sum']]
print('integrity failures:', bad); sys.exit(1 if bad else 0)
