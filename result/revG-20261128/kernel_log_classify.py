"""revG-20261128 kernel-log classifier, v2 (2026-12-05).
Replaces the v1 one-line regex in check-run.py, which counted any 'segfault' / 'trap int3' line as a kernel error and
therefore flagged desktop-session crashes (xfdesktop, xfce4-*, light-locker, gnome-shell) as experiment anomalies.
Only logging classification changes; WAF, geometry, CPU, YCSB/FIO and init checks in check-run.py are untouched.

classify(text) -> dict(anomalies=[lines], gui_userspace=[lines], known_warnings=[lines])
 - gui_userspace: a USER-SPACE fault line ('NAME[PID]: segfault at ... in LIB' or 'traps: NAME[PID] trap int3 ... in LIB')
   whose process NAME is a desktop-session process. Recorded separately, never an anomaly.
 - known_warnings: exactly the NVMeVirt out-of-tree module signature warning.
 - anomalies: everything else that looks like a fault (kernel BUG/Oops/panic/Call Trace/GPF/WARNING, segfault or trap of any
   non-desktop process e.g. fio/ycsb/java/filebench, NVMeVirt/WATGC lines with fail/error words, I/O errors on the device).
"""
import re

# desktop-session processes (kernel truncates comm to 15 chars: 'xfce4-power-man')
GUI_COMM = re.compile(r'^(xfdesktop|xfce4-[\w-]*|light-locker|gnome-shell|gvfsd[\w-]*)$')
TAINT = re.compile(r'^\[\s*[\d.]+\]\s+nvmev: module verification failed: signature and/or required key missing - tainting kernel\s*$')
SEGV = re.compile(r'^\[\s*[\d.]+\]\s+(?P<comm>[^\s\[\]]+)\[(?P<pid>\d+)\]: segfault at \S+ ip \S+ sp \S+ error \d+ in (?P<lib>\S+?)\[')
TRAP = re.compile(r'^\[\s*[\d.]+\]\s+traps: (?P<comm>[^\s\[\]]+)\[(?P<pid>\d+)\] trap \S+ ip:\S+ sp:\S+ error:\d+ in (?P<lib>\S+?)\[')
# (host system disk nvme0 boot messages such as 'missing or invalid SUBNQN' are not the virtual device nvme1+ and are not matched)
# anything fault-like; each hit must be explained as GUI userspace or known warning, otherwise it is an anomaly
FAULT = re.compile(r'BUG:|\bBUG at|WARNING:|Oops|Call Trace|general protection|segfault|trap int3|\btraps:|Kernel panic|kernel panic|Unable to handle|'
                   r'Buffer I/O error|blk_update_request: I/O error|EXT4-fs error|hung task|soft lockup|hard LOCKUP|Out of memory|oom-kill|'
                   r'(?i:nvmev|watgc|nvme[1-9])[^\n]*(?i:fail|error|cannot|invalid|corrupt|abort|timeout)')

def classify(text):
    anomalies, gui, known = [], [], []
    for l in text.splitlines():
        if not FAULT.search(l): continue
        if TAINT.match(l): known.append(l); continue
        m = SEGV.match(l) or TRAP.match(l)
        if m and GUI_COMM.match(m['comm']): gui.append(l); continue
        anomalies.append(l)
    return dict(anomalies=anomalies, gui_userspace=gui, known_warnings=known)
