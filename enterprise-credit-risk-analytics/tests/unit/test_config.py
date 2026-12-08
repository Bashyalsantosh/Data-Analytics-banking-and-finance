from credit_risk.main import main


def test_application_name(capsys):
    main()
    output = capsys.readouterr().out
    assert "Credit Risk Analytics Platform" in output


def test_environment(capsys):
    main()
    output = capsys.readouterr().out
    assert "Environment: Development" in output


def test_target_records(capsys):
    main()
    output = capsys.readouterr().out
    assert "Target records: 100000" in output
