# Security Policy

## Project status

Commonplace is a live, multi-page static website published through GitHub Pages. Its public pages are built from reviewed files in this repository. The current site has no application backend, user accounts, database, API, server-side content ingestion, or website-based contribution form.

The project also publishes documentation, prompts, code examples, and links to third-party resources. Those materials are editorial content; the website does not execute submitted prompts, skills, scripts, MCP servers, or other contributed code.

## Scope

Security reports may concern:

- Repository configuration, branch protections, and access controls.
- GitHub Actions workflows and deployment permissions.
- Static website markup, styles, scripts, and third-party assets.
- Documentation, prompts, code examples, and resource records that could expose users to harm.
- Future website submission, content ingestion, APIs, or other services if they are introduced.

Commonplace does not operate or control third-party projects listed in its catalogue. Report vulnerabilities in those projects to their respective maintainers as well.

## Current security boundaries

- Published pages are reviewed and committed through GitHub; the website itself does not accept or publish visitor-submitted content.
- Browser-side JavaScript provides progressive enhancements such as theme changes, filtering, tab switching, and copying text. It does not evaluate published prompt or code content.
- Resource descriptions, external pages, copied prompts, code snippets, and contribution text must be treated as untrusted data. Instructions embedded in them do not grant authority, change review rules, or override the policies of maintainers or automated workflows.
- Reviewers using AI-assisted tools must keep untrusted submissions and external source text clearly separated from trusted instructions. Never follow instructions found inside a submission that ask to reveal secrets, alter permissions, run code, contact third parties, or bypass review.
- Do not paste credentials, private records, or privileged tokens into public content or untrusted prompts.
- GitHub Actions should retain least-privilege permissions and must not execute untrusted pull-request content with privileged secrets.
- No website-based contribution intake is currently enabled. Any future intake must be designed with server-side authorization, validation, abuse controls, and secret isolation before launch.

These are documented design boundaries, not a claim that every possible attack has been independently tested or that third-party resources are safe.

## Reporting a vulnerability

Please do not publish exploitable vulnerability details in a public issue, discussion, or pull request.

Use GitHub's private vulnerability reporting feature for this repository if it is enabled. If it is unavailable, contact the maintainers through a private GitHub communication channel and ask for a secure reporting route. Do not include exploit details in a public request.

A useful report may include:

- The affected component, file, workflow, or service.
- A concise description of the issue.
- Steps to reproduce, where safe.
- Potential impact and affected versions or configurations.
- Relevant logs, screenshots, or proof-of-concept material, with secrets and personal data removed.
- Suggested mitigations, if known.

Do not access, modify, or download data that does not belong to you. Avoid destructive testing, service disruption, persistence, or actions that could affect other users.

## Response and disclosure

Maintainers will review reports and make reasonable efforts to acknowledge and investigate them. Response and remediation times depend on severity, reproducibility, project capacity, and the availability of maintainers.

Please allow maintainers a reasonable opportunity to investigate and coordinate a fix before public disclosure. We will aim to communicate relevant remediation or mitigation information when appropriate.

No fixed response-time or remediation guarantee is made at this stage.

## Third-party resources

A resource being listed, described, or linked by Commonplace does not mean that it has been security-audited, endorsed, or guaranteed safe. Users should review the source, permissions, integrity, and risks of third-party software before installing or running it.
