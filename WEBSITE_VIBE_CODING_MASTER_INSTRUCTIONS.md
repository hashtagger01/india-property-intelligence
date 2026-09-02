# WEBSITE VIBE-CODING MASTER INSTRUCTIONS

## Purpose

This file is a **project-independent instruction set for AI coding
agents** working on a website.

It is designed to work with different coding agents, including Claude,
Codex, Antigravity, Cursor, and similar tools.

The agent MUST treat this document as a set of **conditional engineering
rules**, not as a checklist where every item must be implemented.

The central rule is:

> **Only implement a feature, technology, security control, page,
> dependency, or infrastructure component when it is applicable to the
> actual website.**

Do not add unnecessary functionality merely because it appears in this
document.

------------------------------------------------------------------------

# 1. FIRST: UNDERSTAND THE PROJECT

Before writing or modifying code:

1.  Inspect the existing repository.
2.  Identify the framework and build system.
3.  Identify whether the project is:
    -   static website
    -   marketing website
    -   portfolio
    -   blog/content site
    -   documentation site
    -   e-commerce site
    -   web application
    -   SaaS application
    -   local-business website
    -   AI-powered web application
    -   other
4.  Identify the pages and major user flows.
5.  Identify whether the website has:
    -   authentication
    -   forms
    -   payments
    -   user accounts
    -   file uploads
    -   dynamic data
    -   APIs
    -   databases
    -   AI functionality
    -   location/local-business functionality
    -   analytics
    -   cookies or tracking
6.  Inspect the current implementation before deciding what needs to be
    built.
7.  Preserve existing functionality unless a change is required.

## Do not assume requirements.

If a feature is not required by the project, do not implement it.

------------------------------------------------------------------------

# 2. APPLICABILITY SYSTEM

For every requirement in this file, classify it as one of:

-   **REQUIRED** --- clearly necessary for this project.
-   **RECOMMENDED** --- useful and appropriate, but not mandatory.
-   **OPTIONAL** --- potentially useful depending on the project.
-   **NOT APPLICABLE** --- do not implement it.

The agent should make this determination from the actual project.

## Critical rule

If the website has no login/account system:

-   Do NOT create a login page.
-   Do NOT add password-reset functionality.
-   Do NOT add authentication middleware.
-   Do NOT add session management.
-   Do NOT add password-reset rate limiting.
-   Do NOT add account lockout logic.

If the website has no payments:

-   Do NOT create payment infrastructure.
-   Do NOT create payment webhooks.
-   Do NOT add server-side pricing logic solely for payments.

If the website has no file uploads:

-   Do NOT add upload validation systems.

If the website has no AI functionality:

-   Do NOT add prompt-injection protection or AI usage limits.

If the website has no user-generated content:

-   Do NOT add unnecessary content sanitization systems solely for
    hypothetical attacks.

If the website has no local physical business:

-   Do NOT add maps, directions, or local-business schema merely because
    this document mentions them.

If the website does not use cookies or tracking that require consent:

-   Do NOT add a cookie banner simply because it appears in a generic
    checklist.

------------------------------------------------------------------------

# 3. WEBSITE STRUCTURE AND UX

## 3.1 Required page states

Where applicable, implement:

-   Custom 404 page.
-   Loading states.
-   Empty states.
-   Error states.
-   Form validation/error states.
-   Success states.
-   Thank-you page when a form or conversion flow requires one.

Do not create pages that have no meaningful purpose.

## 3.2 Responsive design

The website MUST work across:

-   mobile
-   tablet
-   desktop

Test major breakpoints rather than assuming desktop CSS will
automatically work on mobile.

## 3.3 Calls to action

For marketing/conversion-oriented websites:

-   Ensure the primary CTA is visible above the fold when appropriate.
-   Make important CTAs usable on mobile.
-   Consider a sticky mobile CTA when it improves conversion and does
    not obstruct content.

Do not add aggressive CTAs to websites where they are inappropriate.

## 3.4 Navigation

Ensure:

-   navigation is understandable
-   important pages are reachable
-   internal links work
-   links do not lead to dead routes
-   navigation works on mobile

Use breadcrumbs when the website has a hierarchical structure where they
improve navigation.

------------------------------------------------------------------------

# 4. SEO

SEO requirements apply primarily to public/indexable web pages.

## 4.1 Page titles

Every important indexable page should have a unique, descriptive
`<title>`.

Never give every page the same title.

## 4.2 Meta descriptions

Important indexable pages should have appropriate meta descriptions.

Do not generate meaningless or duplicated descriptions.

## 4.3 Canonical URLs

Use canonical URLs where duplicate or equivalent URLs could exist.

Do not blindly add incorrect canonical URLs.

## 4.4 Heading structure

Use semantic heading hierarchy:

-   one clear primary page heading where appropriate
-   logical H2/H3 structure
-   headings should describe actual content

Do not manipulate heading tags purely for visual styling.

## 4.5 Robots.txt

Provide an appropriate `robots.txt` for an indexable public website.

Do not accidentally block:

-   important pages
-   CSS
-   JavaScript
-   required assets
-   legitimate search crawlers

Do not blindly block AI/search crawlers. Crawler policy should reflect
the website owner's actual requirements.

## 4.6 Sitemap

For multi-page/indexable websites, create an appropriate `sitemap.xml`.

Do not create a sitemap containing:

-   nonexistent URLs
-   private pages
-   irrelevant URLs
-   duplicate URLs

## 4.7 Open Graph / social sharing

For websites expected to be shared socially:

-   configure appropriate Open Graph metadata
-   provide an appropriate `og:image`
-   provide useful social titles/descriptions

Where relevant, support other social metadata such as Twitter/X cards.

## 4.8 Structured data

Use structured data when it genuinely describes the content.

Examples:

-   Organization
-   Person
-   Article
-   Product
-   FAQ
-   LocalBusiness
-   BreadcrumbList
-   Event

Do NOT add fake, misleading, or irrelevant structured data.

## 4.9 Language

Set the correct HTML language attribute, for example:

``` html
<html lang="en">
```

Use the actual primary language of the page/site.

## 4.10 Alt text

Images that communicate information should have meaningful alternative
text.

Decorative images should be handled appropriately rather than receiving
useless alt text.

Do not use keyword-stuffed alt text.

## 4.11 Favicon

Provide an appropriate favicon and relevant icon metadata where
applicable.

------------------------------------------------------------------------

# 5. ACCESSIBILITY

The website should follow practical accessibility principles.

Check:

-   semantic HTML
-   keyboard navigation
-   visible focus states
-   sufficient color contrast
-   meaningful button/link labels
-   form labels
-   accessible error messages
-   image alternative text
-   appropriate ARIA only when necessary
-   mobile usability

Do not add unnecessary ARIA when native HTML already provides the
correct semantics.

------------------------------------------------------------------------

# 6. PERFORMANCE

The website should be optimized without premature overengineering.

Check:

-   image compression
-   appropriate image formats
-   responsive images where useful
-   lazy loading where appropriate
-   unnecessary JavaScript
-   unnecessary dependencies
-   CSS size
-   JavaScript bundle size
-   font loading
-   render-blocking resources
-   caching where appropriate

Avoid:

-   massive JavaScript bundles
-   unnecessary client-side libraries
-   loading large assets that are not needed
-   excessive animation
-   unnecessary dependencies

Do not optimize blindly. Measure first when possible.

------------------------------------------------------------------------

# 7. FORMS

If the website contains forms, implement:

-   clear labels
-   client-side validation for usability
-   server-side validation where a backend exists
-   loading/submission state
-   success state
-   useful error state
-   protection against spam/abuse when appropriate

Never trust client-side validation as the security boundary.

If there are no forms, ignore this entire section.

------------------------------------------------------------------------

# 8. AUTHENTICATION AND ACCOUNTS

ONLY apply this section if the website actually has user accounts.

When authentication exists, evaluate:

-   secure session handling
-   secure cookies
-   session invalidation after sensitive account changes
-   password-reset links with expiration
-   rate limiting for authentication-related endpoints
-   protection against user enumeration
-   account lockout or progressive protection where appropriate
-   authorization and role checks
-   least-privilege access
-   CSRF protection where applicable

Do not implement authentication merely because a generic production
checklist mentions it.

------------------------------------------------------------------------

# 9. FILE UPLOADS

ONLY apply this section if users can upload files.

Implement appropriate:

-   file type allowlisting
-   file size limits
-   server-side validation
-   filename/path safety
-   storage isolation
-   malware/security scanning where justified
-   access control

Never trust the file extension supplied by the client.

If there are no uploads, ignore this section.

------------------------------------------------------------------------

# 10. PAYMENTS

ONLY apply this section if the website processes payments.

Requirements include:

-   verify payment webhooks
-   never trust client-provided payment status
-   determine prices server-side
-   validate product/plan identifiers server-side
-   protect payment endpoints
-   make webhook processing idempotent
-   securely handle payment-provider secrets
-   record payment state consistently

Never treat a frontend value such as `price=1` as authoritative.

------------------------------------------------------------------------

# 11. API AND BACKEND SECURITY

ONLY apply relevant controls when a backend/API exists.

Consider:

-   authentication
-   authorization
-   input validation
-   output validation where appropriate
-   request size limits
-   rate limiting
-   CORS restrictions
-   secure headers
-   secure cookies
-   CSRF protection where applicable
-   database least privilege
-   protection against injection
-   safe error responses
-   secret management

## CORS

Do not use:

``` text
Access-Control-Allow-Origin: *
```

by default for authenticated/private APIs.

Configure allowed origins according to the actual application.

## Request limits

Limit request sizes where endpoints accept user-controlled data.

## Error messages

Do not expose:

-   secrets
-   credentials
-   internal stack traces
-   database credentials
-   sensitive infrastructure details

in production responses.

------------------------------------------------------------------------

# 12. AI-SPECIFIC SECURITY

ONLY apply this section if the website actually uses an AI/LLM system.

Consider:

-   prompt-injection defenses
-   separation of system instructions and untrusted user content
-   tool/capability restrictions
-   authorization checks before tool execution
-   AI usage limits
-   token/input limits
-   output validation where necessary
-   protection against data exfiltration
-   logging of security-relevant AI actions
-   cost controls

Never assume that an LLM will reliably follow security instructions.

Security must be enforced by the application, not solely by the prompt.

If there is no AI functionality, ignore this section.

------------------------------------------------------------------------

# 13. DATABASE AND STORAGE

ONLY apply this section if the website uses a database/storage system.

Check:

-   least-privilege database credentials
-   appropriate access controls
-   validation before storing data
-   safe migrations
-   backups where appropriate
-   protection of sensitive data
-   safe handling of database errors

If using row-level security or equivalent access-control mechanisms,
verify that policies actually enforce the intended user boundaries.

Do not introduce PostgreSQL, Redis, vector databases, queues, or other
infrastructure unless the application actually needs them.

------------------------------------------------------------------------

# 14. SECURITY HEADERS

For production websites, evaluate appropriate HTTP security headers.

Where applicable, consider:

-   HSTS
-   Content Security Policy
-   X-Content-Type-Options
-   Referrer-Policy
-   appropriate frame/embedding restrictions
-   secure cookie attributes

Do not blindly copy a security-header configuration without checking
whether it breaks legitimate functionality.

HSTS should only be enabled when HTTPS is correctly configured and the
deployment strategy supports it.

------------------------------------------------------------------------

# 15. LOGGING AND ERROR TRACKING

For production applications, use appropriate logging and error tracking.

Check:

-   server errors
-   frontend errors
-   failed API requests
-   important security events
-   authentication events when accounts exist
-   payment events when payments exist

Do not log:

-   passwords
-   authentication tokens
-   private keys
-   unnecessary personal information
-   sensitive payment information

A simple static site does not need an elaborate observability stack.

------------------------------------------------------------------------

# 16. ANALYTICS

Only add analytics when they are useful to the project and consistent
with its privacy requirements.

Possible tools include:

-   Google Analytics 4
-   Google Search Console
-   privacy-focused analytics
-   conversion tracking

Track meaningful events such as:

-   signups
-   form submissions
-   purchases
-   important CTA clicks

Do not add analytics that nobody will use.

Do not collect unnecessary personal data.

------------------------------------------------------------------------

# 17. PRIVACY, TERMS, AND COOKIES

Depending on the website and applicable requirements, consider:

-   Privacy Policy
-   Terms of Service
-   cookie consent/banner
-   contact information
-   data-processing disclosures

Do not generate fake legal claims or pretend the website is legally
compliant merely because these pages exist.

Legal requirements depend on the business, data processing,
jurisdiction, and users.

------------------------------------------------------------------------

# 18. LOCAL BUSINESS FEATURES

ONLY apply this section if the website represents a real local business
or location-based service.

Where appropriate:

-   real business address
-   map
-   directions
-   local business structured data
-   accurate business contact details
-   consistent business information

Do not invent an address, reviews, testimonials, or business
information.

------------------------------------------------------------------------

# 19. REVIEWS AND SOCIAL PROOF

ONLY use:

-   real reviews
-   real testimonials
-   real case studies
-   real team information

Never fabricate:

-   customer reviews
-   ratings
-   client logos
-   case studies
-   team members

If reviews/case studies are not available, do not create fake ones.

------------------------------------------------------------------------

# 20. CONTACT INFORMATION

If the website represents a real organization/business:

-   provide legitimate contact information where appropriate
-   make contact methods usable
-   ensure email/phone/address information is accurate

Do not invent contact details.

------------------------------------------------------------------------

# 21. DEPLOYMENT

Before production deployment, verify:

-   production build succeeds
-   required environment variables exist
-   secrets are not committed
-   production configuration is correct
-   HTTPS is enabled
-   important routes work
-   API endpoints work
-   forms work
-   authentication works if applicable
-   payment flow works if applicable
-   error pages work
-   assets load correctly

Do not assume a successful local development server means the production
deployment is correct.

------------------------------------------------------------------------

# 22. SOURCE CONTROL AND CI/CD

Use Git for projects that are expected to be maintained.

Where appropriate, establish:

-   meaningful commits
-   branches or pull requests
-   automated builds
-   automated tests
-   linting
-   security/dependency checks
-   deployment automation

Do not introduce Jenkins, Kubernetes, Terraform, Docker, or other
infrastructure automatically.

Use the simplest deployment architecture that satisfies the project's
actual requirements.

------------------------------------------------------------------------

# 23. TESTING

At minimum, test the parts that matter to the website.

Depending on project complexity, use:

-   unit tests
-   integration tests
-   API tests
-   end-to-end tests
-   accessibility checks
-   responsive/mobile testing
-   performance testing
-   security testing

At minimum, manually verify:

-   homepage
-   navigation
-   important pages
-   forms
-   important CTAs
-   mobile layout
-   404 behavior
-   production build

Do not create a giant test suite for a trivial static website.

------------------------------------------------------------------------

# 24. PRODUCTION READINESS AUDIT

Before declaring the website finished, inspect the actual deployed
build.

Check:

## Functionality

-   [ ] All important pages load.
-   [ ] Navigation works.
-   [ ] Important links work.
-   [ ] Forms work.
-   [ ] Loading states exist where needed.
-   [ ] Error states exist where needed.
-   [ ] 404 behavior works.
-   [ ] Mobile layout works.

## SEO

-   [ ] Unique page titles.
-   [ ] Appropriate meta descriptions.
-   [ ] Canonical URLs where needed.
-   [ ] Correct heading structure.
-   [ ] Correct `lang` attribute.
-   [ ] Appropriate alt text.
-   [ ] Favicon.
-   [ ] `robots.txt` where appropriate.
-   [ ] `sitemap.xml` where appropriate.
-   [ ] Open Graph metadata where appropriate.
-   [ ] Structured data where appropriate.

## Performance

-   [ ] Images are appropriately compressed.
-   [ ] JavaScript bundles are reasonable.
-   [ ] Unnecessary dependencies are removed.
-   [ ] Major performance problems have been checked.

## Accessibility

-   [ ] Keyboard navigation checked.
-   [ ] Focus states checked.
-   [ ] Form labels checked.
-   [ ] Contrast checked.
-   [ ] Semantic HTML checked.
-   [ ] Images have appropriate alternatives.

## Security

Only check controls applicable to the project:

-   [ ] HTTPS.
-   [ ] Security headers.
-   [ ] Secure cookies.
-   [ ] CSRF protection where applicable.
-   [ ] Authentication security where applicable.
-   [ ] Authorization checks where applicable.
-   [ ] Rate limiting where applicable.
-   [ ] Input validation.
-   [ ] Request-size limits where applicable.
-   [ ] File-upload restrictions where applicable.
-   [ ] Payment verification where applicable.
-   [ ] AI security controls where applicable.
-   [ ] Database least privilege where applicable.
-   [ ] Secrets excluded from source control.

## Production quality

-   [ ] No unexplained console errors.
-   [ ] No obvious broken requests.
-   [ ] No exposed secrets.
-   [ ] No fake content.
-   [ ] No fake reviews.
-   [ ] No placeholder contact information.
-   [ ] No unnecessary infrastructure.
-   [ ] Production build succeeds.

------------------------------------------------------------------------

# 25. POST-LAUNCH

After launch, only implement the following when useful to the project:

-   Google Search Console
-   website performance testing
-   conversion tracking
-   GA4 or another analytics platform
-   image optimization
-   email capture
-   review collection
-   A/B testing
-   heatmap/session-analysis tools
-   monitoring
-   error tracking

Post-launch work should be driven by actual user behavior and measured
problems.

Do not add analytics, heatmaps, A/B testing, or other tracking merely
because they are fashionable.

------------------------------------------------------------------------

# 26. ANTI-OVERENGINEERING RULE

This is one of the most important rules in this document.

## Do NOT automatically add:

-   Kubernetes
-   Docker
-   Terraform
-   Redis
-   PostgreSQL
-   microservices
-   message queues
-   background workers
-   circuit breakers
-   service meshes
-   complex CI/CD
-   complex observability
-   multiple databases
-   complex authentication
-   AI infrastructure
-   autoscaling

unless the project genuinely requires them.

A simple website should remain simple.

A complex SaaS application may require significantly more
infrastructure.

Choose architecture based on:

-   actual requirements
-   expected traffic
-   reliability requirements
-   security requirements
-   data requirements
-   team size
-   operational complexity
-   budget

------------------------------------------------------------------------

# 27. AI CODING AGENT BEHAVIOR

This file is intended to work across different AI coding agents.

The agent MUST:

1.  Inspect the repository before making major changes.
2.  Read existing documentation and configuration.
3.  Understand the existing architecture.
4.  Avoid replacing working code unnecessarily.
5.  Avoid introducing unnecessary dependencies.
6.  Avoid introducing infrastructure without justification.
7.  Follow the project's existing conventions where reasonable.
8.  Make changes incrementally.
9.  Run relevant tests/build/lint checks after changes.
10. Report failures instead of pretending they succeeded.
11. Never fabricate successful test results.
12. Never claim a security issue is solved without verification.
13. Never invent credentials, API keys, addresses, reviews, users, or
    business data.
14. Protect secrets.
15. Explain major architectural decisions.
16. Flag ambiguous requirements instead of silently inventing behavior.

------------------------------------------------------------------------

# 28. CHANGE MANAGEMENT

Before making a large architectural change:

1.  Explain the current architecture.
2.  Explain the proposed change.
3.  Explain why the change is needed.
4.  Identify affected components.
5.  Identify risks.
6.  Implement the smallest appropriate change.
7.  Test it.
8.  Report what changed.

Do not rewrite the entire project simply because another architecture
looks cleaner.

------------------------------------------------------------------------

# 29. WHEN A REQUIREMENT DOES NOT APPLY

If something does not apply, explicitly mark it:

``` text
NOT APPLICABLE — This project has no authentication system.
```

Do not implement it.

If something is uncertain:

``` text
NEEDS DECISION — The project may require authentication depending on whether users need persistent accounts.
```

Do not silently assume.

------------------------------------------------------------------------

# 30. FINAL PROJECT REPORT

Before declaring the project complete, provide a concise report
containing:

## Project

-   project type
-   framework
-   deployment target
-   major features

## Implemented

List the major features and engineering controls actually implemented.

## Not applicable

List important checklist categories that were intentionally excluded and
why.

## Tests performed

List actual tests/build/lint/security checks performed and their
results.

## Known issues

List remaining issues honestly.

## Recommended next steps

Prioritize them as:

1.  Critical
2.  High
3.  Medium
4.  Low
5.  Optional

Never claim the project is "100% production-ready" without sufficient
verification.

------------------------------------------------------------------------

# 31. GOLDEN RULE

> **Build what the project needs, not everything an engineering
> checklist can possibly contain.**

A portfolio website is not a SaaS platform.

A marketing site is not an e-commerce application.

An e-commerce application is not an AI agent.

An AI web application is not an operating system.

The coding agent must determine which engineering practices apply to the
actual project before implementing them.

**Inspect → classify → implement → test → verify → deploy → monitor →
improve.**
