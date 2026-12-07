# Aval Projects website

Website for Aval Projects Ltd., a custom home builder in Surrey, Langley and Metro Vancouver.

It is a static site with no build step:
- `index.html` holds all the pages (Home, Projects, Gallery, Design + Build, About and Contact).
- `img/` holds the logo and photos.

To view it, open `index.html` in a browser.

## Publishing with GitHub Pages

1. In this repository, go to **Settings > Pages**. Under **Source**, choose **Deploy from a branch**, pick the `main` branch and the `/ (root)` folder, and save.
2. Under **Custom domain**, enter `www.avalprojects.ca`.
3. At your domain provider, replace the `www` CNAME record (it currently points to `ghs.googlehosted.com`) with `net411-labs.github.io`.
4. Once the certificate is ready, turn on **Enforce HTTPS**.

## Still to do before going live

- **Estimate form:** it doesn't send anything yet. Connect it to a form service such as Formspree.
- **Placeholders:** fill in the office hours, team names and photos, and the write-up for each project.
- **Photos:** replace the stand-in photos taken from the design mockup (`hero`, `f1`–`f3`, `cta`, `g-*`) with photos of real Aval homes.
