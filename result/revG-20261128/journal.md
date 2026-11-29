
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
