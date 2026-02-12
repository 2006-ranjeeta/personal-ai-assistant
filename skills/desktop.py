from skills.base import BaseSkill
from skills.filesystem import open_folder

class OpenDesktopSkill(BaseSkill):
    name = "OPEN_DESKTOP"
    description = "Opens the user's desktop folder"

    def execute(self, message: str) -> str:
        return open_folder("desktop")
