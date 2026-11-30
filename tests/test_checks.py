from santa_portal import checks


def make_day(root, part_1_passes):
    tests = root / "day_99" / "tests"
    tests.mkdir(parents=True)
    (tests / "test_part_1_greeting.py").write_text(f"def test_one():\n    assert {part_1_passes}\n")
    (tests / "test_part_2.py").write_text("def test_two():\n    assert False\n")
    return tests


def test_a_part_is_fixed_when_all_its_tests_pass(tmp_path):
    make_day(tmp_path, part_1_passes=True)
    assert checks.fixed_parts("day_99", root=tmp_path) == {1: True, 2: False}


def test_the_tests_run_again_once_the_day_changes(tmp_path):
    tests = make_day(tmp_path, part_1_passes=False)
    assert checks.fixed_parts("day_99", root=tmp_path)[1] is False
    (tests / "test_part_1_greeting.py").write_text("def test_one():\n    assert True\n")
    assert checks.fixed_parts("day_99", root=tmp_path)[1] is True


def test_a_day_without_tests_has_no_parts(tmp_path):
    (tmp_path / "day_99").mkdir()
    assert checks.fixed_parts("day_99", root=tmp_path) == {}


def test_a_day_whose_code_wont_load_shows_as_broken(tmp_path):
    tests = make_day(tmp_path, part_1_passes=True)
    (tmp_path / "day_99" / "__init__.py").write_text("")
    (tmp_path / "day_99" / "code.py").write_text("def broken(:\n    pass\n")
    for part in ("test_part_1_greeting.py", "test_part_2.py"):
        (tests / part).write_text("from day_99 import code\n\ndef test_it():\n    assert True\n")
    assert checks.fixed_parts("day_99", root=tmp_path) == {1: False, 2: False}
