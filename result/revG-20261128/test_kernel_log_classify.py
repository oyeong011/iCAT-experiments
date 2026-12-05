import sys, unittest
sys.path.insert(0, '/home/oy/iCAT/result/revG-20261128')
from kernel_log_classify import classify
def one(l): return classify(l)
class T(unittest.TestCase):
    def test_gui(self):
        for l in ['[  132.409211] xfdesktop[5635]: segfault at 834 ip 000077d5dbc69634 sp 00007ffefee80c20 error 4 in libICE.so.6.3.0[8634,77d5dbc65000+f000] likely on CPU 3',
                  '[  132.435319] xfce4-power-man[5665]: segfault at 68 ip 00007ca33dd945e7 sp 00007ffcfa764a38 error 4 in libICE.so.6.3.0[85e7,7ca33dd90000+f000]',
                  '[  139.325051] traps: light-locker[7149] trap int3 ip:71078302c15f sp:7ffd754418c0 error:0 in libglib-2.0.so.0.8000.0[6215f,710782fe8000+a0000]',
                  '[  494.134007] traps: gnome-shell[8555] trap int3 ip:77e77014915f sp:7fff1ca8f8e0 error:0 in libglib-2.0.so.0.8000.0[6215f,77e770105000+a0000]']:
            r = one(l); self.assertEqual((len(r['gui_userspace']), len(r['anomalies'])), (1, 0), l)
    def test_taint(self):
        r = one('[  128.607535] nvmev: module verification failed: signature and/or required key missing - tainting kernel')
        self.assertEqual((len(r['known_warnings']), len(r['anomalies'])), (1, 0))
    def test_anomalies(self):
        for l in ['[ 10.1] Oops: 0000 [#1] SMP NOPTI', '[ 10.1] Kernel panic - not syncing: Fatal exception', '[ 10.1] kernel BUG at mm/slub.c:100!',
                  '[ 10.1] BUG: unable to handle page fault for address: 0000000000000008',
                  '[ 10.1] nvmev: failed to initialize ssd, ssd_init+0x138', '[ 10.1] nvmev: page allocation failure: order:6',
                  '[ 10.1] Call Trace:', '[ 10.1] WATGC_V2 gc error: victim line invalid', '[ 10.1] general protection fault, probably for non-canonical address',
                  '[ 10.1] fio[4242]: segfault at 0 ip 00007f sp 00007f error 4 in libc.so.6[7f,7f+1]',
                  '[ 10.1] traps: java[4242] trap int3 ip:7f sp:7f error:0 in libjvm.so[7f,7f+1]',
                  '[ 10.1] nvmev: module verification failed: something else entirely', '[ 10.1] WARNING: CPU: 1 PID: 77 at x.c:1 y+0x1/0x2',
                  '[ 10.1] blk_update_request: I/O error, dev nvme1n1, sector 0']:
            self.assertEqual(len(one(l)['anomalies']), 1, l)
    def test_mixed_and_clean(self):
        t = '[ 1.0] xfdesktop[1]: segfault at 4 ip 0 sp 0 error 4 in libICE.so.6.3.0[8634,0+f000]\n[ 2.0] ordinary line\n[ 3.0] nvmev: ns 0/1: size 15311 MiB\n[ 4.0] Oops: 0000'
        r = one(t); self.assertEqual((len(r['gui_userspace']), len(r['anomalies'])), (1, 1))
        self.assertEqual(one('[ 1.0] nvmev: ns 0/1: size 15311 MiB')['anomalies'], [])
unittest.main(verbosity=2)
