from credit_risk.main import main


def test_application_name(capsys):
    main()
    assert "Credit Risk Analytics Platform" in capsys.readouterr().out


def test_environment(capsys):
    main()
    assert "Environment: Development" in capsys.readouterr().out


def test_target_records(capsys):
    main()
    assert "Target records: 100000" in capsys.readouterr().out
