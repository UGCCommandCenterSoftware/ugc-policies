// UGC Command Center Software - shared site script (homepage and guide pages)
// Copyright (c) 2026 Ben Royal. All rights reserved.
//
// >>> PASTE YOUR ETSY LISTING LINK BETWEEN THE QUOTES BELOW once it is live. <<<
// Every "Order on Etsy" button on the site (and in the Microsoft popup) uses this one link.
var ETSY_URL = "https://benroyalsoftware.etsy.com";

(function () {
  // Load GA4 on guide/subpages that don't include gtag.js directly in <head> (never double-fires)
  if (typeof window.gtag !== "function") {
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", "G-0245T4QS6Z");
    var gaScript = document.createElement("script");
    gaScript.async = true;
    gaScript.src = "https://www.googletagmanager.com/gtag/js?id=G-0245T4QS6Z";
    document.head.appendChild(gaScript);
  }

  function trackEvent(name, params) {
    if (typeof window.gtag !== "function") return;
    var payload = { transport_type: "beacon", page_path: window.location.pathname };
    if (params) {
      for (var k in params) {
        if (Object.prototype.hasOwnProperty.call(params, k)) payload[k] = params[k];
      }
    }
    window.gtag("event", name, payload);
  }

  function ready(fn) {
    if (document.readyState !== "loading") fn();
    else document.addEventListener("DOMContentLoaded", fn);
  }

  ready(function () {
    var etsyLinks = document.querySelectorAll("a.js-etsy");
    for (var i = 0; i < etsyLinks.length; i++) etsyLinks[i].href = ETSY_URL;

    var dlg = null;
    function buildDialog() {
      dlg = document.createElement("dialog");
      dlg.className = "ms-modal";
      dlg.setAttribute("aria-labelledby", "ms-modal-title");
      dlg.innerHTML =
        '<h2 id="ms-modal-title">Coming Soon to Microsoft Store</h2>' +
        "<p>UGC Command Center Software is still pending approval on the Microsoft Store. It's coming soon! " +
        "You can order it right now on Etsy and get started today.</p>" +
        '<div class="ms-modal-actions">' +
        '<a class="btn btn-etsy js-etsy" target="_blank" rel="noopener">Order on Etsy Now</a>' +
        '<button type="button" class="btn btn-close">Close</button>' +
        "</div>";
      dlg.querySelector("a.js-etsy").href = ETSY_URL;
      dlg.querySelector(".btn-close").addEventListener("click", function () { dlg.close(); });
      // Clicking the dark area outside the box also closes it.
      dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
      document.body.appendChild(dlg);
    }

    function openDialog() {
      trackEvent("ms_store_interest", { button_location: "page_cta" });
      if (!dlg) buildDialog();
      if (typeof dlg.showModal === "function") dlg.showModal();
      else window.alert("Coming Soon to Microsoft Store\n\nUGC Command Center Software is still pending approval on the Microsoft Store. It's coming soon! You can order it right now on Etsy and get started today.");
    }

    var msButtons = document.querySelectorAll(".js-ms-store");
    for (var j = 0; j < msButtons.length; j++) {
      msButtons[j].addEventListener("click", function (e) { e.preventDefault(); openDialog(); });
    }

    var RECOVERY_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLScMZ_EkTToVUp3E1d755nkZRnu2rKm-QLDfes18FAcq-Sqmow/viewform";
    var recDlg = null;
    function buildRecoveryDialog() {
      recDlg = document.createElement("dialog");
      recDlg.className = "ms-modal";
      recDlg.setAttribute("aria-labelledby", "rec-modal-title");
      recDlg.innerHTML =
        '<h2 id="rec-modal-title">License Key Recovery &amp; PC Transfer</h2>' +
        "<p><strong>Lost Key:</strong> Enter the email address you used to claim your key and your Etsy Order Number in our automated form. Once verified, your existing license key is re-sent automatically within seconds.</p>" +
        '<p style="margin-top:12px"><strong>Moving to a New Computer:</strong> Because each KeyAuth license is locked to one Windows PC (HWID), select the New PC (HWID) Reset option in the form—your purchase is verified and routed straight to support for a free hardware reset so you can activate on your replacement PC.</p>' +
        '<div class="ms-modal-actions">' +
        '<a class="btn btn-etsy" href="' + RECOVERY_FORM_URL + '" target="_blank" rel="noopener noreferrer">Open License Recovery &amp; PC Transfer Form</a>' +
        '<button type="button" class="btn btn-close">Close</button>' +
        "</div>" +
        '<p style="margin-top:14px;font-size:14px;color:#64748b">Need extra help? Email <a href="mailto:support@ugccommandcentersoftware.com?subject=License%20Key%20Recovery%20%2F%20New%20PC%20Reset%20Request">support@ugccommandcentersoftware.com</a> with your Etsy Order Number.</p>';
      recDlg.querySelector(".btn-close").addEventListener("click", function () { recDlg.close(); });
      recDlg.addEventListener("click", function (e) { if (e.target === recDlg) recDlg.close(); });
      document.body.appendChild(recDlg);
    }

    function openRecoveryDialog() {
      if (!recDlg) buildRecoveryDialog();
      if (typeof recDlg.showModal === "function") recDlg.showModal();
      else window.open(RECOVERY_FORM_URL, "_blank", "noopener");
    }

    var recLinks = document.querySelectorAll(".js-license-recovery");
    for (var k = 0; k < recLinks.length; k++) {
      recLinks[k].addEventListener("click", function (e) { e.preventDefault(); openRecoveryDialog(); });
    }

    // GA4 custom conversion & engagement events (delegated so modal buttons are tracked too)
    document.addEventListener("click", function (e) {
      var target = e.target;
      if (!target || !target.closest) return;

      var recBtn = target.closest(".js-license-recovery");
      if (recBtn) {
        trackEvent("verification_link_click", { resource: "license_recovery" });
        return;
      }

      var link = target.closest("a[href]");
      if (!link) return;

      var rawHref = link.getAttribute("href") || "";
      var href = link.href || rawHref;
      var text = (link.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80);
      var isSocialPill = !!link.closest(".social-pill");
      var insideModal = !!link.closest("dialog.ms-modal");

      if (isSocialPill) {
        trackEvent("social_link_click", { platform: text, link_url: href });
      }

      if (link.classList.contains("js-etsy") || href.indexOf("etsy.com") !== -1) {
        trackEvent("etsy_buy_click", {
          button_text: text,
          button_location: insideModal ? "ms_store_modal" : (isSocialPill ? "social_banner" : "page_cta"),
          link_url: href
        });
      }

      if (rawHref.indexOf("specifications.html") !== -1 || rawHref.indexOf("#quick-overview") !== -1) {
        trackEvent("specs_page_click", { target: rawHref, button_text: text });
      }

      if (href.indexOf("coursera.org") !== -1) {
        trackEvent("verification_link_click", { resource: "coursera", link_url: href });
      } else if (href.indexOf("virustotal.com") !== -1) {
        trackEvent("verification_link_click", { resource: "virustotal", link_url: href });
      }
    });

    // Maximum Shield: block right-click, image/video drag, copy/cut, and save/source shortcuts outside form inputs
    (function initCopyShield() {
      var shieldToast = null;
      var shieldTimer = null;

      function isEditable(el) {
        if (!el) return false;
        var tag = el.tagName ? el.tagName.toUpperCase() : "";
        return tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || el.isContentEditable === true;
      }

      function showShieldNotice() {
        if (!shieldToast) {
          shieldToast = document.createElement("div");
          shieldToast.className = "copy-shield-toast";
          shieldToast.setAttribute("role", "status");
          shieldToast.setAttribute("aria-live", "polite");
          shieldToast.textContent = "\u00A9 2026 Ben Royal \u2014 UGC Command Center Software. Content protected.";
          document.body.appendChild(shieldToast);
        }
        shieldToast.classList.add("show");
        if (shieldTimer) clearTimeout(shieldTimer);
        shieldTimer = setTimeout(function () {
          shieldToast.classList.remove("show");
        }, 2200);
      }

      var mediaImgs = document.querySelectorAll("img");
      for (var m = 0; m < mediaImgs.length; m++) {
        mediaImgs[m].setAttribute("draggable", "false");
      }
      var mediaVids = document.querySelectorAll("video");
      for (var v = 0; v < mediaVids.length; v++) {
        mediaVids[v].setAttribute("draggable", "false");
        mediaVids[v].setAttribute("controlsList", "nodownload");
        mediaVids[v].disablePictureInPicture = true;
      }

      document.addEventListener("contextmenu", function (e) {
        if (isEditable(e.target)) return;
        e.preventDefault();
        showShieldNotice();
      });

      document.addEventListener("dragstart", function (e) {
        var t = e.target;
        var tag = t && t.tagName ? t.tagName.toUpperCase() : "";
        if (tag === "IMG" || tag === "VIDEO" || (t && t.closest && t.closest(".shot-trigger"))) {
          e.preventDefault();
        }
      });

      document.addEventListener("copy", function (e) {
        if (isEditable(e.target)) return;
        e.preventDefault();
        showShieldNotice();
      });

      document.addEventListener("cut", function (e) {
        if (isEditable(e.target)) return;
        e.preventDefault();
        showShieldNotice();
      });

      document.addEventListener("keydown", function (e) {
        if (isEditable(e.target)) return;
        var key = (e.key || "").toLowerCase();
        var mod = e.ctrlKey || e.metaKey;
        if (key === "f12") {
          e.preventDefault();
          showShieldNotice();
          return;
        }
        if (mod && e.shiftKey && (key === "i" || key === "j" || key === "c")) {
          e.preventDefault();
          showShieldNotice();
          return;
        }
        if (mod && (key === "c" || key === "x" || key === "s" || key === "u" || key === "a" || key === "p")) {
          e.preventDefault();
          showShieldNotice();
        }
      });
    })();
  });
})();
