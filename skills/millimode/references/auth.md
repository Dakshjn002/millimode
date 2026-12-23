# Millimode: sign up, log in and accounts for a million people

Prefer a proven auth library or service (Better Auth, Auth.js, Clerk,
Supabase Auth, Firebase Auth, Django/Rails/Laravel built-ins) over writing
your own. Then check it does all of this.

## Sign up

- Email compared case-insensitively and trimmed; store a normalized copy.
  Do not reject `+` addresses or long new top-level domains.
- Verify the email before the account can send anything or spend anything.
- Names: one "full name" field, any script, any length up to a sane limit.
  Do not require first and last name; many people have one name.
- Phone numbers stored in E.164 (`+919876543210`) with a country picker
  that defaults from the user's locale, not from yours.
- Password: at least 8 characters, no upper limit under 64, no forced
  symbol rules, checked against known-breached passwords if you can.
  `autocomplete="new-password"` so password managers work.
- Bot protection on the form (Turnstile, hCaptcha or similar) once sign-ups
  are open to the public.
- Terms and privacy consent recorded with a timestamp where law needs it.
- One free trial per person: tie it to the verified email or phone, not
  only to the account.

## Log in

- Hash passwords with argon2id or bcrypt. Never store or log them.
- Same message for "no such account" and "wrong password", so nobody can
  test which emails are registered.
- Rate-limit by IP and by account (for example 5 tries in 15 minutes, then
  slow down). Never lock an account forever: that lets anyone lock anyone out.
- Offer "Sign in with Google" (and Apple, for iPhone apps) because many
  people never want another password. Link it to an existing account only
  through a verified email.
- Two-factor (authenticator app or passkey) available, and required for admins.
- `autocomplete="username"` and `"current-password"` on the fields.

## Sessions

- Session id in an `HttpOnly`, `Secure`, `SameSite=Lax` cookie. Not in
  localStorage.
- Rotate the session id at login and on privilege change.
- Expire idle sessions; let the user see and sign out of other devices.
- Log out invalidates the session on the server, not only in the browser.
- Protect state-changing requests from CSRF (SameSite cookies plus a token
  or Origin check).

## Password reset and magic links

- Token random, single-use, expiring (15 to 60 minutes), stored hashed.
- Same response whether or not the email exists.
- After a reset: sign out other sessions and email the user that it happened.
- Rate-limit the send so nobody can flood someone's inbox.

## Roles and permissions

- Check permission on the server for every request, by the session's
  user, never by an id the browser sends.
- Least privilege by default: a new member can use, not administer.
- The last owner of an organization cannot remove themselves.
- Admin actions logged with who, what and when.

## Account lifecycle

- "Delete my account" really deletes or anonymizes personal data
  (GDPR, India DPDP, CCPA), with a short grace period if you want undo.
- "Export my data" for the same laws.
- Email change verified at the new address and announced at the old one.
- Children: if under-13s (or under-16 in some countries) may sign up,
  that needs parental consent. Usually: set a minimum age and ask for it.

## Auth emails at a million users

Verification and reset mail is time-critical. Use a transactional email
service with its own domain, SPF, DKIM and DMARC set, and know its daily
limit. A million sign-ups means a million emails; check the plan covers it
before launch, and tell the person if it does not.
