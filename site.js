// UGC Command Center Software - shared site script (homepage and guide pages)
// Copyright (c) 2026 Ben Royal. All rights reserved.
//
// >>> PASTE YOUR ETSY LISTING LINK BETWEEN THE QUOTES BELOW once it is live. <<<
// Every "Order on Etsy" button on the site (and in the Microsoft popup) uses this one link.
var ETSY_URL = "https://benroyalsoftware.etsy.com";

(function () {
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
        "<p>The UGC Command Center is still pending approval on the Microsoft Store. It's coming soon! " +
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
      if (!dlg) buildDialog();
      if (typeof dlg.showModal === "function") dlg.showModal();
      else window.alert("Coming Soon to Microsoft Store\n\nThe UGC Command Center is still pending approval on the Microsoft Store. It's coming soon! You can order it right now on Etsy and get started today.");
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
  });
})();
