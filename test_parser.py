import pytest
from parser import parse_config

def test_number():
    cfg = parse_config("array(123)")
    assert cfg["values"] == [[123]]
    assert cfg["constants"] == {}

def test_negative_number():
    cfg = parse_config("array(-42)")
    assert cfg["values"] == [[-42]]

def test_single_line_comment():
    cfg = parse_config("\\ comment\narray(1,2)")
    assert cfg["values"] == [[1, 2]]

def test_multiline_comment():
    cfg = parse_config("/* multi\nline */ array(3,4)")
    assert cfg["values"] == [[3, 4]]

def test_array():
    cfg = parse_config("array(1,2,3)")
    assert cfg["values"] == [[1, 2, 3]]

def test_nested_array():
    cfg = parse_config("array(1,array(2,3))")
    assert cfg["values"] == [[1, [2, 3]]]

def test_constant_definition():
    cfg = parse_config("def a = 10; array(a)")
    assert cfg["values"] == [[10]]
    assert cfg["constants"]["a"] == 10

def test_multiple_constants():
    cfg = parse_config("def a=5; def b=7; array(a,b)")
    assert cfg["values"] == [[5, 7]]
    assert cfg["constants"]["a"] == 5
    assert cfg["constants"]["b"] == 7

def test_sum_expression():
    cfg = parse_config("array($[+ 1 2 3])")
    assert cfg["values"] == [[6]]

def test_max_expression():
    cfg = parse_config("array($[max 1 5 3])")
    assert cfg["values"] == [[5]]

def test_min_expression():
    cfg = parse_config("array($[min 1 5 3])")
    assert cfg["values"] == [[1]]

def test_nested_expression():
    cfg = parse_config("array($[+ 1 $[max 2 3]])")
    assert cfg["values"] == [[4]]

def test_expression_with_constants():
    cfg = parse_config("def a=10; def b=20; array($[+ a b])")
    assert cfg["values"] == [[30]]

def test_multiple_arrays():
    cfg = parse_config("array(1) array(2) array(3)")
    assert cfg["values"] == [[1], [2], [3]]

def test_graphics_config():
    cfg_text = """
    \\ Графические настройки
    def width = 1920;
    def height = 1080;
    def max_fps = 144;
    def min_fps = 30;
    def target = $[max 60 $[min max_fps min_fps]];
    def quality = 8;

    array(
        width,
        height,
        $[+ width height],
        max_fps,
        min_fps,
        target,
        quality,
        $[max width height],
        $[min max_fps min_fps]
    )
    """
    cfg = parse_config(cfg_text)
    values = cfg["values"][0]
    constants = cfg["constants"]
    assert constants["width"] == 1920
    assert constants["height"] == 1080
    assert constants["max_fps"] == 144
    assert constants["min_fps"] == 30
    assert constants["target"] == 60
    assert constants["quality"] == 8
    assert values == [1920,1080,3000,144,30,60,8,1920,30]

def test_unknown_constant_error():
    with pytest.raises(SystemExit):
        parse_config("array(x)")

def test_syntax_error():
    with pytest.raises(SystemExit):
        parse_config("array(1,)")
