# CDNServer

Shared design-language asset server for the projectnova stack: one source of truth for front-end
component CSS and for the third-party assets the sites link to.

Stack: Python 3.14, FastAPI, Granian, MySQL 8.4, Caddy in front, MkDocs for the docs.
It runs at `https://cdn.projectnova.download/` as the `cdn` stack on Dockhand env 4.

## What it serves

| Path | What |
| --- | --- |
| `/<language>/<theme>/theme.css` | the whole kit for one language and theme (tokens and components) |
| `/<language>/<theme>/tokens.css` | the `:root` design tokens only |
| `/<language>/<theme>/components/<component>.css` | one component, e.g. `.../components/button.css` |
| `/<language>/<theme>/manifest.json` | machine-readable class list (the parity contract) |
| `/vendor/<lib>/<version>/...` | rehosted third-party assets, pinned by version |
| `/custom-<project>/...` | a project one-off, outside parity and tracking |
| `/` | public landing: language endpoints and the rehosted-asset list |
| `/manage` | dashboard behind GateKeeper: asset tracking, refresh, parity checker |

Languages: `material`, `flat`, `brutalism`, `glassmorphism`, `neomorphism`, each with `light` and
`dark`. Every language exposes the same class set, and `cdn/schema.json` is the contract, so a
theme switch is one `<link>` change.

## How it works

`caddy` on `:7080` is the entry point and fans out by path to `cdn_main` and `cdn_documentation`
over the compose network. GateKeeper does the gating, so the local `Caddyfile` carries no
`forward_auth` and the app holds no auth code of its own.

## Running it locally

```bash
export DEPLOYMENT_TYPE=debug SECRET_KEY=change-me MYSQL_PASS=change-me MYSQL_USER=root MYSQL_DATABASE=cdnserver

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

npm install && npm run build   # Tailwind for the dashboard templates

python run.py                  # dev server on :7081
pytest
```

## Environment

See `.env.example`. There is no `.env` file: values come from compose interpolation (`${VAR:?}`)
or from your shell.

## License

All rights reserved. See [LICENSE](LICENSE).
