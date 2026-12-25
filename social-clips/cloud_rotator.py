"""
24/7 Cloud Social Rotator for UGC Command Center Software.
Dispatches one rotating 9:16 video clip + caption + hashtags per run to Make.com
via MAKE_ROTATOR_WEBHOOK_URL so Instagram Reels, YouTube Shorts, and Facebook Page
keep publishing 3x/day even when the user's Windows PC is shut down.
"""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request
import uuid

DOMAIN = "ugccommandcentersoftware.com"
WEBSITE_URL = "https://ugccommandcentersoftware.com"
BUSINESS_NAME = "UGC Command Center Software"
CLIPS_DIR = Path(__file__).resolve().parent

UGC_ROTATOR_ITEMS = [
    {
        "id": "FULL-01",
        "format": "Full Caption",
        "angle": "Speed-to-Pitch",
        "board": "24/7 Alerts Board",
        "caption": (
            "Most UGC creators don't lose brand deals because their videos are bad—they lose them "
            "because they saw the casting call 3 hours too late.\n\n"
            "UGC Command Center Software monitors 34 creator platforms and agencies 24/7, fires instant "
            "Gmail & Telegram alerts, and lets you pitch 15x faster in 1 click.\n\n"
            f"Own it for life ($599 one-time, $0/month): {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorEconomy #ContentCreation #UGCJobs",
    },
    {
        "id": "MOTION-01",
        "format": "Animated Motion Reel",
        "angle": "34 UGC Platforms Pre-Loaded",
        "board": "34 Platforms Board",
        "caption": (
            "No searching. No spreadsheet clutter. All 34 vetted creator platforms and agencies—#paid, Aspire, "
            "Billo, Insense, Cohley, Collabstr, JoinBrands, and 27 more—are pre-loaded inside UGC Command Center Software "
            "with upfront pay ranges ($100–$1,000+) and links to tens of thousands of brands.\n\n"
            f"One-time $599 license, $0/month forever: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #UGCJobs #CreatorEconomy #ContentCreation",
    },
    {
        "id": "FULL-02",
        "format": "Full Caption",
        "angle": "Subscription Fatigue",
        "board": "Price Comparison / ROI Board",
        "caption": (
            "Stop paying $14 to $100+ every single month for creator SaaS, contracts, or invoicing apps you never own.\n\n"
            "UGC Command Center Software ($599 one-time) includes 34 platforms, 15x faster 1-click pitching, 24/7 alerts, "
            "AND the FREE offline Creator Contract & Invoice Vault Bonus ($0/mo forever vs. DUPAY & Bonsai).\n\n"
            f"Get lifetime access: {DOMAIN}"
        ),
        "x_hashtags": "#CreatorEconomy #UGCTips #CreatorTools",
        "youtube_hashtags": "#UGCCreator #CreatorEconomy #CreatorTools #UGCTips #BrandDeals",
    },
    {
        "id": "BOOM-01",
        "format": "Motion Boom Clip",
        "angle": "Capture the $71.7B UGC Boom (Blue)",
        "board": "UGC Creator Boom Motion Board",
        "caption": (
            "Individual creators are projected to make up $71.7B of the $122.37B UGC market by 2035 (+29.8% annual growth).\n\n"
            f"Organize your workflow and pitch 15x faster across 34 platforms with UGC Command Center Software ($599 one-time, $0/mo + FREE Contract & Invoice Vault Bonus): {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorEconomy #ContentCreation #UGCJobs",
    },
    {
        "id": "FULL-03",
        "format": "Full Caption",
        "angle": "2-4 Video ROI Math",
        "board": "ROI Math Board",
        "caption": (
            "At $150–$300 per UGC video, landing just 2 to 4 brand deals pays for UGC Command Center "
            "Software for life.\n\n"
            "Every deal after that is 100% yours—no monthly fees eating into your creator income.\n\n"
            f"See the full breakdown: {DOMAIN}"
        ),
        "x_hashtags": "#UGCWork #PaidCollabs #UGCPortfolio",
        "youtube_hashtags": "#UGCCreator #UGCWork #PaidCollabs #BrandDeals #ContentCreator",
    },
    {
        "id": "MOTION-09",
        "format": "Animated Motion Reel",
        "angle": "No Followers Needed to Get Paid",
        "board": "UGC Creator Boom Motion Board",
        "caption": (
            "No followers needed to get paid as a UGC creator. The global UGC market is growing from "
            "$11.69B to $122.37B by 2035—and brands pay everyday creators for authentic product videos.\n\n"
            f"Own UGC Command Center Software forever ($599 once, $0/month, free updates): {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorEconomy #UGCJobs #ContentCreation",
    },
    {
        "id": "MOTION-02",
        "format": "Animated Motion Reel",
        "angle": "3 UGC Contract Red Flags + Offline Scanner",
        "board": "Bonus Contract Vault Board",
        "caption": (
            "Before signing your next brand deal, watch for these 3 UGC contract traps:\n"
            "1. Unlimited perpetual usage rights with zero licensing fee\n"
            "2. Vague payment deadlines (lock in Net-15 or Net-30)\n"
            "3. No revision cap (limit to 1–2 rounds max)\n\n"
            "UGC Command Center Software includes a FREE offline Red-Flag Contract Scanner & Contract Builder (EN & ES):\n"
            f"{DOMAIN}"
        ),
        "x_hashtags": "#UGCTips #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #UGCTips #BrandDeals #CreatorTools #ContentCreation",
    },
    {
        "id": "FULL-04",
        "format": "Full Caption",
        "angle": "34 Platforms in One Place",
        "board": "34 Platforms Board",
        "caption": (
            "Tired of refreshing 15 tabs every morning just to hunt for UGC gigs?\n\n"
            "UGC Command Center Software connects you to 34 pre-loaded creator platforms and agencies—"
            "reaching tens of thousands of active brands—from one 64-bit Windows command center.\n\n"
            f"One-time $599 license. No recurring bills: {DOMAIN}"
        ),
        "x_hashtags": "#BrandDeals #UGCOpportunities #ContentCreator",
        "youtube_hashtags": "#UGCOpportunities #BrandDeals #UGCCreator #UGCJobs #CreatorEconomy",
    },
    {
        "id": "BOOM-02",
        "format": "Motion Boom Clip",
        "angle": "Unified Multi-Network Pipeline (Red)",
        "board": "UGC Creator Boom Motion Board",
        "caption": (
            "Stop juggling scattered spreadsheets and browser tabs. Connect to 34 vetted creator networks in one Windows workstation.\n\n"
            f"Pitch 15x faster with UGC Command Center Software ($599 once, $0/mo + FREE Bonus Contract & Invoice Vault): {DOMAIN}"
        ),
        "x_hashtags": "#UGCCreator #BrandDeals #CreatorTools",
        "youtube_hashtags": "#UGCCreator #BrandDeals #UGCWork #CreatorTools #CreatorEconomy",
    },
    {
        "id": "FULL-05",
        "format": "Full Caption",
        "angle": "Instant Gmail & Telegram Alerts",
        "board": "24/7 Alerts Board",
        "caption": (
            "Brands pick from the first wave of pitches. If you're checking your inbox manually, you're "
            "already behind.\n\n"
            "Get 24/7 real-time Gmail and Telegram alerts the moment opportunities drop, plus 1-click "
            "clipboard pitching so you respond before the crowd.\n\n"
            f"Check it out: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #UGCCommunity",
        "youtube_hashtags": "#UGCCreator #UGCCommunity #BrandDeals #UGCTips #ContentCreation",
    },
    {
        "id": "MOTION-03",
        "format": "Animated Motion Reel",
        "angle": "How to Pitch UGC Brands (3 Steps)",
        "board": "Pitching Tips Board",
        "caption": (
            "3 steps to get your UGC pitch noticed today:\n"
            "1. Respond in the first wave\n"
            "2. Lead with relevant niches & hooks\n"
            "3. Drop direct portfolio links—no downloads\n\n"
            "UGC Command Center Software delivers 24/7 brand alerts and 1-click clipboard pitching so you beat the crowd:\n"
            f"{DOMAIN}"
        ),
        "x_hashtags": "#UGCTips #BrandDeals #UGCCreator",
        "youtube_hashtags": "#UGCCreator #UGCTips #BrandDeals #UGCWork #CreatorEconomy",
    },
    {
        "id": "FULL-06",
        "format": "Full Caption",
        "angle": "Upgrade Over Free Trackers",
        "board": "Workflow / Compatibility Board",
        "caption": (
            "Free mobile trackers and web notes only organize deals you already found yourself.\n\n"
            "UGC Command Center Software is the Windows deal-hunting engine that actively brings brand "
            "opportunities to you—while exporting clean 1-click CSVs to pair seamlessly with your "
            "spreadsheets, QuickBooks, or mobile tracker.\n\n"
            f"Learn more: {DOMAIN}"
        ),
        "x_hashtags": "#CreatorEconomy #UGCTips #CreatorTools",
        "youtube_hashtags": "#CreatorTools #UGCCreator #CreatorEconomy #BrandDeals #UGCWork",
    },
    {
        "id": "BOOM-03",
        "format": "Motion Boom Clip",
        "angle": "Automated Asset & File Cabinet (Yellow)",
        "board": "UGC Creator Boom Motion Board",
        "caption": (
            "Zero cloud waiting—organize local .mp4 clips, trigger 24/7 Gmail & Telegram alerts, and export 1-click CSVs straight into protected contracts & PDF invoices.\n\n"
            f"See UGC Command Center Software in action: {DOMAIN}"
        ),
        "x_hashtags": "#UGCWork #PaidCollabs #UGCTips",
        "youtube_hashtags": "#UGCCreator #UGCWork #PaidCollabs #CreatorTools #ContentCreation",
    },
    {
        "id": "FULL-07",
        "format": "Full Caption",
        "angle": "Local File Cabinet & CSV Export",
        "board": "Features Board",
        "caption": (
            "Running a real UGC business means managing clips, contracts, red-flag checks, and brand invoices.\n\n"
            "Organize videos locally with zero cloud lag, export 1-click CSVs, and auto-fill the FREE offline "
            "Creator Contract & Invoice Vault (EN & ES, 5 protection clauses + red-flag scanner).\n\n"
            f"$599 once. Yours forever: {DOMAIN}"
        ),
        "x_hashtags": "#UGCWork #PaidCollabs #UGCPortfolio",
        "youtube_hashtags": "#UGCWork #UGCCreator #CreatorTools #ContentCreator #PaidCollabs",
    },
    {
        "id": "MOTION-10",
        "format": "Animated Motion Reel",
        "angle": "1-Click Pitching — 15X Faster",
        "board": "Features Board",
        "caption": (
            "No cloud uploads. Just Ctrl+V and submit.\n\n"
            "UGC Command Center Software packs 34 pre-loaded platforms & pay ranges, 1-click Bio + Portfolio "
            "clipboard auto-copy, and local video pitching on Windows.\n\n"
            f"$599 once. $0/month. Free lifetime updates: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #UGCTips #CreatorTools #ContentCreation",
    },
    {
        "id": "FULL-08",
        "format": "Full Caption",
        "angle": "Feature Bullet Summary",
        "board": "Main Launch Flyer Board",
        "caption": (
            "• 34 UGC platforms & agencies + 24/7 Gmail & Telegram alerts.\n"
            "• 15x faster 1-click pitching on Windows.\n"
            "• FREE Bonus: Offline EN/ES Contract Builder, Red-Flag Scanner & Invoice Vault ($0/mo vs. $14–$29/mo DUPAY).\n"
            "• $599 one-time lifetime license ($0/mo forever).\n\n"
            f"Built for working Windows creators: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #UGCCommunity",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorEconomy #ContentCreation #UGCJobs",
    },
    {
        "id": "MOTION-04",
        "format": "Animated Motion Reel",
        "angle": "Stop Paying Monthly Fees ($599 Lifetime)",
        "board": "Price Comparison / ROI Board",
        "caption": (
            "Why keep renting creator software when you can own it forever?\n\n"
            "UGC Command Center Software gives you 34 vetted platforms, 24/7 unlimited live alerts, local Windows 10/11 speed, "
            "AND the FREE offline Contract & Invoice Vault—$599 one-time, $0/month forever.\n\n"
            f"Check it out: {DOMAIN}"
        ),
        "x_hashtags": "#CreatorEconomy #CreatorTools #UGCCreator",
        "youtube_hashtags": "#UGCCreator #CreatorTools #CreatorEconomy #BrandDeals #UGCTips",
    },
    {
        "id": "BOOM-04",
        "format": "Motion Boom Clip",
        "angle": "Zero Admin Chaos + 15X Speed (Orange)",
        "board": "UGC Creator Boom Motion Board",
        "caption": (
            "Zero admin chaos: auto-copy your Bio + Portfolio in 1 click, pitch 15x faster, and protect every deal with our FREE offline EN/ES Contract & Invoice Vault.\n\n"
            f"Own UGC Command Center Software for life: {DOMAIN}"
        ),
        "x_hashtags": "#UGCOpportunities #BrandDeals #CreatorEconomy",
        "youtube_hashtags": "#UGCCreator #BrandDeals #UGCTips #CreatorEconomy #UGCJobs",
    },
    {
        "id": "SHORT-01",
        "format": "Short One-Liner",
        "angle": "24/7 Alerts Across 34 Platforms",
        "board": "24/7 Alerts Board",
        "caption": (
            "Stop refreshing 20 tabs for brand deals—get 24/7 Gmail & Telegram alerts across 34 UGC "
            f"platforms in 1 click: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #UGCJobs #CreatorEconomy #ContentCreation",
    },
    {
        "id": "SHORT-02",
        "format": "Short One-Liner",
        "angle": "2-Video Payback Math",
        "board": "ROI Math Board",
        "caption": (
            "Two $300 UGC videos pay for your entire lifetime software license. $0/month forever after "
            f"that: {DOMAIN}"
        ),
        "x_hashtags": "#UGCWork #PaidCollabs #UGCPortfolio",
        "youtube_hashtags": "#UGCWork #PaidCollabs #UGCCreator #BrandDeals #CreatorEconomy",
    },
    {
        "id": "SHORT-03",
        "format": "Short One-Liner",
        "angle": "15x Faster 1-Click Pitching",
        "board": "Features Board",
        "caption": (
            "Brands hire from the first wave of pitches. Pitch 15x faster with 1-click clipboard copy "
            f"on Windows: {DOMAIN}"
        ),
        "x_hashtags": "#BrandDeals #UGCOpportunities #ContentCreator",
        "youtube_hashtags": "#BrandDeals #UGCTips #UGCCreator #ContentCreator #UGCJobs",
    },
    {
        "id": "MOTION-05",
        "format": "Animated Motion Reel",
        "angle": "Stop Refreshing 20 Tabs a Day",
        "board": "24/7 Alerts Board",
        "caption": (
            "Stop refreshing 20 tabs a day hunting for UGC gigs.\n\n"
            "Let UGC Command Center Software's 3-layer alerts—Native Windows Toast, Telegram phone alerts, and 24/7 Cloud Gmail Watcher—"
            f"bring brand deals straight to you: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #UGCJobs #CreatorTools #ContentCreation",
    },
    {
        "id": "BOOM-05",
        "format": "Motion Boom Clip",
        "angle": "29.8% Annual Market Growth (Purple)",
        "board": "UGC Creator Boom Motion Board",
        "caption": (
            "Brands are shifting ad budgets toward everyday creators at 29.8% annual growth. Treat your workflow like a business with UGC Command Center Software ($599 one-time, $0/mo): "
            f"{DOMAIN}"
        ),
        "x_hashtags": "#UGC #CreatorEconomy #BrandDeals",
        "youtube_hashtags": "#UGCCreator #CreatorEconomy #BrandDeals #ContentCreation #UGCJobs",
    },
    {
        "id": "SHORT-04",
        "format": "Short One-Liner",
        "angle": "No Monthly SaaS Bills",
        "board": "Price Comparison / ROI Board",
        "caption": (
            f"Why pay $14–$29/mo to DUPAY or $99/mo for creator SaaS when UGC Command Center Software includes your Contract & Invoice Vault at $0/mo? {DOMAIN}"
        ),
        "x_hashtags": "#CreatorEconomy #UGCTips #CreatorTools",
        "youtube_hashtags": "#CreatorTools #CreatorEconomy #UGCCreator #UGCTips #BrandDeals",
    },
    {
        "id": "MOTION-11",
        "format": "Animated Motion Reel",
        "angle": "Free Included Bonus — Contract & Invoice Vault",
        "board": "Bonus Contract Vault Board",
        "caption": (
            "Included FREE with UGC Command Center Software ($0/month forever vs. $14–$29/mo tools):\n"
            "• Creator Contract Builder\n"
            "• Offline Red-Flag Scanner\n"
            "• PDF Invoice Generator & Google Calendar Sync\n\n"
            f"Protect every brand deal you land: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #CreatorTools",
        "youtube_hashtags": "#UGCCreator #CreatorTools #BrandDeals #PaidCollabs #UGCTips",
    },
    {
        "id": "SHORT-05",
        "format": "Short One-Liner",
        "angle": "Active Engine vs Passive Tracker",
        "board": "Workflow / Compatibility Board",
        "caption": (
            "Passive trackers only log deals you already found. Start getting instant 24/7 alerts when "
            f"new gigs drop: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #UGCCommunity",
        "youtube_hashtags": "#UGCCreator #UGCCommunity #CreatorTools #BrandDeals #UGCWork",
    },
    {
        "id": "SHORT-06",
        "format": "Short One-Liner",
        "angle": "34 Pre-Loaded Platforms",
        "board": "34 Platforms Board",
        "caption": (
            f"34 creator platforms and agencies pre-loaded into one native 64-bit Windows workstation: {DOMAIN}"
        ),
        "x_hashtags": "#BrandDeals #UGCOpportunities #ContentCreator",
        "youtube_hashtags": "#UGCOpportunities #BrandDeals #UGCCreator #UGCJobs #ContentCreation",
    },
    {
        "id": "MOTION-06",
        "format": "Animated Motion Reel",
        "angle": "24/7 Deal Alert System (PC Off Mode)",
        "board": "24/7 Alerts Board",
        "caption": (
            "Your 24/7 UGC deal alert system works even when your PC is turned off:\n"
            "1. Windows Toast Notification\n"
            "2. Telegram Phone Alerts\n"
            "3. Cloud Gmail Watcher\n\n"
            f"Built right into UGC Command Center Software ($599 once, $0/mo): {DOMAIN}"
        ),
        "x_hashtags": "#UGCOpportunities #UGCCreator #CreatorTools",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorTools #UGCJobs #ContentCreation",
    },
    {
        "id": "BOOM-06",
        "format": "Motion Boom Clip",
        "angle": "Own Your Workflow Forever (Indigo)",
        "board": "UGC Creator Boom Motion Board",
        "caption": (
            "Stop renting templates for $14–$99/month. Own UGC Command Center Software + the bilingual EN/ES Creator Contract & Invoice Vault for life: "
            f"{DOMAIN}"
        ),
        "x_hashtags": "#CreatorTools #UGCCreator #UGCTips",
        "youtube_hashtags": "#CreatorTools #UGCCreator #BrandDeals #CreatorEconomy #UGCWork",
    },
    {
        "id": "SHORT-07",
        "format": "Short One-Liner",
        "angle": "Local Video Cabinet & CSV Export",
        "board": "Features Board",
        "caption": (
            f"Organize raw UGC clips locally, export 1-click CSVs, and generate protected contracts & PDF invoices offline at $0/mo: {DOMAIN}"
        ),
        "x_hashtags": "#UGCWork #PaidCollabs #UGCPortfolio",
        "youtube_hashtags": "#UGCWork #CreatorTools #UGCCreator #ContentCreator #PaidCollabs",
    },
    {
        "id": "SHORT-08",
        "format": "Short One-Liner",
        "angle": "Built for Full-Time Creators",
        "board": "Main Launch Flyer Board",
        "caption": (
            f"Built for full-time UGC creators tired of recurring monthly software bills: {DOMAIN}"
        ),
        "x_hashtags": "#CreatorEconomy #UGCTips #CreatorTools",
        "youtube_hashtags": "#UGCCreator #CreatorEconomy #UGCWork #BrandDeals #ContentCreation",
    },
    {
        "id": "MOTION-12",
        "format": "Animated Motion Reel",
        "angle": "Set It Up Once, Pitch Forever",
        "board": "Main Launch Flyer Board",
        "caption": (
            "Set it up once. Pitch forever.\n\n"
            "UGC Command Center Software includes 1-click CSV export for Excel & QuickBooks, complete "
            "EN & ES PDF User Manuals, and our 60-Day Platform Maintenance Guarantee.\n\n"
            f"$599 once. $0/month. Free lifetime updates: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorTools #UGCWork #ContentCreation",
    },
    {
        "id": "MOTION-07",
        "format": "Animated Motion Reel",
        "angle": "Free Offline Bonus Vault Included",
        "board": "Bonus Contract Vault Board",
        "caption": (
            "Included FREE with every UGC Command Center Software lifetime license (Windows 10/11, EN & ES):\n"
            "• Creator Contract Builder\n"
            "• Brand Invoice PDF Export\n"
            "• Offline Red-Flag Scanner\n"
            "• 1-Click Google Calendar & .ics Sync\n\n"
            f"Zero monthly fees forever: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #CreatorTools",
        "youtube_hashtags": "#UGCCreator #CreatorTools #BrandDeals #PaidCollabs #CreatorEconomy",
    },
    {
        "id": "SHORT-09",
        "format": "Short One-Liner",
        "angle": "Never Miss a Casting Call",
        "board": "24/7 Alerts Board",
        "caption": (
            "Never miss a casting call because you checked your email late—automate your deal alerts "
            f"24/7: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #UGCCommunity",
        "youtube_hashtags": "#UGCCreator #UGCJobs #BrandDeals #UGCTips #ContentCreation",
    },
    {
        "id": "SHORT-10",
        "format": "Short One-Liner",
        "angle": "One-Time Lifetime License",
        "board": "Main Launch Flyer Board",
        "caption": (
            f"One-time $599 license + FREE offline Contract & Invoice Vault Bonus ($0/mo forever). Built to land more brand deals: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorEconomy #ContentCreation #UGCJobs",
    },
    {
        "id": "BOOM-07",
        "format": "Motion Boom Clip",
        "angle": "UGC Creator Boom Master Showcase (Green)",
        "board": "UGC Creator Boom Motion Board",
        "caption": (
            "34 pre-loaded agencies, 24/7 Gmail & Telegram alerts, 15x faster pitching, and a FREE offline Contract & Invoice Vault—all inside UGC Command Center Software: "
            f"{DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorEconomy #UGCJobs #ContentCreator",
    },
    {
        "id": "MOTION-08",
        "format": "Animated Motion Reel",
        "angle": "Pitch 15X Faster (Zero Admin Chaos)",
        "board": "Features Board",
        "caption": (
            "How UGC Command Center Software saves hours every morning:\n"
            "1. 24/7 Live Deal Alerts straight to desktop & phone\n"
            "2. One-Click Copy & Go directly into submission forms\n"
            "3. Fast Built-In Tracking with zero messy browser tabs\n\n"
            f"1-click pitching. Zero admin chaos: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #UGCWork #CreatorTools #ContentCreation",
    },
    {
        "id": "MOTION-13",
        "format": "Animated Motion Reel",
        "angle": "Global UGC — Bilingual English & Spanish in 1 Click",
        "board": "Global Bilingual Board",
        "caption": (
            "Switch English & Spanish in 1 click—built for global UGC creators.\n\n"
            "Pitch international brands paying USD rates, manage EN/ES deliverables & manuals, "
            "and access UGC Command Center Software from your phone via Chrome Remote Desktop (free).\n\n"
            f"$599 once. $0/month. Own it forever: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BilingualCreator",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorEconomy #UGCJobs #ContentCreation",
    },
    {
        "id": "MOTION-14",
        "format": "Animated Motion Reel",
        "angle": "5-Step UGC Creator Workflow (Alerts to Paid Invoice)",
        "board": "5-Step Overview Slides Board",
        "caption": (
            "Stop pitching UGC tabs by hand. Here's the complete 5-step workflow inside UGC Command Center Software:\n"
            "1. 24/7 Live Brand Alerts (Windows, Telegram & Gmail)\n"
            "2. Pitch 15X Faster with 1-click bio copy & local video organizer\n"
            "3. Offline Contract Builder, Red-Flag Scanner, PDF Invoices & Google Calendar sync\n"
            "4. Free mobile access from your phone via Chrome Remote Desktop\n\n"
            f"$599 once. $0/month forever: {DOMAIN}"
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #CreatorTools #UGCWorkflow #ContentCreation",
    },
    {
        "id": "VIRAL-01",
        "format": "Faceless Viral Hook",
        "angle": "POV: Stop Refreshing 20 UGC Tabs (24/7 Alerts)",
        "board": "Viral Hook Reels Board",
        "caption": (
            "POV: You stopped refreshing 20 UGC tabs every morning and set up 24/7 brand deal alerts instead.\n\n"
            "Most UGC creators don't lose deals because their videos are bad—they lose them because they saw the casting call 3 hours too late.\n\n"
            "UGC Command Center Software (Windows 10/11) loads 34 vetted platforms, 24/7 Gmail & Telegram phone alerts, local video organizing, and free phone access via Chrome Remote Desktop. $599 once, $0/month forever.\n\n"
            f'Comment "UGC" or check full specs: {DOMAIN}'
        ),
        "x_hashtags": "#UGC #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #BrandDeals #UGCJobs #CreatorEconomy #ContentCreation",
    },
    {
        "id": "VIRAL-02",
        "format": "Faceless Viral Hook",
        "angle": "Still Copy-Pasting Into 20 Tabs? (1-Click Speed)",
        "board": "Viral Hook Reels Board",
        "caption": (
            "If you're still copy-pasting your UGC pitch into 20 different tabs every morning, we need to talk.\n\n"
            "Inside UGC Command Center Software (Windows 10/11):\n"
            "• 34 vetted UGC platforms pre-loaded with pay ranges\n"
            "• Bio + portfolio auto-copied in 1 click (just press Ctrl+V)\n"
            "• Zero ban-risky bots & free lifetime updates\n\n"
            f'Comment "SPEED" or visit: {DOMAIN}'
        ),
        "x_hashtags": "#UGCTips #UGCCreator #CreatorTools",
        "youtube_hashtags": "#UGCCreator #UGCTips #CreatorTools #BrandDeals #UGCWork",
    },
    {
        "id": "VIRAL-03",
        "format": "Faceless Viral Hook",
        "angle": "Unpopular Opinion: Stop Paying $29/Mo For Contracts",
        "board": "Viral Hook Reels Board",
        "caption": (
            "Unpopular opinion: UGC creators shouldn't pay $29/month forever just to write a contract and send an invoice.\n\n"
            "Every license of UGC Command Center Software includes the FREE offline Bonus Vault ($0/month forever):\n"
            "• English & Spanish Contract Builder\n"
            "• Offline Red-Flag Clause Scanner\n"
            "• Brand PDF Invoice Generator + Google Calendar sync\n\n"
            f'Comment "VAULT" or compare specs: {DOMAIN}'
        ),
        "x_hashtags": "#UGC #UGCCreator #CreatorEconomy",
        "youtube_hashtags": "#UGCCreator #CreatorEconomy #CreatorTools #BrandDeals #UGCTips",
    },
    {
        "id": "VIRAL-04",
        "format": "Faceless Viral Hook",
        "angle": "Save-Bait: 3 UGC Contract Traps Before You Sign",
        "board": "Viral Hook Reels Board",
        "caption": (
            "Save this before you sign your next UGC brand deal — watch for these 3 contract traps:\n"
            "1. 'In perpetuity' usage rights with $0 ongoing fee\n"
            "2. AI voice & likeness cloning buried in fine print\n"
            "3. Slow Net-60 or Net-90 payment terms\n\n"
            "Catch all 3 offline in seconds with the FREE Bonus Vault inside UGC Command Center Software (0/70 clean on VirusTotal, owned by Google).\n\n"
            f'Comment "SAFE" or visit: {DOMAIN}'
        ),
        "x_hashtags": "#UGCTips #UGCCreator #BrandDeals",
        "youtube_hashtags": "#UGCCreator #UGCTips #BrandDeals #PaidCollabs #CreatorTools",
    },
    {
        "id": "VIRAL-05",
        "format": "Faceless Viral Hook",
        "angle": "Bilingual EN/ES + Mini UGC Agency Advantage",
        "board": "Viral Hook Reels Board",
        "caption": (
            "Most UGC creators fight over the exact same English briefs—while bilingual English/Spanish & agency deals are wide open.\n\n"
            "UGC Command Center Software (Windows 10/11) lets you switch English & Spanish in 1 click (software, contracts & invoices)—and gives you full freedom to run solo or run your own mini UGC agency from one hub.\n\n"
            f'Comment "AGENCY" or see full specs: {DOMAIN}'
        ),
        "x_hashtags": "#UGC #BilingualCreator #UGCCreator",
        "youtube_hashtags": "#UGCCreator #BilingualCreator #BrandDeals #CreatorEconomy #UGCJobs",
    },
]


def select_item(override_post_id: str = "", now_utc: datetime | None = None, schedule_cron: str = "") -> dict:
    """Pick an item by explicit POST_ID, pinned SCHEDULE_CRON slot, or fallback UTC hour."""
    clean_id = (override_post_id or "").strip().upper()
    if clean_id:
        for item in UGC_ROTATOR_ITEMS:
            if item["id"] == clean_id:
                return item
        raise ValueError(f"Unknown POST_ID '{clean_id}'.")

    dt = now_utc or datetime.now(timezone.utc)
    days_since_epoch = int(dt.timestamp() // 86400)
    hour = dt.hour
    cron = (schedule_cron or "").strip()
    if cron == "17 2 * * *":
        slot = 0
    elif cron == "17 14 * * *":
        slot = 1
        if hour < 10:
            days_since_epoch -= 1
    elif cron == "17 20 * * *":
        slot = 2
        if hour < 12:
            days_since_epoch -= 1
    else:
        slot = 0 if hour < 8 else (1 if hour < 17 else 2)
    ROTATOR_OFFSET = 36  # Calibrated so 2026-12-25 20:17 UTC stays on MOTION-14, then plays VIRAL-01..05 next.
    idx = (days_since_epoch * 3 + slot + ROTATOR_OFFSET) % len(UGC_ROTATOR_ITEMS)
    return UGC_ROTATOR_ITEMS[idx]


def build_multipart_payload(item: dict, mp4_path: Path, now_utc: datetime | None = None) -> tuple[bytes, str, dict]:
    """Assemble RFC-2388 multipart/form-data matching Business Control Panel webhook schema."""
    dt = now_utc or datetime.now(timezone.utc)
    caption = item["caption"]
    full_caption_x = f"{caption}\n\n{item['x_hashtags']}".strip()
    full_caption_youtube = f"{caption}\n\n{item['youtube_hashtags']}".strip()

    payload_meta = {
        "event": "rotator.post",
        "timestamp": dt.isoformat(),
        "entity_id": "entity_1",
        "business_name": BUSINESS_NAME,
        "website_url": WEBSITE_URL,
        "domain": DOMAIN,
        "post_id": item["id"],
        "format": item["format"],
        "hook_angle": item["angle"],
        "recommended_board": item["board"],
        "caption": caption,
        "full_caption_x": full_caption_x,
        "full_caption_youtube": full_caption_youtube,
        "hashtags_x": item["x_hashtags"],
        "hashtags_youtube": item["youtube_hashtags"],
        "has_mp4": True,
    }
    form_data = {k: (json.dumps(v) if isinstance(v, (dict, list)) else str(v)) for k, v in payload_meta.items()}
    form_data["payload_json"] = json.dumps(payload_meta)

    boundary = f"----UgcRotatorBoundary{uuid.uuid4().hex}"
    chunks: list[bytes] = []
    for field_name, field_val in form_data.items():
        chunks.append(f"--{boundary}\r\n".encode("utf-8"))
        chunks.append(f'Content-Disposition: form-data; name="{field_name}"\r\n\r\n'.encode("utf-8"))
        chunks.append(f"{field_val}\r\n".encode("utf-8"))

    mp4_bytes = mp4_path.read_bytes()
    chunks.append(f"--{boundary}\r\n".encode("utf-8"))
    chunks.append(
        f'Content-Disposition: form-data; name="mp4_file"; filename="{mp4_path.name}"\r\n'.encode("utf-8")
    )
    chunks.append(b"Content-Type: video/mp4\r\n\r\n")
    chunks.append(mp4_bytes)
    chunks.append(b"\r\n")
    chunks.append(f"--{boundary}--\r\n".encode("utf-8"))

    body = b"".join(chunks)
    content_type = f"multipart/form-data; boundary={boundary}"
    return body, content_type, payload_meta


def main() -> int:
    dry_run = "--dry-run" in sys.argv
    if dry_run:
        for item in UGC_ROTATOR_ITEMS:
            clip = CLIPS_DIR / f"{item['id']}.mp4"
            if not clip.exists() or clip.stat().st_size < 1000:
                raise FileNotFoundError(f"Missing or invalid MP4 clip: {clip}")
            body, content_type, meta = build_multipart_payload(item, clip)
            assert meta["event"] == "rotator.post"
            assert "{" not in meta["caption"] and "}" not in meta["caption"], f"Unformatted brace in {item['id']}"
            assert DOMAIN in meta["caption"], f"Missing domain in {item['id']}"
            assert b'name="mp4_file"' in body
            assert f'filename="{item["id"]}.mp4"'.encode("utf-8") in body
            assert content_type.startswith("multipart/form-data; boundary=")
        delayed_dt = datetime(2026, 12, 18, 18, 30, tzinfo=timezone.utc)
        pinned_ids = {
            select_item("", delayed_dt, schedule_cron=c)["id"]
            for c in ("17 2 * * *", "17 14 * * *", "17 20 * * *")
        }
        assert len(pinned_ids) == 3, f"Expected 3 distinct pinned clips, got {pinned_ids}"
        print(f"[DRY RUN OK] Verified all {len(UGC_ROTATOR_ITEMS)} clips & multipart payloads.")
        print(f"[DRY RUN OK] Delayed same-hour slot pinning -> {sorted(pinned_ids)}")
        return 0

    webhook_url = (os.environ.get("MAKE_ROTATOR_WEBHOOK_URL") or "").strip()
    if not webhook_url.startswith(("http://", "https://")):
        print(
            "ERROR: MAKE_ROTATOR_WEBHOOK_URL secret is not set. Add it under GitHub Repo Settings -> Secrets and variables -> Actions.",
            file=sys.stderr,
        )
        return 1

    item = select_item(os.environ.get("POST_ID", ""), schedule_cron=os.environ.get("SCHEDULE_CRON", ""))
    clip_path = CLIPS_DIR / f"{item['id']}.mp4"
    if not clip_path.exists():
        print(f"ERROR: Clip file not found: {clip_path}", file=sys.stderr)
        return 1

    body, content_type, meta = build_multipart_payload(item, clip_path)
    req = urllib.request.Request(
        webhook_url,
        data=body,
        headers={
            "Content-Type": content_type,
            "User-Agent": "UgcCommandCenterSoftware-CloudRotator/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            resp_body = resp.read().decode("utf-8", errors="replace")[:300]
            print(f"[OK] Dispatched {meta['post_id']} ({meta['hook_angle']}) -> HTTP {resp.status}: {resp_body}")
            return 0 if 200 <= resp.status < 300 else 1
    except urllib.error.HTTPError as exc:
        print(f"[ERROR] Make webhook returned HTTP {exc.code}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"[ERROR] Failed dispatching to Make webhook: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
