


class IndentWriter:

    def __init__(self, filename:str, mode: str = "a", indent_char: str = "\t", level_indent: int = 0):
        """
                Initializes an indented file writer.

                Args:
                    filename (str): Path to the file to open.
                    mode (str): File opening mode. Must be "a" (append), "w" (write)
                        or "x" (exclusive creation). Defaults to "a".
                    indent_char (str): Character or string used for indentation.
                        Defaults to a tabulation character.
                    level_indent (int): Initial indentation level. Must be non-negative.
                        Defaults to 0.

                Raises:
                    ValueError: If mode is invalid, level_indent is negative,
                        or indent_char is empty.
                """
        self._closed = True #the file opened not
        match mode:
            case "a" | "w" | "x":
                pass
            case _:
                raise ValueError("Invalid mode")
        if level_indent < 0:
            raise ValueError("Invalid level indent")
        if not self._valid_indent_char(indent_char):
            raise ValueError("Invalid indent_char")#?
        self._file = open(filename, mode)
        self._indent_char = indent_char
        self._level_indent = level_indent
        self._closed = False

    def __enter__(self)->"IndentWriter":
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

    def close(self)->"IndentWriter":
        """
        Closes the file and sets the IndentWriter instance to a closed state.

        Returns:
            IndentWriter: The IndentWriter instance itself, allowing for method chaining.
        """
        if not self._closed:
            self._file.close()
            self._closed = True
            self._file = None
        return self

    def destroy(self)->None:
        """
        Free the data of the IndentWriter instance and closes the instance.
        """
        self.close()
        self._file = None


    def indent(self, value: int = 1)->"IndentWriter":
        """
        Indent the indentation level

        Args:
            value (int): Level indentation adding. Defaults to 1.
        """
        self._level_indent = max(0, self._level_indent + value)
        return self


    def dedent(self, value: int = 1)->"IndentWriter":
        """
            Dedent the indentation level

            Args:
                value (int): Level indentation subbing. Defaults to 1.
            """
        self._level_indent = max(0, self._level_indent - value)
        return self

    def set_indent(self, value: int)->"IndentWriter":
        """
            Set the indentation level
            Args:
                value (int): Level indentation.
            Raises:
                ValueError: If value is negative.
            """
        if value < 0:
            raise ValueError("Invalid level indent")
        self._level_indent = value
        return self

    def get_indent(self) -> int:
        """
        Get the indentation level
        Returns:
            int: Level indentation.
        """
        return self._level_indent

    def set_char_indent(self,char:str)->"IndentWriter":
        """
        Set the indentation char
        Args:
            char (str): Char to set indentation char.
        Returns:
            IndentWriter: The IndentWriter instance itself, allowing for method chaining.
        """
        if not self._valid_indent_char(char):
            raise ValueError("Invalid indentation char")
        self._indent_char = char
        return self
    def get_char_indent(self)->str:
        """
        Get the indentation char
        Returns:
            str: the indentation char.
        """
        return self._indent_char



    def write(self, s: str)->"IndentWriter":
        """
        Write a string to the IndentWriter instance.
        Args:
            s (str): String to write to the IndentWriter instance.
        Raises:
            ValueError: If the instance is closed.
        """
        if self._closed:
            raise ValueError("Cannot write to closed file")
        self._file.write(f"{self._indent_char*self._level_indent}{s}\n")
        return self

    def write_line_empty(self,nb_line:int=1)->"IndentWriter":
        """
        Write an empty line to the IndentWriter instance.
        Args:
            nb_line (int): Number of lines to write to the IndentWriter instance. Defaults to 1.
        Raises:
            ValueError: If the instance is closed, nb_line is negative.
        """
        if nb_line < 0:
            raise ValueError("Invalid number line ")
        if nb_line == 0:
            pass
        if not self._closed:
            self._file.write("\n"*nb_line)
        else:
            raise ValueError("Cannot write to closed file")
        return self

    def write_line(self,nb_line:int=1)->"IndentWriter":
        """
        Write a line to the IndentWriter instance.
        Args:
            nb_line (int): Number of lines to write to the IndentWriter instance. Defaults to 1.
        Raises:
            ValueError: If the instance is closed, nb_line is negative.
        Returns:
            IndentWriter: The IndentWriter instance itself, allowing for method chaining.
        """
        if nb_line < 0:
            raise ValueError("Invalid number line ")
        if nb_line == 0:
            pass
        if not self._closed:
            self._file.write(f"{self._indent_char*self._level_indent}\n"*nb_line)
        else:
            raise ValueError("Cannot write to closed file")
        return self

    def write_multiline(self,paragraphe:str)->"IndentWriter":
        """
        Write a multi-line string to the IndentWriter instance.
        Args:
            paragraphe(str): Multi-line string to write to the IndentWriter instance.
        Raises:
            ValueError: If the instance is closed.
        Returns:
            IndentWriter: The IndentWriter instance itself, allowing for method chaining.
        """
        if not self._closed:
            paragraphe=paragraphe.split("\n")
            for line in paragraphe:
                self.write(line)
        else:
            raise ValueError("Cannot write to closed file")
        return self

    def flush(self)->"IndentWriter":
        """
        Flush the IndentWriter instance.
        Returns:
            IndentWriter: The IndentWriter instance itself, allowing for method chaining.
        """
        if not self._closed:
            self._file.flush()
        return self
    @staticmethod
    def _valid_indent_char(char:str)->bool:
        return not char.find("\n")
