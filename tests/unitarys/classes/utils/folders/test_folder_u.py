"""extra import"""
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.folders.folder import *

class Test_folder_u(unittest.TestCase):
    """
        testing class of the Folder

            attribute:
                folder: class to test

            test list:
                class conformity
                creation
                creation with content by default
                creation without content
                creation without folder
                properties
                readOnly properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                        search_folder_informations
                    check methods:
                        check of each attribute
                        check_attributes_conformity
                    restore methods:
                        restore_folder_informations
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
        self.directory = FolderTool.get_folder_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "sample")

        # sample: readme.txt (5 bytes), sub/data.txt (6 bytes)
        Path(self.samplePath, "sub").mkdir(parents=True)
        Path(self.samplePath, "readme.txt").write_bytes(b"hello")
        Path(self.samplePath, "sub", "data.txt").write_bytes(b" senna")

        self.folder = Folder(
            folderPath=self.samplePath,
            includeContent=True,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["folderTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.folder, Folder)
        assert isinstance(self.folder, MainClass)
        assert self.folder.classType == "Folder"
        assert self.folder.className == "Folder"
        assert self.folder.isConform == True

    def test_creation(self):
        assert self.folder.includeContent == True
        assert self.folder.folderPath == self.samplePath
        assert self.folder.folderRealPath == self.samplePath
        assert self.folder.folderParentDirectory == self.directory
        assert self.folder.folderName == "sample"
        assert self.folder.folderPermissions == FolderTool.get_folder_permissions(self.samplePath)
        assert self.folder.folderExists == True
        assert self.folder.folderIsReadable == True
        assert self.folder.folderIsWritable == True
        assert self.folder.folderIsTraversable == True
        assert self.folder.folderIsLink == False
        assert self.folder.folderIsEmpty == False
        assert self.folder.folderSize == 11
        assert self.folder.folderFileCount == 2
        assert self.folder.folderSubfolderCount == 1
        assert self.folder.folderContentIsComplete == True
        assert self.folder.folderCreationDatetime == FolderTool.get_folder_creation_datetime(self.samplePath)
        assert self.folder.folderModificationDatetime == FolderTool.get_folder_modification_datetime(self.samplePath)
        assert isinstance(self.folder.folderAccessDatetime, datetime)
        assert self.folder.folderCreationDatetimeIsoFormat == self.folder.folderCreationDatetime.isoformat()
        assert self.folder.folderModificationDatetimeIsoFormat == self.folder.folderModificationDatetime.isoformat()
        assert self.folder.folderAccessDatetimeIsoFormat == self.folder.folderAccessDatetime.isoformat()

        with self.assertRaises(TypeError):
            Folder(folderPath=123)
        with self.assertRaises(TypeError):
            Folder(folderPath=self.samplePath, includeContent="bad")

    def test_creation_with_content_by_default(self):
        folder = Folder(self.samplePath)

        assert folder.includeContent == True
        assert folder.folderSize == 11
        assert folder.folderFileCount == 2
        assert folder.folderSubfolderCount == 1
        assert folder.folderContentIsComplete == True

    def test_creation_without_content(self):
        # the content is not read: the creation is fast, even on a very big folder
        with mock.patch.object(FolderTool, "explore_folder") as explore:
            folder = Folder(self.samplePath, includeContent=False)
            assert explore.called == False

        assert folder.includeContent == False
        assert folder.folderExists == True
        assert folder.folderIsEmpty == False
        assert folder.folderSize == -1
        assert folder.folderFileCount == -1
        assert folder.folderSubfolderCount == -1
        assert folder.folderContentIsComplete == False
        assert folder.isConform == True

    def test_creation_without_folder(self):
        missingFolder = Folder(str(Path(self.directory) / "missing.old"), includeContent=True)
        assert missingFolder.folderName == "missing.old"
        assert missingFolder.folderParentDirectory == self.directory

        emptyFolder = Folder()
        assert emptyFolder.readOnly == True
        for attrName in ["folderPath", "folderRealPath", "folderParentDirectory", "folderName"]:
            assert getattr(emptyFolder, attrName) == ""

        # a file is not a folder
        for folder in (missingFolder, emptyFolder, Folder(str(Path(self.samplePath) / "readme.txt"), includeContent=True)):
            assert folder.isConform == True
            assert folder.folderExists == False
            assert folder.folderSize == -1
            assert folder.folderFileCount == -1
            assert folder.folderSubfolderCount == -1
            assert folder.folderContentIsComplete == False
            assert folder.folderPermissions == ""
            assert folder.folderIsReadable == False
            assert folder.folderIsWritable == False
            assert folder.folderIsTraversable == False
            assert folder.folderIsLink == False
            assert folder.folderIsEmpty == False
            assert folder.folderCreationDatetime is None
            assert folder.folderModificationDatetime is None
            assert folder.folderAccessDatetime is None
            assert folder.folderCreationDatetimeIsoFormat == ""
            assert folder.folderModificationDatetimeIsoFormat == ""
            assert folder.folderAccessDatetimeIsoFormat == ""

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other")
        FolderTool.create_folder(otherPath)
        Path(otherPath, "data.txt").write_bytes(b"senna")
        instanceVersion = self.folder.instanceVersion

        self.folder.folderPath = otherPath
        assert self.folder.folderPath == otherPath
        assert self.folder.folderName == "other"
        assert self.folder.folderSize == 5
        assert self.folder.instanceVersion == instanceVersion + 1

        self.folder.includeContent = False
        assert self.folder.includeContent == False

        for attrName, badValue in [("folderPath", 123), ("includeContent", "bad")]:
            with self.assertRaises(TypeError):
                setattr(self.folder, attrName, badValue)

        self.folder.lock()
        for attrName, value in [("folderPath", self.samplePath), ("includeContent", True)]:
            with self.assertRaises(PermissionError):
                setattr(self.folder, attrName, value)
        assert self.folder.folderPath == otherPath

    def test_readOnly_properties(self):
        for attrName in ["folderRealPath", "folderParentDirectory", "folderName", "folderPermissions", "folderExists", "folderIsReadable",
                         "folderIsWritable", "folderIsTraversable", "folderIsLink", "folderIsEmpty", "folderSize", "folderFileCount",
                         "folderSubfolderCount", "folderContentIsComplete", "folderCreationDatetime", "folderModificationDatetime",
                         "folderAccessDatetime", "folderCreationDatetimeIsoFormat", "folderModificationDatetimeIsoFormat",
                         "folderAccessDatetimeIsoFormat"]:
            with self.assertRaises(PermissionError):
                setattr(self.folder, attrName, getattr(self.folder, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.folder.to_dict()

        # the saved informations are kept, without search on the disk
        FolderTool.delete_folder(self.samplePath, deleteContent=True)
        createdFolder = Folder.__init_from_dict__(validDict)

        assert isinstance(createdFolder, Folder)
        assert createdFolder.uuid == self.folder.uuid
        assert createdFolder.folderExists == True
        assert createdFolder == self.folder

        with self.assertRaises(TypeError):
            Folder.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            Folder.__init_from_dict__({"folderPath": self.samplePath})

    def test__init_from_json__(self):
        assert Folder.__init_from_json__(self.folder.to_json()) == self.folder
        with self.assertRaises(TypeError):
            Folder.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert Folder.__init_from_bytes__(self.folder.to_bytes()) == self.folder
        with self.assertRaises(TypeError):
            Folder.__init_from_bytes__(False)

    def test_search_folder_informations(self):
        informations = Folder.search_folder_informations(self.samplePath, True)
        assert informations["folderPath"] == self.samplePath
        assert informations["folderSize"] == 11
        assert informations["folderExists"] == True
        assert Folder.search_folder_informations(self.samplePath)["folderSize"] == 11
        assert Folder.search_folder_informations(self.samplePath, False)["folderSize"] == -1
        assert Folder.search_folder_informations("")["folderExists"] == False

    def test_link(self):
        # links are simulated: Windows refuses their creation without specific rights
        linkPath = str(Path(self.directory) / "link")
        realGetFolderPath = FolderTool.get_folder_path

        with (mock.patch.object(FolderTool, "is_folder_link", return_value=True),
              mock.patch.object(FolderTool, "get_folder_path", side_effect=lambda path: self.samplePath if path == linkPath else realGetFolderPath(path))):
            link = Folder(linkPath)

        assert link.folderIsLink == True
        assert link.folderPath == linkPath
        assert link.folderName == "link"
        assert link.folderRealPath == self.samplePath

    ###methods###
    def test_check_methods(self):
        assert self.folder.check_attributes_conformity() == True

        for attrName in ["includeContent", "folderPath", "folderRealPath", "folderParentDirectory", "folderName", "folderPermissions", "folderExists", "folderIsReadable",
                         "folderIsWritable", "folderIsTraversable", "folderIsLink", "folderIsEmpty", "folderSize", "folderFileCount",
                         "folderSubfolderCount", "folderContentIsComplete", "folderCreationDatetime", "folderModificationDatetime",
                         "folderAccessDatetime"]:
            checkMethod = getattr(self.folder, f"check_{attrName}_conformity")
            validValue = getattr(self.folder, attrName)
            assert checkMethod() == True

            setattr(self.folder, f"_{attrName}", ["bad"])
            assert checkMethod() == False
            assert self.folder.check_attributes_conformity() == False
            setattr(self.folder, f"_{attrName}", validValue)

        for attrName in ["folderCreationDatetimeIsoFormat", "folderModificationDatetimeIsoFormat", "folderAccessDatetimeIsoFormat"]:
            checkMethod = getattr(self.folder, f"check_{attrName}_conformity")
            assert checkMethod() == True
            with mock.patch.object(Folder, attrName, 123):
                assert checkMethod() == False

        assert self.folder.isConform == True
        with mock.patch.object(MainClass, "check_attributes_conformity", return_value=False):
            assert self.folder.check_attributes_conformity() == False

    def test_restore_folder_informations(self):
        informations = Folder.search_folder_informations(self.samplePath)
        folder = Folder(readOnly=False)
        assert folder.restore_folder_informations(informations) == True
        assert folder.folderName == "sample"

        for key, badValue in [("folderName", 123), ("folderExists", "bad"), ("folderSize", "bad"), ("folderAccessDatetimeIsoFormat", 123)]:
            with self.assertRaises(TypeError):
                folder.restore_folder_informations(informations | {key: badValue})
        with self.assertRaises(ValueError):
            folder.restore_folder_informations(informations | {"folderAccessDatetimeIsoFormat": "bad"})
        with self.assertRaises(KeyError):
            folder.restore_folder_informations({})
        assert folder.folderName == "sample"

    def test_refresh(self):
        Path(self.samplePath, "sub", "data.txt").unlink()
        assert self.folder.folderSize == 11
        assert self.folder.refresh() == True
        assert self.folder.folderSize == 5
        assert self.folder.folderFileCount == 1

        FolderTool.delete_folder(self.samplePath, deleteContent=True)
        assert self.folder.refresh() == True
        assert self.folder.folderExists == False
        assert self.folder.folderName == "sample"

        self.folder.lock()
        assert self.folder.refresh() == False
        assert Folder(readOnly=False).refresh() == False

    def test_update(self):
        otherPath = str(Path(self.directory) / "other")
        FolderTool.create_folder(otherPath)
        Path(otherPath, "data.txt").write_bytes(b"senna")

        # includeContent is used by the search, whatever the order of the keys
        assert self.folder.update({"folderPath": otherPath, "includeContent": False, "description": "updated"}) == True
        assert self.folder.folderName == "other"
        assert self.folder.folderSize == -1
        assert self.folder.description == "updated"

        assert self.folder.update({"folderSize": 0}) == False
        assert self.folder.folderSize == -1
        assert self.folder.update("bad") == False

        self.folder.lock()
        assert self.folder.update({"folderPath": self.samplePath}) == False

    def test_to_dict_and_from_dict(self):
        exported = self.folder.to_dict()
        assert exported["folderPath"] == self.samplePath
        assert exported["folderSize"] == 11
        assert exported["folderCreationDatetimeIsoFormat"] == self.folder.folderCreationDatetimeIsoFormat
        assert "checksum" in exported
        assert "checksum" not in self.folder.to_dict(excludeChecksum=True)

        rebuilt = Folder(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.folder

        assert rebuilt.from_dict(exported | {"folderName": "forged", "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt.from_dict("bad") == False
        assert rebuilt == self.folder

        rebuilt.lock()
        assert rebuilt.from_dict(exported) == False

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.folder.to_dict() == {}

        self.folder._folderSize = "bad"
        assert self.folder.to_dict() == {}

    @freeze_time("2026-01-01 00:00:00")
    def test__str__(self):
        assert "folderName: sample" in str(self.folder)
        assert "folderSize: 11" in str(self.folder)
        self.folder._folderSize = "bad"
        assert str(self.folder) == "class not conform"