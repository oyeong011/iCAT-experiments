
### revG-20261128 mixFYF revG-v4 rep1 — started 2026-11-30T08:00:26+09:00
- FIO-Fast 120s -> YCSB-A (load 250000 records + run, 120s total) -> FIO-Fast 120s; Table-3 prep; seeds hot/warm/cold=20260911/20261011/20261111; icat_seed=2026111401; module `/home/oy/iCAT/buildoutput/nvmev-revG-v4.ko`; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-v4-rep1-smoke120`.

- Finished 2026-11-30T08:13:14+09:00; mixFYF revG-v4 exit=0; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-v4-rep1-smoke120`; cleanup attempted.
- total host_bytes=82371031040 host_pages=20110115 gc_pages=17644460 WAF=1.877392
- phaseA(test4) host_pages=9600199 gc_pages=8614585 WAF=1.897334
- phaseB(sqlite-a) host_pages=909708 gc_pages=530445 WAF=1.583094
- phaseC(test4) host_pages=9600208 gc_pages=8499430 WAF=1.885338
- phaseB-load host_pages=452484 gc_pages=358242 WAF=1.791723
- phaseB-run host_pages=457224 gc_pages=172203 WAF=1.376627
- ycsb-load [OVERALL], Throughput(ops/sec), 30196.88368160406
- ycsb-run [OVERALL], Throughput(ops/sec), 80821.74653108875

## 2026-12-05 checker v2
check-run.py: kernel-log classification replaced by kernel_log_classify.py (desktop-session user-space faults and the exact nvmev taint warning are counted separately; every other fault line stays an anomaly). v1 kept as check-run.py.v1-orig-20261128. Old smoke revG-v4 re-judged OK (checks-rejudge-v2-20261205.tsv). Details: EXPERIMENT_LOG.md 2026-12-05. WAF/geometry/CPU/YCSB/FIO/init checks, durations, seeds unchanged.

### revG-20261128 mixFYF revG-random rep1 — started 2026-12-05T00:10:07+09:00
- FIO-Fast 120s -> YCSB-A (load 250000 records + run, 120s total) -> FIO-Fast 120s; Table-3 prep; seeds hot/warm/cold=20260911/20261011/20261111; icat_seed=2026111401; module `/home/oy/iCAT/buildoutput/nvmev-revG-random.ko`; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-random-rep1-smoke120`.

- Finished 2026-12-05T00:22:58+09:00; mixFYF revG-random exit=0; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-random-rep1-smoke120`; cleanup attempted.
- total host_bytes=82447630336 host_pages=20128816 gc_pages=17336818 WAF=1.861293
- phaseA(test4) host_pages=9630386 gc_pages=8506416 WAF=1.883289
- phaseB(sqlite-a) host_pages=898228 gc_pages=252242 WAF=1.280822
- phaseC(test4) host_pages=9600202 gc_pages=8578160 WAF=1.893540
- phaseB-load host_pages=452484 gc_pages=172548 WAF=1.381335
- phaseB-run host_pages=445744 gc_pages=79694 WAF=1.178789
- ycsb-load [OVERALL], Throughput(ops/sec), 30875.632950475483
- ycsb-run [OVERALL], Throughput(ops/sec), 75557.10406447091

### revG-20261128 mixFYF revG-v4 rep1 — started 2026-12-05T00:23:03+09:00
- FIO-Fast 1800s -> YCSB-A (load 250000 records + run, 1800s total) -> FIO-Fast 1800s; Table-3 prep; seeds hot/warm/cold=20260911/20261011/20261111; icat_seed=2026111401; module `/home/oy/iCAT/buildoutput/nvmev-revG-v4.ko`; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-v4-rep1`.

- Finished 2026-12-05T02:55:53+09:00; mixFYF revG-v4 exit=0; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-v4-rep1`; cleanup attempted.
- total host_bytes=1210273910784 host_pages=295477029 gc_pages=264379516 WAF=1.894755
- phaseA(test4) host_pages=144002970 gc_pages=122378987 WAF=1.849837
- phaseB(sqlite-a) host_pages=7471086 gc_pages=295771 WAF=1.039589
- phaseC(test4) host_pages=144002973 gc_pages=141704758 WAF=1.984041
- phaseB-load host_pages=452484 gc_pages=135207 WAF=1.298811
- phaseB-run host_pages=7018602 gc_pages=160564 WAF=1.022877
- ycsb-load [OVERALL], Throughput(ops/sec), 30281.007751937985
- ycsb-run [OVERALL], Throughput(ops/sec), 76800.96992853306

### revG-20261128 mixFYF revG-random rep1 — started 2026-12-05T02:55:59+09:00
- FIO-Fast 1800s -> YCSB-A (load 250000 records + run, 1800s total) -> FIO-Fast 1800s; Table-3 prep; seeds hot/warm/cold=20260911/20261011/20261111; icat_seed=2026111401; module `/home/oy/iCAT/buildoutput/nvmev-revG-random.ko`; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-random-rep1`.

- Finished 2026-12-05T05:28:48+09:00; mixFYF revG-random exit=0; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-random-rep1`; cleanup attempted.
- total host_bytes=1205349773312 host_pages=294274847 gc_pages=276029456 WAF=1.937999
- phaseA(test4) host_pages=144049574 gc_pages=120400652 WAF=1.835828
- phaseB(sqlite-a) host_pages=6222303 gc_pages=251193 WAF=1.040370
- phaseC(test4) host_pages=144002970 gc_pages=155377611 WAF=2.078989
- phaseB-load host_pages=452486 gc_pages=153303 WAF=1.338802
- phaseB-run host_pages=5769817 gc_pages=97890 WAF=1.016966
- ycsb-load [OVERALL], Throughput(ops/sec), 30182.30109863576
- ycsb-run [OVERALL], Throughput(ops/sec), 77495.22881822784

### revG-20261128 mixFYF revG-v4 rep2 — started 2026-12-05T05:28:54+09:00
- FIO-Fast 1800s -> YCSB-A (load 250000 records + run, 1800s total) -> FIO-Fast 1800s; Table-3 prep; seeds hot/warm/cold=20260912/20261012/20261112; icat_seed=2026111402; module `/home/oy/iCAT/buildoutput/nvmev-revG-v4.ko`; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-v4-rep2`.

- Finished 2026-12-05T08:01:44+09:00; mixFYF revG-v4 exit=0; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-v4-rep2`; cleanup attempted.
- total host_bytes=1206857265152 host_pages=294642887 gc_pages=266934287 WAF=1.905959
- phaseA(test4) host_pages=144054190 gc_pages=122180191 WAF=1.848154
- phaseB(sqlite-a) host_pages=6585727 gc_pages=330060 WAF=1.050117
- phaseC(test4) host_pages=144002970 gc_pages=144424036 WAF=2.002924
- phaseB-load host_pages=452484 gc_pages=199405 WAF=1.440690
- phaseB-run host_pages=6133243 gc_pages=130655 WAF=1.021303
- ycsb-load [OVERALL], Throughput(ops/sec), 28968.713789107762
- ycsb-run [OVERALL], Throughput(ops/sec), 77654.08924927356

### revG-20261128 mixFYF revG-random rep2 — started 2026-12-05T08:01:50+09:00
- FIO-Fast 1800s -> YCSB-A (load 250000 records + run, 1800s total) -> FIO-Fast 1800s; Table-3 prep; seeds hot/warm/cold=20260912/20261012/20261112; icat_seed=2026111402; module `/home/oy/iCAT/buildoutput/nvmev-revG-random.ko`; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-random-rep2`.

- Finished 2026-12-05T10:34:40+09:00; mixFYF revG-random exit=0; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-random-rep2`; cleanup attempted.
- total host_bytes=1204998090752 host_pages=294188987 gc_pages=274389623 WAF=1.932698
- phaseA(test4) host_pages=144003132 gc_pages=120837045 WAF=1.839128
- phaseB(sqlite-a) host_pages=6182882 gc_pages=266522 WAF=1.043106
- phaseC(test4) host_pages=144002973 gc_pages=153286056 WAF=2.064465
- phaseB-load host_pages=452484 gc_pages=158766 WAF=1.350876
- phaseB-run host_pages=5730398 gc_pages=107756 WAF=1.018804
- ycsb-load [OVERALL], Throughput(ops/sec), 30667.320902845928
- ycsb-run [OVERALL], Throughput(ops/sec), 78309.89869707149

### revG-20261128 mixFYF revG-v4 rep3 — started 2026-12-05T10:34:46+09:00
- FIO-Fast 1800s -> YCSB-A (load 250000 records + run, 1800s total) -> FIO-Fast 1800s; Table-3 prep; seeds hot/warm/cold=20260913/20261013/20261113; icat_seed=2026111403; module `/home/oy/iCAT/buildoutput/nvmev-revG-v4.ko`; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-v4-rep3`.

- Finished 2026-12-05T13:07:34+09:00; mixFYF revG-v4 exit=0; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-v4-rep3`; cleanup attempted.
- total host_bytes=1205592604672 host_pages=294334132 gc_pages=263313957 WAF=1.894609
- phaseA(test4) host_pages=144021384 gc_pages=122088214 WAF=1.847709
- phaseB(sqlite-a) host_pages=6309754 gc_pages=289883 WAF=1.045942
- phaseC(test4) host_pages=144002994 gc_pages=140935860 WAF=1.978701
- phaseB-load host_pages=452484 gc_pages=184602 WAF=1.407975
- phaseB-run host_pages=5857270 gc_pages=105281 WAF=1.017974
- ycsb-load [OVERALL], Throughput(ops/sec), 28127.812781278128
- ycsb-run [OVERALL], Throughput(ops/sec), 80862.61491460218

### revG-20261128 mixFYF revG-random rep3 — started 2026-12-05T13:07:40+09:00
- FIO-Fast 1800s -> YCSB-A (load 250000 records + run, 1800s total) -> FIO-Fast 1800s; Table-3 prep; seeds hot/warm/cold=20260913/20261013/20261113; icat_seed=2026111403; module `/home/oy/iCAT/buildoutput/nvmev-revG-random.ko`; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-random-rep3`.

- Finished 2026-12-05T15:40:28+09:00; mixFYF revG-random exit=0; evidence `/home/oy/iCAT/result/revG-20261128/raw/mixFYF-revG-random-rep3`; cleanup attempted.
- total host_bytes=1209609494528 host_pages=295314818 gc_pages=272552103 WAF=1.922921
- phaseA(test4) host_pages=144060379 gc_pages=118736365 WAF=1.824212
- phaseB(sqlite-a) host_pages=7251469 gc_pages=297449 WAF=1.041019
- phaseC(test4) host_pages=144002970 gc_pages=153518289 WAF=2.066077
- phaseB-load host_pages=452482 gc_pages=151079 WAF=1.333890
- phaseB-run host_pages=6798987 gc_pages=146370 WAF=1.021528
- ycsb-load [OVERALL], Throughput(ops/sec), 32855.8286239979
- ycsb-run [OVERALL], Throughput(ops/sec), 78564.46580157643
