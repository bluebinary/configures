from __future__ import annotations


class Runtime(object):
    """The Runtime class holds and provides access to application runtime info."""

    _instance: Runtime = None
    _attributes: dict[str, object] = None

    def __new__(cls, **attributes: dict[str, object]) -> Runtime:
        """Ensures that the Runtime class is always created as a singleton."""

        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self, **attributes: dict[str, object]):
        """Supports initialising the Runtime class with key/value pair attribute data."""

        if self._attributes is None:
            self._attributes: dict[str, object] = {}

        for key, value in attributes.items():
            self._attributes[key] = value

    def __getattr__(self, name: str) -> object:
        """Supports getting an attribute, if set, or raises an error otherwise."""

        if name.startswith("_"):
            return super().__getattr__(name)
        elif name in self._attributes:
            return self._attributes[name]
        else:
            raise AttributeError(
                f"No '{name}' attribute exists on the '{self.__class__.__name__}' class!"
            )

    def __setattr__(self, name: str, value: object):
        """Supports setting an attribute and its value."""

        if name.startswith("_"):
            return super().__setattr__(name, value)
        else:
            self._attributes[name] = value

    def __delattr__(self, name: str):
        """Supports deleting an attribute."""

        if name.startswith("_"):
            return super().__detattr__(name)
        elif name in self._attributes:
            del self._attributes[name]

    def has(self, name: str) -> bool:
        """Supports checking if an attribute exists or not."""

        if not isinstance(name, str):
            raise TypeError("The 'name' argument must have a string value!")

        return hasattr(self, name)

    def get(self, name: str, default: object = None) -> object:
        """Supports getting an attribute, if set, or returns the default otherwise."""

        if not isinstance(name, str):
            raise TypeError("The 'name' argument must have a string value!")

        if hasattr(self, name):
            return getattr(self, name)

        return default

    def set(self, name: str, value: object) -> Runtime:
        """Supports setting an attribute and its value."""

        if not isinstance(name, str):
            raise TypeError("The 'name' argument must have a string value!")

        setattr(self, name, value)

        return self

    def unset(self, name: str) -> Runtime:
        """Supports deleting (unsetting) an attribute."""

        if not isinstance(name, str):
            raise TypeError("The 'name' argument must have a string value!")

        delattr(self, name)

        return self
