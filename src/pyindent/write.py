


class IndentWriter:
    def __init__(self, filename, mode: str = "a", indent_char: str = "\t", level_indent: int = 0):
        self._closed = True #the file opened not
        match mode:
            case "a" | "w" | "x":
                pass
            case _:
                raise ValueError("Invalid mode")
        if level_indent < 0:
            raise ValueError("Invalid level indent")
        if indent_char == "":
            raise ValueError("Invalid indent_char")
        self._file = open(filename, mode)
        self._indent_char = indent_char
        self._level_indent = level_indent
        self._closed = False

    def __enter__(self)->IndentWriter:
        return self

    def __exit__(self, exc_type: object, exc_val: object, exc_tb: object) -> None:
        self.close()

    def __del__(self)->None:
        self.close()

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._file=}, {self._level_indent=}, {self._indent_char=}, {self._closed=})"

    __str__     = None
    __eq__      = None
    __hash__    = None
    __ge__      = None
    __ne__      = None
    __gt__      = None
    __lt__      = None
    __le__      = None

    def close(self)->IndentWriter:
        if not self._closed:
            self._file.close()
            self._closed = True
            self._file = None
        return self

    def destroy(self)->None:
        self.close()
        self._file = None


    def indent(self, value: int = 1)->IndentWriter:
        self._level_indent = max(0, self._level_indent + value)
        return self

    def dedent(self, value: int = 1)->IndentWriter:
        self._level_indent = max(0, self._level_indent - value)
        return self

    def set_indent(self, value: int)->IndentWriter:
        if value < 0:
            raise ValueError("Invalid level indent")
        self._level_indent = value
        return self

    def get_indent(self) -> int:
        return self._level_indent

    def write(self, s: str)->IndentWriter:
        if self._closed:
            raise ValueError("Cannot write to closed file")
        self._file.write(f"{self._indent_char*self._level_indent}{s}\n")
        return self

    def write_line_empty(self,nb_line:int=1)->IndentWriter:
        if nb_line < 0:
            raise ValueError("Invalid number line ")
        if nb_line == 0:
            pass
        if not self._closed:
            self._file.write("\n"*nb_line)
        return self

    def write_line(self,nb_line:int=1)->IndentWriter:
        if nb_line < 0:
            raise ValueError("Invalid number line ")
        if nb_line == 0:
            pass
        if not self._closed:
            self._file.write(f"{self._indent_char*self._level_indent}\n"*nb_line)
        return self

    def write_multiline(self,paragraphe:str)->IndentWriter:
        if not self._closed:
            paragraphe=paragraphe.split("\n")
            for line in paragraphe:
                self.write(line)
        return self

    def flush(self)->IndentWriter:
        if not self._closed:
            self._file.flush()
        return self

