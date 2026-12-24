# encryptedpedro.pages.dev

My portfolio and CV, in English and Portuguese: https://encryptedpedro.pages.dev

One HTML file with no framework and no build step, plus [Create Quest](https://encryptedpedro.pages.dev/#quest), a browser RPG that loads only when you launch it.

## How it ships

```
push to main ──> quality checks ──> production
pull request ──> quality checks ──> preview address
```

If a check fails, nothing is deployed. The checks cover:

- internal links that lead nowhere, and repeated ids
- text missing in one of the two languages
- links without https
- invalid structured data
- missing files, or files over their size budget

## Run it locally

```sh
node scripts/check.mjs
npx serve site
```

## Setup

The workflow needs two repository secrets:

| Secret | Value |
| --- | --- |
| `CLOUDFLARE_API_TOKEN` | A token limited to **Account > Cloudflare Pages > Edit** |
| `CLOUDFLARE_ACCOUNT_ID` | The Cloudflare account ID |

## Structure

| Path | What it is |
| --- | --- |
| `site/` | Everything that is published |
| `scripts/check.mjs` | The quality checks |
| `scripts/cv.sh` | Builds the downloadable PDF CVs from the page, on every deploy |
| `.github/workflows/deploy.yml` | The pipeline |
