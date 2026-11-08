"""Project documented with autosummary."""


class Foo:
    """Foo test class."""

    def meth(self) -> int:
        """Test method."""


def bar() -> Foo:
    """
    Bar test function.

    .. code:: python

       from autosummary_project import bar
       bar().meth()
    """
