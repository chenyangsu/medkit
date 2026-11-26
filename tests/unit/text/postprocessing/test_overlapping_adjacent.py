from medkit.core.text import Entity, Span
from medkit.text.postprocessing import filter_overlapping_entities


def test_filter_overlapping_entities_keeps_adjacent():
    first = Entity(label="A", spans=[Span(0, 5)], text="hello")
    second = Entity(label="B", spans=[Span(5, 12)], text=" world!")
    third = Entity(label="C", spans=[Span(12, 15)], text="end")

    kept = filter_overlapping_entities([first, second, third])
    assert [e.uid for e in kept] == [first.uid, second.uid, third.uid]
