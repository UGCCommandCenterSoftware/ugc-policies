#!/usr/bin/env python3
"""
BenRoyal — Automated Daily B2B Consulting Article Publisher
Generates unique, layman's-terms SEO articles on Google Cloud Security Audits,
Make.com & Gemini AI Automation, Social Networking Automation, and Webhooks.
Rebuilds articles.json, index.html, sitemap.xml, and rss.xml.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARTICLES_JSON = BASE_DIR / "articles.json"
INDEX_HTML = BASE_DIR / "index.html"
SITEMAP_XML = BASE_DIR / "sitemap.xml"
RSS_XML = BASE_DIR / "rss.xml"
SITE_ROOT = "https://ugccommandcentersoftware.com"
GUIDES_URL = f"{SITE_ROOT}/consulting-guides"
CONSULTING_URL = f"{SITE_ROOT}/cloud-security-audits-and-ai-automation"

TOPIC_POOL = [
    ("Hire a Make.com Expert: What to Look For When Automating Your Small Business", "AI & Make.com"),
    ("Perpetual Autopilot Content & Social Engine: Replace $3,000/mo Agencies With Owned Make.com + GitHub Automation", "Social & Webhooks"),
    ("Make.com Social Media Content Automation With Google Sheets, Webhooks & Gemini AI", "Social & Webhooks"),
    ("Connect a Custom Webhook to Make.com for Multi-Platform Auto-Posting (IG, YouTube, FB, Threads)", "Social & Webhooks"),
    ("Google Cloud Security Audit for Small Business: Complete CIS Benchmark Checklist", "GCP Security"),
    ("Best AI Agents for Small Business Operations, Lead Routing & Gmail Triage in Make.com", "AI & Make.com"),
    ("Make.com Scenario Design Blueprint: How 10 Modules Replace Hours of Manual Admin Every Week", "AI & Make.com"),
    ("Make.com Error Handling Consultant Guide: How to Fix Broken Scenarios & Stop Dropping Leads", "AI & Make.com"),
    ("What Is a Webhook in Layman's Terms? The Secret Behind Instant Business Automation", "Social & Webhooks"),
    ("How to Build AI Workflows for Lead Qualification, Gmail Replies & Google Calendar Booking", "AI & Make.com"),
    ("Public Google Cloud Storage Buckets Explained: Why Read-Only Audits Catch Breaches Early", "GCP Security"),
    ("Open 0.0.0.0/0 Firewalls on GCP: What They Are and Why Bots Scan Them 24/7", "GCP Security"),
    ("Stale Google Cloud Service Account Keys (>90 Days): The Forgotten Backdoor Risk", "GCP Security"),
    ("Preparing Your Startup for Cyber Insurance With Monthly Read-Only GCP Cybersecurity Inspector Monitoring", "GCP Security"),
    ("Why Small Businesses Prefer a Read-Only 'Cybersecurity Inspector' Cloud Audit Over Auto-Fix Tools", "GCP Security"),
    ("How to Automate Client Onboarding From Stripe or Etsy Payment to Welcome Email in Make.com", "AI & Make.com"),
    ("Zero-Downtime Make.com Error Handlers: How to Stop Broken Webhooks From Dropping Leads", "AI & Make.com"),
    ("How AI Agents Inside Make.com Use Tools & MCP to Run Multi-Step Workflows Automatically", "AI & Make.com"),
    ("Automating Daily Content Distribution: Google Drive to Instagram, YouTube, Facebook & Threads", "Social & Webhooks"),
    ("Why Flat-Fee Automation Packages Beat Hourly Agency Retainers for Small Businesses", "AI & Make.com"),
    ("Google Cloud Audit Logs (CIS 2.1): Turning On Your Cloud's Security Cameras", "GCP Security"),
    ("How Automated Order Fulfillment & License Delivery Works With Webhooks, Sheets & Gmail", "Social & Webhooks"),
    ("Replacing Manual Copy-Paste Between Forms, Google Sheets, CRM & Gmail With Make.com", "AI & Make.com"),
    ("How to Protect Client PII When Connecting Business Workflows to AI Models", "GCP Security"),
    ("Automated Daily Business Reports: Let Gemini AI Summarize Your Leads & Sales Every Morning", "AI & Make.com"),
    ("Least-Privilege IAM Roles on Google Cloud: Why Owner & Editor Keys Are Dangerous", "GCP Security"),
    ("How Small Agencies Save 20+ Hours a Week Automating Social Media & Client Reporting", "Social & Webhooks"),
    ("Broken Make.com Automation? Why a Mechanic-Style Inspection Beats Guesswork Flat Repairs", "AI & Make.com"),
    ("Connecting GitHub, Webhooks & Gemini AI to Publish Daily SEO Articles Automatically", "Social & Webhooks"),
    ("Why Ongoing Monthly GCP Drift Monitoring Catches New Security Holes After Deployments", "GCP Security"),
    ("From Chaos to Autopilot: 5 Small-Business Tasks You Should Never Do By Hand Again", "AI & Make.com"),
    ("How BenRoyal Combines Google Cloud Security Audits & Make.com AI Automation Worldwide", "AI & Make.com"),
]


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return re.sub(r"-+", "-", s)[:72].rstrip("-")


def load_articles() -> list[dict]:
    if ARTICLES_JSON.exists():
        return json.loads(ARTICLES_JSON.read_text(encoding="utf-8"))
    return []


def save_articles(articles: list[dict]) -> None:
    ARTICLES_JSON.write_text(json.dumps(articles, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def render_article_html(article: dict) -> str:
    title = html.escape(article["title"])
    desc = html.escape(article["summary"])
    cat = html.escape(article["category"])
    date_str = html.escape(article["date"])
    slug = article["slug"]
    canonical = f"{GUIDES_URL}/{slug}.html"
    body_html = article["body_html"]

    ld_json = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": article["title"],
            "description": article["summary"],
            "datePublished": article["date"],
            "dateModified": article["date"],
            "author": {
                "@type": "Person",
                "name": "Ben Royal",
                "jobTitle": "Google Cloud Security Audits & AI Automation Consultant",
                "url": CONSULTING_URL,
            },
            "publisher": {
                "@type": "Organization",
                "name": "BenRoyal — Google Cloud Security Audits & AI Automation",
                "logo": {
                    "@type": "ImageObject",
                    "url": f"{SITE_ROOT}/ben-royal-cloud-audits-logo.jpg",
                },
            },
            "mainEntityOfPage": canonical,
        },
        ensure_ascii=False,
        indent=2,
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-0245T4QS6Z"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-0245T4QS6Z');
</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | BenRoyal Google Cloud Security Audits &amp; AI Automation</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{title}, {cat}, BenRoyal, hire Make.com expert, Make.com automation consultant, perpetual autopilot content engine, webhook automation, Gemini AI workflow automation, Google Cloud security audit, GCP CIS benchmark assessment">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE_ROOT}/ben-royal-cloud-audits-logo.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE_ROOT}/ben-royal-cloud-audits-logo.jpg">
<link rel="icon" href="../logo.png">
<script type="application/ld+json">
{ld_json}
</script>
<style>
:root {{ color-scheme: light; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; font-size: 17.5px; line-height: 1.7; color: #1e293b; background: #f8fafc; }}
header {{ background: #0b0f19; color: #fff; }}
.bar {{ max-width: 860px; margin: 0 auto; padding: 20px 20px 18px; display: flex; flex-direction: column; align-items: flex-start; gap: 14px; }}
.bar a.brand img {{ display: block; height: 140px; width: auto; max-width: 100%; object-fit: contain; border-radius: 8px; }}
.bar nav {{ display: flex; gap: 18px; flex-wrap: wrap; }}
.bar nav a {{ color: #7dd3fc; text-decoration: none; font-weight: 600; }}
.bar nav a:hover {{ text-decoration: underline; }}
main {{ max-width: 860px; margin: 0 auto; padding: 30px 24px 52px; background: #fff; border-left: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; }}
.crumb {{ font-size: 14px; color: #64748b; margin: 0 0 12px; }}
.crumb a {{ color: #0369a1; text-decoration: none; font-weight: 600; }}
.pill {{ display: inline-block; background: #e0f2fe; color: #0369a1; border: 1px solid #7dd3fc; font-size: 12.5px; font-weight: 800; padding: 3px 10px; border-radius: 999px; margin-bottom: 10px; }}
h1 {{ font-size: 30px; line-height: 1.25; margin: 4px 0 10px; color: #0b0f19; }}
.meta {{ color: #64748b; font-size: 14.5px; margin: 0 0 22px; }}
h2 {{ font-size: 22px; margin: 28px 0 10px; color: #0b0f19; border-bottom: 2px solid #0ea5e9; padding-bottom: 4px; }}
h3 {{ font-size: 18.5px; margin: 20px 0 8px; color: #0f2942; }}
ul, ol {{ padding-left: 22px; }}
li {{ margin: 7px 0; }}
a {{ color: #0369a1; }}
.cta-box {{ margin: 32px 0 12px; background: #0b0f19; color: #f8fafc; border-radius: 12px; padding: 22px 24px; border-top: 4px solid #10b981; }}
.cta-box h2 {{ color: #fff; border: none; margin: 0 0 8px; padding: 0; font-size: 21px; }}
.cta-box p {{ color: #cbd5e1; margin: 0 0 14px; font-size: 15.5px; }}
.cta-btn {{ display: inline-block; background: #10b981; color: #052e23; text-decoration: none; font-weight: 800; padding: 11px 18px; border-radius: 8px; font-size: 15.5px; }}
.cta-btn:hover {{ filter: brightness(1.08); }}
footer {{ max-width: 860px; margin: 0 auto; padding: 20px; color: #64748b; font-size: 14.5px; text-align: center; }}
@media (max-width: 640px) {{ h1 {{ font-size: 25px; }} .bar a.brand img {{ height: auto; max-height: 110px; }} }}
</style>
</head>
<body>
<header>
  <div class="bar">
    <a class="brand" href="https://benroyalai.com/"><img src="../ben-royal-cloud-audits-logo.jpg" alt="BenRoyal — Google Cloud Security Audits &amp; AI Automation Consultant" width="1600" height="500"></a>
    <nav>
      <a href="../cloud-security-audits-and-ai-automation">&larr; Back to Cloud Security &amp; AI Automation</a>
      <a href="index.html">All Consulting Articles</a>
      <a href="../cloud-security-audits-and-ai-automation#project-intake">Request Proposal</a>
      <a href="mailto:ben@benroyalai.com">Support</a>
    </nav>
  </div>
</header>
<main>
  <p class="crumb"><a href="https://benroyalai.com/">BenRoyalAI.com</a> &rsaquo; <a href="index.html">Articles</a> &rsaquo; {cat}</p>
  <span class="pill">{cat}</span>
  <h1>{title}</h1>
  <p class="meta">By <strong>Ben Royal</strong> &mdash; Make AI Agent Builder (Advanced) &middot; Google AI &amp; Cloud Certified Consultant &middot; Published {date_str}</p>

  {body_html}

  <div class="cta-box">
    <h2>Ready to Lock Down Google Cloud or Automate Your Workflows?</h2>
    <p>100% remote async delivery worldwide &mdash; simple offers built exclusively in <strong>Make.com</strong>, <strong>GitHub</strong> &amp; Google Cloud: <strong>1. Make.com Fix Service (Custom Quote)</strong> &mdash; tell me what&rsquo;s broken, I inspect it first, then email a clear quote (just like a mechanic); <strong>2. BenRoyal AI Automation Engine ($5,000 Flat for 3 Social Networks / $9,000 Full Upgrade for ALL 6 Social Networks &mdash; paid in full up front, no 50/50)</strong> &mdash; Fresh Daily GitHub Website Articles (365/yr) + Make.com Social Poster + New Daily 8-Second Videos + Private Control Panel &amp; 1-Tap Phone App, 60-day fix &amp; maintenance guarantee ($500 flat after 60 days), unlocking optional VIP Read-Only GCP Monitoring for <strong>$50/mo ($5,000 Engine)</strong> or <strong>$25/mo ($9,000 Engine)</strong>; <strong>3. Read-Only GCP Cybersecurity Inspector Monitoring Standalone ($500/mo per 1 GCP project)</strong> &mdash; monthly read-only 7-check CIS scan, layman&rsquo;s-terms HTML/PDF report, before-and-after difference report &amp; automatic email alerts to up to 3 recipients (cancel anytime).</p>
    <a class="cta-btn" href="https://benroyalai.com/#project-intake">&#9889; Submit Your Project Brief to Ben Royal &rarr;</a>
    <p style="margin:12px 0 0;font-size:14px;color:#cbd5e1;">Need a Make.com account first? <a href="https://www.make.com/en/register?pc=benroyal" target="_blank" rel="noopener noreferrer" style="color:#7dd3fc;font-weight:700;">Open a free Make.com account here &#8599;</a> <em>(affiliate link)</em>.</p>
  </div>
  <p style="margin-top:20px;"><a href="index.html">&larr; Browse All Consulting Articles</a> &nbsp;&middot;&nbsp; <a href="https://benroyalai.com/">Back to BenRoyalAI.com &rarr;</a></p>
</main>
<footer>
  &copy; 2026&ndash;2027 Ben Royal. All rights reserved.<br>
  <strong>BenRoyalAI.com</strong> &mdash; Google Cloud Security Audits &amp; AI Automation Consultant &middot; <a href="mailto:ben@benroyalai.com">ben@benroyalai.com</a>
</footer>
</body>
</html>
"""


def rebuild_index_sitemap_rss(articles: list[dict]) -> None:
    # Sort newest first
    articles_sorted = sorted(articles, key=lambda a: (a["date"], a["slug"]), reverse=True)

    cards_html = []
    for a in articles_sorted:
        t = html.escape(a["title"])
        s = html.escape(a["summary"])
        c = html.escape(a["category"])
        d = html.escape(a["date"])
        slug = a["slug"]
        search_blob = html.escape(f"{a['title']} {a['summary']} {a['category']}".lower())
        cards_html.append(
            f'    <a class="art-card" href="{slug}.html" data-cat="{c}" data-search="{search_blob}">\n'
            f'      <div class="art-meta"><span class="art-pill">{c}</span><span class="art-byline">By <b>Ben Royal</b> &middot; {d}</span></div>\n'
            f'      <strong class="art-title">{t}</strong>\n'
            f'      <p>{s}</p>\n'
            f'    </a>'
        )
    cards_joined = "\n".join(cards_html)

    index_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-0245T4QS6Z"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-0245T4QS6Z');
</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Google Cloud Security Audits &amp; AI Automation Articles | BenRoyal</title>
<meta name="description" content="Practical, layman's-terms articles on Google Cloud Security Audits, Make.com &amp; Gemini AI workflow automation, perpetual autopilot content engines, social media automation, and webhooks by Ben Royal.">
<link rel="canonical" href="{GUIDES_URL}/index.html">
<meta property="og:image" content="{SITE_ROOT}/ben-royal-cloud-audits-logo.jpg">
<link rel="icon" href="../logo.png">
<style>
:root {{ color-scheme: light; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; font-size: 17px; line-height: 1.65; color: #1e293b; background: #f8fafc; }}
header {{ background: #0b0f19; color: #fff; }}
.bar {{ max-width: 880px; margin: 0 auto; padding: 20px 20px 18px; display: flex; flex-direction: column; align-items: flex-start; gap: 14px; }}
.bar a.brand img {{ display: block; height: 140px; width: auto; max-width: 100%; object-fit: contain; border-radius: 8px; }}
.bar nav {{ display: flex; gap: 18px; flex-wrap: wrap; }}
.bar nav a {{ color: #7dd3fc; text-decoration: none; font-weight: 600; }}
.bar nav a:hover {{ text-decoration: underline; }}
main {{ max-width: 880px; margin: 0 auto; padding: 28px 22px 52px; background: #fff; border-left: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; }}
h1 {{ font-size: 30px; margin: 4px 0 8px; color: #0b0f19; }}
.search-bar {{ width: 100%; padding: 12px 15px; font-size: 16px; border: 2px solid #cbd5e1; border-radius: 10px; margin: 14px 0 12px; font-family: inherit; }}
.search-bar:focus {{ outline: none; border-color: #0ea5e9; }}
.cat-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 18px; }}
.cat-btn {{ background: #f1f5f9; color: #0f172a; border: 1px solid #cbd5e1; border-radius: 999px; padding: 6px 13px; font-size: 13.5px; font-weight: 700; cursor: pointer; }}
.cat-btn.active {{ background: #0f2942; color: #fff; border-color: #0f2942; }}
.art-grid {{ display: grid; gap: 14px; }}
.art-card {{ display: block; border: 1px solid #cbd5e1; border-left: 4px solid #0ea5e9; border-radius: 10px; padding: 15px 18px; text-decoration: none; color: #1e293b; background: #f8fafc; }}
.art-card:hover {{ border-color: #0369a1; background: #f0f9ff; }}
.art-card .art-title {{ display: block; font-size: 18.5px; color: #0b0f19; margin: 6px 0 6px; line-height: 1.35; }}
.art-card p {{ margin: 0; font-size: 14.5px; color: #475569; }}
.art-meta {{ display: flex; justify-content: flex-start; align-items: center; flex-wrap: wrap; font-size: 13px; color: #64748b; gap: 8px; }}
.art-byline {{ display: inline; font-size: 13px; color: #475569; }}
.art-byline b {{ font-weight: 700; color: #0f172a; }}
.art-pill {{ background: #e0f2fe; color: #0369a1; font-weight: 800; padding: 2px 9px; border-radius: 999px; }}
footer {{ max-width: 880px; margin: 0 auto; padding: 20px; color: #64748b; font-size: 14.5px; text-align: center; }}
</style>
</head>
<body>
<header>
  <div class="bar">
    <a class="brand" href="https://benroyalai.com/"><img src="../ben-royal-cloud-audits-logo.jpg" alt="BenRoyal — Google Cloud Security Audits &amp; AI Automation Consultant" width="1600" height="500"></a>
    <nav>
      <a href="https://benroyalai.com/">&larr; Back to Cloud Security &amp; AI Automation</a>
      <a href="https://benroyalai.com/#project-intake">Request Proposal</a>
      <a href="mailto:ben@benroyalai.com">Support</a>
    </nav>
  </div>
</header>
<main>
  <h1>Google Cloud Security Audits &amp; AI Automation Articles</h1>
  <p style="color:#475569;margin:0 0 10px;">Plain-language guides on social networking automation, webhooks, Make.com &amp; Gemini AI workflows, perpetual autopilot engines, and read-only Google Cloud security audits.</p>
  <input type="search" id="guideSearch" class="search-bar" placeholder="Search articles (e.g., webhooks, social media, Make.com, Gemini AI, Google Cloud, audit)..." aria-label="Search consulting articles">
  <div class="cat-row" id="catRow">
    <button type="button" class="cat-btn active" data-cat="all">All Articles ({len(articles_sorted)})</button>
    <button type="button" class="cat-btn" data-cat="Social &amp; Webhooks">Social &amp; Webhooks</button>
    <button type="button" class="cat-btn" data-cat="AI &amp; Make.com">AI &amp; Make.com</button>
    <button type="button" class="cat-btn" data-cat="GCP Security">GCP Security</button>
  </div>
  <div class="art-grid" id="artGrid">
{cards_joined}
  </div>
  <p id="noMatch" style="display:none;color:#64748b;margin-top:14px;">No matching articles found. Try another keyword like <strong>Make.com</strong>, <strong>webhooks</strong>, <strong>Gemini AI</strong>, or <strong>Google Cloud</strong>.</p>
</main>
<footer>
  &copy; 2026&ndash;2027 Ben Royal. All rights reserved. &middot; <a href="https://benroyalai.com/">BenRoyalAI.com</a> &middot; <a href="mailto:ben@benroyalai.com">ben@benroyalai.com</a>
</footer>
<script>
(function () {{
  var input = document.getElementById("guideSearch");
  var btns = document.querySelectorAll("#catRow .cat-btn");
  var cards = document.querySelectorAll("#artGrid .art-card");
  var noMatch = document.getElementById("noMatch");
  var activeCat = "all";
  function filter() {{
    var q = (input.value || "").trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {{
      var okCat = activeCat === "all" || card.getAttribute("data-cat") === activeCat;
      var okQ = !q || (card.getAttribute("data-search") || "").indexOf(q) !== -1;
      card.style.display = (okCat && okQ) ? "" : "none";
      if (okCat && okQ) shown++;
    }});
    if (noMatch) noMatch.style.display = shown ? "none" : "block";
  }}
  input.addEventListener("input", filter);
  btns.forEach(function (btn) {{
    btn.addEventListener("click", function () {{
      activeCat = btn.getAttribute("data-cat");
      btns.forEach(function (b) {{ b.classList.toggle("active", b === btn); }});
      filter();
    }});
  }});
}})();
</script>
</body>
</html>
"""
    INDEX_HTML.write_text(index_doc, encoding="utf-8")

    # Sitemap XML
    today = dt.date.today().isoformat()
    urls = [f"  <url><loc>{GUIDES_URL}/index.html</loc><lastmod>{today}</lastmod></url>"]
    for a in articles_sorted:
        urls.append(f"  <url><loc>{GUIDES_URL}/{a['slug']}.html</loc><lastmod>{a['date']}</lastmod></url>")
    sitemap_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    SITEMAP_XML.write_text(sitemap_doc, encoding="utf-8")

    # RSS XML
    items = []
    for a in articles_sorted[:30]:
        items.append(
            "    <item>\n"
            f"      <title>{html.escape(a['title'])}</title>\n"
            f"      <link>{GUIDES_URL}/{a['slug']}.html</link>\n"
            f"      <guid>{GUIDES_URL}/{a['slug']}.html</guid>\n"
            f"      <description>{html.escape(a['summary'])}</description>\n"
            f"      <category>{html.escape(a['category'])}</category>\n"
            "    </item>"
        )
    rss_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n'
        "  <channel>\n"
        "    <title>BenRoyal — Google Cloud Security Audits &amp; AI Automation Articles</title>\n"
        f"    <link>{CONSULTING_URL}</link>\n"
        "    <description>Practical B2B guides on Google Cloud Security Audits, Make.com, Gemini AI, Webhooks &amp; Social Automation.</description>\n"
        + "\n".join(items)
        + "\n  </channel>\n"
        "</rss>\n"
    )
    RSS_XML.write_text(rss_doc, encoding="utf-8")


ANGLES = [
    None,
    "practical step-by-step workflow and checklist for busy owners",
    "common mistakes small businesses make and how to avoid them",
    "real-world cost breakdown and return-on-investment comparison",
    "beginner-friendly action plan in plain layman's terms",
]


def call_gemini(api_key: str, topic: str, category: str, angle: str | None = None) -> tuple[str, str]:
    angle_note = f'\n- Focus specifically on this fresh angle: "{angle}".' if angle else ""
    prompt = f"""Write a helpful, authoritative, practical B2B article in layman's terms for small business owners, startups, and agencies.
Topic: {topic}
Category: {category}
Author: Ben Royal (BenRoyal — Make Academy AI Agent Builder Advanced Certified [Credly Verified], Google AI Professional Certified, Google Cloud Digital Leader Certified — Google Cloud Security Audits & AI Automation Consultant).

Requirements:{angle_note}
- Return JSON ONLY with two keys: "summary" (1-2 crisp sentences, max 170 chars) and "body_html" (clean semantic HTML using ONLY <h2>, <h3>, <p>, <ul>, <li>, <strong>, <em> — no <h1>, no <html>, no markdown fences).
- Length: 550-750 words, clear sections with 3-4 <h2> headings.
- Explain technical concepts (webhooks, Make.com modules/circles, Gemini AI, read-only GCP audits) in plain layman's terms.
- Mention naturally how BenRoyal helps businesses worldwide with ONLY 3 simple services built exclusively in Make.com & Google Cloud (do NOT offer Zapier or n8n builds/migrations, and do NOT invent any other price tiers or flat repair prices):
  1. Make.com Fix Service — Custom Quote Only (mechanic model: tell Ben what's broken, he inspects it first, then emails a clear custom quote before any work begins — quick fix or full rebuild).
  2. BenRoyal AI Automation Engine — $5,000 Flat One-Time for 3 Social Networks, OR $9,000 Flat Full Upgrade for ALL 6 Social Networks (paid in full up front, no 50/50 — clients who want to split payments can use their credit card, bank, or PayPal Pay Monthly / PayPal Credit; Daily GitHub Website Article Publisher 365 articles/yr at $0/mo hosting + Make.com Social Media Poster 3 posts/day per channel + fresh new daily 8-second videos + Private Control Panel & 1-Tap Phone App + built-in Make.com Break error-handler safety net; 100% owned inside client's accounts; 60-day fix & maintenance guarantee, $500 flat after 60 days; unlocks optional VIP Read-Only GCP Cybersecurity Inspector Monitoring for $50/month on $5,000 Engine or $25/month on $9,000 Engine, per 1 GCP project with up to 3 alert email recipients).
  3. Read-Only GCP Cybersecurity Inspector Monitoring (Standalone) — $500/month per 1 GCP project (cancel anytime; automated monthly 100% read-only 7-check CIS scan + layman's-terms HTML/PDF Diagnostic Report + before-and-after difference report + automatic email alerts to up to 3 recipients: owner, engineer, or IT).
- Never include gcloud CLI commands or remediation commands for security audits (strictly "Cybersecurity Inspector" read-only diagnostic model).
"""
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = json.dumps(
        {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.7, "responseMimeType": "application/json"},
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    raw = data["candidates"][0]["content"]["parts"][0]["text"].strip()
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.I)
    parsed = json.loads(raw)
    return parsed["summary"].strip(), parsed["body_html"].strip()


def main() -> int:
    articles = load_articles()
    existing_slugs = {a["slug"] for a in articles}

    if "--rebuild-only" in sys.argv:
        for a in articles:
            (BASE_DIR / f"{a['slug']}.html").write_text(render_article_html(a), encoding="utf-8")
        rebuild_index_sitemap_rss(articles)
        print(f"Rebuilt {len(articles)} consulting articles + index/sitemap/rss.")
        return 0

    raw_key = os.environ.get("GEMINI_API_KEY", "")
    match = re.search(r"AIza[0-9A-Za-z_\-]{30,}", raw_key)
    api_key = match.group(0) if match else "".join(raw_key.split())
    if not api_key:
        print("[-] GEMINI_API_KEY is not set. Add it in GitHub Repository Secrets.", file=sys.stderr)
        return 1

    per_run = int(os.environ.get("ARTICLES_PER_RUN", "1"))
    created = 0
    failures = 0
    MAX_FAILURES = 3
    cycle = 1
    today = dt.date.today().isoformat()

    while created < per_run and failures < MAX_FAILURES and cycle <= len(ANGLES):
        angle = ANGLES[cycle - 1]
        for topic, category in TOPIC_POOL:
            if created >= per_run or failures >= MAX_FAILURES:
                break
            base_slug = slugify(topic)
            slug = base_slug if cycle == 1 else f"{base_slug}-v{cycle}"
            if slug in existing_slugs:
                continue
            print(f"[*] Generating consulting article (cycle {cycle}): {topic}")
            try:
                summary, body_html = call_gemini(api_key, topic, category, angle=angle)
            except urllib.error.HTTPError as exc:
                detail = exc.read().decode("utf-8", "replace")[:300]
                print(f"[!] Gemini API error on '{topic}': HTTP {exc.code} {detail}", file=sys.stderr)
                failures += 1
                continue
            except Exception as exc:
                print(f"[!] Gemini generation failed for '{topic}': {exc}", file=sys.stderr)
                failures += 1
                continue
            article = {
                "slug": slug,
                "title": topic if cycle == 1 else f"{topic} (Part {cycle})",
                "category": category,
                "date": today,
                "summary": summary,
                "body_html": body_html,
            }
            (BASE_DIR / f"{slug}.html").write_text(render_article_html(article), encoding="utf-8")
            articles.append(article)
            existing_slugs.add(slug)
            created += 1
            print(f"[+] Published: {slug}.html")
        cycle += 1

    if created == 0:
        print("[-] No new consulting articles generated. Check the Gemini API error above (GEMINI_API_KEY secret or model name).", file=sys.stderr)
        return 1

    save_articles(articles)
    rebuild_index_sitemap_rss(articles)
    print(f"[+] Done. Created {created} new consulting article(s); total = {len(articles)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
