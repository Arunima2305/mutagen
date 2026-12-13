from toy.calc import clamp, is_even


def test_clamp_inside():
    assert clamp(5, 0, 10) == 5


def test_clamp_low():
    assert clamp(-1, 0, 10) == 0


def test_even():
    assert is_even(4)
