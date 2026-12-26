"""extra import"""
import hashlib
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.file import *

class Test_file_u(unittest.TestCase):
    """
        testing class of the File

            attribute:
                file: class to test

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
                        normalize_path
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
        self.samplePath = str(Path(self.directory) / "sample.txt")
        FileTool.write_file(self.samplePath, "hello senna")

        self.file = File(
            filePath=self.samplePath,
            includeChecksum=True,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["fileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.file, File)
        assert isinstance(self.file, MainClass)
        assert self.file.classType == "File"
        assert self.file.className == "File"
        assert self.file.isConform == True

    def test_creation(self):
        assert self.file.includeChecksum == True
        assert self.file.filePath == self.samplePath
        assert self.file.fileRealPath == self.samplePath
        assert self.file.fileDirectory == self.directory
        assert self.file.fileName == "sample.txt"
        assert self.file.fileBaseName == "sample"
        assert self.file.fileExtension == ".txt"
        assert self.file.fileSize == 11
        assert self.file.filePermissions == FileTool.get_file_permissions(self.samplePath)
        assert self.file.fileChecksum == hashlib.sha256(b"hello senna").hexdigest()
        assert self.file.fileExists == True
        assert self.file.fileIsReadable == True
        assert self.file.fileIsWritable == True
        assert self.file.fileIsExecutable == FileTool.is_file_executable(self.samplePath)
        assert self.file.fileIsSymlink == False
        assert self.file.fileCreationDatetime == FileTool.get_file_creation_datetime(self.samplePath)
        assert self.file.fileModificationDatetime == FileTool.get_file_modification_datetime(self.samplePath)
        assert isinstance(self.file.fileAccessDatetime, datetime)
        assert self.file.fileCreationDatetimeIsoFormat == self.file.fileCreationDatetime.isoformat()
        assert self.file.fileModificationDatetimeIsoFormat == self.file.fileModificationDatetime.isoformat()
        assert self.file.fileAccessDatetimeIsoFormat == self.file.fileAccessDatetime.isoformat()

        assert File(self.samplePath, includeChecksum=False).fileChecksum == ""

        with self.assertRaises(TypeError):
            File(filePath=123)
        with self.assertRaises(TypeError):
            File(filePath=self.samplePath, includeChecksum="bad")

    def test_creation_without_file(self):
        missingFile = File(str(Path(self.directory) / "missing.tar.gz"))
        assert missingFile.fileName == "missing.tar.gz"
        assert missingFile.fileBaseName == "missing.tar"
        assert missingFile.fileExtension == ".gz"
        assert missingFile.fileDirectory == self.directory

        emptyFile = File()
        assert emptyFile.readOnly == True
        for attrName in ["filePath", "fileRealPath", "fileDirectory", "fileName", "fileBaseName", "fileExtension"]:
            assert getattr(emptyFile, attrName) == ""

        # a directory is not a file
        for file in (missingFile, emptyFile, File(self.directory)):
            assert file.isConform == True
            assert file.fileExists == False
            assert file.fileSize == -1
            assert file.filePermissions == ""
            assert file.fileChecksum == ""
            assert file.fileIsReadable == False
            assert file.fileIsWritable == False
            assert file.fileIsExecutable == False
            assert file.fileCreationDatetime is None
            assert file.fileModificationDatetime is None
            assert file.fileAccessDatetime is None
            assert file.fileCreationDatetimeIsoFormat == ""
            assert file.fileModificationDatetimeIsoFormat == ""
            assert file.fileAccessDatetimeIsoFormat == ""

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.md")
        FileTool.write_file(otherPath, "senna")
        instanceVersion = self.file.instanceVersion

        self.file.filePath = otherPath
        assert self.file.filePath == otherPath
        assert self.file.fileName == "other.md"
        assert self.file.fileSize == 5
        assert self.file.instanceVersion == instanceVersion + 1

        self.file.includeChecksum = False
        assert self.file.includeChecksum == False

        for attrName, badValue in [("filePath", 123), ("includeChecksum", "bad")]:
            with self.assertRaises(TypeError):
                setattr(self.file, attrName, badValue)

        self.file.lock()
        for attrName, value in [("filePath", self.samplePath), ("includeChecksum", True)]:
            with self.assertRaises(PermissionError):
                setattr(self.file, attrName, value)
        assert self.file.filePath == otherPath

    def test_readOnly_properties(self):
        for attrName in ["fileRealPath", "fileDirectory", "fileName", "fileBaseName", "fileExtension", "fileSize",
                         "filePermissions", "fileChecksum", "fileExists", "fileIsReadable", "fileIsWritable",
                         "fileIsExecutable", "fileIsSymlink", "fileCreationDatetime", "fileModificationDatetime",
                         "fileAccessDatetime", "fileCreationDatetimeIsoFormat", "fileModificationDatetimeIsoFormat",
                         "fileAccessDatetimeIsoFormat"]:
            with self.assertRaises(PermissionError):
                setattr(self.file, attrName, getattr(self.file, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.file.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = File.__init_from_dict__(validDict)

        assert isinstance(createdFile, File)
        assert createdFile.uuid == self.file.uuid
        assert createdFile.fileExists == True
        assert createdFile == self.file

        with self.assertRaises(TypeError):
            File.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            File.__init_from_dict__({"filePath": self.samplePath})

    def test__init_from_json__(self):
        assert File.__init_from_json__(self.file.to_json()) == self.file
        with self.assertRaises(TypeError):
            File.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert File.__init_from_bytes__(self.file.to_bytes()) == self.file
        with self.assertRaises(TypeError):
            File.__init_from_bytes__(False)

    def test_normalize_path(self):
        assert File.normalize_path(self.samplePath) == self.samplePath
        assert File.normalize_path(str(Path(self.directory) / "sub" / ".." / "sample.txt")) == self.samplePath
        assert File.normalize_path(str(Path(self.directory) / "sub" / "..")) == self.directory
        assert File.normalize_path(Path(self.directory).anchor) == FileTool.get_file_path(Path(self.directory).anchor)
        assert File.normalize_path("sample.txt") == str(Path(FileTool.get_file_path(os.getcwd())) / "sample.txt")
        assert File.normalize_path("") == ""
        assert File.normalize_path("   ") == ""
        assert File.normalize_path(123) == ""

        # the user directory is replaced, a name which only starts with "~" is kept
        with mock.patch.dict(os.environ, {"HOME": self.directory, "USERPROFILE": self.directory}):
            assert File.normalize_path("~/sample.txt") == self.samplePath
            assert File.normalize_path("~$report.docx") == str(Path(FileTool.get_file_path(os.getcwd())) / "~$report.docx")

    def test_search_file_informations(self):
        informations = File.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["fileSize"] == 11
        assert informations["fileExists"] == True
        assert len(informations["fileChecksum"]) == 64
        assert File.search_file_informations(self.samplePath, False)["fileChecksum"] == ""
        assert File.search_file_informations("")["fileExists"] == False

    def test_symlink(self):
        # links are simulated: Windows refuses their creation without specific rights
        linkPath = str(Path(self.directory) / "link.txt")
        realGetFilePath = FileTool.get_file_path

        with (mock.patch.object(FileTool, "is_file_symlink", return_value=True),
              mock.patch.object(FileTool, "get_file_path", side_effect=lambda path: self.samplePath if path == linkPath else realGetFilePath(path))):
            link = File(linkPath)

        assert link.fileIsSymlink == True
        assert link.filePath == linkPath
        assert link.fileName == "link.txt"
        assert link.fileRealPath == self.samplePath

    ###methods###
    def test_check_methods(self):
        assert self.file.check_attributes_conformity() == True

        for attrName in ["includeChecksum", "filePath", "fileRealPath", "fileDirectory", "fileName", "fileBaseName",
                         "fileExtension", "fileSize", "filePermissions", "fileChecksum", "fileExists", "fileIsReadable",
                         "fileIsWritable", "fileIsExecutable", "fileIsSymlink", "fileCreationDatetime",
                         "fileModificationDatetime", "fileAccessDatetime"]:
            checkMethod = getattr(self.file, f"check_{attrName}_conformity")
            validValue = getattr(self.file, attrName)
            assert checkMethod() == True

            setattr(self.file, f"_{attrName}", ["bad"])
            assert checkMethod() == False
            assert self.file.check_attributes_conformity() == False
            setattr(self.file, f"_{attrName}", validValue)

        for attrName in ["fileCreationDatetimeIsoFormat", "fileModificationDatetimeIsoFormat", "fileAccessDatetimeIsoFormat"]:
            checkMethod = getattr(self.file, f"check_{attrName}_conformity")
            assert checkMethod() == True
            with mock.patch.object(File, attrName, 123):
                assert checkMethod() == False

        assert self.file.isConform == True

    def test_restore_file_informations(self):
        informations = File.search_file_informations(self.samplePath)
        file = File(readOnly=False)
        assert file.restore_file_informations(informations) == True
        assert file.fileName == "sample.txt"

        for key, badValue in [("fileName", 123), ("fileExists", "bad"), ("fileSize", "bad"), ("fileAccessDatetimeIsoFormat", 123)]:
            with self.assertRaises(TypeError):
                file.restore_file_informations(informations | {key: badValue})
        with self.assertRaises(ValueError):
            file.restore_file_informations(informations | {"fileAccessDatetimeIsoFormat": "bad"})
        with self.assertRaises(KeyError):
            file.restore_file_informations({})
        assert file.fileName == "sample.txt"

    def test_refresh(self):
        FileTool.write_file(self.samplePath, "hello")
        assert self.file.fileSize == 11
        assert self.file.refresh() == True
        assert self.file.fileSize == 5

        FileTool.delete_file(self.samplePath)
        assert self.file.refresh() == True
        assert self.file.fileExists == False
        assert self.file.fileName == "sample.txt"

        self.file.lock()
        assert self.file.refresh() == False
        assert File(readOnly=False).refresh() == False

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.md")
        FileTool.write_file(otherPath, "senna")

        # includeChecksum is used by the search, whatever the order of the keys
        assert self.file.update({"filePath": otherPath, "includeChecksum": False, "description": "updated"}) == True
        assert self.file.fileName == "other.md"
        assert self.file.fileChecksum == ""
        assert self.file.description == "updated"

        assert self.file.update({"fileSize": 0}) == False
        assert self.file.fileSize == 5
        assert self.file.update("bad") == False

        self.file.lock()
        assert self.file.update({"filePath": self.samplePath}) == False

    def test_to_dict_and_from_dict(self):
        exported = self.file.to_dict()
        assert exported["filePath"] == self.samplePath
        assert exported["fileSize"] == 11
        assert exported["fileCreationDatetimeIsoFormat"] == self.file.fileCreationDatetimeIsoFormat
        assert "checksum" in exported
        assert "checksum" not in self.file.to_dict(excludeChecksum=True)

        rebuilt = File(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.file

        assert rebuilt.from_dict(exported | {"fileName": "forged", "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt.from_dict("bad") == False
        assert rebuilt == self.file

        rebuilt.lock()
        assert rebuilt.from_dict(exported) == False

        self.file._fileSize = "bad"
        assert self.file.to_dict() == {}

    @freeze_time("2026-01-01 00:00:00")
    def test__str__(self):
        assert "fileName: sample.txt" in str(self.file)
        assert "fileSize: 11" in str(self.file)
        self.file._fileSize = "bad"
        assert str(self.file) == "class not conform"