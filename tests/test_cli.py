from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_d57bf5():
    raw = [" vertex ", "quartz\n", "  ", "bravo"]
    assert process_data(raw) == ["vertex", "quartz", "bravo"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
