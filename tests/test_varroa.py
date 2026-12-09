from apiary.varroa import mite_percentage, needs_treatment 


def test_mite_percentage():
    assert mite_percentage(9, 300) == 3.0
    assert mite_percentage(4, 300) == 1.3


def test_treatment_threshold():
    assert not needs_treatment(9, 300)
    assert needs_treatment(12, 300)
