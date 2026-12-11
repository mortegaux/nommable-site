# Nommable website

The marketing site for [Nommable](https://github.com/mortegaux/nommable), the open-source self-hosted recipe manager. Built with [Astro](https://astro.build) as a fully static site and published to [nommable.eat](https://nommable.eat) through GitHub Actions.

## What this is

A single-page static site: hero, feature tour, AI and self-hosting sections, FAQ, and footer. There is no backend and no database. Everything is prerendered into `dist/` and served from shared hosting.

## Local development

Requires Node 22 or newer.

```bash
npm install
npm run dev      # local dev server with hot reload
npm run build    # static output written to dist/
npm run preview  # serve the built dist/ locally
```

## Deployment

Pushing to `main`, or running the workflow manually, triggers `.github/workflows/deploy.yml`. It builds the site and uploads `dist/` to the web host over FTPS using [SamKirkland/FTP-Deploy-Action](https://github.com/SamKirkland/FTP-Deploy-Action) — the same action and pattern the [portfolio site](https://github.com/mortegaux/portfolio) uses. A final verification step confirms the live site is serving the new build before the run is allowed to pass.

### Required configuration

Add these under **Settings > Secrets and variables > Actions**:

**Secrets** (required):

| Name | Purpose |
|---|---|
| `FTP_SERVER` | Hostname of your web host |
| `FTP_USERNAME` | FTP or SFTP username |
| `FTP_PASSWORD` | FTP or SFTP password |
| `FTP_WEBROOT` | Target directory, usually `public_html` |

**Variables** (optional):

| Name | Default | Purpose |
|---|---|---|
| `FTP_PROTOCOL` | `ftps` | One of `ftps`, `ftp`, or `sftp` |

Credentials are never hardcoded and never logged. The upload does not delete existing files in the webroot, so anything else stored there is left untouched.

## Notes

- `npm audit` reports 4 moderate advisories in a build-time-only chain (`css-what` to `css-select` to `svgo` to `astro`). They do not affect the shipped static site. `npm audit fix --force` is intentionally not run because it would downgrade Astro.
- Screenshots are WebP-optimized and lazy-loaded with explicit `width` and `height` to avoid layout shift.

## Links

- Nommable (the app): https://github.com/mortegaux/nommable
- Live site: https://nommable.eat
