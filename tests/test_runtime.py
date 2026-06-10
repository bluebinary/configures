from configures import (
    Runtime,
)


def test_runtime_instantiation():
    """Test the instantiation and functionality of the Runtime class."""

    runtime = Runtime()

    assert isinstance(runtime, Runtime)


def test_runtime_instantiation_as_singleton():
    """Test the instantiation and functionality of the Runtime class."""

    runtime_a = Runtime()

    assert isinstance(runtime_a, Runtime)

    runtime_b = Runtime()

    assert isinstance(runtime_b, Runtime)

    assert runtime_a is runtime_b


def test_runtime_attribute_setter():
    """Test the instantiation and functionality of the Runtime class."""

    runtime = Runtime()

    runtime.a = 123


def test_runtime_attribute_getter():
    """Test the instantiation and functionality of the Runtime class."""

    runtime = Runtime()

    assert hasattr(runtime, "a")
    assert isinstance(runtime.a, int)
    assert runtime.a == 123


def test_runtime_attribute_deleter():
    """Test the instantiation and functionality of the Runtime class."""

    runtime = Runtime()

    assert hasattr(runtime, "a")
    assert isinstance(runtime.a, int)
    assert runtime.a == 123

    del runtime.a

    assert not hasattr(runtime, "a")


def test_runtime_set_method():
    """Test the instantiation and functionality of the Runtime class."""

    runtime = Runtime()

    runtime.set("a", 123)


def test_runtime_has_method():
    """Test the instantiation and functionality of the Runtime class."""

    runtime = Runtime()

    assert runtime.has("a")


def test_runtime_get_method():
    """Test the instantiation and functionality of the Runtime class."""

    runtime = Runtime()

    value = runtime.get("a")

    assert isinstance(value, int)
    assert value == 123


def test_runtime_unset_method():
    """Test the instantiation and functionality of the Runtime class."""

    runtime = Runtime()

    runtime.unset("a")

    assert not runtime.has("a")
