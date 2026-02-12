from skills.filesystem import open_folder

class FolderSkill:
    def __init__(self, name: str, folder_name: str):
        self.name = name
        self.folder_name = folder_name

    def execute(self, message: str) -> str:
        return open_folder(self.folder_name)
