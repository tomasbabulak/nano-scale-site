# nano-scale-site

Home, privacy and support pages for the Nano Scale app. Plain HTML, no build step.

The App Store listing and the app link to `/privacy/` and `/support/`, so keep those paths. When the privacy policy changes, change its date too.

## Publish

```bash
python3 scripts/check.py   # pages and links
git tag v1.0.1
git push origin main v1.0.1
```

Pushing a `v*` tag runs `.github/workflows/publish.yml`: it checks the pages, publishes them and opens them. Pushing to `main` alone publishes nothing. To publish without a tag: Actions → Publish site → Run workflow.

## One-time setup

1. Create an empty **public** GitHub repo named `nano-scale-site`, and push `main`.
2. Settings → Pages → Source: **GitHub Actions**.
3. Settings → Environments → `github-pages` → Deployment branches and tags → add a **tag** rule `v*`. Without it GitHub refuses to publish from a tag.
4. Push the first tag.
