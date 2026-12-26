# Publish with GitHub Pages

The static site is in `docs/` and needs no backend, packages, or external assets. The repository's GitHub Actions workflow generates the portable ZIP downloads and deploys the site when changes are pushed to `main`.

To run the same preparation locally:

```sh
python3 scripts/build_site.py
```

Open `docs/index.html` to preview the page and download assets.

For a new copy of the project, select **Settings → Pages → Build and deployment → GitHub Actions**. Commit the workflow in `.github/workflows/pages.yml` to the default branch. Wait for the deployment to succeed and check the resulting site URL. Every subsequent push to `main` rebuilds and publishes the static site.

Before public announcements, verify each individual ZIP, the full ZIP, the prompt download, installation tabs, and official documentation links on the deployed site. Mark compatibility only after actual install and invocation tests.

Repository: https://github.com/lldenriquez/ai-builder-skills

Project site: https://lldenriquez.github.io/ai-builder-skills/

[Official GitHub Pages custom workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).
