from proxy.tor import format_status


def test_format_status_aligns_columns():
    row = format_status(
        10000,
        "185.220.101.31",
        12773,
        {
            "countryCode": "DE",
            "city": "Brandenburg an der Havel",
            "lat": 52.62,
            "lon": 13.12,
        },
    )
    assert "(DE) Brandenburg an der Havel" in row
    assert "+52.62 /  +13.12" in row


def test_format_status_without_location():
    row = format_status(10002, "---", "----")
    assert "---" in row
    assert row.endswith("| ---")
