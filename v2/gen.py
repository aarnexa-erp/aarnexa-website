import os
OUT='./'
S='assets/screens/'

def head(title,on=''):
    def a(h,t,k): return f'<a href="{h}"{" class=on" if on==k else ""}>{t}</a>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="icon" href="assets/favicon.svg">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="v2.css"></head><body>
<div class="mock"><b>MOCK · NEW WEBSITE</b> — self-check trial, no demo booking</div>
<header class="hd"><div class="c">
<a href="index.html"><img src="assets/aarnexa-logo.svg" alt="Aarnexa" style="height:34px;width:auto;display:block"></a>
<nav>{a("products.html","Products","p")}{a("features.html","Features","f")}{a("pricing.html","Pricing","pr")}{a("help.html","Help","h")}</nav>
<div class="rt"><a class="hide" href="https://erp.aarnexa.com">Log in</a><a class="btn sm" href="start.html">Start free trial</a><span class="menu">☰</span></div>
</div></header>'''

FOOT='''<footer class="ft"><div class="c">
<div><img src="assets/aarnexa-logo.svg" style="height:30px;width:auto"><p style="margin-top:12px;line-height:1.6">Freight forwarding ERP, built by a freight forwarder. Mumbai, India.</p></div>
<div><b>Product</b><a>Sea Export</a><a>Sea Import</a><a>Sales CRM</a><a>Finance and GST</a><a>Air (coming soon)</a></div>
<div><b>Try it</b><a>Start free trial</a><a>Pricing</a><a>Help and videos</a><a>Log in</a></div>
<div><b>Company</b><a>support@aarnexa.com</a><a>Privacy Policy</a><a>Terms of Use</a><a>System status</a></div>
</div><div class="c" style="display:block;margin-top:26px;font-size:13px;color:#9CA3AF">© 2026 Aarnexa Solutions</div></footer></body></html>'''

def frame(img,label='Aarnexa ERP · sample data',style=''):
    return f'<div class="frame" style="{style}"><div class="bar"><i></i><i></i><i></i>&nbsp;&nbsp;{label}</div><img src="{S}{img}-1x.jpg" srcset="{S}{img}-1x.jpg 820w, {S}{img}.jpg 2200w" alt=""></div>'

def ib(cls,icon,pill,title,text):
    return f'<div class="bx {cls}" style="padding:24px"><div style="width:48px;height:48px;border-radius:12px;background:#FFF1E6;display:flex;align-items:center;justify-content:center;margin-bottom:16px">{icon}</div><span class="pill">{pill}</span><h3>{title}</h3><p class="sub" style="font-size:15px">{text}</p></div>'
def ico(d): return f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#EA580C" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
I=dict(doc=ico('<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M4 12h16"/>'),bolt=ico('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),rupee=ico('<path d="M6 4h12M6 9h12M6 4c6 0 9 1.5 9 5s-3 5-9 5l8 6"/>'),ship=ico('<path d="M3 17l2 4h14l2-4z"/><path d="M5 17V9h14v8"/><path d="M12 3v6"/>'),clock=ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),list=ico('<path d="M9 6h11M9 12h11M9 18h11M4 6h1M4 12h1M4 18h1"/>'),undo=ico('<path d="M9 14L4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>'),chat=ico('<path d="M21 12a8 8 0 0 1-12 7l-5 2 2-5a8 8 0 1 1 15-4z"/>'))
def bx(cls,img,pos,size,pill,title,text):
    return f'<div class="bx {cls}"><div class="pic" style="background-image:url({S}{img}-1x.jpg);background-position:{pos};background-size:{size}"></div><div class="tx"><span class="pill">{pill}</span><h3>{title}</h3><p>{text}</p></div></div>'

BAND='''<section class="sec" style="padding-top:20px"><div class="c"><div class="band">
<h2 style="color:#fff;margin:0 0 10px">Open your own Aarnexa now</h2>
<p style="color:#D1D5DB;font-size:17px">7 days free · no call · no credit card · your data stays private</p>
<p style="margin-top:26px"><a class="btn lg" href="start.html">Start free trial →</a></p>
</div></div></section>'''

STEPS='''<div class="steps">
<div class="st"><div class="n">1</div><h3>Sign up in 1 minute</h3><p class="sub">Name and work email. A link comes to your inbox.</p></div>
<div class="st"><div class="n">2</div><h3>Look around</h3><p class="sub">Sample customers, jobs and quotes are ready to click.</p></div>
<div class="st"><div class="n">3</div><h3>Try your real work</h3><p class="sub">Upload your own BL or invoice. Add your team.</p></div>
<div class="st"><div class="n">4</div><h3>Go live</h3><p class="sub">Pick your plan. Start fresh with your own details.</p></div>
</div>'''

# ---------- HOME
home=head('Aarnexa – freight forwarding ERP. Try it free.')+f'''
<section class="hero"><div class="c nar">
<p class="eye">Built by a freight forwarder</p>
<h1>The freight ERP you can try yourself, today.</h1>
<p class="lead">Sea export, import, CRM and finance in one place. Open your own Aarnexa in a minute and watch Nexa read your real BL or invoice. No sales call, no waiting.</p>
<p style="margin-top:28px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap"><a class="btn lg" href="start.html">Start free trial →</a><a class="ghost" href="help.html">▶ Watch 2-min tour</a></p>
<div class="ticks" style="margin-top:20px"><span>7 days free</span><span>No credit card</span><span>Private to you</span></div>
</div>
<div class="c" style="max-width:1000px;margin-top:48px">
<div class="tabs hx" style="margin:0 0 18px"><button class="tab on" data-i="0">Sea Import</button><button class="tab" data-i="1">Sea Export</button><button class="tab" data-i="2">Sales CRM</button><button class="tab" data-i="3">Finance</button><button class="tab" data-i="4">Air · soon</button></div>
<div class="frame"><div class="bar"><i></i><i></i><i></i>&nbsp;&nbsp;<span id="hxl">Your trial · Sea import dashboard</span></div>
<div style="position:relative;aspect-ratio:1100/688;background:#F8FAFC">
<img class="hxi" data-l="Your trial · Sea import dashboard" src="{S}imp-1-1x.jpg" srcset="{S}imp-1-1x.jpg 820w, {S}imp-1.jpg 2200w" style="position:absolute;inset:0;width:100%;height:100%;opacity:1;transition:opacity .5s">
<img class="hxi" data-l="Your trial · Sea export dashboard" src="{S}exp-1-1x.jpg" srcset="{S}exp-1-1x.jpg 820w, {S}exp-1.jpg 2200w" style="position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .5s">
<img class="hxi" data-l="Your trial · Sales CRM dashboard" src="{S}crm-1-1x.jpg" srcset="{S}crm-1-1x.jpg 820w, {S}crm-1.jpg 2200w" style="position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .5s">
<img class="hxi" data-l="Your trial · Finance dashboard" src="{S}fin-1-1x.jpg" srcset="{S}fin-1-1x.jpg 820w, {S}fin-1.jpg 2200w" style="position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .5s">
<div class="hxi" data-l="Air export and import · coming soon" style="position:absolute;inset:0;opacity:0;transition:opacity .5s;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center;background:linear-gradient(135deg,#FFF8F2,#F8FAFC)">
<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#EA580C" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17.8 19.2L16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/></svg>
<b style="font-size:24px">Air export and import</b><span class="sub">Coming soon · included at no extra cost</span></div>
</div></div>
<script>(function(){{var t=document.querySelectorAll('.hx .tab'),im=document.querySelectorAll('.hxi'),l=document.getElementById('hxl'),k=0,tm;
function go(i){{k=i;t.forEach(function(x,j){{x.classList.toggle('on',j===i)}});im.forEach(function(x,j){{x.style.opacity=j===i?1:0}});l.textContent=im[i].getAttribute('data-l')}}
function auto(){{clearInterval(tm);if(window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;tm=setInterval(function(){{go((k+1)%t.length)}},4000)}}
t.forEach(function(x,j){{x.addEventListener('click',function(){{go(j);auto()}})}});auto()}})();</script>
</div>
</section>

<section class="sec"><div class="c">
<div class="nar"><p class="eye">Only in Aarnexa</p><h2>Work that does itself</h2><p class="lead">Things your old freight software can't do. Try each one on day one.</p></div>
<div class="bento">
{ib("w2",I["doc"],"Nexa","Nexa reads your documents","Drop a BL, SI draft or vendor invoice. The job fills itself; you just confirm.")}
{ib("w2",I["bolt"],"Every morning","Ready for You","DO pending, free days ending, documents missing. No searching.")}
{ib("w2",I["rupee"],"Finance","No cost left unbilled","A vendor bill not charged to the customer is flagged before the job closes.")}
{ib("w2",I["ship"],"Live","Sea journey on every job","Where the ship is, days at sea, telex status and what is pending.")}
{ib("w2",I["undo"],"Safe","Move and undo in one tap","Wrong tab? Move the file. Deleted by mistake? Tap to undo.")}
{ib("w2",I["chat"],"Team","Chat inside every job","Your team talks on the job, not in WhatsApp groups.")}
</div></div></section>

<section class="sec soft"><div class="c">
<div class="nar"><p class="eye">One ERP for the whole job</p><h2>From enquiry to invoice</h2></div>
<div class="bento" style="margin-top:34px">
{ib("w2",I["list"],"Sales CRM","Leads to won quotes","Leads, My Day, costing per container, quotation PDF by email or WhatsApp.")}
{ib("w2",I["ship"],"Sea Export","Booking to BL","Cut-offs, SI, VGM, BL and customer DSR, with alerts before anything is missed.")}
{ib("w2",I["clock"],"Sea Import","Arrival to delivery","IGM, BOE, DO and free days, with warnings before detention starts.")}
{ib("w3",I["rupee"],"Finance","Invoices, GST and TDS","Vendor bills, receipts, debit and credit notes, GST and TDS reports.")}
{ib("w3",I["bolt"],"Coming soon","Air export and import","Included at no extra cost when it launches.")}
</div></div></section>

<section class="sec"><div class="c">
<div class="nar"><p class="eye">No demo needed</p><h2>How your free trial works</h2><p class="lead">All on your own, at your own time.</p></div>
{STEPS}
</div></section>

<section class="sec soft"><div class="c">
<div class="nar"><p class="eye">Your data is safe</p><h2>Never lose a job or an invoice</h2></div>
<div class="trust">
<div class="tr"><div class="ic">🌙</div><b>Backed up every night</b><span>Copied to a separate cloud at 2 am, plus a second copy every week.</span></div>
<div class="tr"><div class="ic">🔒</div><b>Locked and encrypted</b><span>Backups nobody can delete or change for 30 days. 90 days of history.</span></div>
<div class="tr"><div class="ic">📦</div><b>Your own data box</b><span>Each company's data is kept apart from every other company.</span></div>
<div class="tr"><div class="ic">↶</div><b>Undo mistakes</b><span>Deleted a file? Tap to undo. Excel uploads can be undone for 14 days.</span></div>
</div></div></section>

<section class="sec"><div class="c nar">
<h2>Questions</h2>
<div class="faq">
<div class="q"><b>Do I need to talk to anyone? <span>–</span></b><p>No. Sign up, try it and decide. If you get stuck, the chat button inside the trial and the help videos are there.</p></div>
<div class="q"><b>What happens after 7 days? <span>+</span></b></div>
<div class="q"><b>Can I use my real data in the trial? <span>+</span></b></div>
<div class="q"><b>Is air freight included? <span>+</span></b></div>
</div></div></section>
{BAND}{FOOT}'''

# ---------- START TRIAL
start=head('Start your free trial – Aarnexa')+'''
<section class="hero" style="padding-bottom:80px"><div class="c split" style="grid-template-columns:1fr 1fr;align-items:start">
<div style="padding-top:20px">
<p class="eye">Free for 7 days</p>
<h1 style="font-size:50px">Open your own Aarnexa</h1>
<p class="lead">Your trial is ready in about a minute, with sample jobs to click through.</p>
<ul class="list" style="margin-top:26px">
<li>Sea export, sea import, Sales CRM and finance – everything switched on</li>
<li>Nexa reads your real documents (25 reads in the trial)</li>
<li>Add your team with their own emails</li>
<li>Short videos on every screen show what to click</li>
<li>After 7 days the trial pauses. Nothing is charged.</li>
</ul></div>
<div class="card">
<h3 style="font-size:24px">Start your free trial</h3><p class="small">We email you a link to open it.</p>
<label>Your name</label><div class="in">Full name</div>
<label>Company name</label><div class="in">Your forwarding company</div>
<label>Work email</label><div class="in">name@company.com</div>
<label>Mobile</label><div class="in">+91 · for your login code only</div>
<label>Your team size</label><div class="in">1–5 · 6–20 · 21–50 · 50+</div>
<p style="margin-top:20px"><a class="btn lg" style="width:100%">Start my free trial →</a></p>
<p class="small" style="text-align:center;margin-top:10px">By starting you agree to the Terms and Privacy Policy. We never call unless you ask.</p>
</div></div></section>'''+FOOT

# ---------- PRODUCT (Sea Import)
prod=head('Sea Import – Aarnexa','p')+f'''
<section class="hero" style="padding-bottom:30px"><div class="c nar">
<p class="eye">Sea Import</p>
<h1 style="font-size:52px">Arrival to delivery, with no detention surprises</h1>
<p class="lead">IGM, BOE, CFS, DO and free days in one job file. The ERP warns you before free days run out.</p>
<p style="margin-top:26px"><a class="btn lg" href="start.html">Try Sea Import free →</a></p>
</div>
<div class="c" style="max-width:920px;margin-top:44px">{frame("imp-2","Logged in as: Import operations · sample data")}
<p style="text-align:center;margin-top:14px" class="small">● ○ ○ ○ &nbsp; Job page with live sea journey</p></div></section>

<section class="sec"><div class="c">
<div class="nar"><div><h2>What your import team gets</h2>
<ul class="list"><li>Dashboard of what needs action today</li><li>Live sea journey, telex and pending activities on every job</li><li>DO progress and free-days bar</li><li>Vendor bills read by Nexa and sent to Finance</li><li>Move a document to the right tab in one tap</li><li>Chat inside every job</li></ul></div>
</div></div></section>

<section class="sec soft"><div class="c nar">
<p class="eye">See it in action</p><h2>Filed in the wrong tab? Move it in one tap</h2>
<video src="assets/video/move-document.mp4" poster="assets/video/move-document.jpg" muted playsinline style="width:100%;border-radius:16px;border:1px solid #E5E7EB;margin-top:22px;box-shadow:0 20px 50px rgba(17,24,39,.12)"></video>
</div></section>
{BAND}{FOOT}'''

# ---------- FEATURES
def fcard(ic,t,d): return f'<div class="tr"><div class="ic">{ic}</div><b>{t}</b><span>{d}</span></div>'
feat=head('Features – Aarnexa','f')+f'''
<section class="hero" style="padding-bottom:40px"><div class="c nar">
<p class="eye">Features</p><h1 style="font-size:52px">Everything a forwarder does, in one ERP</h1>
<p class="lead">Every feature below is in your free trial.</p>
<p style="margin-top:24px"><a class="btn lg" href="start.html">Start free trial →</a></p></div></section>
<section class="sec" style="padding-top:30px"><div class="c">
<h2 style="font-size:28px">Smart features</h2>
<div class="trust" style="margin-top:18px">
{fcard("📄","Nexa reads documents","BL, SI draft, vendor invoice, visiting card.")}
{fcard("⚡","Ready for You","Today's actions on every dashboard.")}
{fcard("₹","Unbilled cost alert","Nothing left uncharged.")}
{fcard("🚢","Live sea journey","Ship, days at sea, telex.")}
{fcard("📧","Email pull","Documents filed to the right job.")}
{fcard("💬","Job chat","Your team talks on the job.")}
{fcard("↶","Move and undo","Wrong tab or deleted by mistake.")}
{fcard("🔗","Track my shipment","Customers track their own.")}
</div>
<h2 style="font-size:28px;margin-top:56px">By module</h2>
<div class="bento" style="margin-top:18px">
{ib("w2",I["list"],"Sales CRM","Leads to won quotes","Leads, My Day, costing, quotations, pipeline.")}
{ib("w2",I["ship"],"Sea Export","Booking to BL","Cut-offs, SI, VGM, BL and DSR.")}
{ib("w2",I["clock"],"Sea Import","Arrival to delivery","IGM, BOE, DO and free days.")}
{ib("w3",I["rupee"],"Finance","Invoices and GST","Vendor bills, receipts, GST and TDS.")}
{ib("w3",I["bolt"],"Your way","Made to fit your team","Roles, formats, numbering, branches.")}
</div></div></div></section>
{BAND}{FOOT}'''

# ---------- PRICING
pricing=head('Pricing – Aarnexa','pr')+'''
<section class="hero" style="padding-bottom:70px"><div class="c nar">
<p class="eye">Pricing</p><h1 style="font-size:52px">Simple price per user. No per-shipment fees.</h1>
<p class="lead">Try everything free for 7 days. Pick a plan only if you like it.</p>
<div class="plans">
<div class="plan"><b style="font-size:18px">Standard</b><p class="small">Everything except Nexa</p><div class="price">₹ [PRICE]</div><p class="small">per user / month, billed yearly</p>
<ul class="list"><li>Sea export and import</li><li>Sales CRM and quotations</li><li>Finance, GST and TDS</li><li>Nightly backups</li></ul>
<p style="margin-top:24px"><a class="ghost" style="width:100%;justify-content:center">Start free trial</a></p></div>
<div class="plan best"><b style="font-size:18px">Smart</b> <span class="pill" style="margin-left:6px">Most chosen</span><p class="small">Everything + Nexa reads documents</p><div class="price">₹ [PRICE]</div><p class="small">per user / month, billed yearly</p>
<ul class="list"><li>Everything in Standard</li><li>Nexa reads BLs, SIs, invoices, cards</li><li>[N] reads per user per month</li><li>Price locked for 2 years</li></ul>
<p style="margin-top:24px"><a class="btn" style="width:100%">Start free trial</a></p></div>
</div>
<p class="small" style="margin-top:20px">One-time setup: [SETUP FEE] for data import, formats and training. Minimum 5 users.</p>
</div></section>'''+FOOT

# ---------- HELP
def vid(img,pos,t,d): return f'<div class="vid"><div class="th" style="background:linear-gradient(135deg,#1F2937,#374151)"></div><div class="tx"><b>{t}</b><p class="dur">{d}</p></div></div>'
helpp=head('Help and videos – Aarnexa','h')+f'''
<section class="hero" style="padding-bottom:40px"><div class="c nar">
<p class="eye">Help</p><h1 style="font-size:52px">Learn Aarnexa on your own</h1>
<p class="lead">Short videos and guides for every screen.</p>
<div class="search">🔍&nbsp; Search: create import job, send quotation, GST…</div>
<div class="tabs" style="margin-bottom:0"><span class="tab on">Getting started</span><span class="tab">Sales CRM</span><span class="tab">Sea Export</span><span class="tab">Sea Import</span><span class="tab">Finance</span><span class="tab">Admin</span></div>
</div></section>
<section class="sec" style="padding-top:20px"><div class="c">
<h2 style="font-size:26px">Getting started</h2>
<div class="vids">
{vid("crm-2","10% 20%","Your first 10 minutes","2 min · video")}
{vid("imp-1","20% 20%","Create your first import job","3 min · video")}
{vid("crm-4","20% 20%","Send your first quotation","3 min · video")}
{vid("imp-4","40% 40%","Let Nexa read a vendor invoice","2 min · video")}
{vid("cus-2","20% 30%","Add your team and set roles","2 min · video")}
{vid("fin-1","20% 20%","Finance in 5 minutes","4 min · video")}
</div>
<div class="trust" style="margin-top:40px;grid-template-columns:repeat(3,1fr)">
<div class="tr"><div class="ic">📘</div><b>Step-by-step guides</b><span>Written guides with pictures, for each module. Download as PDF.</span></div>
<div class="tr"><div class="ic">💬</div><b>Chat inside the ERP</b><span>Ask from the screen you are on. We answer on email.</span></div>
<div class="tr"><div class="ic">✉️</div><b>support@aarnexa.com</b><span>For anything else. Reply within one working day.</span></div>
</div></div></section>
{BAND}{FOOT}'''

for n,h in [('index',home),('start',start),('sea-import',prod),('features',feat),('pricing',pricing),('help',helpp)]:
    open(OUT+n+'.html','w').write(h)
print('ok')
