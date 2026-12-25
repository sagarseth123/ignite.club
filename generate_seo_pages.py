from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).parent
BASE = "https://igniteclub.novoraft.com"
WEB = "https://app.igniteclub.novoraft.com/"
ADMIN = "https://app.igniteclub.novoraft.com/admin/"
PLAY = "https://play.google.com/store/apps/details?id=com.igniteclub.fitness"
APPLE = "https://apps.apple.com/app/id6786595576"

PAGES = [
    {
        "slug": "free-gym-management-software",
        "title": "Free Gym Management Software, Attendance & Gym Website",
        "description": "Free gym management software with Live Member Pass check-ins, 1-day trial passes, Coach Portal, churn scoring, daily owner briefs, and your gym's own SEO website.",
        "eyebrow": "Free gym management software",
        "heading": "Run your gym for free — with your own website & AI copilot",
        "intro": "Ignite Club gives gym owners member management, Live Pass check-ins, Coach Portal, churn risk scoring, daily 8 AM briefs, and a public gym website with QR posters — at zero platform fee to the gym.",
        "cta_primary": ("Enroll Your Gym Free", ADMIN),
        "benefits": [
            "Live 6-digit Member Pass check-ins & single-use 1-day trial passes",
            "Free public SEO gym website with photos, coaches & lead forms",
            "Churn Risk Score & Owner's Daily Brief with top 3 calls to make",
            "Coach Portal with Morning Queue, 14d Pre-Session Brief & Plan in 1 line",
        ],
        "sections": [
            ("0% fee deducted from your gym", "Create paid and ₹0 Free plans, track offline Cash/UPI/Card receipts, export CSVs, and accept optional online renewals where 100% of your plan price goes to your gym."),
            ("Built-in coach & privacy separation", "Assign coaches to members without exposing fees, dues, or payouts. Members explicitly opt in before sharing Workouts, Nutrition, Water, or Body Weight with staff."),
        ],
        "faqs": [
            ("Is Ignite Club free for gym owners?", "Yes. Core gym management, check-ins, Coach Portal, retention insights, and public gym websites are free for gyms."),
            ("Can coaches see member payments or dues?", "No. Member fees, invoices, and payout settings are strictly restricted to Gym Admins."),
        ],
    },
    {
        "slug": "free-calorie-tracker",
        "title": "Free Calorie & Macro Tracker for Web, iOS & Android",
        "description": "Track calories, protein, carbs, fat, fibre, water and workouts for free on Web, iOS, and Android with Ignite Club and optional Coach Novo AI.",
        "eyebrow": "Free calorie and macro tracker",
        "heading": "Track calories and macros with zero clutter",
        "intro": "Ignite Club combines meal, nutrient, workout, hydration, and streak tracking in one high-contrast app across Web, iOS, and Android. Use it solo or optionally connect to a gym.",
        "cta_primary": ("Open Web App", WEB),
        "benefits": [
            "Track calories, protein, carbohydrates, fat and fibre",
            "Compare each day against personalized nutrition targets",
            "Log meals in grams, pieces, bowls, glasses and katori",
            "Sync privately across Web, iOS and Android with zero ads on Web",
        ],
        "sections": [
            ("Full solo experience", "Track your meals, macros, workouts, and progress independently without enrolling in any gym or paying for a tracker subscription. Native mobile apps are supported by ads; the web app has no third-party ads."),
            ("Optional help from Coach Novo", "Coach Novo uses the logs you choose to share to answer questions and suggest practical next steps. AI processing stays off until you explicitly consent."),
        ],
        "faqs": [
            ("Is Ignite Club free?", "Yes. Core tracking is free on Web, iOS, and Android with no required subscription."),
            ("Can I use it without joining a gym?", "Yes. Gym membership is completely optional."),
        ],
    },
    {
        "slug": "indian-food-calorie-tracker",
        "title": "Indian Food Calorie Tracker With Katori and Bowl Units",
        "description": "Log roti, dal, paneer, poha, chai and other Indian foods using familiar portions such as katori, bowls, glasses, pieces, ml and grams.",
        "eyebrow": "Indian food calorie tracker",
        "heading": "Log Indian foods in portions you actually use",
        "intro": "Ignite Club includes broad Indian food coverage and familiar household units, so every meal does not have to be converted into grams first.",
        "cta_primary": ("Open Web App", WEB),
        "benefits": [
            "Search foods such as roti, dal, paneer, poha, rajma and chai",
            "Use katori, bowls, pieces, glasses, ml or grams",
            "See calories and macros against your daily targets instantly",
            "Track mixed Indian and global meals in the same diary",
        ],
        "sections": [
            ("Familiar portions, clearer estimates", "Choose the closest available household portion, then adjust the quantity. Nutrition values remain practical estimates and can vary by recipe and serving size."),
            ("Built for everyday food logging", "The tracker covers calories, protein, carbohydrates, fat and fibre, with selected vitamins and minerals available in the same daily view."),
        ],
        "faqs": [
            ("Can I log food using katori instead of grams?", "Yes. Supported foods can use familiar units including katori, bowls, glasses, pieces and ml."),
            ("Are calorie values exact?", "No food tracker can guarantee an exact value. Recipes and serving sizes vary, so values should be treated as practical estimates."),
        ],
    },
    {
        "slug": "micronutrient-tracker",
        "title": "Free Macro and Micronutrient Tracker",
        "description": "Monitor calories, macros, fibre and selected micronutrients including iron, calcium, potassium and vitamins with daily targets.",
        "eyebrow": "Macro and micronutrient tracker",
        "heading": "See more than calories and protein",
        "intro": "Ignite Club places macros and selected micronutrients beside your daily targets, helping you notice broad patterns in what you log.",
        "cta_primary": ("Open Web App", WEB),
        "benefits": [
            "Track calories, protein, carbohydrates, fat and fibre",
            "Review iron, calcium, potassium and sodium",
            "Monitor vitamins C, D and B12 where food data is available",
            "Use daily targets calibrated to your profile and goal",
        ],
        "sections": [
            ("One daily nutrition view", "Meals contribute to a combined daily view, making it easier to review macro and micronutrient patterns without maintaining separate trackers."),
            ("General wellness information", "Ignite Club is a tracking tool, not a medical device. Nutrient data may be incomplete and does not replace advice from a qualified healthcare professional."),
        ],
        "faqs": [
            ("Which micronutrients can Ignite Club track?", "Available fields include iron, calcium, potassium, sodium, vitamin C, vitamin D and vitamin B12."),
            ("Can the app diagnose a deficiency?", "No. Ignite Club provides general tracking information and cannot diagnose or treat a medical condition."),
        ],
    },
    {
        "slug": "gym-workout-tracker",
        "title": "Free Gym Workout, Sets and Reps Tracker",
        "description": "Plan workouts across 910+ exercises, log sets, reps and weights, reuse previous values, and review PRs, volume and progress trends.",
        "eyebrow": "Gym and workout tracker",
        "heading": "Keep your workout log beside your nutrition",
        "intro": "Ignite Club supports 910+ exercises, ready-made and custom routines, guided sessions, rest timers and PR tracking — all synced privately alongside your nutrition.",
        "cta_primary": ("Open Web App", WEB),
        "benefits": [
            "Browse 910+ exercises filtered by muscle, equipment & level",
            "Log sets, reps and weights during a focused guided workout",
            "Continue from values saved in your previous session",
            "Review personal records, volume and streak trends",
        ],
        "sections": [
            ("Less setup between sets", "Previous workout values can be prefilled, while built-in rest timers and clean tabular set rows keep every session fast."),
            ("Training and nutrition together", "Workout history, meals, hydration, measurements and optional coach plans share one progress view so you stay consistent."),
        ],
        "faqs": [
            ("Can I create my own workout?", "Yes. You can create custom routines as well as follow the included 3-day and 6-day plans."),
            ("Does it remember previous weights and reps?", "Yes. Ignite Club continues from values saved during your previous session."),
        ],
    },
    {
        "slug": "ai-fitness-coach",
        "title": "Optional AI Fitness Coach Based on Your Logs",
        "description": "Coach Novo uses the meals, workouts, goals and preferences you consent to share to provide practical general-wellness guidance.",
        "eyebrow": "Consent-based AI fitness coach",
        "heading": "Ask an AI coach that actually sees your recent logs",
        "intro": "Coach Novo answers questions about what you logged, splits compound meal messages into ready-to-save items, and suggests practical next steps based on your goals.",
        "cta_primary": ("Open Web App", WEB),
        "benefits": [
            "Ask questions or log compound meals in plain English",
            "Use recent meals, workouts and goals as optional context",
            "Review proposed meal/workout logs before anything is saved",
            "Keep AI processing off until you explicitly consent",
        ],
        "sections": [
            ("Your choice before cloud processing", "Coach Novo is optional. After consent, your message and a compact relevant fitness summary are sent via Ignite Club's proxy to Google Gemini without your name or email."),
            ("Wellness guidance, not medical advice", "Coach Novo helps with everyday fitness organization and reflection. It is not a clinician and should not be used for diagnosis, treatment or emergencies."),
        ],
        "faqs": [
            ("Does Coach Novo read my logs automatically?", "No. Coach Novo remains off until you accept the in-app disclosure and choose to use it."),
            ("Is Coach Novo medical advice?", "No. It provides general wellness information and is not a substitute for professional medical advice."),
        ],
    },
]

STYLE = """
:root{--bg:#fff8ef;--surface:#ffffff;--surface2:#fdf8f1;--fg:#231a14;--muted:#7c6a5c;--body:#5c4a3d;--border:#ede0ce;--soft:#f4ead9;--primary:#c6431d;--saff:#e2622b;--ember:#c6431d}
*{box-sizing:border-box}body{margin:0;font-family:"Inter",ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:var(--fg);line-height:1.65;background:var(--bg);-webkit-font-smoothing:antialiased}
h1,h2,h3,.brand{font-family:"Bricolage Grotesque","Inter",sans-serif}
a{color:inherit}.wrap{max-width:1040px;margin:auto;padding:0 20px}
nav{height:64px;display:flex;align-items:center;border-bottom:1px solid var(--border);background:rgba(255,248,239,0.85);backdrop-filter:blur(12px)}
.nav-in{width:100%;display:flex;justify-content:space-between;align-items:center;gap:12px}
.brand{font-size:18px;font-weight:700;letter-spacing:-0.02em;text-decoration:none;display:inline-flex;align-items:center;gap:8px}
.brand::before{content:"I";width:28px;height:28px;border-radius:9px;background:var(--saff);color:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:14px;font-weight:800}
.stores{display:flex;gap:14px;font-size:13px;font-weight:600;color:var(--muted)}
.stores a{text-decoration:none}.stores a:hover{color:var(--fg)}
header{background:var(--bg);padding:64px 0 48px;border-bottom:1px solid var(--border)}
.eyebrow{display:inline-block;padding:5px 12px;border-radius:999px;background:#fbe7da;border:1px solid #f2cfb8;color:var(--ember);font-weight:600;text-transform:uppercase;letter-spacing:.09em;font-size:11px}
h1{font-size:clamp(34px,5.6vw,54px);line-height:1.03;letter-spacing:-.04em;max-width:820px;margin:16px 0 18px;font-weight:700}
.lead{font-size:17px;color:var(--body);max-width:680px;margin:0}
.buttons{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.button{display:inline-flex;align-items:center;justify-content:center;padding:12px 20px;border-radius:14px;text-decoration:none;font-weight:600;font-size:14px;border:1px solid var(--border);background:var(--surface);color:var(--fg)}
.button.primary{background:var(--fg);border-color:var(--fg);color:var(--bg)}
main{padding:48px 0 32px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.card{border:1px solid var(--border);background:var(--surface);border-radius:16px;padding:22px;font-weight:600;font-size:15px}
.section{padding:40px 0;border-bottom:1px solid var(--border)}h2{font-size:26px;letter-spacing:-.025em;margin:0 0 10px;font-weight:700}.section p,.faq p{color:var(--body);margin:0;font-size:15px}
.faq{padding:18px 0;border-top:1px solid var(--soft)}.faq:first-of-type{border-top:0}.faq h3{margin:0 0 6px;font-size:16px;font-weight:700}
.links{display:flex;flex-wrap:wrap;gap:16px;padding:32px 0 16px}.links a{color:var(--ember);font-weight:600;font-size:14px;text-decoration:none}.links a:hover{text-decoration:underline}
footer{border-top:1px solid var(--border);padding:28px 0;color:var(--muted);font-size:13px}
footer a{color:var(--muted);text-decoration:none}footer a:hover{color:var(--fg)}
@media(max-width:640px){.grid{grid-template-columns:1fr}.stores{gap:10px;font-size:12px}header{padding:44px 0 36px}}
"""


def schema(page):
    app = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "Ignite Club",
        "applicationCategory": "HealthApplication",
        "operatingSystem": "Web, Android, iOS",
        "url": f"{BASE}/{page['slug']}/",
        "description": page["description"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "downloadUrl": [WEB, PLAY, APPLE],
        "featureList": page["benefits"],
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in page["faqs"]
        ],
    }
    return json.dumps(app, separators=(",", ":")), json.dumps(faq, separators=(",", ":"))


def render(page):
    app_schema, faq_schema = schema(page)
    cta_label, cta_href = page.get("cta_primary", ("Open Web App", WEB))
    cards = "".join(f'<div class="card">{escape(item)}</div>' for item in page["benefits"])
    sections = "".join(
        f'<section class="section"><h2>{escape(title)}</h2><p>{escape(body)}</p></section>'
        for title, body in page["sections"]
    )
    faqs = "".join(
        f'<article class="faq"><h3>{escape(question)}</h3><p>{escape(answer)}</p></article>'
        for question, answer in page["faqs"]
    )
    related = "".join(
        f'<a href="/{other["slug"]}/">{escape(other["eyebrow"])}</a>'
        for other in PAGES if other["slug"] != page["slug"]
    )
    canonical = f"{BASE}/{page['slug']}/"
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(page["title"])} | Ignite Club</title>
<meta name="description" content="{escape(page["description"], quote=True)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Ignite Club">
<meta property="og:title" content="{escape(page["title"], quote=True)}">
<meta property="og:description" content="{escape(page["description"], quote=True)}">
<meta property="og:url" content="{canonical}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<script type="application/ld+json">{app_schema}</script>
<script type="application/ld+json">{faq_schema}</script>
<style>{STYLE}</style></head><body>
<nav><div class="wrap nav-in">
<a class="brand" href="/">Ignite Club</a>
<div class="stores"><a href="{WEB}">Web App</a><a href="{PLAY}">Google Play</a><a href="{APPLE}">App Store</a></div>
</div></nav>
<header><div class="wrap"><div class="eyebrow">{escape(page["eyebrow"])}</div>
<h1>{escape(page["heading"])}</h1><p class="lead">{escape(page["intro"])}</p>
<div class="buttons"><a class="button primary" href="{cta_href}">{escape(cta_label)}</a><a class="button" href="{PLAY}">Google Play</a><a class="button" href="{APPLE}">App Store</a></div>
</div></header>
<main class="wrap"><div class="grid">{cards}</div>{sections}
<section class="section"><h2>Common questions</h2>{faqs}</section>
<div class="links">{related}</div>
<p style="color:var(--muted);font-size:13px">Ignite Club provides general wellness information, tracking tools, and gym operations software — not medical advice. Nutrition values are estimates and may vary by food and serving.</p>
</main><footer><div class="wrap">© 2026 Ignite Club · <a href="/privacy.html">Privacy</a> · <a href="/support.html">Support</a> · <a href="mailto:igniteclub@welqa.com">igniteclub@welqa.com</a></div></footer>
</body></html>"""


for page in PAGES:
    directory = ROOT / page["slug"]
    directory.mkdir(exist_ok=True)
    (directory / "index.html").write_text(render(page), encoding="utf-8")

urls = "\n".join(
    f"  <url><loc>{BASE}/{page['slug']}/</loc><changefreq>monthly</changefreq><priority>0.8</priority></url>"
    for page in PAGES
)
(ROOT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n'
    f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f'  <url><loc>{BASE}/</loc><changefreq>monthly</changefreq><priority>1.0</priority></url>\n'
    f"{urls}\n</urlset>\n",
    encoding="utf-8",
)
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
print(f"Generated {len(PAGES)} SEO pages, sitemap.xml and robots.txt")
