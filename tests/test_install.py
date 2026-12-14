from tests import library


def test_version_is_root_level_attribute():
    assert library.__version__
