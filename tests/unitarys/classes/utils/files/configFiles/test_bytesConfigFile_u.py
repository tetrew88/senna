"""extra import"""
import codecs
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.utils.files.configFiles.bytesConfigFile import *

class Test_bytesConfigFile_u(unittest.TestCase):
    """
        testing class of the BytesConfigFile

            attribute:
                bytesConfigFile: class to test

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
        self.samplePath = str(Path(self.directory) / "sample.bin")
        BytesFileTool.write_bytes_file(self.samplePath, b'{"name": "senna", "level": 3}')

        self.bytesConfigFile = BytesConfigFile(
            filePath=self.samplePath,
            includeChecksum=True,
            configRequiredKeys=["name", "language"],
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
        assert isinstance(self.bytesConfigFile, BytesConfigFile)
        assert isinstance(self.bytesConfigFile, BytesFile)
        assert isinstance(self.bytesConfigFile, ConfigFile)
        assert isinstance(self.bytesConfigFile, File)
        assert isinstance(self.bytesConfigFile, MainClass)
        assert self.bytesConfigFile.classType == "BytesConfigFile"
        assert self.bytesConfigFile.className == "BytesConfigFile"
        assert self.bytesConfigFile.isConform == True

    def test_creation(self):
        assert self.bytesConfigFile.filePath == self.samplePath
        assert self.bytesConfigFile.fileExtension == ".bin"
        assert self.bytesConfigFile.fileSize == 29
        assert self.bytesConfigFile.id == 1
        assert self.bytesConfigFile.priority == 2
        assert self.bytesConfigFile.tags == ["bytesTag"]
        assert self.bytesConfigFile.bytesIsAnalyzed == True
        assert self.bytesConfigFile.bytesFormat == ""
        assert self.bytesConfigFile.bytesIsBinary == False
        assert self.bytesConfigFile.configFormat == "bytes"
        assert self.bytesConfigFile.configIsValid == True
        assert self.bytesConfigFile.configKeys == ["name", "level"]
        assert self.bytesConfigFile.configRequiredKeys == ["name", "language"]
        assert self.bytesConfigFile.configMissingKeys == ["language"]
        assert self.bytesConfigFile.configIsComplete == False

        # the config is searched even without the checksum of the file
        withoutChecksum = BytesConfigFile(self.samplePath, includeChecksum=False)
        assert withoutChecksum.fileChecksum == ""
        assert withoutChecksum.configIsValid == True

        with self.assertRaises(TypeError):
            BytesConfigFile(filePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFile(filePath=self.samplePath, includeChecksum="bad")
        with self.assertRaises(TypeError):
            BytesConfigFile(filePath=self.samplePath, configRequiredKeys="bad")
        with self.assertRaises(TypeError):
            BytesConfigFile(filePath=self.samplePath, configRequiredKeys=[123])

    def test_creation_without_file(self):
        for bytesConfigFile in (BytesConfigFile(), BytesConfigFile(str(Path(self.directory) / "missing.bin")), BytesConfigFile(self.directory)):
            assert bytesConfigFile.isConform == True
            assert bytesConfigFile.fileExists == False
            assert bytesConfigFile.bytesIsAnalyzed == False
            assert bytesConfigFile.bytesFormat == ""
            assert bytesConfigFile.bytesIsBinary == False
            assert bytesConfigFile.configFormat == "bytes"
            assert bytesConfigFile.configIsValid == False
            assert bytesConfigFile.configKeys == []
            assert bytesConfigFile.configIsComplete == False

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.bin")
        BytesFileTool.write_bytes_file(otherPath, b"PK\x03\x04")

        self.bytesConfigFile.filePath = otherPath
        assert self.bytesConfigFile.fileName == "other.bin"
        assert self.bytesConfigFile.bytesFormat == "zip"
        assert self.bytesConfigFile.bytesIsBinary == True

        # the bytes are analyzed but they are not a config
        assert self.bytesConfigFile.bytesIsAnalyzed == True
        assert self.bytesConfigFile.configIsValid == False
        assert self.bytesConfigFile.configKeys == []

    def test_configRequiredKeys(self):
        self.bytesConfigFile.configRequiredKeys = ["level", "name"]
        assert self.bytesConfigFile.configMissingKeys == []
        assert self.bytesConfigFile.configIsComplete == True

        with self.assertRaises(TypeError):
            self.bytesConfigFile.configRequiredKeys = "name"
        self.bytesConfigFile.lock()
        with self.assertRaises(PermissionError):
            self.bytesConfigFile.configRequiredKeys = []

    def test_readOnly_properties(self):
        for attrName in ["bytesIsAnalyzed", "bytesFormat", "bytesIsBinary", "configFormat", "configIsValid", "configKeys", "configMissingKeys", "configIsComplete"]:
            with self.assertRaises(PermissionError):
                setattr(self.bytesConfigFile, attrName, getattr(self.bytesConfigFile, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFile.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = BytesConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdFile, BytesConfigFile)
        assert createdFile.uuid == self.bytesConfigFile.uuid
        assert createdFile.configKeys == ["name", "level"]
        assert createdFile == self.bytesConfigFile

        with self.assertRaises(TypeError):
            BytesConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFile.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            BytesConfigFile.__init_from_dict__(BytesFile(self.samplePath).to_dict())
        with self.assertRaises(KeyError):
            BytesConfigFile.__init_from_dict__(ConfigFile(self.samplePath).to_dict())

    def test__init_from_json__(self):
        assert BytesConfigFile.__init_from_json__(self.bytesConfigFile.to_json()) == self.bytesConfigFile
        with self.assertRaises(TypeError):
            BytesConfigFile.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert BytesConfigFile.__init_from_bytes__(self.bytesConfigFile.to_bytes()) == self.bytesConfigFile
        with self.assertRaises(TypeError):
            BytesConfigFile.__init_from_bytes__(False)

    def test_search_config_format(self):
        for fileName in ("settings.bin", "settings.json", "senna.conf", ""):
            assert BytesConfigFile.search_config_format(fileName) == "bytes"

    def test_read_config_keys(self):
        for content, awaitedKeys in [
            (b'{"b": 1, "a": {"c": 2}}', ["b", "a"]),
            (b"{}", []),
            (b' \t\r\n{"a": 1}\r\n', ["a"]),
            (b" " * (BYTES_SAMPLE_SIZE + 1) + b'{"a": 1}', ["a"]),
            (codecs.BOM_UTF8 + b'{"bom": true}', ["bom"]),
            ('{"thème": "été"}'.encode(BYTES_ENCODING), ["thème"]),
            ('{"thème": "été"}'.encode("latin-1"), False),
            ('{"a": 1}'.encode("utf-16"), False),
            (b"", False),
            (b"  ", False),
            (b" " * (BYTES_SAMPLE_SIZE + 1) + b"[1, 2]", False),
            (b"[1, 2]", False),
            (b"null", False),
            (b"{", False),
            (b"{'a': 1}", False),
            (b'{"a": NaN}', False),
            (b"\x89PNG\r\n\x1a\n", False)
        ]:
            BytesFileTool.write_bytes_file(self.samplePath, content)
            assert BytesConfigFile.read_config_keys(self.samplePath) == awaitedKeys, content[-20:]

        BytesFileTool.write_bytes_file(self.samplePath, b'{"a": 1}')
        assert BytesConfigFile.read_config_keys(self.samplePath, "bytes") == ["a"]
        assert BytesConfigFile.read_config_keys(self.samplePath, "json") == False
        assert BytesConfigFile.read_config_keys("") == False

        # the file disappears between the two readings
        with mock.patch.object(BytesFileTool, "read_bytes_file", return_value=False):
            assert BytesConfigFile.read_config_keys(self.samplePath) == False

    def test_search_config_informations(self):
        for content, configIsValid, configKeys in [(b'{"b": 1, "a": 2}', True, ["b", "a"]), (b"{}", True, []), (b"[1]", False, []), (b"{", False, [])]:
            BytesFileTool.write_bytes_file(self.samplePath, content)
            assert BytesConfigFile.search_config_informations(self.samplePath) == {"configFormat": "bytes", "configIsValid": configIsValid, "configKeys": configKeys}

    def test_search_file_informations(self):
        informations = BytesConfigFile.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["fileSize"] == 29
        assert informations["bytesIsAnalyzed"] == True
        assert informations["bytesIsBinary"] == False
        assert informations["configIsValid"] == True
        assert informations["configKeys"] == ["name", "level"]
        assert BytesConfigFile.search_file_informations(self.samplePath, False)["fileChecksum"] == ""
        assert BytesConfigFile.search_file_informations("")["configIsValid"] == False

    ###methods###
    def test_check_methods(self):
        assert self.bytesConfigFile.check_attributes_conformity() == True

        for attrName, badValues in [("bytesIsAnalyzed", ["bad", 1]), ("bytesFormat", [123, None]), ("bytesIsBinary", ["bad", 1]), ("configFormat", [123]), ("configIsValid", ["bad"]), ("configKeys", ["bad", [123]]), ("configRequiredKeys", ["bad", [123]])]:
            checkMethod = getattr(self.bytesConfigFile, f"check_{attrName}_conformity")
            validValue = getattr(self.bytesConfigFile, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.bytesConfigFile, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.bytesConfigFile.check_attributes_conformity() == False
            setattr(self.bytesConfigFile, f"_{attrName}", validValue)

        self.bytesConfigFile._fileSize = "bad"
        assert self.bytesConfigFile.check_attributes_conformity() == False

    def test_restore_file_informations(self):
        informations = BytesConfigFile.search_file_informations(self.samplePath)
        bytesConfigFile = BytesConfigFile(readOnly=False)
        assert bytesConfigFile.restore_file_informations(informations) == True
        assert bytesConfigFile.fileName == "sample.bin"
        assert bytesConfigFile.configKeys == ["name", "level"]

        for key, badValue in [("bytesIsAnalyzed", "bad"), ("bytesFormat", 123), ("bytesIsBinary", "bad"), ("configFormat", 123), ("configIsValid", "bad"), ("configKeys", "bad"), ("configKeys", [123]), ("fileSize", "bad")]:
            with self.assertRaises(TypeError):
                bytesConfigFile.restore_file_informations(informations | {"bytesFormat": "zip"} | {key: badValue})
        with self.assertRaises(KeyError):
            bytesConfigFile.restore_file_informations({})
        assert bytesConfigFile.bytesFormat == ""

        with mock.patch.object(BytesFile, "restore_file_informations", return_value=False):
            assert bytesConfigFile.restore_file_informations(informations | {"configFormat": "ini"}) == False
        assert bytesConfigFile.configFormat == "bytes"

    def test_refresh(self):
        BytesFileTool.write_bytes_file(self.samplePath, b'{"name": "senna"')
        assert self.bytesConfigFile.configIsValid == True
        assert self.bytesConfigFile.refresh() == True
        assert self.bytesConfigFile.fileExists == True
        assert self.bytesConfigFile.bytesIsAnalyzed == True
        assert self.bytesConfigFile.configIsValid == False
        assert self.bytesConfigFile.configKeys == []
        assert self.bytesConfigFile.configRequiredKeys == ["name", "language"]

        self.bytesConfigFile.lock()
        assert self.bytesConfigFile.refresh() == False

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.bin")
        BytesFileTool.write_bytes_file(otherPath, b"%PDF-1.7")

        assert self.bytesConfigFile.update({"filePath": otherPath, "description": "updated"}) == True
        assert self.bytesConfigFile.bytesFormat == "pdf"
        assert self.bytesConfigFile.description == "updated"
        assert self.bytesConfigFile.update({"bytesFormat": "png"}) == False
        assert self.bytesConfigFile.update({"configKeys": ["forged"]}) == False
        assert self.bytesConfigFile.update({"configRequiredKeys": ["forged"]}) == True
        assert self.bytesConfigFile.configRequiredKeys == ["forged"]
        assert self.bytesConfigFile.bytesFormat == "pdf"

    def test_to_dict_and_from_dict(self):
        exported = self.bytesConfigFile.to_dict()
        assert exported["bytesIsAnalyzed"] == True
        assert exported["bytesFormat"] == ""
        assert exported["bytesIsBinary"] == False
        assert exported["configFormat"] == "bytes"
        assert exported["configIsValid"] == True
        assert exported["configKeys"] == ["name", "level"]
        assert exported["configRequiredKeys"] == ["name", "language"]
        assert exported["configMissingKeys"] == ["language"]
        assert exported["configIsComplete"] == False
        assert exported["fileSize"] == 29
        assert "checksum" in exported
        assert "checksum" not in self.bytesConfigFile.to_dict(excludeChecksum=True)

        rebuilt = BytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesConfigFile

        assert rebuilt.from_dict(exported | {"configKeys": ["forged"], "configRequiredKeys": ["forged"], "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt == self.bytesConfigFile

        with mock.patch.object(BytesFile, "to_dict", return_value=False):
            assert self.bytesConfigFile.to_dict() == {}

        self.bytesConfigFile._bytesFormat = 123
        assert self.bytesConfigFile.to_dict() == {}

    @freeze_time("2026-01-01 00:00:00")
    def test__str__(self):
        assert "fileName: sample.bin" in str(self.bytesConfigFile)
        assert "bytesIsAnalyzed: True" in str(self.bytesConfigFile)
        assert "configFormat: bytes" in str(self.bytesConfigFile)
        assert "configKeys: ['name', 'level']" in str(self.bytesConfigFile)
        assert "configMissingKeys: ['language']" in str(self.bytesConfigFile)
        assert str(self.bytesConfigFile).count("filePath:") == 1
        self.bytesConfigFile._bytesFormat = 123
        assert str(self.bytesConfigFile) == "class not conform"