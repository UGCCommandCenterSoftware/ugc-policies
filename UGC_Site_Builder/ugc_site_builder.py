# UGC Command Center Software
# Copyright (c) 2026 Ben Royal. All rights reserved.
"""
ugc_site_builder.py  -  builds a small "guides" section for your website.

WHAT IT MAKES (all plain HTML files, nothing to install):
  guides/index.html            list of all guides
  guides/<slug>.html           one page per guide (8 guides, written for creators)
  guides/sitemap.xml           for Google Search Console and Bing Webmaster Tools
  guides/rss.xml               RSS feed with working links
  guides/<key>.txt             IndexNow key file (lets you notify Bing and other engines)

HOW TO USE
  1. Edit the SETTINGS just below (at least BASE_URL).
  2. Run:        python ugc_site_builder.py
  3. Upload the "guides" folder to the top folder of your website (with FileZilla, or use --upload).
  4. Optional:   python ugc_site_builder.py --ping       (tells IndexNow engines about your pages)

Uses only Python's standard library. Needs Python 3.8 or newer.
"""
import argparse, datetime, html, json, os, secrets, shutil, sys, urllib.request
from xml.sax.saxutils import escape as xml_escape

# ============================== SETTINGS ==============================
BASE_URL     = "https://ugccommandcentersoftware.com"   # your website, no slash at the end
GUIDES_DIR   = "UGC_Site_Builder/guides"                 # where the guides live on your website (matches this GitHub repo)
STORE_URL    = ""   # PASTE your Microsoft Store link here once your app is live, then rebuild
POLICY_BASE  = ""   # PASTE your GitHub Pages address, for example https://yourname.github.io/ugc-policies
SUPPORT_EMAIL = "support@ugccommandcentersoftware.com"
SITE_NAME    = "UGC Command Center Software"
AUTHOR       = "Ben Royal"
OUTPUT_DIR   = "guides"                                  # where the files are written on your computer
LOGO_FILE    = "UGC_COMM_CTR_SOFT_LOGO-2.jpg"            # wide banner logo, copied into the guides folder on build
SITE_ROOT    = "../.."   # path from the guides folder back to the main site (Home, Privacy, Terms, site.css, site.js)
# ======================================================================

CTA_URL = STORE_URL or BASE_URL

# SEO keywords placed in the <meta name="keywords"> tag of every page.
KEYWORDS = ("UGC, UGC creator, UGC Command Center Software, how to make money with ugc, ugc creator salary, "
            "how to become a ugc creator, ugc brand deals, how to get brand deals, best ugc platforms to get paid, "
            "how much do ugc creators make, ugc jobs remote, ugc creator beginner blueprint, ugc side hustle, "
            "how to start ugc with no experience, how to make money with ugc on tiktok, "
            "how to get paid for ugc without followers, ugc creator portfolio examples to get clients, "
            "how to pitch brands for ugc examples, highest paying ugc platforms, "
            "how to make money as a faceless ugc creator, ugc creator rates and pricing guide, "
            "how to make 5k a month with ugc, remote ugc creator jobs no experience, how to invoice brands for ugc work, "
            "ugc contract template for getting paid, how to get retainers as a ugc creator, "
            "best apps to find ugc brand deals, how to make money doing ugc for small businesses, "
            "ugc creator taxes and business setup, how to sell ugc videos to local businesses, "
            "ugc licensing fees and usage rights pricing, how to automate ugc client outreach, "
            "ugc creator jobs for beginners work from home, how to negotiate higher rates for ugc, "
            "ugc video creator salary per month, how to scale a ugc side hustle to full time, "
            "ugc agency pitching script that works, how to make money with ugc organic vs paid ads, "
            "ugc brand deal email template to get paid, how to find high ticket ugc clients, "
            "ugc creator workflow tools and management, how to get recurring monthly income with ugc, "
            "ugc platform fees comparison, how to get international brand deals as a ugc creator, "
            "remote ugc jobs paying daily, how to charge usage rights for ugc, ugc retainer package pricing examples, "
            "how to get paid upfront for ugc content, software tools to manage ugc brand deals")

# Search-optimized <title> and meta description for the guides index page.
INDEX_SEO_TITLE = "UGC Creator Guides: Make Money & Land Brand Deals | UGC Command Center Software"
INDEX_SEO_DESCRIPTION = ("Free guides for every UGC creator: how to make money with UGC, pitch for UGC brand deals, "
                         "find the best UGC platforms to get paid, build a portfolio and stay organized.")

ARTICLES = [
 {
  "slug": "how-to-pitch-brands-for-ugc",
  "seo_title": "How to Pitch Brands for UGC Brand Deals: Examples for UGC Creators",
  "seo_description": "Pitch examples every UGC creator can adapt: a simple four-part structure for landing UGC brand deals, plus follow-up tips to help you make money with UGC.",
  "title": "How to Pitch Brands for UGC: Examples You Can Adapt",
  "description": "A simple structure for pitching brands as a UGC creator, with short examples you can adapt and tips for following up.",
  "date": "2026-10-24",
  "body": """
<p>Brands that hire UGC creators want a quick answer to one question: can this person make the kind of video we need? A good pitch answers it in a few lines.</p>
<h2>A simple four-part structure</h2>
<ul>
  <li><strong>Who you are.</strong> One sentence with your name and what you make, such as short product demos or unboxing videos.</li>
  <li><strong>Why this brand.</strong> Mention one specific product or recent campaign you noticed. Generic pitches get ignored.</li>
  <li><strong>Proof.</strong> A link to your portfolio or two sample videos.</li>
  <li><strong>The ask.</strong> Say what you are offering and invite a reply.</li>
</ul>
<h2>Example 1: a short, direct pitch</h2>
<blockquote>Hi [Name], I'm [Your Name], a UGC creator who films short, phone-shot product videos. I noticed your recent campaign focuses on [angle], and I think a [type of video] would fit well. Here are two samples in a similar style: [link]. Could I send over a rate and a few ideas?</blockquote>
<h2>Example 2: answering a brief</h2>
<blockquote>Hi [Name], thanks for posting the brief for [campaign]. I can deliver [number] videos in [format and length] with a hook built around [idea]. My portfolio is here: [link]. I'm happy to confirm usage terms and timing before I start.</blockquote>
<h2>Tips that help</h2>
<ul>
  <li>Keep it under about 100 words, with one link.</li>
  <li>Personalize the first line. It is the part people actually read.</li>
  <li>Follow up once after a few days, politely, and then move on.</li>
  <li>Confirm usage rights, deadlines and payment terms in writing before you film.</li>
  <li>Keep a record of who you pitched and when, so you never pitch the same brand twice by accident.</li>
</ul>
<p>Pitching many brands is easier when your bio, portfolio link and pitch are saved in one place. <a href="{cta}">UGC Command Center Software</a>, our Windows app, copies your saved pitch to the clipboard in one click and keeps a record of what you submitted.</p>
""",
 },
 {
  "slug": "ugc-brand-deal-email-template",
  "seo_title": "UGC Brand Deal Email Template (Copy & Paste) for UGC Creators",
  "seo_description": "Copy-and-paste UGC brand deal email templates for UGC creators: first outreach, replying to a brief, following up and confirming usage rights and payment.",
  "title": "UGC Brand Deal Email Template (Copy and Paste)",
  "description": "Copy-and-paste email templates for UGC brand deals: first outreach, replying to a brief, following up and confirming the details.",
  "date": "2026-10-24",
  "body": """
<p>Use these templates as a starting point. Replace the parts in brackets, shorten them, and make them sound like you.</p>
<h2>1. First outreach</h2>
<blockquote><strong>Subject:</strong> UGC videos for [Brand]<br><br>Hi [Name],<br>I'm [Your Name], a UGC creator. I've been using [product] and would love to make a short video for your team in the style of [example]. Here is my portfolio: [link].<br>Would you like me to send a rate and two concept ideas?<br>Thanks,<br>[Your Name]</blockquote>
<h2>2. Replying to a brief</h2>
<blockquote><strong>Subject:</strong> Re: [Campaign] brief<br><br>Hi [Name],<br>Thank you for the brief. I can deliver [number] videos of [length] in [format]. My idea for the hook is [idea]. Here are samples that match the style: [link].<br>Please confirm the usage terms and the deadline, and I'll get started.<br>[Your Name]</blockquote>
<h2>3. Follow-up</h2>
<blockquote><strong>Subject:</strong> Quick follow-up: UGC videos for [Brand]<br><br>Hi [Name],<br>Just checking whether you had a chance to look at my last message. I'm happy to send a sample concept if that helps.<br>Thanks,<br>[Your Name]</blockquote>
<h2>4. Confirming the details</h2>
<blockquote><strong>Subject:</strong> Confirming details for [Campaign]<br><br>Hi [Name],<br>To confirm: [number] videos, [length], delivered by [date], with [number] round(s) of revisions. Usage: [where and for how long]. Payment: [amount and timing].<br>Please reply "confirmed" and I'll begin.<br>[Your Name]</blockquote>
<h2>What to confirm before you film</h2>
<ul>
  <li>How many videos, how long, and what format.</li>
  <li>Where the brand will use the videos and for how long (usage rights).</li>
  <li>Deadline and how many revisions are included.</li>
  <li>The payment amount, when you will be paid and how.</li>
  <li>How you should send the files.</li>
</ul>
<p>Keep your standard pitch saved so you can send it quickly. <a href="{cta}">UGC Command Center Software</a> stores your bio and portfolio link and copies them to the clipboard when you open a platform.</p>
""",
 },
 {
  "slug": "best-apps-to-find-ugc-brand-deals",
  "seo_title": "Best UGC Platforms to Get Paid: Apps to Find UGC Brand Deals",
  "seo_description": "Compare the best UGC platforms to get paid: marketplaces, job boards and apps that help a UGC creator find UGC brand deals, and how to choose between them.",
  "title": "Best Apps and Tools to Find UGC Brand Deals",
  "description": "The main types of apps and tools that help UGC creators find brand deals, and how to choose between them.",
  "date": "2026-10-24",
  "body": """
<p>There is no single place where all UGC brand deals live. Most creators combine a few different kinds of tools. Here are the main types and what each is good for.</p>
<h2>Types of places to find deals</h2>
<ul>
  <li><strong>UGC marketplaces and creator platforms.</strong> Brands post briefs and creators apply. You create a profile once and apply to many briefs.</li>
  <li><strong>Influencer marketing platforms.</strong> Some brands run campaigns here. Requirements often depend on your audience, so check each platform.</li>
  <li><strong>Freelance job boards.</strong> Useful for custom video work with small businesses.</li>
  <li><strong>Direct outreach.</strong> Pitching brands by email or social message. It takes effort but you control who you contact.</li>
  <li><strong>Agencies.</strong> Some UGC and social agencies hire creators for client campaigns.</li>
</ul>
<h2>How to choose a platform</h2>
<ul>
  <li>Read the fees, payout timing and usage-rights terms before you sign up.</li>
  <li>Check what the platform requires: followers, location, or sample videos.</li>
  <li>Start with two or three platforms, learn how they work, then add more.</li>
</ul>
<h2>Tools that help you work faster</h2>
<p>Finding deals is only half of the job. You also need to keep your videos organized, send pitches quickly and track what you applied to.</p>
<p><a href="{cta}">UGC Command Center Software</a> is a Windows desktop tool built for this part. It is not a marketplace and it does not provide jobs. It keeps a directory of creator platforms in one place, copies your saved pitch to the clipboard and opens the platform you pick, keeps your videos in a local folder, and can send optional Windows, Telegram and Gmail-based alerts. You still apply on each platform yourself.</p>
<p>Platform terms, fees and requirements change, so always check the current details on each platform's own site.</p>
""",
 },
 {
  "slug": "apply-to-ugc-platforms-faster",
  "seo_title": "How to Apply to the Best UGC Platforms to Get Paid, Faster",
  "seo_description": "A practical UGC creator workflow for applying to the best UGC platforms to get paid without retyping your bio, so you can pitch more UGC brand deals in less time.",
  "title": "How to Apply to Multiple UGC Platforms Faster",
  "description": "A practical workflow for applying to several UGC platforms without losing time to copy-pasting and hunting through browser tabs.",
  "date": "2026-10-24",
  "body": """
<p>Applying to ten platforms can eat an afternoon if you retype the same details each time. A little preparation removes most of that work.</p>
<h2>1. Prepare once</h2>
<ul>
  <li>Write a short bio and a standard pitch you can adapt.</li>
  <li>Put your best sample videos in one folder and your portfolio at one link.</li>
  <li>Keep your email, name and any profile photo ready.</li>
</ul>
<h2>2. Make a platform checklist</h2>
<p>A simple sheet works: platform name, link, date applied, status. It stops you from applying twice and helps you follow up.</p>
<h2>3. Batch your applications</h2>
<p>Set aside one block of time and go platform by platform. Switching between tasks is what makes applying feel slow.</p>
<h2>4. Track and follow up</h2>
<p>Note the date you applied. If a platform tells you to wait, set a reminder instead of checking every day.</p>
<h2>5. Reply quickly to briefs</h2>
<p>Turn on notifications for the emails you receive from platforms so you can respond while a brief is still open.</p>
<h2>How the software helps</h2>
<p>In <a href="{cta}">UGC Command Center Software</a>, you click "Open &amp; Prepare (Safe)" on a platform. Your saved bio and portfolio link are copied to the clipboard and the platform opens in your browser. You paste with Ctrl+V, fill in the rest yourself, and then click "Mark as Submitted" to log it. There are no bots and no auto-login, so you stay in control of your own accounts.</p>
""",
 },
 {
  "slug": "ugc-creator-workflow-tools",
  "seo_title": "UGC Creator Workflow Tools: Organize Videos, Pitches & UGC Brand Deals",
  "seo_description": "Organize the work behind your UGC brand deals: the tools a UGC creator needs for storing videos, sending pitches, tracking applications and getting alerts.",
  "title": "UGC Creator Workflow Tools: Organize Videos, Pitches and Alerts",
  "description": "What a simple UGC creator workflow looks like, and which tools help with storing videos, sending pitches, tracking applications and getting alerts.",
  "date": "2026-10-24",
  "body": """
<p>A UGC workflow has four parts: your videos, your pitches, your tracking, and your alerts. You do not need many tools, but each part needs a home.</p>
<h2>Videos</h2>
<ul>
  <li>Keep finished videos in one folder with clear names, such as brand, product and date.</li>
  <li>Keep your best samples together so you can find them fast.</li>
  <li>Preview files before you send them so you never share the wrong version.</li>
</ul>
<h2>Pitches</h2>
<p>Save a bio, a portfolio link and one or two pitch versions. Adapt the first line for each brand instead of starting from scratch.</p>
<h2>Tracking</h2>
<p>Record what you sent, where and when. A spreadsheet is enough. The goal is to know which applications are waiting and which need a follow-up.</p>
<h2>Alerts</h2>
<p>Briefs and replies arrive by email. Set filters or notifications for the senders you care about, so you see them quickly.</p>
<h2>Where UGC Command Center Software fits</h2>
<p><a href="{cta}">UGC Command Center Software</a> covers these four parts on one Windows computer:</p>
<ul>
  <li>A local drop folder for your videos, with previews. Your videos stay on your computer.</li>
  <li>Your bio and portfolio link saved and copied to the clipboard with one click.</li>
  <li>A record of which videos you marked as submitted to which platforms.</li>
  <li>Optional Windows notifications, Telegram alerts and a Gmail watcher that run while the software is open.</li>
</ul>
<p>It is a workflow tool. It does not find jobs for you and it does not guarantee income.</p>
""",
 },
 {
  "slug": "ugc-brand-deal-alerts-on-your-phone",
  "seo_title": "UGC Brand Deal Alerts on Your Phone: Setup Guide for UGC Creators",
  "seo_description": "How a UGC creator can get UGC brand deal alerts on their phone: Gmail filters, Telegram alerts and a desktop tool, so you can reply fast to briefs on the best UGC platforms to get paid.",
  "title": "How to Get UGC Brand Deal Alerts on Your Phone",
  "description": "Three ways to get notified quickly when a brand or platform emails you an opportunity: Gmail filters, Telegram alerts and a desktop tool.",
  "date": "2026-10-24",
  "body": """
<p>Some briefs fill up quickly, so seeing a message early can matter. Here are three ways to get notified on your phone.</p>
<h2>1. Gmail filters and label notifications</h2>
<p>This is free and uses only Gmail.</p>
<ol>
  <li>In Gmail on a computer, open Settings, then "See all settings", then "Filters and Blocked Addresses".</li>
  <li>Click "Create a new filter". In "From", enter the platform's website domain. In "Has the words", add phrases such as "new brief" or "campaign invite".</li>
  <li>Choose "Apply the label" and make a new label, such as "UGC".</li>
  <li>In the Gmail app on your phone, open the label's notification settings and turn notifications on for it.</li>
</ol>
<h2>2. A Telegram bot</h2>
<p>Telegram can send a message to your phone from a bot you create yourself. You create the bot with @BotFather, press Start on it, and get your chat ID. Then something has to send messages to the bot. Free automation services such as Zapier or Make, or a small Google Apps Script, can watch your Gmail and send the message. These are separate services with their own terms and setup.</p>
<h2>3. A desktop tool</h2>
<p><a href="{cta}">UGC Command Center Software</a> has optional Windows notifications, Telegram alerts and a Gmail Opportunity Watcher. The Gmail watcher uses read-only access and looks for unread emails from creator-platform websites that contain certain phrases. Setting it up needs a free Google Cloud project, and the software's user manual walks through it step by step.</p>
<p>The software runs on your computer, so these alerts work while the software is open and your PC is on. If you want alerts while your PC is off, use the Gmail filters above, or a cloud automation service.</p>
""",
 },
 {
  "slug": "ugc-creator-portfolio",
  "seo_title": "UGC Creator Portfolio: What to Include to Win UGC Brand Deals",
  "seo_description": "What brands want in a UGC creator portfolio: sample videos, a short bio and easy access. Build one that helps you land UGC brand deals, even without a big following.",
  "title": "What to Put in a UGC Creator Portfolio",
  "description": "What brands want to see in a UGC portfolio: sample videos, a short bio and easy access, even if you do not have a big following.",
  "date": "2026-10-24",
  "body": """
<p>A UGC portfolio is a small, easy-to-open collection that shows brands the kind of videos you can make. It does not need a big following.</p>
<h2>What to include</h2>
<ul>
  <li><strong>Three to six of your best samples.</strong> Quality matters more than quantity.</li>
  <li><strong>Variety.</strong> Show different styles, such as a product demo, an unboxing, a testimonial and a how-to.</li>
  <li><strong>The right format.</strong> Many brands want vertical videos for short-form ads. Check what the briefs you want are asking for.</li>
  <li><strong>A strong first few seconds.</strong> Show that you can open with a clear hook.</li>
  <li><strong>A short bio.</strong> Who you are, what you make and how to contact you.</li>
  <li><strong>A one-line note per sample.</strong> What the video was for and what it showed.</li>
</ul>
<h2>Honest samples</h2>
<p>If you made a sample video on your own product or as practice, label it that way. Brands care about the quality of the video, not about whether a client paid for it.</p>
<h2>Make it easy to open</h2>
<ul>
  <li>Use a link that opens without a login.</li>
  <li>Test the link on your phone before you send it.</li>
  <li>Keep it updated, and remove older samples that no longer reflect your best work.</li>
</ul>
<h2>Keep the link ready</h2>
<p>You will paste your portfolio link into many applications. <a href="{cta}">UGC Command Center Software</a> saves your portfolio link and bio and copies them to the clipboard when you open a platform, so you do not have to look for them each time.</p>
""",
 },
 {
  "slug": "how-to-become-a-ugc-creator",
  "seo_title": "How to Become a UGC Creator & Make Money with UGC: Beginner Checklist",
  "seo_description": "A beginner UGC creator checklist on how to make money with UGC: what to learn, what to film, how to build samples and which UGC platforms to start pitching on.",
  "title": "How to Become a UGC Creator: A Beginner Checklist",
  "description": "A beginner checklist for becoming a UGC creator: what to learn, what to film, how to build samples and where to start pitching.",
  "date": "2026-10-24",
  "body": """
<p>UGC stands for user-generated content. Brands hire creators to make authentic, phone-style videos, such as reviews, unboxings and demos, and then use those videos in their marketing. Here is a checklist for getting started.</p>
<h2>1. Learn what brands ask for</h2>
<p>Read a few briefs on UGC platforms. Note the typical length, the format and what the brand wants to show.</p>
<h2>2. Get the basics</h2>
<ul>
  <li>A modern smartphone with a clean lens.</li>
  <li>Good light, such as a window or a ring light.</li>
  <li>Clear sound, in a quiet room.</li>
  <li>A simple way to hold the phone steady.</li>
</ul>
<h2>3. Learn a simple video structure</h2>
<p>Many ads follow the same shape: a hook at the start, a short demo or story in the middle, and a clear call to action at the end. Practice that shape with products you already own.</p>
<h2>4. Make three to five practice videos</h2>
<p>Choose a niche you like, such as beauty, food, wellness or apps, and make sample videos for it. Label practice videos honestly.</p>
<h2>5. Put them in a portfolio</h2>
<p>Put your best samples at one link with a short bio and your contact details.</p>
<h2>6. Start pitching and applying</h2>
<p>Join a couple of UGC platforms and apply to briefs that match your samples. Pitch a few brands directly too.</p>
<h2>7. Keep your work organized</h2>
<p>Keep your videos in one folder and write down where you applied. A tool such as <a href="{cta}">UGC Command Center Software</a> can help with the paperwork side by saving your pitch and tracking what you sent.</p>
  <h2>What to expect</h2>
  <p>It takes time to build samples and hear back from brands. Results vary from person to person, and nobody can promise you income or deals. Read each brief's usage terms, and talk to a tax professional about how to report what you earn.</p>
""",
 },
 {
  "slug": "ai-dubbing-for-ugc-creators",
  "seo_title": "AI Dubbing for UGC Creators: English & Spanish Videos in Your Own Voice",
  "seo_description": "Record one UGC video and use AI dubbing to deliver both English and Spanish versions in your own voice—5 simple steps, free vs. paid tools, and two key rules.",
  "title": "AI Dubbing for UGC Creators: Record Once, Deliver in English & Spanish",
  "description": "How UGC creators can record one video and dub it into English and Spanish in their own voice to pitch bilingual brand deals.",
  "date": "2026-12-12",
  "body": """
<p>Brands that advertise across the U.S., Latin America, and Spain often want the same ad in both English and Spanish. Instead of filming every script twice, UGC creators can record <strong>one</strong> clean video and use AI dubbing to translate it into the second language in their own voice.</p>
<h2>How it works in 5 steps</h2>
<ol>
  <li><strong>Record one clean master video.</strong> Film in a quiet room with clear audio and steady lighting so the AI can read your voice and mouth movements accurately.</li>
  <li><strong>Write or check your translated script.</strong> Translate your hook, demo lines, and call to action so the second language sounds natural, not robotic.</li>
  <li><strong>Upload to an AI dubbing tool.</strong> Choose your source language (for example, English) and target language (Spanish, or vice versa).</li>
  <li><strong>Review the lip-sync and pacing.</strong> Watch the dubbed clip from start to finish to make sure product names and numbers sound right.</li>
  <li><strong>Export both versions and organize them.</strong> Save your English and Spanish files clearly so you can attach either one—or offer both as a bilingual add-on—when you pitch.</li>
</ol>
<h2>Best tools (and what is actually free)</h2>
<ul>
  <li><strong>HeyGen (best for on-camera lip-sync):</strong> Translates your talking-head video and adjusts your lip movement to match the new language. HeyGen's free plan ($0/month, no card required) lets you test up to <strong>3 short videos per month</strong> (up to 1 minute each—enough for 15–60 second UGC clips), though free exports include a HeyGen watermark. For clean, watermark-free client deliverables, you'll want a paid plan.</li>
  <li><strong>ElevenLabs (best for voiceover &amp; b-roll):</strong> Great when your hands, product unboxing, or screen recording are on camera and your voice is off-screen. ElevenLabs offers <strong>10,000 free credits per month</strong> to test dubbing and voiceovers, though free-tier audio is non-commercial and requires attribution—upgrade to a paid tier before using dubbed audio in paid brand ads.</li>
</ul>
<h2>Two rules every creator must follow</h2>
<ol>
  <li><strong>Only clone your own voice (or get written permission).</strong> Never clone another creator's, actor's, or client's voice without explicit written consent.</li>
  <li><strong>Label it as AI-dubbed.</strong> Tell the brand upfront and follow each platform's AI disclosure rules so there are no surprises during ad review.</li>
</ol>
<h2>Pitch both languages without the chaos</h2>
<p>Offering English and Spanish versions doubles your deliverable options—as long as you keep your videos, pitches, and platform applications organized. <a href="{cta}">UGC Command Center Software</a> (Windows 10/11 64-bit) gives you a bilingual English/Spanish interface, a local video drop folder to keep both language versions ready, and 1-click clipboard pitching across 34 creator platforms—available on Etsy (and coming soon to the Microsoft Store) with no monthly fees.</p>
""",
 },
]

# Load any AI-generated unique guides stored in generated_articles.json
_GEN_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated_articles.json")
if os.path.exists(_GEN_PATH):
    try:
        with open(_GEN_PATH, encoding="utf-8") as _gf:
            _extra = json.load(_gf)
        _seen_slugs = {a["slug"] for a in ARTICLES}
        for _item in _extra:
            if isinstance(_item, dict) and _item.get("slug") and _item["slug"] not in _seen_slugs:
                ARTICLES.append(_item)
                _seen_slugs.add(_item["slug"])
    except Exception as _e:
        print(f"[!] Could not load generated_articles.json: {_e}")

# ---------------------------------------------------------------------------
CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:18px;line-height:1.65;color:#1e293b;background:#f8fafc}
header{background:#0b0f19}.bar{max-width:860px;margin:0 auto;padding:20px 20px 18px;display:flex;flex-direction:column;align-items:flex-start;gap:14px}
.bar a{color:#7dd3fc;text-decoration:none;font-weight:600}.bar a.brand{display:flex;align-items:center;flex-shrink:0;line-height:0}.bar a.brand img{height:153px;width:auto;max-width:100%;object-fit:contain;display:block;border-radius:8px}.bar nav{margin-left:0;display:flex;gap:18px;flex-wrap:wrap}.bar nav a:hover,.bar nav a:focus{text-decoration:underline}
main{max-width:860px;margin:0 auto;padding:28px 20px 40px;background:#fff;border-left:1px solid #e2e8f0;border-right:1px solid #e2e8f0}
h1{font-size:32px;line-height:1.25;margin:6px 0 6px;color:#0b0f19}h2{font-size:23px;margin:30px 0 8px;color:#0b0f19;border-bottom:2px solid #0ea5e9;padding-bottom:4px}
.meta{color:#64748b;font-size:15px;margin:0 0 18px}blockquote{margin:14px 0;padding:12px 18px;background:#f1f5f9;border-left:4px solid #0ea5e9;border-radius:4px}
a{color:#0369a1}ul,ol{padding-left:26px}li{margin:6px 0}.card{display:block;border:1px solid #cbd5e1;border-radius:10px;padding:14px 18px;margin:14px 0;text-decoration:none;color:#1e293b;background:#f8fafc}
.card:hover{border-color:#0ea5e9}.card strong{display:block;font-size:20px;color:#0369a1}.about{margin-top:34px;padding:14px 18px;background:#eff6ff;border-radius:8px;font-size:16px}
footer{max-width:860px;margin:0 auto;padding:20px;color:#64748b;font-size:15px;text-align:center}
.social-banner{margin:28px 0 0;padding:22px 18px;background:#0b0f19;border:1px solid #1e293b;border-radius:12px;text-align:center;color:#f8fafc}
.social-banner-title{margin:0 0 6px;font-size:20px;font-weight:700;color:#fff}
.social-banner-sub{margin:0 0 16px;font-size:15px;color:#cbd5e1}
.social-links{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.social-pill{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border-radius:999px;background:#1e293b;border:1px solid #334155;color:#f8fafc;text-decoration:none;font-size:15px;font-weight:600;transition:background .15s ease,border-color .15s ease,transform .15s ease}
.social-pill:hover,.social-pill:focus{background:#0ea5e9;border-color:#38bdf8;color:#0b0f19;transform:translateY(-1px);text-decoration:none}
.social-pill svg{width:18px;height:18px;flex-shrink:0;fill:currentColor}
@media(max-width:600px){body{font-size:17px}h1{font-size:26px}.bar nav{margin-left:0}.bar a.brand img{height:auto;max-height:115px}}
"""

def nav_html():
    # Same menu as the main site: Home / Specifications / About / Guides / Privacy / Terms / Support
    return "".join([
        f'<a href="{SITE_ROOT}/index.html">Home</a>',
        f'<a href="{SITE_ROOT}/specifications.html">Specifications</a>',
        f'<a href="{SITE_ROOT}/about.html">About</a>',
        '<a href="index.html">Guides</a>',
        f'<a href="{SITE_ROOT}/privacy.html">Privacy</a>',
        f'<a href="{SITE_ROOT}/terms.html">Terms</a>',
        f'<a href="mailto:{SUPPORT_EMAIL}">Support</a>',
    ])

BUY_BOX = f"""<div class="buy-box"><p><strong>Watch the {SITE_NAME} Walkthrough</strong></p>
<div class="video-wrap"><iframe src="https://www.youtube.com/embed/8f1QHUewA4c" title="{SITE_NAME} Walkthrough" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>
<p><strong>Get {SITE_NAME}</strong></p>
<div class="buy-buttons"><a class="btn btn-etsy js-etsy" href="https://benroyalsoftware.etsy.com" target="_blank" rel="noopener">Order on Etsy</a><button type="button" class="btn btn-ms js-ms-store">Microsoft Store &ndash; Coming Soon</button></div></div>"""

SOCIAL_BANNER = f"""<section class="social-banner" aria-label="Follow {SITE_NAME} on social media">
<p class="social-banner-title">Follow {SITE_NAME}</p>
<p class="social-banner-sub">Daily UGC creator tips, workflow demos, and platform updates across our official channels.</p>
<div class="social-links">
<a class="social-pill" href="https://youtube.com/@ugccommandcentersoftware" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.2 3.6-6.2 3.6z"/></svg><span>YouTube</span></a>
<a class="social-pill" href="https://www.instagram.com/ugccommandcentersoftware/reels/" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1.1.4 2.2.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1.1.4-2.2.4-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1.1-.4-2.2-.1-1.3-.1-1.6-.1-4.8s0-3.6.1-4.8c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1.1-.4 2.2-.4 1.2-.1 1.6-.1 4.8-.1zm0-2.2C8.7 0 8.3 0 7.1.1 5.8.1 4.9.3 4.1.6c-.8.3-1.5.7-2.2 1.4C1.2 2.6.8 3.3.5 4.1.2 4.9.1 5.8.1 7.1 0 8.3 0 8.7 0 12s0 3.7.1 4.9c.1 1.3.2 2.2.5 2.9.3.8.7 1.5 1.4 2.2.7.7 1.3 1.1 2.2 1.4.8.3 1.7.5 2.9.5 1.2.1 1.6.1 4.9.1s3.7 0 4.9-.1c1.3-.1 2.2-.2 2.9-.5.8-.3 1.5-.7 2.2-1.4.7-.7 1.1-1.3 1.4-2.2.3-.8.5-1.7.5-2.9.1-1.2.1-1.6.1-4.9s0-3.7-.1-4.9c-.1-1.3-.2-2.2-.5-2.9-.3-.8-.7-1.5-1.4-2.2-.7-.7-1.3-1.1-2.2-1.4-.8-.3-1.7-.5-2.9-.5C15.7 0 15.3 0 12 0zm0 5.8a6.2 6.2 0 1 0 0 12.4 6.2 6.2 0 0 0 0-12.4zm0 10.2a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.4-11.8a1.4 1.4 0 1 0 0 2.9 1.4 1.4 0 0 0 0-2.9z"/></svg><span>Instagram</span></a>
<a class="social-pill" href="https://www.facebook.com/profile.php?id=61597422517642" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M24 12.07C24 5.41 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.09 10.13 24v-8.44H7.08v-3.49h3.04V9.41c0-3.02 1.8-4.7 4.54-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.5c-1.5 0-1.96.93-1.96 1.89v2.26h3.32l-.53 3.5h-2.8V24C19.62 23.1 24 18.1 24 12.07z"/></svg><span>Facebook</span></a>
<a class="social-pill" href="https://www.tiktok.com/@benroyalsoftware" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.6 6.7a4.8 4.8 0 0 1-3.8-4.2V2h-3.4v13.7a2.9 2.9 0 0 1-2.9 2.5 2.9 2.9 0 0 1-2.9-2.9 2.9 2.9 0 0 1 3.7-2.8V9a6.3 6.3 0 0 0-7.1 6.3A6.3 6.3 0 0 0 9.5 21.6a6.3 6.3 0 0 0 6.3-6.3V8.6a8.2 8.2 0 0 0 4.8 1.5V6.7h-1z"/></svg><span>TikTok</span></a>
<a class="social-pill" href="https://www.pinterest.com/benroyalsoftware/" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0a12 12 0 0 0-4.4 23.2c-.1-1-.2-2.4 0-3.4l1.4-6s-.4-.7-.4-1.8c0-1.7 1-2.9 2.2-2.9 1 0 1.5.8 1.5 1.7 0 1-.7 2.6-1 4-.3 1.2.6 2.2 1.8 2.2 2.1 0 3.7-2.2 3.7-5.5 0-2.9-2.1-4.9-5-4.9-3.4 0-5.4 2.5-5.4 5.2 0 1 .4 2.1.9 2.7.1.1.1.2.1.3l-.3 1.3c-.1.2-.2.3-.4.2-1.5-.7-2.4-2.9-2.4-4.7 0-3.8 2.8-7.3 8-7.3 4.2 0 7.4 3 7.4 6.9 0 4.2-2.6 7.5-6.2 7.5-1.2 0-2.4-.6-2.8-1.4l-.7 2.9c-.3 1-1 2.4-1.5 3.2A12 12 0 1 0 12 0z"/></svg><span>Pinterest</span></a>
<a class="social-pill" href="https://www.threads.com/@ugccommandcentersoftware" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.9 11.2c-.1-.1-.2-.1-.3-.2-.3-2.5-1.8-4.1-4.3-4.1-1.6 0-3 .7-3.8 2l1.6 1.1c.6-.9 1.4-1.3 2.3-1.3 1.3 0 2.1.6 2.3 1.8-.8-.1-1.7-.2-2.5-.1-2.5.2-4.1 1.6-4 3.6.1 1.1.6 2 1.5 2.6.8.5 1.8.8 2.9.7 1.4-.1 2.5-.6 3.3-1.6.6-.7.9-1.7 1-2.9.6.4 1.1.9 1.3 1.5.4 1 .4 2.6-.7 3.7-1.1 1.1-2.5 1.6-4.5 1.6-2.3 0-4-.7-5.1-2.1C7.1 16.1 6.5 14.3 6.5 12s.6-4.1 1.7-5.4c1.1-1.4 2.8-2.1 5.1-2.1 2.3 0 4 .7 5.2 2.2.6.7 1 1.6 1.3 2.6l1.9-.5c-.4-1.3-.9-2.5-1.7-3.4-1.6-1.9-3.9-2.9-6.7-2.9-2.8 0-5.1 1-6.7 2.9C5 7.2 4.3 9.4 4.3 12s.8 4.8 2.3 6.6c1.6 1.9 3.9 2.9 6.7 2.9 2.5 0 4.5-.7 6-2.2 1.9-1.9 1.8-4.4 1.2-5.9-.5-1.1-1.5-2-2.7-2.4l-.9.2zm-4.1 4.4c-1.2.1-2.4-.5-2.5-1.4-.1-.9.8-1.6 2.2-1.7.7 0 1.3 0 2 .1-.2 1.9-1 2.9-1.7 3z"/></svg><span>Threads</span></a>
<a class="social-pill" href="https://benroyalsoftware.etsy.com" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6h-2c0-2.2-1.8-4-4-4S8 3.8 8 6H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2zm-6-2c1.1 0 2 .9 2 2h-4c0-1.1.9-2 2-2zm6 16H6V8h2v2a1 1 0 1 0 2 0V8h4v2a1 1 0 1 0 2 0V8h2v12z"/></svg><span>Etsy Store</span></a>
</div>
</section>"""

def page(title, description, canonical, body, extra_head="", buy_box=BUY_BOX):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<meta name="keywords" content="{html.escape(KEYWORDS, quote=True)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canonical}">
<link rel="alternate" type="application/rss+xml" title="{SITE_NAME} guides" href="{BASE_URL}/{GUIDES_DIR}/rss.xml">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(description, quote=True)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
{extra_head}<style>{CSS}</style>
<link rel="stylesheet" href="{SITE_ROOT}/site.css?v=5">
<script src="{SITE_ROOT}/site.js?v=8" defer></script>
</head>
<body>
<header><div class="bar"><a class="brand" href="{SITE_ROOT}/index.html" aria-label="{SITE_NAME} home"><img src="{LOGO_FILE}" alt="{SITE_NAME} logo" width="272" height="85"></a><nav>{nav_html()}</nav></div></header>
<main>
<p class="back-home"><a href="{SITE_ROOT}/index.html">&larr; Back to Home</a></p>
{body}
{buy_box}
{SOCIAL_BANNER}
<p class="back-home bottom"><a href="{SITE_ROOT}/index.html">&larr; Back to Home</a></p>
</main>
<footer>&copy; 2026 {AUTHOR}. All rights reserved.<br>{SITE_NAME} &middot; <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a></footer>
</body>
</html>
"""

def article_page(a, all_articles):
    url = f"{BASE_URL}/{GUIDES_DIR}/{a['slug']}.html"
    others = [x for x in all_articles if x["slug"] != a["slug"]]
    related = "".join(f'<li><a href="{x["slug"]}.html">{html.escape(x["title"])}</a></li>' for x in others[:4])
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Article", "headline": a["title"],
        "description": a["description"], "datePublished": a["date"], "dateModified": a["date"],
        "author": {"@type": "Person", "name": AUTHOR},
        "publisher": {"@type": "Organization", "name": SITE_NAME},
        "mainEntityOfPage": url}, ensure_ascii=False)
    body = f"""<h1>{html.escape(a['title'])}</h1>
<p class="meta">By <strong>{AUTHOR}</strong> &middot; Published {a['date']} &middot; {SITE_NAME}</p>
{a['body'].replace('{cta}', CTA_URL)}
<h2>More guides</h2>
<ul>{related}</ul>
<div class="about"><strong>About this guide.</strong> Published by {SITE_NAME}, a Windows desktop tool for UGC creators. We mention our software where it is relevant. This guide is general information, not financial, tax or legal advice. Platform terms, fees and requirements change, so check each platform's current details. No outcome, income or deal is guaranteed.</div>"""
    return page(a.get("seo_title", a["title"]), a.get("seo_description", a["description"]), url, body,
                f'<script type="application/ld+json">{ld}</script>\n')

INDEX_EXTRA_HEAD = """<style>
.guides-controls{background:#0b0f19;border:1px solid #1e293b;border-radius:12px;padding:18px;margin:20px 0 18px}
.guides-search-wrap{display:flex;gap:10px;align-items:center}
.guides-search{width:100%;background:#111827;color:#f8fafc;border:1px solid #334155;border-radius:8px;padding:12px 14px;font-family:inherit;font-size:16px;outline:none;transition:border-color .15s,box-shadow .15s}
.guides-search::placeholder{color:#94a3b8}
.guides-search:focus{border-color:#0ea5e9;box-shadow:0 0 0 3px rgba(14,165,233,.25)}
.filter-pills{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.filter-pill{background:#1e293b;color:#cbd5e1;border:1px solid #334155;border-radius:999px;padding:7px 14px;font-family:inherit;font-size:14px;font-weight:600;cursor:pointer;transition:all .15s}
.filter-pill:hover,.filter-pill:focus-visible{border-color:#7dd3fc;color:#fff}
.filter-pill.active{background:#0ea5e9;color:#0b0f19;border-color:#0ea5e9}
.guides-status{color:#94a3b8;font-size:14px;margin:10px 0 0}
.card.is-hidden{display:none!important}
.guides-empty{display:none;border:1px solid #cbd5e1;border-radius:10px;padding:22px 18px;margin:14px 0;background:#f8fafc;text-align:center}
.guides-empty p{margin:0 0 12px;color:#334155}
.guides-reset-btn{background:#0b0f19;color:#7dd3fc;border:1px solid #334155;border-radius:8px;padding:9px 16px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer}
.guides-reset-btn:hover{border-color:#0ea5e9;color:#fff}
.guides-pagination{margin:22px 0 8px;display:flex;align-items:center;justify-content:center;gap:14px;flex-wrap:wrap}
.guides-pagination.is-hidden{display:none!important}
.page-btn{background:#0b0f19;color:#7dd3fc;border:1px solid #334155;border-radius:8px;padding:9px 16px;font-family:inherit;font-size:15px;font-weight:700;cursor:pointer;transition:border-color .15s,background .15s}
.page-btn:hover:not(:disabled),.page-btn:focus-visible:not(:disabled){border-color:#0ea5e9;background:#111827;color:#fff}
.page-btn:disabled{opacity:.45;cursor:not-allowed}
.page-indicator{font-size:15px;font-weight:600;color:#334155}
@media(max-width:600px){.guides-controls{padding:14px}.filter-pill{font-size:13px;padding:6px 12px}}
</style>
"""

_PITCHING_KW = (
    "pitch", "brand deal", "brand-deal", "outreach", "email", "template", "portfolio",
    "beginner", "become", "make money", "salary", "rate", "pricing", "retainer",
    "invoice", "contract", "negotiate", "client", "side hustle", "paid", "platform",
    "social media app", "tiktok", "follower", "faceless", "international",
    "usage rights", "local business", "small business", "remote", "job",
)
_WORKFLOW_KW = (
    "workflow", "organiz", "file cabinet", "workspace", "management", "command center",
    "alert", "phone", "gmail", "telegram", "tracker", "tax", "business setup",
    "clipboard", "faster", "apply", "scale", "content organizer",
)
_TOOLS_KW = (
    "ai ", "ai-", "dubbing", "software", "tool", "app", "command center",
    "automate", "automation", "panel", "script", "file cabinet", "clipboard",
)

def classify_article(a):
    hay = " ".join([
        str(a.get("slug", "")),
        str(a.get("title", "")),
        str(a.get("description", "")),
        str(a.get("topic", "")),
    ]).lower()
    tags = []
    if any(k in hay for k in _PITCHING_KW):
        tags.append("pitching")
    if any(k in hay for k in _WORKFLOW_KW):
        tags.append("workflow")
    if any(k in hay for k in _TOOLS_KW):
        tags.append("tools")
    if not tags:
        tags.append("pitching")
    return " ".join(tags)

def index_page(articles):
    ordered = list(reversed(articles))
    ordered.sort(key=lambda a: a["date"], reverse=True)
    cards = "".join(
        f'<a class="card" href="{a["slug"]}.html" data-topics="{classify_article(a)}">'
        f'<strong>{html.escape(a["title"])}</strong>'
        f'<span class="meta" style="display:block;margin:2px 0 6px">By <strong>{AUTHOR}</strong> &middot; Published {html.escape(a["date"])}</span>'
        f'{html.escape(a["description"])}</a>'
        for a in ordered
    )
    script = """<script>
(function(){
  var PAGE_SIZE = 12;
  var currentPage = 1;
  var activeTopic = "all";
  var searchTerm = "";

  var searchInput = document.getElementById("guideSearch");
  var pills = Array.prototype.slice.call(document.querySelectorAll(".filter-pill"));
  var listEl = document.getElementById("guidesList");
  var cards = listEl ? Array.prototype.slice.call(listEl.querySelectorAll(".card")) : [];
  var statusEl = document.getElementById("guidesStatus");
  var emptyEl = document.getElementById("guidesEmpty");
  var resetBtn = document.getElementById("guidesResetBtn");
  var navEl = document.getElementById("guidesPagination");
  var prevBtn = document.getElementById("guidesPrevBtn");
  var nextBtn = document.getElementById("guidesNextBtn");
  var pageInfo = document.getElementById("guidesPageInfo");
  var controlsEl = document.querySelector(".guides-controls");

  function render(scrollTop) {
    var q = searchTerm.trim().toLowerCase();
    var matched = [];
    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      var topics = (card.getAttribute("data-topics") || "").split(/\\s+/);
      var topicMatch = activeTopic === "all" || topics.indexOf(activeTopic) !== -1;
      var text = (card.textContent || "").toLowerCase();
      var textMatch = !q || text.indexOf(q) !== -1;
      if (topicMatch && textMatch) {
        matched.push(card);
      } else {
        card.classList.add("is-hidden");
      }
    }

    var totalMatches = matched.length;
    var totalPages = Math.max(1, Math.ceil(totalMatches / PAGE_SIZE));
    if (currentPage > totalPages) currentPage = totalPages;
    if (currentPage < 1) currentPage = 1;

    var start = (currentPage - 1) * PAGE_SIZE;
    var end = start + PAGE_SIZE;
    for (var j = 0; j < matched.length; j++) {
      if (j >= start && j < end) {
        matched[j].classList.remove("is-hidden");
      } else {
        matched[j].classList.add("is-hidden");
      }
    }

    if (emptyEl) emptyEl.style.display = totalMatches === 0 ? "block" : "none";
    if (statusEl) {
      if (totalMatches === 0) {
        statusEl.textContent = "No matching guides found.";
      } else {
        var showingStart = start + 1;
        var showingEnd = Math.min(end, totalMatches);
        statusEl.textContent = "Showing " + showingStart + "\u2013" + showingEnd + " of " + totalMatches + " guides";
      }
    }

    if (navEl) {
      if (totalPages <= 1) {
        navEl.classList.add("is-hidden");
      } else {
        navEl.classList.remove("is-hidden");
        if (pageInfo) pageInfo.textContent = "Page " + currentPage + " of " + totalPages;
        if (prevBtn) prevBtn.disabled = currentPage <= 1;
        if (nextBtn) nextBtn.disabled = currentPage >= totalPages;
      }
    }

    if (scrollTop && controlsEl && controlsEl.scrollIntoView) {
      controlsEl.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  if (searchInput) {
    searchInput.addEventListener("input", function () {
      searchTerm = searchInput.value || "";
      currentPage = 1;
      render(false);
    });
  }

  for (var p = 0; p < pills.length; p++) {
    (function (pill) {
      pill.addEventListener("click", function () {
        activeTopic = pill.getAttribute("data-topic") || "all";
        for (var k = 0; k < pills.length; k++) {
          var isSel = pills[k] === pill;
          pills[k].classList.toggle("active", isSel);
          pills[k].setAttribute("aria-pressed", isSel ? "true" : "false");
        }
        currentPage = 1;
        render(false);
      });
    })(pills[p]);
  }

  if (prevBtn) {
    prevBtn.addEventListener("click", function () {
      if (currentPage > 1) {
        currentPage--;
        render(true);
      }
    });
  }

  if (nextBtn) {
    nextBtn.addEventListener("click", function () {
      currentPage++;
      render(true);
    });
  }

  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      searchTerm = "";
      activeTopic = "all";
      if (searchInput) searchInput.value = "";
      for (var k = 0; k < pills.length; k++) {
        var isAll = pills[k].getAttribute("data-topic") === "all";
        pills[k].classList.toggle("active", isAll);
        pills[k].setAttribute("aria-pressed", isAll ? "true" : "false");
      }
      currentPage = 1;
      render(false);
    });
  }

  render(false);
})();
</script>"""
    body = f"""<h1>Guides for UGC creators</h1>
<p class="meta">Practical guides on pitching brands, organizing your work and getting alerts.</p>
<div class="guides-controls" role="region" aria-label="Search and filter guides">
  <div class="guides-search-wrap">
    <input type="search" id="guideSearch" class="guides-search" aria-label="Search guides" placeholder="Search guides by keyword, topic, or platform...">
  </div>
  <div class="filter-pills" role="group" aria-label="Topic filters">
    <button type="button" class="filter-pill active" data-topic="all" aria-pressed="true">All</button>
    <button type="button" class="filter-pill" data-topic="pitching" aria-pressed="false">Pitching &amp; Brand Deals</button>
    <button type="button" class="filter-pill" data-topic="workflow" aria-pressed="false">Organization &amp; Workflow</button>
    <button type="button" class="filter-pill" data-topic="tools" aria-pressed="false">AI &amp; Software Tools</button>
  </div>
  <p class="guides-status" id="guidesStatus">Showing {min(12, len(ordered))} of {len(ordered)} guides</p>
</div>
<div id="guidesList">{cards}</div>
<div id="guidesEmpty" class="guides-empty">
  <p>No guides matched your search or selected topic filter.</p>
  <button type="button" id="guidesResetBtn" class="guides-reset-btn">Reset filters</button>
</div>
<nav id="guidesPagination" class="guides-pagination" aria-label="Guides pagination">
  <button type="button" id="guidesPrevBtn" class="page-btn">&larr; Previous</button>
  <span id="guidesPageInfo" class="page-indicator">Page 1 of {max(1, (len(ordered) + 11) // 12)}</span>
  <button type="button" id="guidesNextBtn" class="page-btn">Next &rarr;</button>
</nav>
{BUY_BOX}
<div class="about"><strong>About these guides.</strong> Published by <a href="{CTA_URL}">{SITE_NAME}</a>, a Windows desktop tool for UGC creators. General information only. No outcome, income or deal is guaranteed.</div>
{script}"""
    return page(INDEX_SEO_TITLE, INDEX_SEO_DESCRIPTION, f"{BASE_URL}/{GUIDES_DIR}/index.html", body,
                extra_head=INDEX_EXTRA_HEAD, buy_box="")

def sitemap_xml(articles):
    urls = [(f"{BASE_URL}/{GUIDES_DIR}/index.html", max(a["date"] for a in articles))]
    urls += [(f"{BASE_URL}/{GUIDES_DIR}/{a['slug']}.html", a["date"]) for a in articles]
    items = "".join(f"  <url><loc>{xml_escape(u)}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}</urlset>\n'

def rss_xml(articles):
    def rfc822(d):
        return datetime.datetime.strptime(d, "%Y-%m-%d").strftime("%a, %d %b %Y 09:00:00 +0000")
    items = "".join(
        f"  <item><title>{xml_escape(a['title'])}</title><link>{BASE_URL}/{GUIDES_DIR}/{a['slug']}.html</link>"
        f"<guid isPermaLink=\"true\">{BASE_URL}/{GUIDES_DIR}/{a['slug']}.html</guid>"
        f"<description>{xml_escape(a['description'])}</description><pubDate>{rfc822(a['date'])}</pubDate></item>\n"
        for a in articles)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n<channel>\n'
            f'  <title>{xml_escape(SITE_NAME)} Guides</title>\n  <link>{BASE_URL}/{GUIDES_DIR}/index.html</link>\n'
            f'  <description>Practical guides for UGC creators.</description>\n{items}</channel>\n</rss>\n')

def get_indexnow_key():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".indexnow_key")
    if os.path.exists(path):
        return open(path, encoding="utf-8").read().strip()
    key = secrets.token_hex(16)
    open(path, "w", encoding="utf-8").write(key)
    return key

def build():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    def w(name, text):
        with open(os.path.join(OUTPUT_DIR, name), "w", encoding="utf-8") as f:
            f.write(text)
    for a in ARTICLES:
        w(a["slug"] + ".html", article_page(a, ARTICLES))
    w("index.html", index_page(ARTICLES))
    w("sitemap.xml", sitemap_xml(ARTICLES))
    w("rss.xml", rss_xml(ARTICLES))
    logo_src = os.path.join(os.path.dirname(os.path.abspath(__file__)), LOGO_FILE)
    logo_dst = os.path.join(OUTPUT_DIR, LOGO_FILE)
    if os.path.exists(logo_src) and os.path.abspath(logo_src) != os.path.abspath(logo_dst):
        shutil.copyfile(logo_src, logo_dst)
    elif not os.path.exists(logo_dst):
        print(f"[!] Logo file '{LOGO_FILE}' not found. Put it next to this script and rebuild.")
    key = get_indexnow_key()
    w(key + ".txt", key)
    print(f"[+] Built {len(ARTICLES)} guides, index, sitemap.xml, rss.xml and the IndexNow key file in '{OUTPUT_DIR}'.")
    print(f"    Sitemap address once uploaded: {BASE_URL}/{GUIDES_DIR}/sitemap.xml")
    return key

def ping_indexnow(key, dry_run=False):
    host = BASE_URL.split("//", 1)[1]
    urls = [f"{BASE_URL}/{GUIDES_DIR}/index.html"] + [f"{BASE_URL}/{GUIDES_DIR}/{a['slug']}.html" for a in ARTICLES]
    payload = {"host": host, "key": key, "keyLocation": f"{BASE_URL}/{GUIDES_DIR}/{key}.txt", "urlList": urls}
    if dry_run:
        print("[dry run] Would send to IndexNow:", json.dumps(payload)[:300], "...")
        return True
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            print(f"[+] IndexNow answered HTTP {r.status} (200 or 202 means accepted). Your files must already be uploaded.")
            return True
    except Exception as e:
        print(f"[-] IndexNow request failed: {e}")
        print("    Make sure the files are uploaded and open in a browser, then try again.")
        return False

def upload_ftps():
    """Optional. Reads your login from environment variables so no password is stored in this file."""
    import ftplib
    host, user, pw = os.environ.get("UGC_FTP_HOST"), os.environ.get("UGC_FTP_USER"), os.environ.get("UGC_FTP_PASS")
    remote_base = os.environ.get("UGC_FTP_DIR", "/")
    if not (host and user and pw):
        print("[-] Set UGC_FTP_HOST, UGC_FTP_USER and UGC_FTP_PASS first (and UGC_FTP_DIR, the site's top folder, for example /public_html).")
        return False
    try:
        ftps = ftplib.FTP_TLS()
        ftps.connect(host, int(os.environ.get("UGC_FTP_PORT", "21")), timeout=30)
        ftps.login(user, pw)
        ftps.prot_p()
        target = remote_base.rstrip("/") + "/" + GUIDES_DIR
        for part in [p for p in target.split("/") if p]:
            try:
                ftps.cwd(part)
            except ftplib.error_perm:
                ftps.mkd(part); ftps.cwd(part)
        for name in sorted(os.listdir(OUTPUT_DIR)):
            with open(os.path.join(OUTPUT_DIR, name), "rb") as fp:
                ftps.storbinary(f"STOR {name}", fp)
            print(f"    uploaded {name}")
        ftps.quit()
        print("[+] Upload finished.")
        return True
    except Exception as e:
        print(f"[-] Upload failed: {e}")
        return False

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Build the UGC guides for your website.")
    ap.add_argument("--upload", action="store_true", help="upload the guides folder by FTPS (uses environment variables)")
    ap.add_argument("--ping", action="store_true", help="tell IndexNow search engines about your pages (after upload)")
    ap.add_argument("--dry-run", action="store_true", help="with --ping: show what would be sent, send nothing")
    args = ap.parse_args()
    key = build()
    if args.upload:
        upload_ftps()
    if args.ping:
        ping_indexnow(key, dry_run=args.dry_run)
