#!/usr/bin/env bash
# param-20261127 queue v3 (11-29, user directive: gamma group on 승컴, C=0.25 fixed, control bg-v4).
# Smoke (120 s) for pf-g90/g95/g99 (sorted), then main order queue-order.v3-Ggroup.txt = gamma lines of
# queue-order.registered.txt (same relative order). Same checks / stop-on-anomaly as v1/v2.
C=/home/oy/iCAT/result/param-20261127; L=$C/queue.log; cd /home/oy/iCAT
busy() { [[ -e /sys/module/nvmev ]] || mountpoint -q /home/oy/iCAT/mnt; }
ck() { python3 -I $C/check-run.py "$1" >> $L 2>&1 || return 1; python3 -I -B $C/param-check.py "$1" > "$1/param-check.txt" 2>&1 || { echo "$(date -Is) PARAM_CHECK FAIL $1" >> $L; return 1; }; }
push() { git add $C >/dev/null 2>&1; git commit -qm "param-20261127: $1" >/dev/null 2>&1; git push -q 2>/dev/null; }
busy && { echo "$(date -Is) device occupied; v3 not started" >> $L; exit 1; }
echo "$(date -Is) queue-v3 (gamma group) start" >> $L
for pol in pf-g90 pf-g95 pf-g99; do
  $C/run-one.sh $pol 1 smoke; rc=$?
  ck $C/raw/mixFYF-$pol-rep1-smoke120 && (( rc == 0 )) && ! busy || { echo "$(date -Is) smoke failed: $pol (exit=$rc) - main NOT started" >> $L; push "smoke failed $pol"; exit 1; }
done
echo "$(date -Is) gamma-group smokes passed (pf-g90, pf-g95, pf-g99)" >> $L; push "gamma-group smokes"
while read -r pol rep; do
  d=$C/raw/mixFYF-$pol-rep$rep
  [[ -e $d ]] && { echo "$(date -Is) skip existing $pol rep$rep" >> $L; continue; }
  echo "$(date -Is) start $pol rep$rep" >> $L
  $C/run-one.sh "$pol" "$rep"; rc=$?
  ck $d; c=$?
  echo "$(date -Is) end $pol rep$rep exit=$rc check=$c" >> $L; push "mixFYF $pol rep$rep exit=$rc check=$c"
  (( rc == 0 && c == 0 )) && ! busy || { echo "$(date -Is) ANOMALY - queue stopped" >> $L; exit 1; }
done < $C/queue-order.v3-Ggroup.txt
echo "$(date -Is) GAMMAQUEUEDONE" >> $L; push "queue done (gamma group)"
