# Security Rules

Apply these **on the very first write** — do not leave security or secret handling as a follow-up refactor.

## 1. Environment Variables & Secrets (Strict)

- **NEVER hardcode** API keys, tokens, passwords, webhook secrets, DB URLs, or private keys in source code, config files, or tests.
- **Always read from environment variables** so the exact same code works both locally and in production:
  - **Local development**: load from `.env` (or `.dev.vars` for Cloudflare Wrangler).
  - **Production / Deployment**: read from the hosting provider's environment variables / secrets dashboard (e.g., Cloudflare Workers/Pages `env` bindings, Vercel/Netlify/Render env vars, Docker/CI secrets).
- **Cloudflare / Serverless pattern**: pass the runtime `env` binding explicitly (e.g. `env.API_KEY`), with a clean helper if supporting both Node (`process.env.API_KEY`) and edge runtimes.
- **Fail loudly if missing**: validate required env vars at startup/entrypoint and throw a clear error naming the missing variable (never print its value and never fall back to a hardcoded secret).
- **Keep `.env.example` updated**: list every required variable name with placeholder values only (e.g. `API_KEY=your_api_key_here`). Never commit `.env`, `.env.*`, or `.dev.vars`.
- **Never expose server secrets to the browser**: only explicitly public prefixes (`NEXT_PUBLIC_`, `VITE_`, `PUBLIC_`) may reach client bundles — never put private keys there.

## 2. Authentication & Authorization

- Enforce authentication and authorization checks **server-side** on every protected route/action (never rely on UI hiding alone).
- Verify ownership/tenant scope on every read, update, and delete (prevent IDOR).
- Hash passwords with a modern adaptive algorithm (`bcrypt`, `argon2`, or `scrypt`). Never store plaintext or MD5/SHA-1 hashes.
- Use secure, HttpOnly, SameSite cookies or short-lived signed tokens; apply rate limiting on login, signup, and password-reset endpoints.
- Follow **least privilege** for API keys, DB users, IAM roles, and service accounts.

## 3. Input Validation & Injection Protection

- Validate all external input (request bodies, query params, headers, webhooks, file uploads, API responses) using allowlists and strict schemas.
- **SQL / NoSQL**: always use parameterized queries or ORM bindings — never string concatenation.
- **XSS**: escape/sanitize untrusted HTML; avoid `dangerouslySetInnerHTML`, `innerHTML`, or raw HTML interpolation.
- **Command injection**: avoid shell execution when native APIs exist; pass argument arrays instead of interpolated shell strings.
- **SSRF**: validate/allowlist outbound URLs when fetching user-supplied URLs; block internal/loopback/metadata IPs.
- **Path traversal**: join paths with standard path helpers and verify the resolved path stays inside the intended base directory.
- **CSRF**: protect state-changing cookie-based endpoints with CSRF tokens / SameSite cookies.

## 4. Transport, Headers & CORS

- Enforce HTTPS in production; set `Secure`, `HttpOnly`, and `SameSite` flags on cookies.
- Configure strict CORS allowlists — never use `*` with credentials.
- Set sensible security headers (`Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options` / `frame-ancestors`, HSTS in production).

## 5. Error Handling & Logging

- **Never log** secrets, API keys, tokens, passwords, or raw payment/PII fields.
- Return clean, generic error messages to clients — never leak stack traces, SQL errors, file paths, or internal config.
- Verify webhook signatures using constant-time comparison before processing payloads.

## 6. Dependencies & Files

- Validate uploaded file types, extensions, and max sizes; never execute uploaded files.
- Keep dependencies minimal and up to date; avoid unmaintained packages and verify before installing.
- Commit lockfiles; never run remote scripts via `curl | bash` or `wget | sh`.
