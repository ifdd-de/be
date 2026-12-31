# Changelog

The version scheme follows the other IFDD repositories: `YY.MM.XY`, X is the
variant (0 development/demo, 1 first production variant, …), Y the attempt;
releases before 26.11.11 followed `YY.MM.N`.

## [26.12.14] - 2026-12-31

- Version aligned across all ifdd-de repositories (26.12.14).
- `ifdd_be_version` and `ifdd_be_core_version` 26.12.14.
- CI: apt no longer reads the Microsoft packages of the runner image, which
  sometimes answer 403; downloads are tried again.
- Needs ifdd-be-core 26.12.14 with FastAPI 0.170 and uvicorn 0.58.

## [26.12.13] - 2026-12-31

- Version aligned across all ifdd-de repositories (26.12.13).
- `ifdd_be_version` and `ifdd_be_core_version` 26.12.13.
- New variables `ifdd_be_enable_otel` (default `n`) and
  `ifdd_be_otlp_endpoint`: report every request with person and client to an
  OpenTelemetry collector. Older versions of ifdd-be-core ignore them.
- New variables `ifdd_be_role_nodes_erase` (default `ifdd_nodes_erase`) and
  `ifdd_be_role_names_read` (default `ifdd_names_ro`), shared with the keycloak
  template: the roles ifdd-be-core checks for
  `DELETE /{segment}/{id}/versions` and `POST /names`. Older versions of
  ifdd-be-core ignore them.

## [26.12.12] - 2026-12-13

- Version aligned across all ifdd-de repositories (26.12.12).
- Version scheme in the texts: `YY.MM.XY` (before `YY.MM.N`).

## [26.12.11] - 2026-12-11

- Version aligned across all ifdd-de repositories (26.12.11).
- `ifdd_be_version` and `ifdd_be_core_version` 26.12.11 (ifdd-be-core with
  FastAPI 0.167).
- `.gitignore`: `wheels/*.whl`; only the placeholder of `wheels/` is versioned.
- README: `ifdd_be_role_nodes_read`, `ifdd_be_role_nodes_write` and
  `ifdd_be_role_public` are shared variables. The keycloak template creates
  the roles under the same names (before, it had variables of its own for the
  signed-in and the write role), the ui template shows its menu with them.

## [26.11.11] - 2026-11-24

- Version aligned across all ifdd-de repositories: `ifdd_be_version` and
  `ifdd_be_core_version` 26.11.11 (ifdd-be-core 26.11.11 has no code changes).
- Dockerfile comment names `python:3.15-slim`, the image it already uses.
- CI: GitHub Actions pinned to commit SHAs (version as comment),
  `persist-credentials: false` on every checkout; the same in the workflows of
  the instance.

## [26.11.2] - 2026-11-18

- Instance version 26.11.2; the instance still requires `ifdd-be-core`
  26.11.1 (`ifdd_be_core_version`), which has no changes.
- Documentation: `ifdd-be-core` is on PyPI; `wheels/` is needed only for an
  unreleased build. The template README and CI say why the template CI still
  installs be-core from its `main` branch.
- License line with the e-mail address of the holder.

## [26.11.1] - 2026-11-14

- Setup page: section on several servers: realm and content services on
  another server (URLs, no network alias on this server's proxy, CA in
  `certs/` before the build); troubleshooting: 404 on the keys URL.
- Two instances on one server: they need different `ifdd_be_prj_name`; the
  directory, the Traefik names and the image name follow it. The template
  CI renders two instances and checks that they share no Traefik or image
  name (`tests/check_two_instances.py`), with a counter-check for the same
  name twice.
- Documentation: the architecture diagram in `docs/en` and `docs/de` is
  PlantUML instead of Mermaid, so it also renders in PDF builds. The Sphinx
  project of the full documentation needs `sphinxcontrib-plantuml`, Java and
  Graphviz instead of `sphinxcontrib-mermaid`. `tests/docs/get_plantuml.sh`
  downloads the pinned PlantUML jar (1.2026.10) for `tests/check_docs.py`; the
  template CI installs Java and Graphviz.
- `ifdd_be_version` and `ifdd_be_core_version` 26.11.1.
- READMEs: a section on the use of large language models; the READMEs no
  longer carry test reports.

## [26.10.3] - 2026-10-30

- `ifdd_be_version` and `ifdd_be_core_version` 26.10.3: ifdd-be-core 26.10.3
  with FastAPI 0.162.0. The instance needs that release on PyPI or its wheel
  in `wheels/`.
- Template test fixture `single-aspect`: PostgreSQL image `postgres:18.6`
  (was `postgres:18.4`).
- Documentation check: Sphinx 9.2.0 (`tests/docs/requirements.txt`).
- Upgrade to 26.10.3: `cruft update`, rebuild the image
  (`docker compose -f docker-compose-production.yml build`), recreate the
  container.

- Traefik: the router and the service of the backend are named after the
  project slug (`ifdd_be_prj_slug`) instead of the fixed name `data`, in both
  compose files, so that several backends behind one proxy do not declare the
  same router. The external proxy network comes from the new shared variable
  `ifdd_proxy_network` (default `proxy-net`) instead of being fixed, in the
  compose network and in `traefik.docker.network`; the pre-generation hook
  checks the name. `tests/check_traefik.py` checks both for every fixture.
- Upgrade: `cruft update`, then recreate the container
  (`docker compose -f docker-compose-production.yml up -d`). Own Traefik
  configuration that refers to `data@docker` must use `<slug>@docker`.
  Instances with another proxy network set it with
  `cruft update --variables-to-update '{"ifdd_proxy_network": "<name>"}'`.

## [26.10.2] - 2026-10-14

- The template file of the instance `pyproject.toml` is named
  `{{ 'pyproject.toml' }}`; cookiecutter renders the name, so instances still
  get `pyproject.toml`. Under its plain name GitHub's Dependabot graph job
  parsed the unrendered file and failed on the template expression in the
  `ifdd-be-core` requirement. `cruft update` sees no change in instances.
- The backend runs as the unprivileged user `be` (uid/gid 10001) instead of
  root, in `Dockerfile` and `Dockerfile.dev`. The code stays owned by root
  and readable for all; the backend writes no files at run time. The
  security page of the documentation says so. `tests/check_image.py` checks
  that the last `USER` of both Dockerfiles is not root. Existing instances
  get it with `cruft update` and a rebuild of the image; there is nothing to
  migrate.
- Instance test `test_configured_aspect_routes_exist`: reads the paths from
  the OpenAPI document instead of `app.routes`, where included routers have
  no `path` since FastAPI 0.141.1; it failed with every current FastAPI.
  `tests/` is on the skip list: existing instances change the line by hand
  (see the troubleshooting page of the instance documentation).
- `requires-python >=3.13` (was 3.14), so that the instance CI (Python 3.13)
  can install the package.
- `.env`: `IFDD_ASPECTS` and `API_TITLE` in single quotes, so that a shell
  can source the file (`set -a; . ./.env; set +a`); unquoted, the JSON and
  a title with spaces broke the shell. docker compose and pydantic-settings
  read the same values. The pre-generation hook rejects a single quote in
  `ifdd_be_aspects` and `ifdd_be_prj_name`. `.env` belongs to the instance:
  existing instances add the quotes by hand if needed. Template CI sources
  the rendered `.env` and checks the hook.
- API documentation: the instance README describes `/docs`, `/redoc` and
  `/openapi.json` of `ifdd-be-core`: open on purpose (they hold no data),
  what "Authorize" needs (redirect URI `<be url>/docs/oauth2-redirect` in the
  backend client, the realm origin in the proxy's `csp-api-docs`), `/whoami`
  for 403 answers. Existing realms keep `<be url>/*` until it is changed in
  the admin console.
- Production compose file: the comment on `csp-api-docs` no longer says to
  switch to `csp-api` once `/docs` is disabled; `/docs` stays.
- Smoke test of new instances: the documentation pages and their assets are
  served (`tests/` is on the skip list, existing instances keep theirs).
- Documentation of the instance in `docs/en` and `docs/de` (Sphinx sources,
  MyST Markdown): index, setup, build and release, operations, security,
  troubleshooting, reference, API. The instance README is now an entry point
  with a quick start, the links and the license; its
  former sections moved into the documentation.
- `docs/` in `.dockerignore`, `docs/_build/` in `.gitignore` of the instance.
- Template CI: `tests/check_docs.py` checks that both languages match and
  build without warnings (`tests/docs/conf.py`, `tests/docs/requirements.txt`).
- This changelog.
