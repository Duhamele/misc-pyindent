import pytest

from pyindent import IndentWriter

def test_write_raise():
    with IndentWriter(".generated/__raise__.txt") as writer:
        with pytest.raises(ValueError):
            writer.write_line(-1)
        with pytest.raises(ValueError):
            writer.set_indent(-1)
        with pytest.raises(ValueError):
            writer.write_line_empty(-1)
        writer.close()
        with pytest.raises(ValueError):
            writer.write_line_empty(1)
        with pytest.raises(ValueError):
            writer.write("gf")
        with pytest.raises(ValueError):
            writer.write_multiline("fvev")
        with pytest.raises(ValueError):
            writer.write_line(1)
