from app.utils.csv_parser import parse_csv


def test_valid_csv():
    content = "name,address,phone\nHospital A,Delhi,123"
    result = parse_csv(content)

    assert len(result) == 1
    assert result[0]["name"] == "Hospital A"


def test_missing_required_field():
    content = "name,address\n,Delhi"

    try:
        parse_csv(content)
        assert False  # should not reach here
    except ValueError:
        assert True


def test_max_limit():
    content = "name,address\n" + "\n".join(
        [f"H{i},City{i}" for i in range(25)]
    )

    try:
        parse_csv(content)
        assert False
    except ValueError:
        assert True
