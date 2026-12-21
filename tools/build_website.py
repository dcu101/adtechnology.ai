import os, sys
OUT = sys.argv[1]
INC_NAME = "AD Technology Inc."
INC_ADDR = ["1110 Brickell Avenue, Suite 400 - #K-266", "Miami, FL 33131", "United States"]
INC_NOTE = "A Delaware corporation (File No. 10478811). Office: Miami, Florida."
AS_NAME = "AD TEKNOLOJİ ANONİM ŞİRKETİ"
AS_ADDR = ["YALI MAH. MAREŞAL FEVZİ ÇAKMAK CAD. NO: 54 İÇ KAPI NO: 1", "MALTEPE / İSTANBUL", "Türkiye"]
AS_MERSIS = "0091129456700001"
PHONE_US = "+1 (954) 354-6915"; PHONE_US_TEL = "+19543546915"
EMAIL = "dcu@adtechnology.ai"
PHONE_TR = "+90 538 403 06 45"; PHONE_TR_TEL = "+905384030645"

LOGO = ('<svg viewBox="0 0 32 32" width="32" height="32" aria-hidden="true">'
        '<defs><linearGradient id="adg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4f7cff"/>'
        '<stop offset="1" stop-color="#22c1c3"/></linearGradient></defs>'
        '<rect width="32" height="32" rx="8" fill="url(#adg)"/>'
        '<text x="16" y="21" text-anchor="middle" font-family="-apple-system,Segoe UI,Arial,sans-serif" '
        'font-size="13" font-weight="800" fill="#fff">AD</text></svg>')

def svg(path):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round">' + path + '</svg>')

ICON = {
    "build": svg('<path d="M12 2l9 5-9 5-9-5 9-5z"/><path d="M3 17l9 5 9-5"/><path d="M3 12l9 5 9-5"/>'),
    "phone": svg('<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>'),
    "ai": svg('<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>'),
    "clock": svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
    "spark": svg('<path d="M12 3l2.5 6.5L21 12l-6.5 2.5L12 21l-2.5-6.5L3 12l6.5-2.5L12 3z"/>'),
}

CSS = """
:root{--ink:#0e1525;--muted:#5a6478;--line:#e7eaf0;--bg2:#f6f8fb;--navy:#0b1220;--a1:#4f7cff;--a2:#22c1c3;--link:#2f5be0}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:#fff;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:var(--link)}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
header{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.88);backdrop-filter:saturate(180%) blur(12px);-webkit-backdrop-filter:saturate(180%) blur(12px);border-bottom:1px solid var(--line)}
nav{display:flex;align-items:center;justify-content:space-between;height:68px}
.brand{display:inline-flex;align-items:center;gap:10px;font-weight:700;font-size:18px;color:var(--ink);text-decoration:none;letter-spacing:-.01em}
nav ul{list-style:none;display:flex;gap:28px;margin:0;padding:0;align-items:center}
nav ul a{color:var(--muted);text-decoration:none;font-size:15px;font-weight:500}nav ul a:hover{color:var(--ink)}
.btn{display:inline-block;padding:12px 22px;border-radius:10px;font-weight:600;font-size:15px;text-decoration:none;transition:transform .15s}
.btn:hover{transform:translateY(-1px)}
.btn-primary,nav ul a.btn-primary{background:linear-gradient(135deg,var(--a1),var(--a2));color:#fff;box-shadow:0 8px 24px rgba(79,124,255,.3)}
.btn-ghost{color:#fff;border:1px solid rgba(255,255,255,.3)}
.btn-sm{padding:8px 16px;font-size:14px;box-shadow:none}
.hero{position:relative;overflow:hidden;background:var(--navy);color:#fff;padding:112px 0 120px}
.hero:before{content:"";position:absolute;width:720px;height:720px;right:-200px;top:-300px;background:radial-gradient(circle,rgba(79,124,255,.45),transparent 65%)}
.hero:after{content:"";position:absolute;width:600px;height:600px;left:-220px;bottom:-360px;background:radial-gradient(circle,rgba(34,193,195,.35),transparent 65%)}
.hero .wrap{position:relative;z-index:1}
.pill{display:inline-block;font-size:13px;font-weight:600;letter-spacing:.08em;color:#cfe0ff;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);border-radius:999px;padding:6px 14px;margin-bottom:28px}
.hero h1{font-size:60px;line-height:1.05;letter-spacing:-.03em;margin:0 0 22px;max-width:840px}
.grad{background:linear-gradient(135deg,#8fb0ff,#5fe3e0);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{font-size:20px;color:#b9c3d6;max-width:640px;margin:0 0 36px}
.actions{display:flex;gap:14px;flex-wrap:wrap}
.section{padding:96px 0}.section.alt{background:var(--bg2)}.section.tight{padding-top:0}
.eyebrow{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--link);margin:0 0 10px}
h2{font-size:38px;line-height:1.15;letter-spacing:-.02em;margin:0 0 16px}
.sub{font-size:18px;color:var(--muted);max-width:620px;margin:0 0 48px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px}
.card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:28px;transition:box-shadow .2s,transform .2s}
.card:hover{box-shadow:0 12px 32px rgba(14,21,37,.08);transform:translateY(-2px)}
.card h3{margin:0 0 8px;font-size:19px;letter-spacing:-.01em}.card p{margin:0;color:var(--muted)}
.icon{width:44px;height:44px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,rgba(79,124,255,.12),rgba(34,193,195,.14));margin-bottom:18px}
.icon svg{width:22px;height:22px;stroke:var(--link)}
.project{display:flex;flex-direction:column;justify-content:space-between;min-height:250px}
.tag{display:inline-block;font-size:12px;font-weight:700;color:var(--link);background:#eef3ff;border-radius:999px;padding:3px 10px;margin-bottom:16px}
.tag.soon{color:#0f8b8d;background:#e3f8f8}
.more{margin-top:20px;font-weight:600;text-decoration:none}
address{font-style:normal}
.ent .meta{font-size:14px;margin:0 0 14px}.ent address,.ent p.c{color:var(--ink);font-size:15px;margin-top:10px}
.cta{background:var(--navy);color:#fff;border-radius:24px;padding:56px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;position:relative;overflow:hidden}
.cta:before{content:"";position:absolute;width:500px;height:500px;right:-160px;top:-260px;background:radial-gradient(circle,rgba(79,124,255,.4),transparent 65%)}
.cta>*{position:relative}.cta h2{color:#fff;margin:0 0 6px;font-size:32px}.cta p{color:#b9c3d6;margin:0}
main.page{padding:72px 0 96px}main.page h1{font-size:44px;letter-spacing:-.02em;line-height:1.1;margin:0 0 18px}
main.page h2{font-size:26px;margin:44px 0 12px}main.page h3{font-size:18px;margin:28px 0 6px}
main.page .card h3{margin-top:0}main.page .grid{margin-top:24px}
.lead{font-size:20px;color:var(--muted);max-width:700px}
footer{background:var(--navy);color:#9aa6bc;font-size:14px}
.foot{padding-top:64px;padding-bottom:40px}
.foot .top{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:40px}
.foot .brand{color:#fff;margin-bottom:12px}.foot strong{color:#fff;display:block;margin-bottom:6px}
.foot a{color:#cfd8e8}.foot p{margin:0 0 8px}
.foot .small{border-top:1px solid rgba(255,255,255,.1);margin-top:40px;padding-top:24px;font-size:13px;color:#7d889e}
@media(max-width:800px){.hero{padding:80px 0}.hero h1{font-size:40px}h2{font-size:30px}.foot .top{grid-template-columns:1fr}.cta{padding:36px}nav ul{gap:16px}nav ul li.hide{display:none}.section{padding:72px 0}main.page h1{font-size:34px}}
"""

def addr(lines): return "<br>".join(lines)

DEFAULT_DESC = "AD Technology is a product studio in Miami and Istanbul that builds and runs its own software products: mobile apps, web software and AI tools."

def page(fname, title, body, hero="", lang="en", desc=DEFAULT_DESC):
    content = hero if hero else f'<main class="page"><div class="wrap">\n{body}\n</div></main>'
    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="stylesheet" href="/style.css">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
</head>
<body>
<header><div class="wrap"><nav>
<a class="brand" href="/">{LOGO}AD Technology</a>
<ul><li class="hide"><a href="/about.html">About</a></li><li class="hide"><a href="/#projects">Projects</a></li><li><a class="btn btn-primary btn-sm" href="/contact.html">Contact</a></li></ul>
</nav></div></header>
{content}
<footer><div class="wrap foot">
<div class="top">
<div><a class="brand" href="/">{LOGO}AD Technology</a><p>A product studio building and running its own software products, from Miami and Istanbul.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><strong>{INC_NAME}</strong><p>{INC_NOTE}</p><address>{addr(INC_ADDR)}</address><p>Phone: <a href="tel:{PHONE_US_TEL}">{PHONE_US}</a></p></div>
<div><strong>{AS_NAME}</strong><address>{addr(AS_ADDR)}</address><p>MERSİS No: {AS_MERSIS}</p><p>Telefon: <a href="tel:{PHONE_TR_TEL}">{PHONE_TR}</a></p></div>
</div>
<p class="small">© 2026 {INC_NAME} and {AS_NAME}. <a href="/privacy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/contact.html">Contact</a></p>
</div></footer>
</body>
</html>
"""
    p = os.path.join(OUT, fname); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html)

open(os.path.join(OUT, "style.css"), "w").write(CSS.strip() + "\n")
open(os.path.join(OUT, "favicon.svg"), "w").write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))

HOME = f"""
<section class="hero"><div class="wrap">
<span class="pill">MIAMI · ISTANBUL</span>
<h1>We build and run <span class="grad">software products</span> that solve real problems.</h1>
<p>AD Technology is a product studio. We find a real problem, ship a focused product fast and grow it with our customers: mobile apps, web software and AI tools.</p>
<div class="actions"><a class="btn btn-primary" href="#projects">See our projects</a><a class="btn btn-ghost" href="/contact.html">Work with us</a></div>
</div></section>

<section class="section"><div class="wrap">
<p class="eyebrow">What we do</p>
<h2>From first idea to a live product.</h2>
<p class="sub">A small team that owns the whole product: research, design, engineering, launch and support.</p>
<div class="grid">
<div class="card"><div class="icon">{ICON['build']}</div><h3>Product development</h3><p>We turn one clear customer problem into a working product, then improve it with real usage.</p></div>
<div class="card"><div class="icon">{ICON['phone']}</div><h3>Mobile apps</h3><p>Native iPhone and iPad apps built with Swift and SwiftUI, published on the App Store.</p></div>
<div class="card"><div class="icon">{ICON['ai']}</div><h3>Software and AI</h3><p>Web software and AI tools that save people time on work they do every day.</p></div>
</div>
</div></section>

<section class="section alt" id="projects"><div class="wrap">
<p class="eyebrow">Projects</p>
<h2>What we are building.</h2>
<p class="sub">Each project starts small, with a handful of real customers, and grows from there.</p>
<div class="grid">
<div class="card project"><div><span class="tag">Mobile app · iPhone</span><div class="icon">{ICON['clock']}</div><h3>Toddler's Clock</h3><p>A picture clock for young children who can't read numbers yet. Parents set the day, the child sees what happens now.</p></div><a class="more" href="/toddlers-clock/">Learn more →</a></div>
<div class="card project"><div><span class="tag soon">In development</span><div class="icon">{ICON['spark']}</div><h3>Next products</h3><p>New apps and AI tools are in the works. Get in touch to hear about them or to partner with us.</p></div><a class="more" href="/contact.html">Contact us →</a></div>
</div>
</div></section>

<section class="section"><div class="wrap">
<p class="eyebrow">Our companies</p>
<h2>Two companies, one team.</h2>
<p class="sub">We operate through a US corporation and a Turkish company.</p>
<div class="grid">
<div class="card ent"><h3>{INC_NAME}</h3><p class="meta">{INC_NOTE}</p><address>{addr(INC_ADDR)}</address><p class="c">Phone: <a href="tel:{PHONE_US_TEL}">{PHONE_US}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="card ent"><h3>{AS_NAME}</h3><p class="meta">Türkiye company, Istanbul. MERSİS No: {AS_MERSIS}</p><address>{addr(AS_ADDR)}</address><p class="c">Telefon: <a href="tel:{PHONE_TR_TEL}">{PHONE_TR}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
</div>
</div></section>

<section class="section tight"><div class="wrap">
<div class="cta"><div><h2>Have a project or partnership in mind?</h2><p>We reply within 2 business days.</p></div><a class="btn btn-primary" href="mailto:{EMAIL}">Email us</a></div>
</div></section>
"""
page("index.html", "AD Technology | We build and run software products", "", hero=HOME)

page("about.html", "About | AD Technology", f"""
<h1>About AD Technology</h1>
<p class="lead">AD Technology is a product studio. We design, build and operate our own software products, from Miami and Istanbul.</p>
<h2>What we do</h2>
<p>We build software products that solve one clear problem for one clear customer, and we run them ourselves: product, engineering, launch and support. Our work spans mobile apps, web software and AI tools.</p>
<p>Our current projects include <a href="/toddlers-clock/">Toddler's Clock</a>, an iPhone app for families.</p>
<h2>Our companies</h2>
<div class="grid">
<div class="card"><h3>{INC_NAME}</h3><p>Delaware corporation with its office in Miami, Florida. Software development and app publishing.</p><address>{addr(INC_ADDR)}</address><p>Phone: <a href="tel:{PHONE_US_TEL}">{PHONE_US}</a></p></div>
<div class="card"><h3>{AS_NAME}</h3><p>Türkiye company. Software development and computer programming.</p><address>{addr(AS_ADDR)}</address><p>MERSİS No: {AS_MERSIS}<br>Telefon: <a href="tel:{PHONE_TR_TEL}">{PHONE_TR}</a></p></div>
</div>
""")

page("contact.html", "Contact | AD Technology", f"""
<h1>Contact</h1>
<p class="lead">We answer business, partnership and press questions. Email is the fastest way to reach us. We reply within 2 business days.</p>
<div class="grid">
<div class="card"><h3>{INC_NAME} (United States)</h3><p>{INC_NOTE}</p><address>{addr(INC_ADDR)}</address><p>Phone: <a href="tel:{PHONE_US_TEL}">{PHONE_US}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="card"><h3>{AS_NAME} (Türkiye)</h3><address>{addr(AS_ADDR)}</address><p>Telefon: <a href="tel:{PHONE_TR_TEL}">{PHONE_TR}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
</div>
<h2>App support</h2>
<p>For help with one of our apps, see its support page, for example <a href="/support.html">Toddler's Clock support</a>.</p>
""")

page("toddlers-clock/index.html", "Toddler's Clock | AD Technology", f"""
<h1>Toddler's Clock</h1>
<p class="lead">The hour as a picture. For children who cannot read a clock yet.</p>
<p>Parents get asked "what's now?" all day. Toddler's Clock shows each hour of the day as a picture the parent chooses: breakfast, park, nap, bath, sleep. The child only has to look.</p>
<ul>
<li>A clock face with routine pictures instead of numbers</li>
<li>Parents choose the picture for each hour</li>
<li>Home Screen widget, so the answer is one glance away</li>
<li>No accounts, no ads, no tracking</li>
</ul>
<p>Available on the App Store for iPhone. Made for children aged 5 and under.</p>
<p><a href="/support.html">Support</a> · <a href="/privacy.html">Privacy Policy</a></p>
""", desc="Toddler's Clock: a picture clock for children who cannot read numbers yet.")

page("support.html", "Support | Toddler's Clock", f"""
<h1>Support</h1>
<p class="lead">Need help with Toddler's Clock? Email <a href="mailto:{EMAIL}?subject=Toddler's%20Clock%20support">{EMAIL}</a> and we will reply within 2 business days.</p>
<h2>Frequently asked questions</h2>
<h3>How do I change the picture for an hour?</h3>
<p>Open the app, pass the parent check, tap the hour you want to change and choose a new picture.</p>
<h3>How do I add the widget?</h3>
<p>Touch and hold your Home Screen, tap Edit, then Add Widget, and choose Toddler's Clock.</p>
<h3>How do I restore my purchase?</h3>
<p>Open the parent area in the app and tap Restore Purchase. Use the same Apple Account you bought with.</p>
<h3>How do I get a refund?</h3>
<p>Purchases are handled by Apple. Request a refund at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h2>Destek (Türkçe)</h2>
<p>Toddler's Clock ile ilgili her soru için <a href="mailto:{EMAIL}">{EMAIL}</a> adresine yazın. 2 iş günü içinde dönüş yaparız.</p>
""")

page("privacy.html", "Privacy Policy | AD Technology", f"""
<h1>Privacy Policy</h1>
<p>Last updated: 16 December 2026</p>
<p>This policy covers the website adtechnology.ai and our app Toddler's Clock ("the app"), published by AD Technology ({INC_NAME} and {AS_NAME}, "we").</p>
<h2>Summary</h2>
<p>The app does not collect, store or share any personal data. It has no accounts, no advertising, no analytics and no third-party tracking.</p>
<h2>Data the app does not collect</h2>
<ul>
<li>We do not ask for a name, email, photo, voice recording or location.</li>
<li>We do not collect device identifiers or usage data.</li>
<li>We do not use third-party analytics, advertising or tracking tools.</li>
<li>We do not send any data from the app to our servers or to third parties.</li>
</ul>
<h2>Data stored on your device</h2>
<p>The routine pictures and settings you choose are stored only on your device, and are shared with the app's Home Screen widget on the same device. Deleting the app deletes this data.</p>
<h2>Purchases</h2>
<p>Purchases are processed by Apple through the App Store. We do not receive your payment details. Apple's privacy policy applies to the purchase.</p>
<h2>Children</h2>
<p>The app is made for children aged 5 and under and is designed to comply with the Apple App Store Kids category rules, the US Children's Online Privacy Protection Act (COPPA) and the EU GDPR. Because we collect no personal information, we hold no data about any child. Purchases, settings and links that leave the app are behind a parental gate.</p>
<h2>This website</h2>
<p>This website does not use cookies or analytics. If you email us, we use your email address only to reply to you.</p>
<h2>Contact</h2>
<p>{INC_NAME}, {", ".join(INC_ADDR)}. Email: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Changes</h2>
<p>If this policy changes, we will update this page and the date above.</p>
<hr>
<h1 lang="tr">Gizlilik Politikası</h1>
<div lang="tr">
<p>Son güncelleme: 16 Aralık 2026</p>
<p>Bu politika adtechnology.ai sitesini ve AD Technology ({INC_NAME} ve {AS_NAME}) tarafından yayınlanan Toddler's Clock uygulamasını kapsar.</p>
<h2>Özet</h2>
<p>Uygulama hiçbir kişisel veri toplamaz, saklamaz ya da paylaşmaz. Hesap, reklam, analitik ve üçüncü taraf takip yoktur.</p>
<ul>
<li>İsim, e-posta, fotoğraf, ses kaydı veya konum istemeyiz.</li>
<li>Cihaz tanımlayıcısı veya kullanım verisi toplamayız.</li>
<li>Uygulamadan sunucularımıza ya da üçüncü taraflara veri gönderilmez.</li>
</ul>
<p>Seçtiğiniz resimler ve ayarlar yalnızca cihazınızda saklanır. Uygulamayı silmek bu verileri siler. Satın almalar Apple tarafından işlenir, ödeme bilgilerinizi görmeyiz. Uygulama 5 yaş ve altı çocuklar için tasarlanmıştır; satın alma, ayarlar ve dış bağlantılar ebeveyn kilidinin arkasındadır. KVKK kapsamındaki sorularınız için: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
""")

page("terms.html", "Terms of Use | AD Technology", f"""
<h1>Terms of Use</h1>
<p>Last updated: 16 December 2026</p>
<p>Toddler's Clock is licensed to you under Apple's standard Licensed Application End User License Agreement (EULA): <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">apple.com/legal/internet-services/itunes/dev/stdeula</a>.</p>
<p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""")

open(os.path.join(OUT,"404.html"),"w").write(open(os.path.join(OUT,"index.html")).read())
open(os.path.join(OUT,"CNAME"),"w").write("adtechnology.ai\n")
open(os.path.join(OUT,"robots.txt"),"w").write("User-agent: *\nAllow: /\n")
print("ok")
