"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.configFiles.configFile import *

class Test_configFile_u(unittest.TestCase):
    """
        testing class of the ConfigFile

            attribute:
                configFile: class to test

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
                        read_env_keys
                        read_config_keys
                        search_config_informations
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
        self.samplePath = str(Path(self.directory) / "sample.toml")
        FileTool.write_file(self.samplePath, 'name = "senna"\n[database]\nport = 1')

        self.configFile = ConfigFile(
            filePath=self.samplePath,
            includeChecksum=True,
            configRequiredKeys=["name", "language"],
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["configTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.configFile, ConfigFile)
        assert isinstance(self.configFile, File)
        assert isinstance(self.configFile, MainClass)
        assert self.configFile.classType == "ConfigFile"
        assert self.configFile.className == "ConfigFile"
        assert self.configFile.isConform == True

    def test_creation(self):
        assert self.configFile.filePath == self.samplePath
        assert self.configFile.fileExtension == ".toml"
        assert self.configFile.fileSize == 34
        assert self.configFile.id == 1
        assert self.configFile.priority == 2
        assert self.configFile.tags == ["configTag"]
        assert self.configFile.configFormat == "toml"
        assert self.configFile.configIsValid == True
        assert self.configFile.configKeys == ["name", "database"]
        assert self.configFile.configRequiredKeys == ["name", "language"]
        assert self.configFile.configMissingKeys == ["language"]
        assert self.configFile.configIsComplete == False

        # the config is searched even without the checksum of the file
        withoutChecksum = ConfigFile(self.samplePath, includeChecksum=False)
        assert withoutChecksum.fileChecksum == ""
        assert withoutChecksum.configIsValid == True
        assert withoutChecksum.configRequiredKeys == []
        assert withoutChecksum.configIsComplete == True

        with self.assertRaises(TypeError):
            ConfigFile(filePath=123)
        with self.assertRaises(TypeError):
            ConfigFile(filePath=self.samplePath, includeChecksum="bad")
        with self.assertRaises(TypeError):
            ConfigFile(filePath=self.samplePath, configRequiredKeys="bad")
        with self.assertRaises(TypeError):
            ConfigFile(filePath=self.samplePath, configRequiredKeys=[123])

    def test_creation_without_file(self):
        for configFile, configFormat in ((ConfigFile(), ""), (ConfigFile(str(Path(self.directory) / "missing.ini")), "ini"), (ConfigFile(self.directory), "")):
            assert configFile.isConform == True
            assert configFile.fileExists == False
            assert configFile.configFormat == configFormat
            assert configFile.configIsValid == False
            assert configFile.configKeys == []
            assert configFile.configIsComplete == False

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.ini")
        FileTool.write_file(otherPath, "[language]\ncode = fr")

        self.configFile.filePath = otherPath
        assert self.configFile.fileName == "other.ini"
        assert self.configFile.configFormat == "ini"
        assert self.configFile.configKeys == ["language"]
        assert self.configFile.configMissingKeys == ["name"]

    def test_configRequiredKeys(self):
        self.configFile.configRequiredKeys = ["database", "name"]
        assert self.configFile.configRequiredKeys == ["database", "name"]
        assert self.configFile.configMissingKeys == []
        assert self.configFile.configIsComplete == True

        for badValue in ("name", [123], None):
            with self.assertRaises(TypeError):
                self.configFile.configRequiredKeys = badValue
        assert self.configFile.configRequiredKeys == ["database", "name"]

        self.configFile.lock()
        with self.assertRaises(PermissionError):
            self.configFile.configRequiredKeys = []

    def test_readOnly_properties(self):
        for attrName in ["configFormat", "configIsValid", "configKeys", "configMissingKeys", "configIsComplete"]:
            with self.assertRaises(PermissionError):
                setattr(self.configFile, attrName, getattr(self.configFile, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.configFile.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = ConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdFile, ConfigFile)
        assert createdFile.uuid == self.configFile.uuid
        assert createdFile.configKeys == ["name", "database"]
        assert createdFile.configMissingKeys == ["language"]
        assert createdFile == self.configFile

        with self.assertRaises(TypeError):
            ConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFile.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            ConfigFile.__init_from_dict__(File(self.samplePath).to_dict())

    def test__init_from_json__(self):
        assert ConfigFile.__init_from_json__(self.configFile.to_json()) == self.configFile
        with self.assertRaises(TypeError):
            ConfigFile.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert ConfigFile.__init_from_bytes__(self.configFile.to_bytes()) == self.configFile
        with self.assertRaises(TypeError):
            ConfigFile.__init_from_bytes__(False)

    def test_search_config_format(self):
        for fileName, configFormat in [
            ("settings.json", "json"), ("SETTINGS.JSON", "json"),
            ("senna.ini", "ini"), ("setup.cfg", "ini"),
            ("pyproject.toml", "toml"),
            ("docker-compose.yml", "yaml"), ("senna.yaml", "yaml"),
            (".env", "env"), ("prod.env", "env"), (".env.local", "env"), (".env.json", "json"),
            ("senna.conf", ""), ("senna", ""), ("environment", ""), ("", "")
        ]:
            assert ConfigFile.search_config_format(fileName) == configFormat, fileName

    def test_read_env_keys(self):
        for content, awaitedKeys in [
            ("", []),
            ("# comment\n\nNAME=senna\nexport LEVEL = 3\nNAME=again", ["NAME", "LEVEL"]),
            ("EMPTY=\nURL=http://senna?a=b", ["EMPTY", "URL"]),
            ('A="one" # comment\nB=\'two\'', ["A", "B"]),
            ('A="quote \\" inside"\nB=2', ["A", "B"]),
            ('A="first\nHIDDEN=second\\\nlast"\nB=2', ["A", "B"]),
            ("A='first\nHIDDEN=second'\nB=2", ["A", "B"]),
            ("A", False),
            ("1A=2", False),
            ('A="one" two', False),
            ('A="never closed\nB=2', False)
        ]:
            assert ConfigFile.read_env_keys(content) == awaitedKeys, content

    def test_read_config_keys(self):
        for content, configFormat, awaitedKeys in [
            ('{"b": 1, "a": {"c": 2}}', "json", ["b", "a"]),
            ("{}", "json", []),
            ("[1, 2]", "json", False),
            ("{", "json", False),
            ("[b]\nx = 1\nalone\n[a]", "ini", ["b", "a"]),
            ("", "ini", []),
            ("x = 1", "ini", False),
            ("b = 1\n[a.c]", "toml", ["b", "a"]),
            ("b = ", "toml", False),
            ("B=1", "env", ["B"]),
            ("B", "env", False),
            ("\ufeffB=1", "env", ["B"]),
            ("\ufeff[b]", "ini", ["b"]),
            ("b: 1", "yaml", False),
            ("b", "", False)
        ]:
            FileTool.write_file(self.samplePath, content)
            assert ConfigFile.read_config_keys(self.samplePath, configFormat) == awaitedKeys, (content, configFormat)

        assert ConfigFile.read_config_keys(str(Path(self.directory) / "missing.toml"), "toml") == False

    def test_search_config_informations(self):
        assert ConfigFile.search_config_informations(self.samplePath) == {"configFormat": "toml", "configIsValid": True, "configKeys": ["name", "database"]}
        assert ConfigFile.search_config_informations("") == {"configFormat": "", "configIsValid": False, "configKeys": []}

    def test_search_file_informations(self):
        informations = ConfigFile.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["fileSize"] == 34
        assert informations["configFormat"] == "toml"
        assert informations["configIsValid"] == True
        assert ConfigFile.search_file_informations(self.samplePath, False)["fileChecksum"] == ""
        assert ConfigFile.search_file_informations("")["configIsValid"] == False

    ###methods###
    def test_check_methods(self):
        assert self.configFile.check_attributes_conformity() == True

        for attrName, badValues in [("configFormat", [123, None]), ("configIsValid", ["bad", 1]), ("configKeys", ["bad", [123]]), ("configRequiredKeys", ["bad", [123]])]:
            checkMethod = getattr(self.configFile, f"check_{attrName}_conformity")
            validValue = getattr(self.configFile, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.configFile, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.configFile.check_attributes_conformity() == False
            setattr(self.configFile, f"_{attrName}", validValue)

        for attrName, badValue in [("configMissingKeys", [123]), ("configIsComplete", "bad")]:
            with mock.patch.object(ConfigFile, attrName, new_callable=mock.PropertyMock, return_value=badValue):
                assert getattr(self.configFile, f"check_{attrName}_conformity")() == False
                assert self.configFile.check_attributes_conformity() == False

        self.configFile._fileSize = "bad"
        assert self.configFile.check_attributes_conformity() == False

    def test_restore_file_informations(self):
        informations = ConfigFile.search_file_informations(self.samplePath)
        configFile = ConfigFile(readOnly=False)
        assert configFile.restore_file_informations(informations) == True
        assert configFile.fileName == "sample.toml"
        assert configFile.configKeys == ["name", "database"]

        for key, badValue in [("configFormat", 123), ("configIsValid", "bad"), ("configKeys", "bad"), ("configKeys", [123]), ("fileSize", "bad")]:
            with self.assertRaises(TypeError):
                configFile.restore_file_informations(informations | {"configFormat": "ini"} | {key: badValue})
        with self.assertRaises(KeyError):
            configFile.restore_file_informations({})
        assert configFile.configFormat == "toml"

        with mock.patch.object(File, "restore_file_informations", return_value=False):
            assert configFile.restore_file_informations(informations | {"configFormat": "ini"}) == False
        assert configFile.configFormat == "toml"

    def test_refresh(self):
        FileTool.write_file(self.samplePath, "name = ")
        assert self.configFile.configIsValid == True
        assert self.configFile.refresh() == True
        assert self.configFile.fileExists == True
        assert self.configFile.configIsValid == False
        assert self.configFile.configKeys == []
        assert self.configFile.configRequiredKeys == ["name", "language"]

        self.configFile.lock()
        assert self.configFile.refresh() == False

    def test_update(self):
        otherPath = str(Path(self.directory) / ".env")
        FileTool.write_file(otherPath, "LANGUAGE=fr")

        assert self.configFile.update({"filePath": otherPath, "configRequiredKeys": ["LANGUAGE"], "description": "updated"}) == True
        assert self.configFile.configFormat == "env"
        assert self.configFile.configIsComplete == True
        assert self.configFile.description == "updated"
        assert self.configFile.update({"configRequiredKeys": []}) == True
        assert self.configFile.update({"configFormat": "ini"}) == False
        assert self.configFile.update("bad") == False
        assert self.configFile.configFormat == "env"

        self.configFile.lock()
        assert self.configFile.update({"configRequiredKeys": ["LANGUAGE"]}) == False

    def test_to_dict_and_from_dict(self):
        exported = self.configFile.to_dict()
        assert exported["configFormat"] == "toml"
        assert exported["configIsValid"] == True
        assert exported["configKeys"] == ["name", "database"]
        assert exported["configRequiredKeys"] == ["name", "language"]
        assert exported["configMissingKeys"] == ["language"]
        assert exported["configIsComplete"] == False
        assert exported["fileSize"] == 34
        assert "checksum" in exported
        assert "checksum" not in self.configFile.to_dict(excludeChecksum=True)

        rebuilt = ConfigFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.configFile

        assert rebuilt.from_dict(exported | {"configRequiredKeys": ["forged"], "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt.from_dict("bad") == False
        assert rebuilt == self.configFile

        with mock.patch.object(File, "from_dict", return_value=False):
            assert rebuilt.from_dict(exported | {"configRequiredKeys": ["forged"]}) == False
        assert rebuilt == self.configFile

        rebuilt.lock()
        assert rebuilt.from_dict(exported) == False

        with mock.patch.object(File, "to_dict", return_value=False):
            assert self.configFile.to_dict() == {}

        self.configFile._configFormat = 123
        assert self.configFile.to_dict() == {}

    @freeze_time("2026-01-01 00:00:00")
    def test__str__(self):
        assert "fileName: sample.toml" in str(self.configFile)
        assert "configFormat: toml" in str(self.configFile)
        assert "configKeys: ['name', 'database']" in str(self.configFile)
        assert "configMissingKeys: ['language']" in str(self.configFile)
        self.configFile._configFormat = 123
        assert str(self.configFile) == "class not conform"