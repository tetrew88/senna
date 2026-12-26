"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.bytesFile import *

PNG_CONTENT = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"

class Test_bytesFile_u(unittest.TestCase):
    """
        testing class of the BytesFile

            attribute:
                bytesFile: class to test

            test list:
                class conformity
                creation
                creation without file
                properties
                readOnly properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                        read_bytes_sample
                        is_bytes_binary
                        search_bytes_format
                        search_bytes_informations
                        search_file_informations
                    check methods:
                        check of each attribute
                        check_attributes_conformity
                    restore methods:
                        restore_file_informations
                    refresh methods:
                        refresh
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__
    """

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "sample.png")
        BytesFileTool.write_bytes_file(self.samplePath, PNG_CONTENT)

        self.bytesFile = BytesFile(
            filePath=self.samplePath,
            includeChecksum=True,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["bytesTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.bytesFile, BytesFile)
        assert isinstance(self.bytesFile, File)
        assert isinstance(self.bytesFile, MainClass)
        assert self.bytesFile.classType == "BytesFile"
        assert self.bytesFile.className == "BytesFile"
        assert self.bytesFile.isConform == True

    def test_creation(self):
        assert self.bytesFile.filePath == self.samplePath
        assert self.bytesFile.fileExtension == ".png"
        assert self.bytesFile.fileSize == 16
        assert self.bytesFile.id == 1
        assert self.bytesFile.priority == 2
        assert self.bytesFile.tags == ["bytesTag"]
        assert self.bytesFile.bytesIsAnalyzed == True
        assert self.bytesFile.bytesFormat == "png"
        assert self.bytesFile.bytesIsBinary == True

        # the content is searched even without the checksum of the file
        withoutChecksum = BytesFile(self.samplePath, includeChecksum=False)
        assert withoutChecksum.fileChecksum == ""
        assert withoutChecksum.bytesFormat == "png"

        with self.assertRaises(TypeError):
            BytesFile(filePath=123)
        with self.assertRaises(TypeError):
            BytesFile(filePath=self.samplePath, includeChecksum="bad")

    def test_creation_without_file(self):
        for bytesFile in (BytesFile(), BytesFile(str(Path(self.directory) / "missing.bin")), BytesFile(self.directory)):
            assert bytesFile.isConform == True
            assert bytesFile.fileExists == False
            assert bytesFile.bytesIsAnalyzed == False
            assert bytesFile.bytesFormat == ""
            assert bytesFile.bytesIsBinary == False

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.txt")
        FileTool.write_file(otherPath, "text")

        self.bytesFile.filePath = otherPath
        assert self.bytesFile.fileName == "other.txt"
        assert self.bytesFile.bytesIsAnalyzed == True
        assert self.bytesFile.bytesFormat == ""
        assert self.bytesFile.bytesIsBinary == False

    def test_readOnly_properties(self):
        for attrName in ["bytesIsAnalyzed", "bytesFormat", "bytesIsBinary"]:
            with self.assertRaises(PermissionError):
                setattr(self.bytesFile, attrName, getattr(self.bytesFile, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.bytesFile.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = BytesFile.__init_from_dict__(validDict)

        assert isinstance(createdFile, BytesFile)
        assert createdFile.uuid == self.bytesFile.uuid
        assert createdFile.bytesFormat == "png"
        assert createdFile == self.bytesFile

        with self.assertRaises(TypeError):
            BytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFile.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            BytesFile.__init_from_dict__(File(self.samplePath).to_dict())

    def test__init_from_json__(self):
        assert BytesFile.__init_from_json__(self.bytesFile.to_json()) == self.bytesFile
        with self.assertRaises(TypeError):
            BytesFile.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert BytesFile.__init_from_bytes__(self.bytesFile.to_bytes()) == self.bytesFile
        with self.assertRaises(TypeError):
            BytesFile.__init_from_bytes__(False)

    def test_read_bytes_sample(self):
        assert BytesFile.read_bytes_sample(self.samplePath) == PNG_CONTENT

        BytesFileTool.write_bytes_file(self.samplePath, b"")
        assert BytesFile.read_bytes_sample(self.samplePath) == b""

        # only the beginning of the file is read
        BytesFileTool.write_bytes_file(self.samplePath, b"a" * (BYTES_SAMPLE_SIZE + 10))
        assert BytesFile.read_bytes_sample(self.samplePath) == b"a" * BYTES_SAMPLE_SIZE

        for badPath in (str(Path(self.directory) / "missing.bin"), self.directory, "", None):
            assert BytesFile.read_bytes_sample(badPath) == False
            assert BytesFile.read_bytes_sample(badPath, defaultValue=None) is None

        with mock.patch.object(Path, "open", side_effect=PermissionError("locked by another program")):
            assert BytesFile.read_bytes_sample(self.samplePath) == False
            informations = BytesFile.search_bytes_informations(self.samplePath)
        assert informations == {"bytesIsAnalyzed": False, "bytesFormat": "", "bytesIsBinary": False}

    def test_is_bytes_binary(self):
        for sample, awaitedResult in [
            (b"", False),
            (b"text\r\n\twith \x1b[31mcolor", False),
            ("été 日本".encode("utf-8"), False),
            ("été".encode("latin-1"), False),
            ("\ufeffété".encode("utf-8"), False),
            ("été".encode("utf-16"), False),
            ("été".encode("utf-32"), False),
            (b"\x00", True),
            (b"text\x00", True),
            (b"text\x7f", True),
            (b"%PDF-1.7", True),
            (PNG_CONTENT, True),
            ("text", False),
            (None, False)
        ]:
            assert BytesFile.is_bytes_binary(sample) == awaitedResult, sample

    def test_search_bytes_format(self):
        for sample, awaitedFormat in [
            (PNG_CONTENT, "png"),
            (b"\xff\xd8\xff\xe0\x00\x10JFIF\x00", "jpeg"),
            (b"GIF87a\x01\x00\x01\x00", "gif"),
            (b"GIF89a\x01\x00\x01\x00", "gif"),
            (b"RIFF\x24\x00\x00\x00WEBPVP8 ", "webp"),
            (b"II*\x00\x08\x00", "tiff"),
            (b"MM\x00*\x00\x08", "tiff"),
            (b"BM\x46\x00\x00\x00", "bmp"),
            (b"\x00\x00\x01\x00\x01\x00", "ico"),
            (b"%PDF-1.7", "pdf"),
            (b"PK\x03\x04\x14\x00", "zip"),
            (b"PK\x05\x06" + b"\x00" * 18, "zip"),
            (b"\x1f\x8b\x08\x00", "gzip"),
            (b"BZh91AY&SY\x00", "bzip2"),
            (b"\xfd7zXZ\x00\x00", "xz"),
            (b"7z\xbc\xaf\x27\x1c\x00", "7z"),
            (b"Rar!\x1a\x07\x01\x00", "rar"),
            (b"name.txt".ljust(257, b"\x00") + b"ustar\x00", "tar"),
            (b"RIFF\x24\x00\x00\x00WAVEfmt ", "wav"),
            (b"ID3\x03\x00", "mp3"),
            (b"OggS\x00\x02", "ogg"),
            (b"fLaC\x00\x00", "flac"),
            (b"\x00\x00\x00\x18ftypmp42", "mp4"),
            (b"SQLite format 3\x00", "sqlite"),
            (b"MZ\x90\x00", "exe"),
            (b"\x7fELF\x02\x01", "elf"),
            (b"RIFF\x24\x00\x00\x00AVI ", ""),
            (b"\x00\x01\x02\x03", ""),
            (b"BMW and MZ are only text", ""),
            (b"ID3 is only text", ""),
            (b"", ""),
            (None, "")
        ]:
            assert BytesFile.search_bytes_format(sample) == awaitedFormat, sample

    def test_search_bytes_informations(self):
        for content, awaitedInformations in [
            (PNG_CONTENT, (True, "png", True)),
            (b"\x00\x01\x02", (True, "", True)),
            (b"text", (True, "", False)),
            (b"", (True, "", False))
        ]:
            BytesFileTool.write_bytes_file(self.samplePath, content)
            informations = BytesFile.search_bytes_informations(self.samplePath)
            assert tuple(informations.values()) == awaitedInformations, content
            assert list(informations.keys()) == ["bytesIsAnalyzed", "bytesFormat", "bytesIsBinary"]

    def test_search_file_informations(self):
        informations = BytesFile.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["fileSize"] == 16
        assert informations["bytesIsAnalyzed"] == True
        assert informations["bytesFormat"] == "png"
        assert BytesFile.search_file_informations(self.samplePath, False)["fileChecksum"] == ""
        assert BytesFile.search_file_informations("")["bytesIsAnalyzed"] == False

    ###methods###
    def test_check_methods(self):
        assert self.bytesFile.check_attributes_conformity() == True

        for attrName, badValues in [("bytesIsAnalyzed", ["bad", 1]), ("bytesFormat", [123, None]), ("bytesIsBinary", ["bad", None])]:
            checkMethod = getattr(self.bytesFile, f"check_{attrName}_conformity")
            validValue = getattr(self.bytesFile, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.bytesFile, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.bytesFile.check_attributes_conformity() == False
            setattr(self.bytesFile, f"_{attrName}", validValue)

        self.bytesFile._fileSize = "bad"
        assert self.bytesFile.check_attributes_conformity() == False

    def test_restore_file_informations(self):
        informations = BytesFile.search_file_informations(self.samplePath)
        bytesFile = BytesFile(readOnly=False)
        assert bytesFile.restore_file_informations(informations) == True
        assert bytesFile.fileName == "sample.png"
        assert bytesFile.bytesFormat == "png"

        for key, badValue in [("bytesIsAnalyzed", "bad"), ("bytesFormat", 123), ("bytesIsBinary", "bad"), ("fileSize", "bad")]:
            with self.assertRaises(TypeError):
                bytesFile.restore_file_informations(informations | {"bytesFormat": "pdf"} | {key: badValue})
        with self.assertRaises(KeyError):
            bytesFile.restore_file_informations({})
        assert bytesFile.bytesFormat == "png"

        with mock.patch.object(File, "restore_file_informations", return_value=False):
            assert bytesFile.restore_file_informations(informations | {"bytesFormat": "pdf"}) == False
        assert bytesFile.bytesFormat == "png"

    def test_refresh(self):
        FileTool.write_file(self.samplePath, "text")
        assert self.bytesFile.bytesIsBinary == True
        assert self.bytesFile.refresh() == True
        assert self.bytesFile.fileExists == True
        assert self.bytesFile.bytesIsAnalyzed == True
        assert self.bytesFile.bytesFormat == ""
        assert self.bytesFile.bytesIsBinary == False

        self.bytesFile.lock()
        assert self.bytesFile.refresh() == False

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.pdf")
        BytesFileTool.write_bytes_file(otherPath, b"%PDF-1.7")

        assert self.bytesFile.update({"filePath": otherPath, "description": "updated"}) == True
        assert self.bytesFile.bytesFormat == "pdf"
        assert self.bytesFile.description == "updated"
        assert self.bytesFile.update({"bytesFormat": "png"}) == False
        assert self.bytesFile.bytesFormat == "pdf"

    def test_to_dict_and_from_dict(self):
        exported = self.bytesFile.to_dict()
        assert exported["bytesIsAnalyzed"] == True
        assert exported["bytesFormat"] == "png"
        assert exported["bytesIsBinary"] == True
        assert exported["fileSize"] == 16
        assert "checksum" in exported
        assert "checksum" not in self.bytesFile.to_dict(excludeChecksum=True)

        rebuilt = BytesFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesFile

        assert rebuilt.from_dict(exported | {"bytesFormat": "forged", "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt == self.bytesFile

        with mock.patch.object(File, "to_dict", return_value=False):
            assert self.bytesFile.to_dict() == {}

        self.bytesFile._bytesIsBinary = "bad"
        assert self.bytesFile.to_dict() == {}

    @freeze_time("2026-01-01 00:00:00")
    def test__str__(self):
        assert "fileName: sample.png" in str(self.bytesFile)
        assert "bytesIsAnalyzed: True" in str(self.bytesFile)
        assert "bytesFormat: png" in str(self.bytesFile)
        assert "bytesIsBinary: True" in str(self.bytesFile)
        self.bytesFile._bytesIsBinary = "bad"
        assert str(self.bytesFile) == "class not conform"