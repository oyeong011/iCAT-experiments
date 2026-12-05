# check-run.py v1 → v2 (2026-12-05, GoCom revG-20261128)

| | v1 (11-28) | v2 (12-05) |
|---|---|---|
| kernel-log rule | one regex `BUG:\|WARNING:\|Oops\|Call Trace\|general protection\|segfault` over kernel.log + kernel-final.log | `kernel_log_classify.py`: parse `NAME[PID]: segfault … in LIB[` / `traps: NAME[PID] trap int3 … in LIB[`; desktop-session process (xfdesktop, xfce4-*, light-locker, gnome-shell, gvfsd*) → counted as `gui_userspace_faults`; the exact nvmev signature warning → `known_warnings`; everything else fault-like → ANOMALY |
| unchanged | WAF two paths, exit code, phases, FIO/YCSB validity, 16 GiB geometry, γ/C/VARIANT init, NVMeVirt CPU | same |
| old smoke revG-v4 (WAF 1.877392) | ANOMALY: "kernel errors 14" (all desktop crashes) | OK: gui_userspace_faults=25, known_warnings=2, real kernel errors 0 (`checks-rejudge-v2-20261205.tsv`; v1 line kept in `checks.tsv`) |

Unit tests (`test_kernel_log_classify.py`, 4 tests OK): the 4 GUI cases and the taint line are classified as non-anomalies;
Oops, Kernel panic, kernel BUG, nvmev init failure, Call Trace, GC error, GPF, WARNING, I/O error, segfault/trap of fio/java, and a different
"module verification failed" message are all ANOMALY. Two defects found by the tests and fixed before use: lowercase `kernel BUG at`, and a
host-disk (nvme0) boot message "missing or invalid SUBNQN" that is not the virtual device.
Disclosed extension: `gvfsd*` (desktop daemon; 1 segfault in kernel-final.log) is in the desktop list although it was not one of the four names given.
No WAF calculation, duration, seed, workload or policy module was changed. v1 original: `check-run.py.v1-orig-20261128`.
Main-queue results (revG-v4/random rep1-3): gui_userspace_faults=0, known_warnings=0 in every run, all OK.
