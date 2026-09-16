from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
BASE = "https://igniteclub.novoraft.com"
PLAY = "https://play.google.com/store/apps/details?id=com.igniteclub.fitness"
APPLE = "https://apps.apple.com/app/id6786595576"

PAGES = [
    {
        "slug": "free-calorie-tracker",
        "title": "Free Calorie & Macro Tracker Without an Account",
        "description": "Track calories, protein, carbs, fat, fibre, water and workouts for free with Ignite Club. No account or subscription required.",
        "eyebrow": "Free calorie and macro tracker",
        "heading": "Track calories and macros without creating an account",
        "intro": "Ignite Club combines meal, nutrient, workout and progress tracking in one free-with-ads app. Start logging immediately, without a sign-up or subscription screen.",
        "benefits": [
            "Track calories, protein, carbohydrates, fat and fibre",
            "Compare each day with personalized nutrition targets",
            "Log meals in grams, pieces, bowls, glasses and katori",
            "Keep meal and workout tracking together",
        ],
        "sections": [
            ("Useful without a paid tier", "Core calorie, macro, workout, progress and target tracking is available without an account or subscription. Ignite Club is supported by advertising."),
            ("Optional help from Coach Novo", "Coach Novo can use the logs you choose to share to answer questions and suggest practical next steps. AI processing stays off until you provide consent."),
        ],
        "faqs": [
            ("Is Ignite Club free?", "Yes. Ignite Club is free with advertising and does not require a subscription."),
            ("Do I need an account?", "No. You can start tracking without creating an Ignite Club account."),
        ],
    },
    {
        "slug": "indian-food-calorie-tracker",
        "title": "Indian Food Calorie Tracker With Katori and Bowl Units",
        "description": "Log roti, dal, paneer and other Indian foods using familiar portions such as katori, bowls, glasses, pieces, ml and grams.",
        "eyebrow": "Indian food calorie tracker",
        "heading": "Log Indian foods in portions you actually use",
        "intro": "Ignite Club includes broad Indian food coverage and familiar household units, so every meal does not have to be converted into grams first.",
        "benefits": [
            "Search foods such as roti, dal, paneer, poha and rajma",
            "Use katori, bowls, pieces, glasses, ml or grams",
            "See calories and macros against your daily targets",
            "Track mixed Indian and global meals in the same diary",
        ],
        "sections": [
            ("Familiar portions, clearer estimates", "Choose the closest available household portion, then adjust the quantity. Nutrition values remain estimates and can vary by recipe and serving size."),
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
        "benefits": [
            "Track calories, protein, carbohydrates, fat and fibre",
            "Review iron, calcium, potassium and sodium",
            "Monitor vitamins C, D and B12 where food data is available",
            "Use daily targets based on your profile and goal",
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
        "description": "Plan workouts, log sets, reps and weights, reuse previous values, and review strength, volume and muscle-balance trends.",
        "eyebrow": "Gym and workout tracker",
        "heading": "Keep your workout log beside your nutrition",
        "intro": "Ignite Club supports ready-made and custom routines, guided sessions, rest timers and progress views without requiring a separate gym-log subscription.",
        "benefits": [
            "Create custom routines or follow ready-made plans",
            "Log sets, reps and weights during a guided workout",
            "Continue from values saved in your previous session",
            "Review personal records, volume and muscle-balance trends",
        ],
        "sections": [
            ("Less setup between sets", "Previous workout values can be prefilled, while rest timers and one-exercise-at-a-time guidance keep the current session focused."),
            ("Training and nutrition together", "Workout history, meals, hydration, measurements and goals share one progress system so you can review consistency across the whole routine."),
        ],
        "faqs": [
            ("Can I create my own workout?", "Yes. You can create custom routines as well as use the included workout plans."),
            ("Does it remember previous weights and reps?", "Yes. Ignite Club can continue from values saved during your previous workout."),
        ],
    },
    {
        "slug": "ai-fitness-coach",
        "title": "Optional AI Fitness Coach Based on Your Logs",
        "description": "Coach Novo uses the meals, workouts, goals and preferences you consent to share to provide practical general-wellness guidance.",
        "eyebrow": "Consent-based AI fitness coach",
        "heading": "Ask an AI coach that can use your recent logs",
        "intro": "Coach Novo can answer questions about what you logged, what remains against your targets and practical next steps that fit your stated preferences.",
        "benefits": [
            "Ask questions in everyday language",
            "Use recent meals, workouts and goals as optional context",
            "Describe a meal and review a proposed log before applying it",
            "Keep AI processing off until you explicitly consent",
        ],
        "sections": [
            ("Your choice before cloud processing", "Coach Novo is optional. After consent, your message and a compact relevant fitness summary are sent through Ignite Club's service to Google Gemini."),
            ("Wellness guidance, not medical advice", "Coach Novo can help with general fitness organization and reflection. It is not a clinician and should not be used for diagnosis, treatment or emergencies."),
        ],
        "faqs": [
            ("Does Coach Novo read my logs automatically?", "No. Coach Novo remains off until you accept the in-app disclosure and choose to use it."),
            ("Is Coach Novo medical advice?", "No. It provides general wellness information and is not a substitute for professional medical advice."),
        ],
    },
]

STYLE = """
:root{--red:#e11d2a;--dark:#16181d;--muted:#667085;--line:#ececf0;--soft:#fff5f5}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:var(--dark);line-height:1.65;background:#fff}
a{color:inherit}.wrap{max-width:1040px;margin:auto;padding:0 24px}
nav{height:68px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line)}
.brand{font-size:20px;font-weight:850;text-decoration:none}.stores{display:flex;gap:18px;font-size:14px;font-weight:700}
header{background:radial-gradient(700px 420px at 90% 0,#ffe4e5,transparent),var(--soft);padding:88px 0}
.eyebrow{color:var(--red);font-weight:800;text-transform:uppercase;letter-spacing:.1em;font-size:13px}
h1{font-size:clamp(38px,7vw,64px);line-height:1.05;letter-spacing:-.035em;max-width:850px;margin:16px 0 24px}
.lead{font-size:20px;color:var(--muted);max-width:760px}.buttons{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
.button{padding:12px 20px;border-radius:999px;text-decoration:none;font-weight:750;background:var(--dark);color:#fff}
.button.red{background:var(--red)}main{padding:72px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.card{border:1px solid var(--line);border-radius:18px;padding:24px;font-weight:700}
.section{padding:64px 0;border-bottom:1px solid var(--line)}h2{font-size:28px;margin:0 0 10px}.section p,.faq p{color:var(--muted)}
.faq{padding:24px 0}.links{display:flex;flex-wrap:wrap;gap:18px;padding:46px 0}.links a{color:var(--red);font-weight:700}
footer{border-top:1px solid var(--line);padding:36px 0;color:var(--muted);font-size:14px}
@media(max-width:640px){.grid{grid-template-columns:1fr}.stores{gap:10px;font-size:12px}header{padding:60px 0}}
"""


def schema(page):
    import json
    app = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "Ignite Club",
        "applicationCategory": "HealthApplication",
        "operatingSystem": "Android, iOS",
        "url": f"{BASE}/{page['slug']}/",
        "description": page["description"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "downloadUrl": [PLAY, APPLE],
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
    cards = "".join(f'<div class="card">{escape(item)}</div>' for item in page["benefits"])
    sections = "".join(
        f'<section class="section"><h2>{escape(title)}</h2><p>{escape(body)}</p></section>'
        for title, body in page["sections"]
    )
    faqs = "".join(
        f'<article class="faq"><h2>{escape(question)}</h2><p>{escape(answer)}</p></article>'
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
<script type="application/ld+json">{app_schema}</script>
<script type="application/ld+json">{faq_schema}</script>
<style>{STYLE}</style></head><body>
<nav><div class="wrap" style="width:100%;display:flex;justify-content:space-between;align-items:center">
<a class="brand" href="/">🔥 Ignite Club</a><div class="stores"><a href="{PLAY}">Google Play</a><a href="{APPLE}">App Store</a></div>
</div></nav>
<header><div class="wrap"><div class="eyebrow">{escape(page["eyebrow"])}</div>
<h1>{escape(page["heading"])}</h1><p class="lead">{escape(page["intro"])}</p>
<div class="buttons"><a class="button red" href="{PLAY}">Get it on Google Play</a><a class="button" href="{APPLE}">Download on the App Store</a></div>
</div></header>
<main class="wrap"><div class="grid">{cards}</div>{sections}
<section class="section"><h2>Common questions</h2>{faqs}</section>
<div class="links">{related}</div>
<p style="color:var(--muted);font-size:13px">Ignite Club provides general wellness information and tracking tools, not medical advice. Nutrition values are estimates and may vary by food and serving.</p>
</main><footer><div class="wrap">© Ignite Club · <a href="/privacy.html">Privacy</a> · <a href="/support.html">Support</a></div></footer>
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
