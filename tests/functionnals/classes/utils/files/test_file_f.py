"""extra import"""
import os
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.file import *

class Test_file_f(unittest.TestCase):
    """
        functional testing class of the File

            test scenarios:
                1. Follow of a file on the disk (creation, modification, rename, deletion)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Cloning, comparison (__eq__, __ne__) & diff tracking
                4. Relative path kept after a change of the current directory
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.reportPath = str(Path(self.directory) / "rapport été.txt")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_file(self):
        file = File(self.reportPath, readOnly=False)
        assert file.fileExists == False

        assert FileTool.write_file(file.filePath, "version 1") == True
        assert file.refresh() == True
        assert file.fileExists == True
        assert file.fileSize == 9
        firstChecksum = file.fileChecksum

        os.utime(file.filePath, (1_700_000_000, 1_700_000_000))
        assert FileTool.append_file(file.filePath, " and 2") == True
        os.utime(file.filePath, (1_700_000_060, 1_700_000_060))
        assert file.refresh() == True
        assert file.fileSize == 15
        assert file.fileChecksum != firstChecksum
        assert file.fileModificationDatetime == datetime.fromtimestamp(1_700_000_060, tz=timezone.utc)

        assert FileTool.rename_file(file.filePath, "archive.bak") == True
        file.filePath = str(Path(file.fileDirectory) / "archive.bak")
        assert file.fileExists == True
        assert file.fileExtension == ".bak"

        assert FileTool.delete_file(file.filePath) == True
        assert file.refresh() == True
        assert file.fileExists == False
        assert file.isConform == True

    def test_scenario_serialization_pipeline(self):
        FileTool.write_file(self.reportPath, "content")
        sourceFile = File(self.reportPath, readOnly=False, tags=["report"])

        exportedDict = sourceFile.to_dict()
        exportedJson = sourceFile.to_json()
        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (File.__init_from_dict__(exportedDict), File.__init_from_json__(exportedJson), File.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, File)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.fileName == "rapport été.txt"
            assert reconstructed.fileModificationDatetime == sourceFile.fileModificationDatetime

        targetFile = File(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        FileTool.write_file(self.reportPath, "content")

        with freeze_time("2026-01-01 09:00:00"):
            original = File(self.reportPath, readOnly=False)
            cloneFile = original.clone()
            assert cloneFile != original

            cloneFile._uuid = original.uuid
            assert cloneFile == original
            assert original.diff(cloneFile) == {}

        FileTool.write_file(self.reportPath, "longer content")
        assert cloneFile.refresh() == True
        differences = original.diff(cloneFile)
        assert differences["fileSize"] == {"old": 7, "new": 14}
        assert "fileChecksum" in differences
        assert "fileName" not in differences

    def test_scenario_relative_path(self):
        FileTool.write_file(self.reportPath, "content")
        currentDirectory = os.getcwd()

        try:
            os.chdir(self.directory)
            file = File("rapport été.txt", readOnly=False)
        finally:
            os.chdir(currentDirectory)

        assert file.filePath == self.reportPath
        assert file.refresh() == True
        assert file.fileExists == True