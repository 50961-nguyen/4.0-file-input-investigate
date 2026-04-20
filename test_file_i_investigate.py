import pytest
from file_i_investigate import main


class MockFile:
    def __init__(self):
        self.data = ["Name1\n", "Name2\n", "Name3\n"]
    
    def readlines(self):
        return self.data
    
    def read(self):
        assert False, "Please don't use read() function"

    def readline(self):
        assert False, "Please don't use readline() function"


class MockReader:
    def __init__(self, file_name):
        assert file_name == "names.txt", "Please read from the names.txt file"

    def __enter__(self):
        return MockFile()

    def __exit__(self, *args, **kwargs):
        pass


def test_file_investigate(monkeypatch, capsys):
    monkeypatch.setattr("builtins.open", lambda file_name, **kwargs: MockReader(file_name))
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello Name1!\nHello Name2!\nHello Name3!\n"