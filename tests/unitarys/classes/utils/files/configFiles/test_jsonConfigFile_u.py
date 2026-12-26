"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.configFiles.jsonConfigFile import *

class Test_jsonConfigFile_u(unittest.TestCase):
    """
        testing class of the JsonConfigFile

            attribute:
                jsonConfigFile: class to test

            test list:
                class conformity
                creation
                creation without file
                properties
                readOnly properties
                configRequiredKeys, configMissingKeys, configIsComplete

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                        search_config_format
                        search_config_informations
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

        self.jsonConfigFile = JsonConfigFile(
            filePath=self.samplePath,
            includeChecksum=True,
            configRequiredKeys=["name", "language"],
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
        assert isinstance(self.jsonConfigFile, JsonConfigFile)
        assert isinstance(self.jsonConfigFile, JsonFile)
        assert isinstance(self.jsonConfigFile, ConfigFile)
        assert isinstance(self.jsonConfigFile, File)
        assert isinstance(self.jsonConfigFile, MainClass)
        assert self.jsonConfigFile.classType == "JsonConfigFile"
        assert self.jsonConfigFile.className == "JsonConfigFile"
        assert self.jsonConfigFile.isConform == True

    def test_creation(self):
        assert self.jsonConfigFile.filePath == self.samplePath
        assert self.jsonConfigFile.fileExtension == ".json"
        assert self.jsonConfigFile.fileSize == 29
        assert self.jsonConfigFile.id == 1
        assert self.jsonConfigFile.priority == 2
        assert self.jsonConfigFile.tags == ["jsonTag"]
        assert self.jsonConfigFile.jsonIsValid == True
        assert self.jsonConfigFile.jsonRootType == "object"
        assert self.jsonConfigFile.jsonKeys == ["name", "level"]
        assert self.jsonConfigFile.jsonLength == 2
        assert self.jsonConfigFile.configFormat == "json"
        assert self.jsonConfigFile.configIsValid == True
        assert self.jsonConfigFile.configKeys == ["name", "level"]
        assert self.jsonConfigFile.configRequiredKeys == ["name", "language"]
        assert self.jsonConfigFile.configMissingKeys == ["language"]
        assert self.jsonConfigFile.configIsComplete == False

        # the json is searched even without the checksum of the file
        withoutChecksum = JsonConfigFile(self.samplePath, includeChecksum=False)
        assert withoutChecksum.fileChecksum == ""
        assert withoutChecksum.jsonIsValid == True

        with self.assertRaises(TypeError):
            JsonConfigFile(filePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFile(filePath=self.samplePath, includeChecksum="bad")
        with self.assertRaises(TypeError):
            JsonConfigFile(filePath=self.samplePath, configRequiredKeys="bad")
        with self.assertRaises(TypeError):
            JsonConfigFile(filePath=self.samplePath, configRequiredKeys=[123])

    def test_creation_without_file(self):
        for jsonConfigFile in (JsonConfigFile(), JsonConfigFile(str(Path(self.directory) / "missing.json")), JsonConfigFile(self.directory)):
            assert jsonConfigFile.isConform == True
            assert jsonConfigFile.fileExists == False
            assert jsonConfigFile.jsonIsValid == False
            assert jsonConfigFile.jsonRootType == ""
            assert jsonConfigFile.jsonKeys == []
            assert jsonConfigFile.jsonLength == -1
            assert jsonConfigFile.configFormat == "json"
            assert jsonConfigFile.configIsValid == False
            assert jsonConfigFile.configKeys == []
            assert jsonConfigFile.configIsComplete == False

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.json")
        FileTool.write_file(otherPath, "[1, 2, 3]")

        self.jsonConfigFile.filePath = otherPath
        assert self.jsonConfigFile.fileName == "other.json"
        assert self.jsonConfigFile.jsonRootType == "array"
        assert self.jsonConfigFile.jsonKeys == []
        assert self.jsonConfigFile.jsonLength == 3

        # an array is a valid json but not a config
        assert self.jsonConfigFile.jsonIsValid == True
        assert self.jsonConfigFile.configIsValid == False

    def test_configRequiredKeys(self):
        self.jsonConfigFile.configRequiredKeys = ["level", "name"]
        assert self.jsonConfigFile.configMissingKeys == []
        assert self.jsonConfigFile.configIsComplete == True

        with self.assertRaises(TypeError):
            self.jsonConfigFile.configRequiredKeys = "name"
        self.jsonConfigFile.lock()
        with self.assertRaises(PermissionError):
            self.jsonConfigFile.configRequiredKeys = []

    def test_readOnly_properties(self):
        for attrName in ["jsonIsValid", "jsonRootType", "jsonKeys", "jsonLength", "configFormat", "configIsValid", "configKeys", "configMissingKeys", "configIsComplete"]:
            with self.assertRaises(PermissionError):
                setattr(self.jsonConfigFile, attrName, getattr(self.jsonConfigFile, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFile.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = JsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdFile, JsonConfigFile)
        assert createdFile.uuid == self.jsonConfigFile.uuid
        assert createdFile.jsonKeys == ["name", "level"]
        assert createdFile == self.jsonConfigFile

        with self.assertRaises(TypeError):
            JsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFile.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            JsonConfigFile.__init_from_dict__(JsonFile(self.samplePath).to_dict())
        with self.assertRaises(KeyError):
            JsonConfigFile.__init_from_dict__(ConfigFile(self.samplePath).to_dict())

    def test__init_from_json__(self):
        assert JsonConfigFile.__init_from_json__(self.jsonConfigFile.to_json()) == self.jsonConfigFile
        with self.assertRaises(TypeError):
            JsonConfigFile.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert JsonConfigFile.__init_from_bytes__(self.jsonConfigFile.to_bytes()) == self.jsonConfigFile
        with self.assertRaises(TypeError):
            JsonConfigFile.__init_from_bytes__(False)

    def test_search_config_format(self):
        for fileName in ("settings.json", "senna.conf", ""):
            assert JsonConfigFile.search_config_format(fileName) == "json"

    def test_search_config_informations(self):
        for content, configIsValid, configKeys in [('{"b": 1, "a": 2}', True, ["b", "a"]), ("{}", True, []), ("[1]", False, []), ("null", False, []), ("{", False, [])]:
            FileTool.write_file(self.samplePath, content)
            assert JsonConfigFile.search_config_informations(self.samplePath) == {"configFormat": "json", "configIsValid": configIsValid, "configKeys": configKeys}

        # the informations already searched are used without read the file
        informations = {"jsonRootType": "object", "jsonKeys": ["name"]}
        assert JsonConfigFile.search_config_informations(self.samplePath, informations)["configKeys"] == ["name"]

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
            informations = JsonConfigFile.search_json_informations(self.samplePath)
            assert tuple(informations.values()) == awaitedInformations, content
            assert list(informations.keys()) == ["jsonIsValid", "jsonRootType", "jsonKeys", "jsonLength"]

    def test_search_file_informations(self):
        informations = JsonConfigFile.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["fileSize"] == 29
        assert informations["jsonIsValid"] == True
        assert informations["jsonLength"] == 2
        assert informations["configIsValid"] == True
        assert informations["configKeys"] == ["name", "level"]
        assert JsonConfigFile.search_file_informations(self.samplePath, False)["fileChecksum"] == ""
        assert JsonConfigFile.search_file_informations("")["jsonIsValid"] == False

    ###methods###
    def test_check_methods(self):
        assert self.jsonConfigFile.check_attributes_conformity() == True

        for attrName, badValues in [("jsonIsValid", ["bad", 1]), ("jsonRootType", [123, None]), ("jsonKeys", ["bad", [123]]), ("jsonLength", ["bad", 1.5]), ("configFormat", [123]), ("configIsValid", ["bad"]), ("configKeys", ["bad", [123]]), ("configRequiredKeys", ["bad", [123]])]:
            checkMethod = getattr(self.jsonConfigFile, f"check_{attrName}_conformity")
            validValue = getattr(self.jsonConfigFile, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.jsonConfigFile, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.jsonConfigFile.check_attributes_conformity() == False
            setattr(self.jsonConfigFile, f"_{attrName}", validValue)

        self.jsonConfigFile._fileSize = "bad"
        assert self.jsonConfigFile.check_attributes_conformity() == False

    def test_restore_file_informations(self):
        informations = JsonConfigFile.search_file_informations(self.samplePath)
        jsonConfigFile = JsonConfigFile(readOnly=False)
        assert jsonConfigFile.restore_file_informations(informations) == True
        assert jsonConfigFile.fileName == "sample.json"
        assert jsonConfigFile.jsonKeys == ["name", "level"]

        for key, badValue in [("jsonIsValid", "bad"), ("jsonRootType", 123), ("jsonKeys", "bad"), ("jsonKeys", [123]), ("jsonLength", "bad"), ("configFormat", 123), ("configIsValid", "bad"), ("configKeys", "bad"), ("configKeys", [123]), ("fileSize", "bad")]:
            with self.assertRaises(TypeError):
                jsonConfigFile.restore_file_informations(informations | {"jsonRootType": "array"} | {key: badValue})
        with self.assertRaises(KeyError):
            jsonConfigFile.restore_file_informations({})
        assert jsonConfigFile.jsonRootType == "object"

        with mock.patch.object(JsonFile, "restore_file_informations", return_value=False):
            assert jsonConfigFile.restore_file_informations(informations | {"configFormat": "ini"}) == False
        assert jsonConfigFile.configFormat == "json"

    def test_refresh(self):
        FileTool.write_file(self.samplePath, '{"name": "senna"')
        assert self.jsonConfigFile.jsonIsValid == True
        assert self.jsonConfigFile.refresh() == True
        assert self.jsonConfigFile.fileExists == True
        assert self.jsonConfigFile.jsonIsValid == False
        assert self.jsonConfigFile.jsonKeys == []
        assert self.jsonConfigFile.configIsValid == False
        assert self.jsonConfigFile.configKeys == []
        assert self.jsonConfigFile.configRequiredKeys == ["name", "language"]

        self.jsonConfigFile.lock()
        assert self.jsonConfigFile.refresh() == False

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.json")
        FileTool.write_file(otherPath, "null")

        assert self.jsonConfigFile.update({"filePath": otherPath, "description": "updated"}) == True
        assert self.jsonConfigFile.jsonRootType == "null"
        assert self.jsonConfigFile.description == "updated"
        assert self.jsonConfigFile.update({"jsonLength": 5}) == False
        assert self.jsonConfigFile.update({"configKeys": ["forged"]}) == False
        assert self.jsonConfigFile.update({"configRequiredKeys": ["forged"]}) == True
        assert self.jsonConfigFile.configRequiredKeys == ["forged"]
        assert self.jsonConfigFile.jsonLength == -1

    def test_to_dict_and_from_dict(self):
        exported = self.jsonConfigFile.to_dict()
        assert exported["jsonIsValid"] == True
        assert exported["jsonRootType"] == "object"
        assert exported["jsonKeys"] == ["name", "level"]
        assert exported["jsonLength"] == 2
        assert exported["configFormat"] == "json"
        assert exported["configIsValid"] == True
        assert exported["configKeys"] == ["name", "level"]
        assert exported["configRequiredKeys"] == ["name", "language"]
        assert exported["configMissingKeys"] == ["language"]
        assert exported["configIsComplete"] == False
        assert exported["fileSize"] == 29
        assert "checksum" in exported
        assert "checksum" not in self.jsonConfigFile.to_dict(excludeChecksum=True)

        rebuilt = JsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonConfigFile

        assert rebuilt.from_dict(exported | {"jsonKeys": ["forged"], "configRequiredKeys": ["forged"], "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt == self.jsonConfigFile

        with mock.patch.object(JsonFile, "to_dict", return_value=False):
            assert self.jsonConfigFile.to_dict() == {}

        self.jsonConfigFile._jsonLength = "bad"
        assert self.jsonConfigFile.to_dict() == {}

    @freeze_time("2026-01-01 00:00:00")
    def test__str__(self):
        assert "fileName: sample.json" in str(self.jsonConfigFile)
        assert "jsonRootType: object" in str(self.jsonConfigFile)
        assert "jsonKeys: ['name', 'level']" in str(self.jsonConfigFile)
        assert "configFormat: json" in str(self.jsonConfigFile)
        assert "configMissingKeys: ['language']" in str(self.jsonConfigFile)
        assert str(self.jsonConfigFile).count("filePath:") == 1
        self.jsonConfigFile._jsonLength = "bad"
        assert str(self.jsonConfigFile) == "class not conform"