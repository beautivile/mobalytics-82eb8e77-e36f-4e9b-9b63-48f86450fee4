# Infernal Step trade links

Short links for the Mobalytics guide. Each one forwards to a Path of Exile 2 trade search.

    <your site>/<level>/<slot>/      for example  /90/rings/

## GitHub Pages

Settings > Pages > "Deploy from a branch", then `main` and `/ (root)`. The address is:

    https://beautivile.github.io/mobalytics-82eb8e77-e36f-4e9b-9b63-48f86450fee4/

## Your own server

Serve this folder as static files. The server needs to return `index.html` for folder paths, which is the default in nginx and Caddy.

    podman run -d --name poe2-links -p 8080:80 -v ./:/usr/share/nginx/html:ro,Z docker.io/library/nginx:alpine

## Changing a search

1. Edit its `url` in `searches.csv`.
2. Run `python3 build.py`.
3. Commit and push. Pages updates by itself in a minute or two.

Keep `level` and `slug` the same, so links already in the guide keep working.
