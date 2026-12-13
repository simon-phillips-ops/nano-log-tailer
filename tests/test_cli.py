from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_fce4f8():
    raw = [" delta ", "cobalt\n", "  ", "amber"]
    assert process_data(raw) == ["delta", "cobalt", "amber"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
