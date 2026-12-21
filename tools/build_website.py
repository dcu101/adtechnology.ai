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

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1d2433;background:#fff;line-height:1.6}
a{color:#2554c7}header{border-bottom:1px solid #e6e8ee}nav,main,.foot{max-width:960px;margin:0 auto;padding:0 24px}
nav{display:flex;align-items:center;justify-content:space-between;height:64px}nav .brand{font-weight:700;font-size:18px;color:#1d2433;text-decoration:none}
nav ul{list-style:none;display:flex;gap:20px;margin:0;padding:0}nav ul a{color:#465066;text-decoration:none;font-size:15px}nav ul a:hover{color:#1d2433}
main{padding-top:48px;padding-bottom:64px}h1{font-size:36px;line-height:1.2;margin:0 0 16px}h2{font-size:22px;margin:40px 0 12px}
.lead{font-size:19px;color:#465066;max-width:680px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin-top:24px}
.card{border:1px solid #e6e8ee;border-radius:10px;padding:20px}.hero{padding:40px 0 8px}.tag{display:inline-block;font-size:12px;font-weight:600;color:#2554c7;background:#eef3ff;border-radius:999px;padding:2px 10px;margin-bottom:8px}section{margin-top:56px}.card h3{margin:0 0 8px;font-size:17px}address{font-style:normal}
footer{background:#f6f7fa;border-top:1px solid #e6e8ee;margin-top:40px}.foot{padding:32px 24px;font-size:14px;color:#465066}
.foot .ents{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px}.foot strong{color:#1d2433}.small{font-size:13px;color:#6b7385;margin-top:20px}
@media(max-width:600px){nav ul{gap:12px}h1{font-size:28px}}
"""

def addr(lines): return "<br>".join(lines)

def page(fname, title, body, lang="en", desc="AD Technology is a software company in Miami and Istanbul that builds and runs its own digital products."):
    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header><nav>
<a class="brand" href="/">AD Technology</a>
<ul><li><a href="/about.html">About</a></li><li><a href="/#projects">Projects</a></li><li><a href="/contact.html">Contact</a></li></ul>
</nav></header>
<main>
{body}
</main>
<footer><div class="foot">
<div class="ents">
<div><strong>{INC_NAME}</strong><br>{INC_NOTE}<br><address>{addr(INC_ADDR)}</address>Phone: <a href="tel:{PHONE_US_TEL}">{PHONE_US}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div><strong>{AS_NAME}</strong><br><address>{addr(AS_ADDR)}</address>MERSİS No: {AS_MERSIS}<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div>
<p class="small">© 2026 {INC_NAME} and {AS_NAME}. <a href="/privacy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/contact.html">Contact</a></p>
</div></footer>
</body>
</html>
"""
    p = os.path.join(OUT, fname); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html)

open(os.path.join(OUT, "style.css"), "w").write(CSS.strip()+"\n")

page("index.html", "AD Technology | Software company", f"""
<div class="hero">
<h1>We build and run software products.</h1>
<p class="lead">AD Technology is a software company with offices in Miami and Istanbul. We design, build and operate our own digital products, from mobile apps to AI tools.</p>
<p><a href="/contact.html">Get in touch</a></p>
</div>
<section>
<h2>What we do</h2>
<div class="grid">
<div class="card"><h3>Product development</h3><p>We take an idea from first prototype to a live product with paying customers.</p></div>
<div class="card"><h3>Mobile apps</h3><p>Native apps for iPhone and iPad, published on the Apple App Store.</p></div>
<div class="card"><h3>Software and AI</h3><p>Web software and AI tools built for one clear customer problem.</p></div>
</div>
</section>
<section id="projects">
<h2>Projects</h2>
<div class="grid">
<div class="card"><span class="tag">Mobile app</span><h3>Toddler's Clock</h3><p>A picture clock for young children who cannot read numbers yet. For iPhone.</p><a href="/toddlers-clock/">Learn more</a></div>
<div class="card"><span class="tag">In development</span><h3>New products</h3><p>We are building more products. Contact us to hear about them or to work with us.</p><a href="/contact.html">Contact</a></div>
</div>
</section>
<section>
<h2>Our companies</h2>
<div class="grid">
<div class="card"><h3>{INC_NAME}</h3><p>{INC_NOTE}</p><address>{addr(INC_ADDR)}</address><p>Phone: <a href="tel:{PHONE_US_TEL}">{PHONE_US}</a></p></div>
<div class="card"><h3>{AS_NAME}</h3><p>Türkiye company. Istanbul.</p><address>{addr(AS_ADDR)}</address><p>MERSİS No: {AS_MERSIS}</p></div>
</div>
</section>
""")

page("about.html", "About | AD Technology", f"""
<h1>About AD Technology</h1>
<p class="lead">AD Technology is a software company. We design, build and operate our own digital products.</p>
<h2>What we do</h2>
<p>We build software products that solve one clear problem for one clear customer, and we run them ourselves: product, engineering, launch and support. Our work spans mobile apps, web software and AI tools.</p>
<p>Our current projects include <a href="/toddlers-clock/">Toddler's Clock</a>, an iPhone app for families.</p>
<h2>Our companies</h2>
<div class="grid">
<div class="card"><h3>{INC_NAME}</h3><p>Delaware corporation with its office in Miami, Florida. Software development and app publishing.</p><address>{addr(INC_ADDR)}</address><p>Phone: <a href="tel:{PHONE_US_TEL}">{PHONE_US}</a></p></div>
<div class="card"><h3>{AS_NAME}</h3><p>Türkiye company. Software development and computer programming.</p><address>{addr(AS_ADDR)}</address><p>MERSİS No: {AS_MERSIS}</p></div>
</div>
<h2>Leadership</h2>
<p>Doğancan Uluğ, Founder</p>
""")

page("contact.html", "Contact | AD Technology", f"""
<h1>Contact</h1>
<p class="lead">We answer business, partnership and press questions. Email is the fastest way to reach us. We reply within 2 business days.</p>
<div class="grid">
<div class="card"><h3>{INC_NAME} (United States)</h3><p>{INC_NOTE}</p><address>{addr(INC_ADDR)}</address><p>Phone: <a href="tel:{PHONE_US_TEL}">{PHONE_US}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="card"><h3>{AS_NAME} (Türkiye)</h3><address>{addr(AS_ADDR)}</address><p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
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
