import json

#Dùng class để quản lý FS
class Disk:

    #Khởi tạo hệ thống FS
    def __init__(self, disk_name, disk_symbol, disk_content=None):
        self.disk_name = disk_name
        self.disk_symbol = disk_symbol
        with open(f"disks/{self.disk_symbol}.json", "r") as d:
            self.disk_content = json.load(d).get("disk_content", {}) #Nó sẽ là chính nó khi có dữ liệu, còn không thì sẽ là {}

    #Info đĩa
    def __str__(self):
        return f"Disk name: {self.disk_name}\nDisk symbol: {self.disk_symbol}"

    #Debug info đĩa
    def debug_info(self):
        return f"Disk name: {self.disk_name}\nDisk symbol: {self.disk_symbol}\nDisk RAM location: {hex(id(self))}"

    #Đọc đĩa
    def read_disk(self):
        with open(f"disks/{self.disk_symbol}.json", "r") as d:
            data = json.load(d)
            if data.get("filesys_name") != "DotFS":
                raise ValueError("Invalid filesystem format")
            self.disk_name = data.get("disk_name")
            self.disk_symbol = data.get("disk_symbol")
            self.disk_content = data.get("disk_content", {})

    #Ghi đĩa
    def write_disk(self):
        data = {
            "filesys_name": "DotFS",
            "disk_name": self.disk_name,
            "disk_symbol": self.disk_symbol,
            "disk_content": self.disk_content
        }

        with open(f"disks/{self.disk_symbol}.json", "w") as d:
            json.dump(data, d, indent=4) #Dùng để ghi dữ liệu vào đĩa

    #Tạo thư mục mới
    def create_dir(self, name):
        if name in self.disk_content:
            raise NameError(f'Directory "{name}" already exists')
        self.disk_content[name] = {"type": "directory", "content": {}} #Dùng để tạo một dir trong disk_content cùng với attributes của nó
        self.write_disk()
        return f'Directory "{name}" created'

    #Liệt kê các thư mục
    def list_dir(self):
        self.read_disk()
        temp = []
        for name, attr in self.disk_content.items(): #name là key, attr là value (dictionary) của key đó
            if attr["type"] == "directory":
                temp.append(name)
        return f"Directories:\n{temp}"

    #Liệt kê các file
    def list_files(self):
        self.read_disk()
        temp = []
        for name, attr in self.disk_content.items():
            if attr["type"] == "file":
                temp.append(name)
        return f"Files:\n{temp}"

    #Liệt kê tất cả
    def list_all(self):
        self.read_disk()
        return f"Directories and files: \n{list(self.disk_content.keys())}"

    #Tạo file
    def create_file(self, name, content = None):
        if name in self.disk_content:
            raise NameError(f'File "{name}" already exists')
        self.disk_content[name] = {"type": "file", "content": content if content is not None else "" }
        self.write_disk()
        return f'File {name} created'

    #Xóa file và thư mục 
    def delete(self, name, recur=False):
        if not name in self.disk_content:
            raise NameError(f'No file or directory named "{name}"')
        is_dir = False 
        if self.disk_content[name]["type"] == "directory":
            is_dir = True
        if is_dir == True and self.disk_content[name]["content"] != {} and recur == False:
            return f'Directory "{name}" is not empty'
        else:
            del self.disk_content[name]
            self.write_disk()
        self.write_disk()
        if is_dir == True:
            return f'Directory "{name}" deleted'
        else:
            return f'File "{name}" deleted'

    #Chỉnh sửa tên file và thư mục
    def rename(self, name, new_name):
        if not name in self.disk_content:
            raise NameError(f'No file or directory named "{name}"')
        if new_name in self.disk_content:
            raise NameError(f'File or directory "{new_name}" already exists')
        self.disk_content[new_name] = self.disk_content[name]
        del self.disk_content[name]
        self.write_disk()
        return f'"{name}" renamed to "{new_name}"'

    #Đặt lại đĩa
    def reset_disk(self):
        self.disk_content = {}
        self.write_disk()
        return "Disk reset successfully"
