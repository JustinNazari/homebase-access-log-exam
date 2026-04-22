import pytest
from access_log_parser import CardReaderType, AccessLogParser


SITES = "data/sites_description.json"


@pytest.mark.display_name("Details from an 'omnikey' card reader")
def test_get_details_omnikey():
    parser = AccessLogParser(SITES)
    assert parser.get_log_file_details(
        "data/raw_log/log_026706d7e805da846a_19d6.csv"
    ) == (
        "425 Market Street, San Francisco, CA 94105",
        "026706d7e805da846a",
        CardReaderType.OMNIKEY,
    )


@pytest.mark.display_name("Details from an 'elevator' card reader")
def test_get_details_elevator():
    parser = AccessLogParser(SITES)
    assert parser.get_log_file_details(
        "data/raw_log/ELEVATOR-20260413-N2MDF6MZQ9FAB.log"
    ) == (
        "325 King Street West, Toronto, ON M5V 1J5",
        "N2MDF6MZQ9FAB",
        CardReaderType.ELEVATOR,
    )


@pytest.mark.display_name("Details from a 'securepass' card reader")
def test_get_details_securepass():
    parser = AccessLogParser(SITES)
    assert parser.get_log_file_details(
        "data/raw_log/2KPH4DKDVP.access.history.492.txt"
    ) == (
        "1200 Smith Street, Houston, TX 77002",
        "2KPH4DKDVP",
        CardReaderType.SECUREPASS,
    )


@pytest.mark.display_name("Details across all card reader types")
def test_get_details_all():
    cases = (
        ("log_026706d7e805da846a_a5d7.csv",
         "425 Market Street, San Francisco, CA 94105",
         "026706d7e805da846a", CardReaderType.OMNIKEY),
        ("ELEVATOR-20260413-6OHTNANMDH4A.log",
         "425 Market Street, San Francisco, CA 94105",
         "6OHTNANMDH4A", CardReaderType.ELEVATOR),
        ("ELEVATOR-20260413-ID3Y3K33UWXA.log",
         "1701 Wynkoop Street, Denver, CO 80202",
         "ID3Y3K33UWXA", CardReaderType.ELEVATOR),
        ("71HFE86Y5R.access.history.194.txt",
         "425 Market Street, San Francisco, CA 94105",
         "71HFE86Y5R", CardReaderType.SECUREPASS),
    )
    parser = AccessLogParser(SITES)
    for filename, *expected in cases:
        assert parser.get_log_file_details(
            f"data/raw_log/{filename}"
        ) == tuple(expected)
