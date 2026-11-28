from pyindent import write
import pytest

def test_repr():
    with write.IndentWriter(".generated/test") as writer:
        print(repr(writer))

def test_str():
    with write.IndentWriter(".generated/test") as writer:
        with pytest.raises(TypeError):
            str(writer)