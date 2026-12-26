"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.jsonFile import *

class Test_jsonFile_u(unittest.TestCase):
    """
        testing class of the JsonFile

            attribute:
                jsonFile: class to test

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
                        search_json_informations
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
        self.samplePath = str(Path(self.directory) / "sample.json")
        FileTool.write_file(self.samplePath, '{"name": "senna", "level": 3}')

        self.jsonFile = JsonFile(
            filePath=self.samplePath,
            includeChecksum=True,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["jsonTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.jsonFile, JsonFile)
        assert isinstance(self.jsonFile, File)
        assert isinstance(self.jsonFile, MainClass)
        assert self.jsonFile.classType == "JsonFile"
        assert self.jsonFile.className == "JsonFile"
        assert self.jsonFile.isConform == True

    def test_creation(self):
        assert self.jsonFile.filePath == self.samplePath
        assert self.jsonFile.fileExtension == ".json"
        assert self.jsonFile.fileSize == 29
        assert self.jsonFile.id == 1
        assert self.jsonFile.priority == 2
        assert self.jsonFile.tags == ["jsonTag"]
        assert self.jsonFile.jsonIsValid == True
        assert self.jsonFile.jsonRootType == "object"
        assert self.jsonFile.jsonKeys == ["name", "level"]
        assert self.jsonFile.jsonLength == 2

        # the json is searched even without the checksum of the file
        withoutChecksum = JsonFile(self.samplePath, includeChecksum=False)
        assert withoutChecksum.fileChecksum == ""
        assert withoutChecksum.jsonIsValid == True

        with self.assertRaises(TypeError):
            JsonFile(filePath=123)
        with self.assertRaises(TypeError):
            JsonFile(filePath=self.samplePath, includeChecksum="bad")

    def test_creation_without_file(self):
        for jsonFile in (JsonFile(), JsonFile(str(Path(self.directory) / "missing.json")), JsonFile(self.directory)):
            assert jsonFile.isConform == True
            assert jsonFile.fileExists == False
            assert jsonFile.jsonIsValid == False
            assert jsonFile.jsonRootType == ""
            assert jsonFile.jsonKeys == []
            assert jsonFile.jsonLength == -1

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.json")
        FileTool.write_file(otherPath, "[1, 2, 3]")

        self.jsonFile.filePath = otherPath
        assert self.jsonFile.fileName == "other.json"
        assert self.jsonFile.jsonRootType == "array"
        assert self.jsonFile.jsonKeys == []
        assert self.jsonFile.jsonLength == 3

    def test_readOnly_properties(self):
        for attrName in ["jsonIsValid", "jsonRootType", "jsonKeys", "jsonLength"]:
            with self.assertRaises(PermissionError):
                setattr(self.jsonFile, attrName, getattr(self.jsonFile, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.jsonFile.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = JsonFile.__init_from_dict__(validDict)

        assert isinstance(createdFile, JsonFile)
        assert createdFile.uuid == self.jsonFile.uuid
        assert createdFile.jsonKeys == ["name", "level"]
        assert createdFile == self.jsonFile

        with self.assertRaises(TypeError):
            JsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFile.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            JsonFile.__init_from_dict__(File(self.samplePath).to_dict())

    def test__init_from_json__(self):
        assert JsonFile.__init_from_json__(self.jsonFile.to_json()) == self.jsonFile
        with self.assertRaises(TypeError):
            JsonFile.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert JsonFile.__init_from_bytes__(self.jsonFile.to_bytes()) == self.jsonFile
        with self.assertRaises(TypeError):
            JsonFile.__init_from_bytes__(False)

    def test_search_json_informations(self):
        for content, awaitedInformations in [
            ('{"b": 1, "a": {"c": 2}}', (True, "object", ["b", "a"], 2)),
            ("{}", (True, "object", [], 0)),
            ('[{"a": 1}, 2]', (True, "array", [], 2)),
            ("[]", (True, "array", [], 0)),
            ('"senna"', (True, "string", [], -1)),
            ("12", (True, "number", [], -1)),
            ("-1.5e3", (True, "number", [], -1)),
            ("true", (True, "boolean", [], -1)),
            ("false", (True, "boolean", [], -1)),
            ("null", (True, "null", [], -1)),
            ('\ufeff{"bom": true}', (True, "object", ["bom"], 1)),
            ("", (False, "", [], -1)),
            ("{'a': 1}", (False, "", [], -1)),
            ("NaN", (False, "", [], -1))
        ]:
            FileTool.write_file(self.samplePath, content)
            informations = JsonFile.search_json_informations(self.samplePath)
            assert tuple(informations.values()) == awaitedInformations, content
            assert list(informations.keys()) == ["jsonIsValid", "jsonRootType", "jsonKeys", "jsonLength"]

    def test_search_file_informations(self):
        informations = JsonFile.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["fileSize"] == 29
        assert informations["jsonIsValid"] == True
        assert informations["jsonLength"] == 2
        assert JsonFile.search_file_informations(self.samplePath, False)["fileChecksum"] == ""
        assert JsonFile.search_file_informations("")["jsonIsValid"] == False

    ###methods###
    def test_check_methods(self):
        assert self.jsonFile.check_attributes_conformity() == True

        for attrName, badValues in [("jsonIsValid", ["bad", 1]), ("jsonRootType", [123, None]), ("jsonKeys", ["bad", [123]]), ("jsonLength", ["bad", 1.5])]:
            checkMethod = getattr(self.jsonFile, f"check_{attrName}_conformity")
            validValue = getattr(self.jsonFile, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.jsonFile, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.jsonFile.check_attributes_conformity() == False
            setattr(self.jsonFile, f"_{attrName}", validValue)

        self.jsonFile._fileSize = "bad"
        assert self.jsonFile.check_attributes_conformity() == False

    def test_restore_file_informations(self):
        informations = JsonFile.search_file_informations(self.samplePath)
        jsonFile = JsonFile(readOnly=False)
        assert jsonFile.restore_file_informations(informations) == True
        assert jsonFile.fileName == "sample.json"
        assert jsonFile.jsonKeys == ["name", "level"]

        for key, badValue in [("jsonIsValid", "bad"), ("jsonRootType", 123), ("jsonKeys", "bad"), ("jsonKeys", [123]), ("jsonLength", "bad"), ("fileSize", "bad")]:
            with self.assertRaises(TypeError):
                jsonFile.restore_file_informations(informations | {"jsonRootType": "array"} | {key: badValue})
        with self.assertRaises(KeyError):
            jsonFile.restore_file_informations({})
        assert jsonFile.jsonRootType == "object"

        with mock.patch.object(File, "restore_file_informations", return_value=False):
            assert jsonFile.restore_file_informations(informations | {"jsonLength": 5}) == False
        assert jsonFile.jsonLength == 2

    def test_refresh(self):
        FileTool.write_file(self.samplePath, '{"name": "senna"')
        assert self.jsonFile.jsonIsValid == True
        assert self.jsonFile.refresh() == True
        assert self.jsonFile.fileExists == True
        assert self.jsonFile.jsonIsValid == False
        assert self.jsonFile.jsonKeys == []

        self.jsonFile.lock()
        assert self.jsonFile.refresh() == False

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.json")
        FileTool.write_file(otherPath, "null")

        assert self.jsonFile.update({"filePath": otherPath, "description": "updated"}) == True
        assert self.jsonFile.jsonRootType == "null"
        assert self.jsonFile.description == "updated"
        assert self.jsonFile.update({"jsonLength": 5}) == False
        assert self.jsonFile.jsonLength == -1

    def test_to_dict_and_from_dict(self):
        exported = self.jsonFile.to_dict()
        assert exported["jsonIsValid"] == True
        assert exported["jsonRootType"] == "object"
        assert exported["jsonKeys"] == ["name", "level"]
        assert exported["jsonLength"] == 2
        assert exported["fileSize"] == 29
        assert "checksum" in exported
        assert "checksum" not in self.jsonFile.to_dict(excludeChecksum=True)

        rebuilt = JsonFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonFile

        assert rebuilt.from_dict(exported | {"jsonKeys": ["forged"], "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt == self.jsonFile

        with mock.patch.object(File, "to_dict", return_value=False):
            assert self.jsonFile.to_dict() == {}

        self.jsonFile._jsonLength = "bad"
        assert self.jsonFile.to_dict() == {}

    @freeze_time("2026-01-01 00:00:00")
    def test__str__(self):
        assert "fileName: sample.json" in str(self.jsonFile)
        assert "jsonRootType: object" in str(self.jsonFile)
        assert "jsonKeys: ['name', 'level']" in str(self.jsonFile)
        self.jsonFile._jsonLength = "bad"
        assert str(self.jsonFile) == "class not conform"