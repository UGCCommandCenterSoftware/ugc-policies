# UGC Command Center Software
# Copyright (c) 2026 Ben Royal. All rights reserved.
"""
ai_article_writer.py - Generates unique, helpful UGC creator guides using the
Gemini API, appends them to generated_articles.json, and rebuilds guides/
(including index.html, rss.xml, and sitemap.xml).

Requires GEMINI_API_KEY in the environment (stored in GitHub Actions Secrets).
"""
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.request

import ugc_site_builder as builder

HERE = os.path.dirname(os.path.abspath(__file__))
GEN_FILE = os.path.join(HERE, "generated_articles.json")

# 58 topics (Meta's 13 Etsy tags + 45 creator search topics). Each is used once.
TOPICS = [
    "UGC software",
    "Creator tool",
    "UGC management",
    "Social media app",
    "Creator workspace",
    "UGC Command Center",
    "File cabinet tool",
    "Content organizer",
    "Agency software",
    "UGC organization",
    "Workflow tool",
    "Social media panel",
    "Clipboard tool",
    "how to make money with ugc",
    "ugc creator salary",
    "how to become a ugc creator",
    "ugc brand deals",
    "best ugc platforms to get paid",
    "how much do ugc creators make",
    "ugc jobs remote",
    "ugc creator beginner blueprint",
    "ugc side hustle",
    "how to start ugc with no experience",
    "how to make money with ugc on tiktok",
    "how to get paid for ugc without followers",
    "ugc creator portfolio examples to get clients",
    "how to pitch brands for ugc examples",
    "highest paying ugc platforms",
    "how to make money as a faceless ugc creator",
    "ugc creator rates and pricing guide",
    "how to make 5k a month with ugc",
    "remote ugc creator jobs no experience",
    "how to invoice brands for ugc work",
    "ugc contract template for getting paid",
    "how to get retainers as a ugc creator",
    "best apps to find ugc brand deals",
    "how to make money doing ugc for small businesses",
    "ugc creator taxes and business setup",
    "how to sell ugc videos to local businesses",
    "ugc licensing fees and usage rights pricing",
    "how to automate ugc client outreach",
    "ugc creator jobs for beginners work from home",
    "how to negotiate higher rates for ugc",
    "ugc video creator salary per month",
    "how to scale a ugc side hustle to full time",
    "ugc agency pitching script that works",
    "how to make money with ugc organic vs paid ads",
    "ugc brand deal email template to get paid",
    "how to find high ticket ugc clients",
    "ugc creator workflow tools and management",
    "how to get recurring monthly income with ugc",
    "ugc platform fees comparison",
    "how to get international brand deals as a ugc creator",
    "remote ugc jobs paying daily",
    "how to charge usage rights for ugc",
    "ugc retainer package pricing examples",
    "how to get paid upfront for ugc content",
    "software tools to manage ugc brand deals",
]


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s


def load_generated():
    if not os.path.exists(GEN_FILE):
        return []
    with open(GEN_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def save_generated(items):
    with open(GEN_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)
        f.write("\n")


def call_gemini(api_key, topic, angle=None, previous_titles=None):
    angle_note = f'\n- Focus specifically on this fresh angle: "{angle}".' if angle else ""
    prev_note = (
        "\n- Avoid repeating these already-published titles/angles: " + "; ".join(previous_titles)
        if previous_titles
        else ""
    )
    prompt = f"""Write a genuinely helpful, original, practical guide for UGC (user-generated content) creators on the topic: "{topic}".

Rules:{angle_note}{prev_note}
- Return ONLY a valid JSON object with keys: "seo_title", "seo_description", "title", "description", "body".
- "seo_title": 50-65 characters, natural, includes the topic.
- "seo_description": 135-155 characters, clear summary.
- "title": Clear article heading (5-10 words).
- "description": 1-2 sentence summary for the guides index card.
- "body": 600-850 words of clean HTML using ONLY <p>, <h2>, <ul>, <ol>, <li>, <strong>, <em>, <blockquote>, and <a href="{{cta}}">UGC Command Center Software</a>. Do NOT include <h1>, <html>, <head>, <style>, or <script>.
- Upbeat, confident, solution-focused tone: show how smooth and straightforward the creator workflow can be once organized. Avoid negative, discouraging, or defensive disclaimers (never write "software cannot magically...", "do not fall for myths", "running into problems", or doom/friction language).
- Honest and FTC-compliant: NO fake income guarantees, NO "guaranteed $5k/month", NO spammy keyword stuffing. If the topic mentions earnings or rates, frame them positively as scaling with usage rights, deliverables, and consistency.
- Confidently feature <a href="{{cta}}">UGC Command Center Software</a> near the end as a fast, easy-to-use Windows 10/11 (64-bit) desktop workstation with 34 pre-loaded creator platforms, 1-click clipboard pitching, local video organization, 24/7 Windows/Telegram/Gmail alerts, and the free offline EN/ES Contract & Invoice Vault ($599 one-time, $0/month forever). Never mention bots or auto-applying.
"""
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.7,
            "responseMimeType": "application/json",
        },
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = json.loads(resp.read().decode("utf-8"))
    text = raw["candidates"][0]["content"]["parts"][0]["text"]
    article = json.loads(text)
    for key in ("seo_title", "seo_description", "title", "description", "body"):
        if not article.get(key) or not isinstance(article[key], str):
            raise ValueError(f"Missing or invalid field: {key}")
    return article


ANGLES = [
    None,
    "practical step-by-step workflow & checklist",
    "common mistakes creators make and how to avoid them",
    "what brands and agencies actually look for",
    "time-saving habits and daily systems for creators",
    "beginner-friendly action plan from scratch",
]


def main():
    raw_key = os.environ.get("GEMINI_API_KEY", "")
    # Pull out just the key, even if extra text or blank lines were pasted into the secret.
    match = re.search(r"AIza[0-9A-Za-z_\-]{30,}", raw_key)
    api_key = match.group(0) if match else "".join(raw_key.split())
    if not api_key:
        print("[-] GEMINI_API_KEY is not set. Add it in GitHub Secrets first.")
        sys.exit(1)

    per_run = int(os.environ.get("ARTICLES_PER_RUN", "1"))
    generated = load_generated()
    used_slugs = {a["slug"] for a in builder.ARTICLES} | {a["slug"] for a in generated}

    today = datetime.date.today().isoformat()
    added = 0
    cycle = 1
    failures = 0
    MAX_FAILURES = 3  # stop early instead of looping forever if the API key or service has a problem

    while added < per_run and failures < MAX_FAILURES:
        angle = ANGLES[(cycle - 1) % len(ANGLES)]
        for topic in TOPICS:
            if added >= per_run or failures >= MAX_FAILURES:
                break
            base_slug = slugify(topic)
            slug = base_slug if cycle == 1 else f"{base_slug}-v{cycle}"
            if slug in used_slugs:
                continue

            prev_titles = [a["title"] for a in generated if a.get("topic", "").lower() == topic.lower()]
            print(f"[*] Generating unique guide (cycle {cycle}) for: {topic}")
            try:
                art = call_gemini(api_key, topic, angle=angle, previous_titles=prev_titles)
            except urllib.error.HTTPError as e:
                detail = e.read().decode("utf-8", "replace")[:300]
                print(f"[!] Gemini API error on '{topic}': HTTP {e.code} {detail}")
                failures += 1
                continue
            except (urllib.error.URLError, ValueError, KeyError, json.JSONDecodeError) as e:
                print(f"[!] Failed on '{topic}': {e}")
                failures += 1
                continue

            entry = {
                "slug": slug,
                "topic": topic,
                "cycle": cycle,
                "seo_title": art["seo_title"].strip(),
                "seo_description": art["seo_description"].strip(),
                "title": art["title"].strip(),
                "description": art["description"].strip(),
                "date": today,
                "body": art["body"].strip(),
            }
            generated.append(entry)
            builder.ARTICLES.append(entry)
            used_slugs.add(slug)
            added += 1
        cycle += 1

    if added == 0:
        print("[-] No new articles generated. See the Gemini error above (check the GEMINI_API_KEY secret or the model name).")
        sys.exit(1)

    save_generated(generated)
    os.chdir(HERE)
    builder.build()
    print(f"[+] Added {added} new guide(s) and rebuilt guides/, rss.xml, and sitemap.xml.")


if __name__ == "__main__":
    main()
