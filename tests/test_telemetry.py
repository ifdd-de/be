"""Reporting who asked for what is a switch of the template, off by default.

Code under test: ``IFDD_BE_OTEL_ENABLED``, ``OTEL_EXPORTER_OTLP_ENDPOINT`` and
``OTEL_SERVICE_NAME`` in ``dotenv.dist``.

Before
    ifdd-be-core can report every request with person and client to an OpenTelemetry
    collector, but the template did not offer it: the switch and the address of the
    collector had to be added to ``.env`` by hand.

After
    Two variables. Without them nothing is reported. Switched on without a usable address
    the template refuses to be rendered, since the records would silently go nowhere.
"""

from pathlib import Path

import pytest
from cookiecutter.exceptions import FailedHookException
from cookiecutter.main import cookiecutter

TEMPLATE = Path(__file__).resolve().parent.parent
COLLECTOR = "http://otel-collector:4318"


def render(directory, **variables):
    return Path(cookiecutter(str(TEMPLATE), no_input=True, output_dir=str(directory),
                             default_config=True, extra_context=variables))


def environment(instance):
    lines = (instance / ".env").read_text().splitlines()
    return dict(line.split("=", 1) for line in lines if "=" in line and not line.startswith("#"))


# --- new --------------------------------------------------------------------------------


def test_nothing_is_reported_by_default(tmp_path):
    env = environment(render(tmp_path))
    assert env.get("IFDD_BE_OTEL_ENABLED") == "n"
    assert env.get("OTEL_EXPORTER_OTLP_ENDPOINT") == ""


def test_the_backend_gets_switch_and_address(tmp_path):
    env = environment(render(tmp_path, ifdd_be_enable_otel="y", ifdd_be_otlp_endpoint=COLLECTOR))
    assert env.get("IFDD_BE_OTEL_ENABLED") == "y"
    assert env.get("OTEL_EXPORTER_OTLP_ENDPOINT") == COLLECTOR


def test_two_backends_can_be_told_apart(tmp_path):
    """The collector sees which backend a record comes from."""
    names = [environment(render(tmp_path, ifdd_be_prj_name=name)).get("OTEL_SERVICE_NAME")
             for name in ("South Backend", "North Backend")]
    assert names == ["south_backend", "north_backend"]


@pytest.mark.parametrize(
    "address",
    ["", "otel-collector:4318", "http://", "ftp://otel-collector", "http://otel collector"],
)
def test_switched_on_without_a_usable_address_is_refused(tmp_path, address):
    with pytest.raises(FailedHookException):
        render(tmp_path, ifdd_be_enable_otel="y", ifdd_be_otlp_endpoint=address)


@pytest.mark.parametrize("language", ["en", "de"])
def test_the_documentation_says_what_is_reported(tmp_path, language):
    page = (render(tmp_path) / "docs" / language / "security.md").read_text()
    assert "`user.id`" in page and "`ifdd.client`" in page


# --- unchanged --------------------------------------------------------------------------


def test_the_rest_of_the_environment_stays(tmp_path):
    env = environment(render(tmp_path))
    assert env["IFDD_BE_AUTH_ENABLED"] == "n"
    assert env["FORWARDED_ALLOW_IPS"] == '"*"'
