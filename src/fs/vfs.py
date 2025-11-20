class PermissionError(Exception):
    pass


class VNode:
    def __init__(self, name, owner="root", is_dir=False, mode="rwxr-x---"):
        self.name = name
        self.owner = owner
        self.is_dir = is_dir
        self.mode = mode
        self.children = {} if is_dir else None
        self.data = b"" if not is_dir else None

    def can_read(self, user: str) -> bool:
        if user == self.owner:
            return "r" in self.mode[:3]
        return "r" in self.mode[3:6]

    def can_write(self, user: str) -> bool:
        if user == self.owner:
            return "w" in self.mode[:3]
        return "w" in self.mode[3:6]