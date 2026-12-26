"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.bytesFile import *

PNG_CONTENT = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"

class Test_bytesFile_f(unittest.TestCase):
    """
        functional testing class of the BytesFile

            test scenarios:
                1. Follow of a bytes file on the disk (creation, replacement, append, deletion)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Cloning, comparison (__eq__, __ne__) & diff tracking
                4. Format recognized whatever the extension
                5. Very big file: only the beginning is read
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.photoPath = str(Path(self.directory) / "photo été.png")

    def tearDown(self):
        self.tempDir.cleanup()

    def test_scenario_follow_bytes_file(self):
        bytesFile = BytesFile(self.photoPath, readOnly=False)
        assert bytesFile.fileExists == False
        assert bytesFile.bytesIsAnalyzed == False

        assert BytesFileTool.write_bytes_file(bytesFile.filePath, PNG_CONTENT) == True
        assert bytesFile.refresh() == True
        assert bytesFile.fileExists == True
        assert bytesFile.bytesIsAnalyzed == True
        assert bytesFile.bytesFormat == "png"
        assert bytesFile.bytesIsBinary == True

        assert BytesFileTool.append_bytes_file(bytesFile.filePath, b"\x00\x01") == True
        assert bytesFile.refresh() == True
        assert bytesFile.fileSize == len(PNG_CONTENT) + 2
        assert bytesFile.bytesFormat == "png"

        assert FileTool.write_file(bytesFile.filePath, "été") == True
        assert bytesFile.refresh() == True
        assert bytesFile.bytesIsAnalyzed == True
        assert bytesFile.bytesFormat == ""
        assert bytesFile.bytesIsBinary == False

        assert FileTool.delete_file(bytesFile.filePath) == True
        assert bytesFile.refresh() == True
        assert bytesFile.fileExists == False
        assert bytesFile.bytesIsAnalyzed == False
        assert bytesFile.isConform == True

    def test_scenario_serialization_pipeline(self):
        BytesFileTool.write_bytes_file(self.photoPath, PNG_CONTENT)
        sourceFile = BytesFile(self.photoPath, readOnly=False, tags=["photo"])

        exportedBytes = sourceFile.to_bytes()

        for reconstructed in (BytesFile.__init_from_dict__(sourceFile.to_dict()), BytesFile.__init_from_json__(sourceFile.to_json()), BytesFile.__init_from_bytes__(exportedBytes)):
            assert isinstance(reconstructed, BytesFile)
            assert reconstructed == sourceFile
            assert reconstructed.checksum == sourceFile.checksum
            assert reconstructed.bytesFormat == "png"

        targetFile = BytesFile(readOnly=False)
        assert targetFile.from_bytes(exportedBytes) == True
        assert targetFile == sourceFile

    def test_scenario_clone_and_diff_tracking(self):
        BytesFileTool.write_bytes_file(self.photoPath, PNG_CONTENT)

        with freeze_time("2026-01-01 09:00:00"):
            original = BytesFile(self.photoPath, readOnly=False)
            cloneFile = original.clone()
            assert isinstance(cloneFile, BytesFile)
            assert cloneFile != original

            cloneFile._uuid = original.uuid
            assert cloneFile == original
            assert original.diff(cloneFile) == {}

        BytesFileTool.write_bytes_file(self.photoPath, b"%PDF-1.7")
        assert cloneFile.refresh() == True
        differences = original.diff(cloneFile)
        assert differences["bytesFormat"] == {"old": "png", "new": "pdf"}
        assert "bytesIsBinary" not in differences

    def test_scenario_other_extension(self):
        # a program hidden behind the extension of an image
        BytesFileTool.write_bytes_file(self.photoPath, b"MZ\x90\x00\x03")

        bytesFile = BytesFile(self.photoPath)
        assert bytesFile.fileExtension == ".png"
        assert bytesFile.bytesFormat == "exe"

    def test_scenario_big_file(self):
        with Path(self.photoPath).open("wb") as fileHandle:
            fileHandle.write(PNG_CONTENT)
            fileHandle.truncate(50_000_000)

        with mock.patch.object(BytesFileTool, "read_bytes_file", side_effect=AssertionError("all the content is loaded")):
            bytesFile = BytesFile(self.photoPath, includeChecksum=False)
        assert bytesFile.fileSize == 50_000_000
        assert bytesFile.fileChecksum == ""
        assert bytesFile.bytesFormat == "png"