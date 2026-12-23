/* CompanyCard — password reset page. Without a link: ask for the email.
   With a link (window.CC_RESET, read and cleared in reset.html): choose a new password. */
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var hash = /^[A-Za-z0-9_-]{20,200}$/.test(window.CC_RESET || "") ? window.CC_RESET : "", busy = false;
  function err(m) { $("err").textContent = m; $("err").style.display = m ? "block" : "none"; }
  function done(title, text) { $("title").textContent = title; $("sub").textContent = text; $("email-f").hidden = $("pass-f").hidden = $("go").hidden = true; err(""); }
  function ask() {
    hash = ""; $("title").textContent = "Reset your password"; $("sub").textContent = "Type your account email. We send a link for choosing a new password.";
    $("email-f").hidden = false; $("pass-f").hidden = true; $("go").textContent = "Send the link";
  }
  if (!CCAuth.canReset()) { done("Password reset isn't available yet", "Write to hello@company-card.com from your account email and we'll help you get back in."); return; }
  if (hash) {
    $("title").textContent = "Choose a new password"; $("sub").textContent = "You'll be signed in here and signed out on every other device.";
    $("email-f").hidden = true; $("pass-f").hidden = false; $("go").textContent = "Save the new password"; $("pass").focus();
  } else if (window.CC_RESET) err("This link is broken. Ask for a new one.");

  $("f").addEventListener("submit", function (e) {
    e.preventDefault(); if (busy) return; err("");
    var label = $("go").textContent, p;
    if (hash) {
      var pass = $("pass").value;
      if (pass.length < 8) return err("The password needs 8 characters or more.");
      p = CCAuth.finishReset(hash, pass).then(function (r) {
        if (!r.error) { $("pass").value = ""; return CCAuth.init().then(function (prof) { location.replace(CCAuth.homeFor(prof ? prof.role : "employee")); }); }
        if (r.error.stage === "link" && (r.error.status >= 400 && r.error.status < 500 && r.error.status !== 429)) { ask(); label = "Send the link"; return err("This link has expired or was already used. Ask for a new one."); }
        err(/different from the old/i.test(r.error.message || "") ? "That is your current password. Choose a different one." : r.error.status >= 400 && r.error.status < 500 && r.error.stage !== "link" ? r.error.message : "We couldn't reach the server. Try again in a moment.");
      });
    } else {
      var email = $("email").value.trim();
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return err("Type your account email.");
      p = CCAuth.requestReset(email).then(function (r) {
        /* the same answer whether or not the account exists */
        if (!r.error) return done("Check your inbox", "If " + email + " has a CompanyCard account, a link is on its way. It works for one hour. Check spam too.");
        err(r.error.status === 429 ? "A link was just requested. Wait a minute and try again." : "We couldn't send the email. Try again in a moment.");
      });
    }
    busy = true; $("go").disabled = true; $("go").textContent = "One moment\u2026";
    p.catch(function () { err("We couldn't reach the server. Try again in a moment."); })
      .then(function () { busy = false; $("go").disabled = false; $("go").textContent = label; });
  });
})();
