class FileReader:
    def __init__(self, filename):
        self.filename = filename

    def read(self) -> list[str]:
        with open(self.filename) as file:
            return file.readlines()