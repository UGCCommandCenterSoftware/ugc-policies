UGC GUIDES BUILDER: HOW TO USE
==============================
This makes 8 real guides for UGC creators, plus a guides index, a sitemap, an RSS feed and an IndexNow key file.
The "guides" folder in here is already built. You can upload it as it is.

THE FAST WAY (no Python needed)
 1. Open FileZilla and connect to your website host.
 2. Upload the whole "guides" folder into the top folder of your website (often called public_html).
 3. Open https://ugccommandcentersoftware.com/guides/index.html in your browser and click through every guide.

THE WAY THAT LETS YOU CHANGE THINGS (Python)
 1. Open ugc_site_builder.py in Notepad. Edit the SETTINGS block near the top:
      BASE_URL     your website address (already set)
      STORE_URL    your Microsoft Store link, once your app is live
      POLICY_BASE  your GitHub Pages address, for example https://yourname.github.io/ugc-policies
 2. In a terminal in this folder, run:   python ugc_site_builder.py
 3. Upload the "guides" folder again.
 Keep the hidden file  .indexnow_key  in this folder. It keeps your IndexNow key the same each time you rebuild.

OPTIONAL: UPLOAD WITHOUT FILEZILLA (FTPS)
 Never type your password inside the script. In a PowerShell window in this folder, run these lines one at a time:
      $env:UGC_FTP_HOST="ftp.yourhost.com"
      $env:UGC_FTP_USER="your-ftp-username"
      $env:UGC_FTP_PASS="your-ftp-password"
      $env:UGC_FTP_DIR="/public_html"
      python ugc_site_builder.py --upload
 (Your host must allow FTPS. Check your host's help page for the right server name.)

AFTER THE FILES ARE UPLOADED
 1. Google Search Console: add your website, verify it, then Sitemaps > add
      https://ugccommandcentersoftware.com/guides/sitemap.xml
 2. Bing Webmaster Tools: do the same (you can import your site from Search Console).
 3. Optional: run  python ugc_site_builder.py --ping  . This tells Bing and other IndexNow engines about the pages.
    Google does not use IndexNow, so submit the sitemap to Google as in step 1.
    (Use  --ping --dry-run  to see what it would send without sending anything.)
 4. Link to /guides/ from your home page, your GitHub pages, your resume and LinkedIn. Links from other sites help most.
 5. When your Store page is live, paste the link into STORE_URL, rebuild, and upload again.

HOW THIS DIFFERS FROM THE FIRST SCRIPT YOU SHOWED ME
 - Eight different guides that each say something useful, not 45 copies of one template. Google treats mass copies as spam.
 - Every statement matches what your software really does. No enterprise or income claims.
 - The sitemap, RSS feed and index only list pages that exist.
 - No fake "pings". IndexNow is real and only runs when you ask for it.
 - No password inside the script.

ADDING MORE GUIDES LATER
 Copy one block in the ARTICLES list, change the slug, title, description and text, and rebuild. Write each one for a real reader.
 Skip "how much do UGC creators make" topics unless you are ready to back every number with a source.
