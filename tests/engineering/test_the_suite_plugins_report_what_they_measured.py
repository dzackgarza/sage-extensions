r"""The suite's plugins report what they measured, and the run still runs its tests.

``pyproject.toml`` loads ``sage_extensions.testing.suite_budget`` and
``sage_extensions.testing.test_lint`` into every run of ``tests/``.  Each ended
the run from its own hook, before the first selected test ran: a collection
over its ceiling, or one lint finding anywhere in the tree, produced a run that
reported that and none of the tests those commands had selected.  A test that
reached its time limit ended the run the same way, with the tests after it unrun.  These ask for
the counts a reader wants instead.

The ceilings are ini settings, so the gate here is breached by stating a
ceiling of zero seconds in the probe's own configuration, not by making a
collection slow: the illustration holds whatever the host's speed.
"""

import pytest


def test_a_collection_over_its_ceiling_still_runs_the_selected_tests(probe_runner):
    tree = {
        "pytest.ini": "[pytest]\nlog_file = pytest.log\ntime_gate_collection_ceiling = 0\n",
        "test_the_first_probe.py": "def test_the_first_probe():\n    assert 1 + 1 == 2\n",
    }

    run = probe_runner(
        tree,
        "-p",
        "sage_extensions.testing.suite_budget",
    )

    assert run.outcomes == {"test_the_first_probe.py::test_the_first_probe": "passed"}
    assert run.exit_status == 1
    assert "collection took" in run.transcript
    assert "the measured ceiling is 0 s" in run.transcript


def test_a_test_stopped_by_its_time_limit_still_leaves_the_others_to_run(probe_runner):
    tree = {
        "test_the_probes.py": (
            "import time\n\n\n"
            "def test_a_probe_that_blocks():\n    time.sleep(30)\n    assert 1 + 1 == 2\n\n\n"
            "def test_a_probe_that_blocks_in_gap():\n    from sage.libs.gap.libgap import libgap\n\n"
            "    libgap.eval('while true do od;')\n    assert 1 + 1 == 2\n\n\n"
            "def test_the_probe_after_it():\n    assert 1 + 1 == 2\n"
        ),
    }

    run = probe_runner(tree, "-p", "sage_extensions.testing.suite_budget", "--timeout=1", "--timeout-method=signal")

    assert run.outcomes == {
        "test_the_probes.py::test_a_probe_that_blocks": "failed",
        "test_the_probes.py::test_a_probe_that_blocks_in_gap": "failed",
        "test_the_probes.py::test_the_probe_after_it": "passed",
    }
    assert run.exit_status == 1


@pytest.mark.parametrize(
    "setting",
    (
        "time_gate_star_import_ceiling",
        "time_gate_collection_ceiling",
        "time_gate_call_ceiling",
    ),
)
def test_the_repository_refuses_a_ceiling_override(setting, repository_collection):
    run = repository_collection("-o", f"{setting}=100000")

    assert run.returncode == 4
    assert setting in run.stderr
    assert "ceiling overrides" in run.stderr
    assert "collected" not in run.stdout


def test_a_probe_ini_cannot_raise_ceilings_for_repository_tests(repository_collection):
    run = repository_collection(
        ini="[pytest]\ntime_gate_star_import_ceiling=100000\ntime_gate_collection_ceiling=100000\ntime_gate_call_ceiling=100000\n",
    )

    assert run.returncode == 4
    assert "ceiling" in run.stderr
    assert "isolated probe" in run.stderr
    assert "collected" not in run.stdout


def test_a_lint_finding_fails_the_tests_of_the_file_that_holds_it(probe_runner):
    tree = {
        "test_a_probe_that_keeps_the_standard.py": ("def test_a_probe_that_keeps_the_standard():\n    assert 1 + 1 == 2\n"),
        "test_a_probe_that_ignores_the_standard.py": ("def test_a_probe_that_ignores_the_standard():\n    assert True\n"),
    }

    run = probe_runner(tree, "-p", "sage_extensions.testing.test_lint")

    assert run.outcomes == {
        "test_a_probe_that_keeps_the_standard.py::test_a_probe_that_keeps_the_standard": "passed",
        "test_a_probe_that_ignores_the_standard.py::test_a_probe_that_ignores_the_standard": "failed",
    }
    assert run.exit_status == 1
    assert any("test_a_probe_that_ignores_the_standard.py" in message and "TL09" in message for message in run.messages)
