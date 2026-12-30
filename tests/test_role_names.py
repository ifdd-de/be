"""The names of all roles that ifdd-be-core checks are variables of the template.

Code under test: ``IFDD_ROLE_NODES_ERASE`` and ``IFDD_ROLE_NAMES_READ`` in
``dotenv.dist``.

Before
    The template passed on the names of three roles. ifdd-be-core checks two more: one
    for erasing a document with its history (``DELETE /{segment}/{id}/versions``) and
    one for reading names (``POST /names``). Their names could not be set, so a realm
    with names of its own answered these requests with 403 for everybody.

After
    Both names are variables, shared with the keycloak template, which creates the
    roles. The defaults are those of ifdd-be-core, so nothing changes without them.
"""

from pathlib import Path

import pytest
from cookiecutter.main import cookiecutter

TEMPLATE = Path(__file__).resolve().parent.parent

#: variable of the template: (variable the backend reads, default in ifdd-be-core)
NEW = {
    "ifdd_be_role_nodes_erase": ("IFDD_ROLE_NODES_ERASE", "ifdd_nodes_erase"),
    "ifdd_be_role_names_read": ("IFDD_ROLE_NAMES_READ", "ifdd_names_ro"),
}
KNOWN = {
    "ifdd_be_role_nodes_read": ("IFDD_ROLE_NODES_READ", "ifdd_nodes_ro"),
    "ifdd_be_role_nodes_write": ("IFDD_ROLE_NODES_WRITE", "ifdd_nodes_rw"),
    "ifdd_be_role_public": ("IFDD_ROLE_PUBLIC", "ifdd_public"),
}


def render(directory, **variables):
    return Path(cookiecutter(str(TEMPLATE), no_input=True, output_dir=str(directory),
                             default_config=True, extra_context=variables))


def environment(instance):
    lines = (instance / ".env").read_text().splitlines()
    return dict(line.split("=", 1) for line in lines if "=" in line and not line.startswith("#"))


# --- new --------------------------------------------------------------------------------


@pytest.mark.parametrize("variable", NEW)
def test_the_backend_gets_the_name_that_was_chosen(tmp_path, variable):
    setting, _ = NEW[variable]
    env = environment(render(tmp_path, **{variable: "example_role"}))
    assert env.get(setting) == "example_role"


@pytest.mark.parametrize("variable", NEW)
def test_the_default_is_the_one_of_the_backend(tmp_path, variable):
    setting, default = NEW[variable]
    assert environment(render(tmp_path)).get(setting) == default


@pytest.mark.parametrize("language", ["en", "de"])
def test_the_documentation_says_what_each_role_allows(tmp_path, language):
    page = (render(tmp_path) / "docs" / language / "security.md").read_text()
    for _, default in NEW.values():
        assert f"| `{default}` |" in page


# --- unchanged --------------------------------------------------------------------------


@pytest.mark.parametrize("variable", KNOWN)
def test_the_other_roles_keep_their_names(tmp_path, variable):
    setting, default = KNOWN[variable]
    assert environment(render(tmp_path)).get(setting) == default
