"""Marks the Suite 101 brochures as LEASED and removes the Suite 101 expansion banner from the Suite 100 brochures.
Idempotent. Run from the repo folder: python3 tools/mark_suite101_leased.py
Then: python3 tools/make_print_brochures.py and print each brochure html to PDF (see README steps)."""
import re,os
B='brochures/'
STAMP_CSS='''
/* Suite 101 leased */
.sheet{position:relative}
.leasedstamp{position:absolute;right:.85in;top:2.55in;z-index:20;transform:rotate(-11deg);border:5px solid #8a3f31;color:#8a3f31;background:rgba(255,255,255,.88);font:600 64px/1 CG,serif;letter-spacing:.2em;padding:6px 26px 6px 36px;text-transform:uppercase}
.expand.leasedbar{background:#8a3f31!important;color:#fff!important;border-bottom:0!important}
.expand.leasedbar b{color:#fff}
.pricebox strong.lv{font-size:34px}
'''
def mark101(f):
    s=open(B+f,encoding='utf-8').read()
    if 'leasedstamp' in s: print('already marked',f); return
    s=s.replace('For Lease | 2490 Walton Blvd','Leased | 2490 Walton Blvd',1) if 'Office Space For Lease' not in s else s.replace('Office Space For Lease','(Leased)',1)
    s=re.sub(r'<div class="pricebox"><small>Lease Rate</small><strong>\$1,675<span[^>]*> / month</span></strong><em>[^<]*</em></div>',
             '<div class="pricebox"><small>Status</small><strong class="lv">Leased</strong><em>No longer available</em></div>',s,count=1)
    s=s.replace('<div class="tag">For Lease &nbsp;&middot;&nbsp; Office / Medical','<div class="tag">Leased &nbsp;&middot;&nbsp; Office / Medical',1)
    s=re.sub(r'<div class="expand">.*?</div>','<div class="expand leasedbar"><b>Leased</b> &nbsp;&middot;&nbsp; Suite 101 is no longer available &nbsp;&middot;&nbsp; See <b>Suite 100</b> (725 rentable sq ft) at centralerealty.com/suite-100</div>',s,count=1,flags=re.S)
    s=s.replace('</style>',STAMP_CSS+'</style>',1)
    s=s.replace('<div class="sheet">','<div class="sheet"><div class="leasedstamp">Leased</div>',1)
    open(B+f,'w',encoding='utf-8').write(s); print('marked',f)
def strip100(f):
    s=open(B+f,encoding='utf-8').read()
    n=len(re.findall(r'<div class="expand">.*?</div>',s,flags=re.S))
    s=re.sub(r'\s*<div class="expand">.*?</div>','',s,flags=re.S)
    open(B+f,'w',encoding='utf-8').write(s); print('expansion removed',f,n)
for f in ['suite-101-brochure.html','suite-101-mls-brochure.html']: mark101(f)
for f in ['suite-100-brochure.html','suite-100-mls-brochure.html']: strip100(f)
