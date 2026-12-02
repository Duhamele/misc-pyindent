import filecmp

import pytest

from pyindent import IndentWriter

def test_write():
    with IndentWriter(".generated/__test__.txt",level_indent=1,mode='w') as writer:
        writer.write("test")
        writer.indent()
        writer.write("test")
        writer.dedent()
        writer.write("Test")
        writer.set_indent(4)
        writer.write("Test")
    assert filecmp.cmp(".generated/__test__.txt","tests/data/test.txt",shallow=False)
def test_write_close():
    write=IndentWriter(".generated/__empty__.txt",level_indent=1,mode='w')
    write.close()
    with pytest.raises(ValueError):
        write.write("test")
    write.destroy()
    with pytest.raises(ValueError):
        write.write("test")
    write = IndentWriter(".generated/__empty__.txt", level_indent=1, mode='w')
    write.destroy()
    with pytest.raises(ValueError):
        write.write("test")
def test_write_line():
    write=IndentWriter(".generated/__test_write_line__.txt",level_indent=1,mode='w')
    write.set_indent(2)
    write.set_char_indent('a')
    write.write_line_empty(2)
    write.write("Text")
    write.set_indent(3)
    write.write_multiline("Text\ntest")
    write.write_line(1)
    write.close()
    assert filecmp.cmp(".generated/__test_write_line__.txt","tests/data/test_empty.txt",shallow=False)

