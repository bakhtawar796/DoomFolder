class FileData:
    def __init__(self, name, extension, size, path, created_time, modified_time):
        self.name = name
        self.extension = extension
        self.size = size
        self.path = path
        self.created_time = created_time
        self.modified_time = modified_time

    def display(self):
        print(f"Name: {self.name}")
        print(f"Extension: {self.extension}")
        print(f"Size: {self.size} bytes")
        print(f"Path: {self.path}")
        print(f"Created: {self.created_time}")
        print(f"Modified: {self.modified_time}")