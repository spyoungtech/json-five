import pytest

from json5 import dumps
from json5 import JSON5DecodeError
from json5 import loads
from json5.dumper import ModelDumper
from json5.loader import ModelLoader


# These tests used to cause the program to hang indefinitely
def test_no_hang():
    json_string = '{"foo": ["foo", [0o11]}, ["baz"]]'
    with pytest.raises(JSON5DecodeError):
        loads(json_string)


def test_no_hang2():
    json_string = '[{foo:]}'
    with pytest.raises(JSON5DecodeError):
        loads(json_string)


def test_no_hang3():
    json_string = '[true, {foo:]false}'
    with pytest.raises(JSON5DecodeError):
        loads(json_string)


@pytest.mark.parametrize('space', ['\u1680', '\u2000', '\u2003', '\u202f', '\u205f', '\u3000'])
def test_unicode_space_separators(space):
    text = f'[1,{space}2]'
    assert loads(text) == [1, 2]
    assert dumps(loads(text, loader=ModelLoader()), dumper=ModelDumper()) == text


def test_next_line_is_not_json5_whitespace():
    with pytest.raises(JSON5DecodeError):
        loads('[\u0085]')
