"""extra import"""
import os
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.utils.folders.folder import *

class Test_folder_f(unittest.TestCase):
    """
        functional testing class of the Folder

            test scenarios:
                1. Follow of a folder on the disk (creation, modification, rename, deletion)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Cloning, comparison (__eq__, __ne__) & diff tracking
                4. Relative path kept after a change of the current directory
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FolderTool.get_folder_path(self.tempDir.name)
        self.reportPath = str(Path(self.directory) / "rapports été")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_folder(self):
        folder = Folder(self.reportPath, includeContent=True, readOnly=False)
        assert folder.folderExists == False

        assert FolderTool.create_folder(folder.folderPath) == True
        assert folder.refresh() == True
        assert folder.folderExists == True
        assert folder.folderIsEmpty == True
        assert folder.folderSize == 0

        Path(folder.folderPath, "version 1.txt").write_bytes(b"version 1")
        os.utime(folder.folderPath, (1_700_000_060, 1_700_000_060))
        assert folder.refresh() == True
        assert folder.folderIsEmpty == False
        assert folder.folderSize == 9
        assert folder.folderFileCount == 1
        assert folder.folderModificationDatetime == datetime.fromtimestamp(1_700_000_060, tz=timezone.utc)

        assert FolderTool.rename_folder(folder.folderPath, "archive") == True
        folder.folderPath = str(Path(folder.folderParentDirectory) / "archive")
        assert folder.folderExists == True
        assert folder.folderName == "archive"

        assert FolderTool.delete_folder(folder.folderPath, deleteContent=True) == True
        assert folder.refresh() == True
        assert folder.folderExists == False
        assert folder.isConform == True

    def test_scenario_serialization_pipeline(self):
        FolderTool.create_folder(self.reportPath)
        Path(self.reportPath, "data.txt").write_bytes(b"content")
        sourceFolder = Folder(self.reportPath, includeContent=True, readOnly=False, tags=["report"])

        exportedDict = sourceFolder.to_dict()
        exportedJson = sourceFolder.to_json()
        exportedBytes = sourceFolder.to_bytes()

        for reconstructed in (Folder.__init_from_dict__(exportedDict), Folder.__init_from_json__(exportedJson), Folder.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, Folder)
            assert reconstructed == sourceFolder
            assert reconstructed.checksum == sourceFolder.checksum
            assert reconstructed.folderName == "rapports été"
            assert reconstructed.folderModificationDatetime == sourceFolder.folderModificationDatetime

        targetFolder = Folder(readOnly=False)
        assert targetFolder.from_bytes(exportedBytes) == True
        assert targetFolder == sourceFolder

    def test_scenario_clone_and_diff_tracking(self):
        FolderTool.create_folder(self.reportPath)
        Path(self.reportPath, "data.txt").write_bytes(b"content")

        with freeze_time("2026-01-01 09:00:00"):
            original = Folder(self.reportPath, includeContent=True, readOnly=False)
            cloneFolder = original.clone()
            assert cloneFolder != original

            cloneFolder._uuid = original.uuid
            assert cloneFolder == original
            assert original.diff(cloneFolder) == {}

        Path(self.reportPath, "data.txt").write_bytes(b"longer content")
        assert cloneFolder.refresh() == True
        differences = original.diff(cloneFolder)
        assert differences["folderSize"] == {"old": 7, "new": 14}
        assert "folderFileCount" not in differences
        assert "folderName" not in differences

    def test_scenario_relative_path(self):
        FolderTool.create_folder(self.reportPath)
        Path(self.reportPath, "data.txt").write_bytes(b"content")
        currentDirectory = os.getcwd()

        try:
            os.chdir(self.directory)
            folder = Folder("rapports été", readOnly=False)
        finally:
            os.chdir(currentDirectory)

        assert folder.folderPath == self.reportPath
        assert folder.refresh() == True
        assert folder.folderExists == True