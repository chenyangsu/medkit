from medkit.text.ner.date_attribute import DateAttribute


def test_date_attribute_format_with_seconds():
    attr = DateAttribute(
        label="date",
        year=2020,
        month=1,
        day=2,
        hour=10,
        minute=30,
        second=45,
    )
    assert attr.value == "2020-01-02 10:30:45"

    partial = DateAttribute(label="date", second=5)
    assert partial.value == "??:??:05"

    no_seconds = DateAttribute(label="date", hour=8, minute=15)
    assert no_seconds.value == "08:15:??"
