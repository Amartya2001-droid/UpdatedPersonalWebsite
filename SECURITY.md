# Deployment checks

This is a static portfolio. Web3Forms access keys are **public routing identifiers**, not private API credentials. Keep genuine secrets out of frontend files and Git history.

- Activate and require hCaptcha in the Web3Forms dashboard before deploying this branch; the new provider widget alone is not proof of server enforcement. Verify on a staging origin using a test enquiry and a failed CAPTCHA; do not use real personal information. If available, restrict submissions to the intended production domain.
- Inputs have browser constraints for usability; treat all values as untrusted. Verify the provider's server-side validation and abuse controls separately.
- Netlify's `_headers` applies a small enforcing CSP plus a broader report-only policy. The report-only policy is intentionally staged; validate analytics, animation, form CAPTCHA, images and fonts in a staging deploy, then tighten it. Do not assume these headers are applied by non-Netlify hosts.
- Never put private API keys in JavaScript. Run secret scanning over all branches/history before publishing.

Run local static checks: `python test_security.py`. These tests do not contact third parties.
