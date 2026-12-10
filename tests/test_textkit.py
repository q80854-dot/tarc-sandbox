from sandbox.textkit import slugify, word_count


def test_word_count():
    assert word_count("") == 0
    assert word_count("hello  TARC world") == 3


def test_slugify():
    assert slugify("Hello, TARC World!") == "hello-tarc-world"
    assert slugify("   ") == ""
