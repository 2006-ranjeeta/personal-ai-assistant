from skills.folder_skill import FolderSkill

skill_registry = {
    "OPEN_DESKTOP": FolderSkill("OPEN_DESKTOP", "desktop"),
    "OPEN_DOWNLOADS": FolderSkill("OPEN_DOWNLOADS", "downloads"),
    "OPEN_DOCUMENTS": FolderSkill("OPEN_DOCUMENTS", "documents"),
    "OPEN_HOME": FolderSkill("OPEN_HOME", "home"),
}
