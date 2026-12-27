"""extra import"""
import codecs
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.configFiles.encryptedConfigFile import *
from tests.commons.commonClassTests_u import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedConfigFile_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFile

            heritage:
                CommonClassTests_u

            test list:
                creation
                creation without file
                readOnly properties
                check of each attribute
                restore_file_informations
                to_dict, from_dict
                __str__
                analyze
                configRequiredKeys, configMissingKeys, configIsComplete
                convert_content_to_config, convert_config_to_content
                read_config_keys
                search_config_informations, search_content_informations
                read_config, write_config
    """

    coreClass = EncryptedConfigFile

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "réglages.sen")
        self.instance = EncryptedConfigFile(filePath=self.samplePath, id=1, readOnly=False, description="testDescription", tags=["encryptedTag"], timeToLive=60, priority=2, configRequiredKeys=["name", "language"])
        assert self.instance.write_config({"name": "senna", "level": 3}, SECRET_KEY) == True

    def tearDown(self):
        self.tempDir.cleanup()

    def test_creation(self):
        assert self.instance.filePath == self.samplePath
        assert self.instance.fileExists == True
        assert self.instance.id == 1
        assert self.instance.encryptedIsAnalyzed == True

        # without the secret key, only the outside of the file is known
        otherInstance = EncryptedConfigFile(self.samplePath)
        assert otherInstance.classType == otherInstance.className == "EncryptedConfigFile"
        assert otherInstance.encryptedIsAnalyzed == False
        assert otherInstance.encryptedFormat == "SEN1"
        assert otherInstance.encryptedIsValid == True
        assert otherInstance.isConform == True
        assert otherInstance.configFormat == "encrypted"
        assert otherInstance.configIsValid == False
        assert otherInstance.configKeys == []

        with self.assertRaises(TypeError):
            EncryptedConfigFile(configRequiredKeys="bad")

        with self.assertRaises(TypeError):
            EncryptedConfigFile(filePath=123)
        with self.assertRaises(TypeError):
            EncryptedConfigFile(includeChecksum="bad")

    def test_creation_without_file(self):
        for instance in (EncryptedConfigFile(), EncryptedConfigFile(str(Path(self.directory) / "missing.sen")), EncryptedConfigFile(self.directory)):
            assert instance.isConform == True
            assert instance.fileExists == False
            assert instance.encryptedIsAnalyzed == False
            assert instance.encryptedFormat == ""
            assert instance.encryptedIsValid == False

    def test_readOnly_properties(self):
        for attrName in ["encryptedIsAnalyzed", "encryptedFormat", "encryptedIsValid", "configFormat", "configIsValid", "configKeys"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, attrName, getattr(self.instance, attrName))

    def test_check_methods(self):
        assert self.instance.check_attributes_conformity() == True

        for attrName, badValue in [("encryptedIsAnalyzed", "bad"), ("encryptedFormat", 123), ("encryptedIsValid", "bad"), ("configFormat", 123), ("configIsValid", "bad"), ("configKeys", [123])]:
            validValue = getattr(self.instance, attrName)
            assert getattr(self.instance, f"check_{attrName}_conformity")() == True
            setattr(self.instance, f"_{attrName}", badValue)
            assert getattr(self.instance, f"check_{attrName}_conformity")() == False
            assert self.instance.check_attributes_conformity() == False
            assert self.instance.to_dict() == {}
            assert str(self.instance) == "class not conform"
            setattr(self.instance, f"_{attrName}", validValue)

        self.instance._fileSize = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_restore_file_informations(self):
        informations = self.instance.to_dict()
        otherInstance = EncryptedConfigFile(readOnly=False)

        for key, badValue in [("encryptedIsAnalyzed", "bad"), ("encryptedFormat", 123), ("encryptedIsValid", "bad"), ("configFormat", 123), ("configIsValid", "bad"), ("configKeys", [123])]:
            with self.assertRaises(TypeError):
                otherInstance.restore_file_informations(informations | {key: badValue})
        with self.assertRaises(KeyError):
            otherInstance.restore_file_informations({})
        assert otherInstance.encryptedFormat == ""

        with mock.patch.object(EncryptedFile, "restore_file_informations", return_value=False):
            assert otherInstance.restore_file_informations(informations) == False
        assert otherInstance.restore_file_informations(informations) == True
        assert otherInstance.encryptedIsAnalyzed == True

    def test_to_dict_and_from_dict(self):
        exported = self.instance.to_dict()
        for attrName in ["encryptedIsAnalyzed", "encryptedFormat", "encryptedIsValid", "configFormat", "configIsValid", "configKeys"]:
            assert exported[attrName] == getattr(self.instance, attrName)
        assert "checksum" not in self.instance.to_dict(excludeChecksum=True)

        rebuilt = EncryptedConfigFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.instance
        assert rebuilt.from_dict(exported | {"encryptedFormat": "forged", "id": "bad"}) == False
        assert rebuilt == self.instance

        with mock.patch.object(EncryptedFile, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        for text in ["encryptedFormat: SEN1", "configFormat: encrypted", "configKeys: ['name', 'level']", "configMissingKeys: ['language']", "configIsComplete: False"]:
            assert text in str(self.instance)
        assert str(self.instance).count("filePath:") == 1

    def test_analyze(self):
        # the informations of the content are forgotten by a refresh, which has no secret key
        assert self.instance.refresh() == True
        assert self.instance.encryptedIsAnalyzed == False
        assert self.instance.encryptedIsValid == True

        for badKey in (OTHER_KEY, "too short", None):
            assert self.instance.analyze(badKey) == False
            assert self.instance.encryptedIsAnalyzed == False

        version = self.instance.instanceVersion
        assert self.instance.analyze(SECRET_KEY) == True
        assert self.instance.encryptedIsAnalyzed == True
        assert self.instance.instanceVersion == version + 1

        self.instance.lock()
        assert self.instance.analyze(SECRET_KEY) == False
        assert self.instance.encryptedIsAnalyzed == True
        assert EncryptedConfigFile(readOnly=False).analyze(SECRET_KEY) == False

    def test_configRequiredKeys(self):
        assert self.instance.configKeys == ["name", "level"]
        assert self.instance.configMissingKeys == ["language"]
        assert self.instance.configIsComplete == False

        self.instance.configRequiredKeys = ["level"]
        assert self.instance.configMissingKeys == []
        assert self.instance.configIsComplete == True

        # the keys are not known any more without the secret key
        assert self.instance.refresh() == True
        assert self.instance.configRequiredKeys == ["level"]
        assert self.instance.configIsComplete == False

    def test_convert_content_to_config(self):
        for content, awaitedConfig in [
            (b"{}", {}),
            ('{"thème": "été"}'.encode(BYTES_ENCODING), {"thème": "été"}),
            (codecs.BOM_UTF8 + b'{"bom": true}', {"bom": True}),
            (b"", False), (b"[1, 2]", False), (b"null", False), (b"{", False), (b'{"a": NaN}', False), (b"\xff\xfe", False),
            ('{"a": 1}', False), (None, False), (False, False)
        ]:
            assert EncryptedConfigFile.convert_content_to_config(content) == awaitedConfig
        assert EncryptedConfigFile.convert_content_to_config(b"") is False

    def test_convert_config_to_content(self):
        config = {"thème": "été", "nested": {"list": [1, 2.5, None, True]}}
        content = EncryptedConfigFile.convert_config_to_content(config)
        assert EncryptedConfigFile.convert_content_to_config(content) == config

        for badConfig in ([], "text", None, {1: "key not str"}, {"set": {1, 2}}, {"number": float("nan")}, {"text": "\ud800"}):
            assert EncryptedConfigFile.convert_config_to_content(badConfig) is False

    def test_read_config_keys(self):
        assert EncryptedConfigFile.read_config_keys(self.samplePath, "encrypted", SECRET_KEY) == ["name", "level"]
        assert EncryptedConfigFile.read_config_keys(self.samplePath, "json", SECRET_KEY) is False
        assert EncryptedConfigFile.read_config_keys(self.samplePath, "encrypted", OTHER_KEY) is False
        assert EncryptedConfigFile.read_config_keys(self.samplePath) is False

    def test_search_informations(self):
        assert EncryptedConfigFile.search_config_informations(self.samplePath) == {"configFormat": "encrypted", "configIsValid": False, "configKeys": []}
        assert EncryptedConfigFile.search_content_informations(self.samplePath, SECRET_KEY) == {"encryptedIsAnalyzed": True, "configIsValid": True, "configKeys": ["name", "level"]}
        assert EncryptedConfigFile.search_content_informations(self.samplePath, OTHER_KEY) == {"encryptedIsAnalyzed": False, "configIsValid": False, "configKeys": []}

        # content decrypted, but which is not a config
        assert self.instance.write_content(b"[1, 2]", SECRET_KEY) == True
        assert EncryptedConfigFile.search_content_informations(self.samplePath, SECRET_KEY) == {"encryptedIsAnalyzed": True, "configIsValid": False, "configKeys": []}
        assert self.instance.read_config(SECRET_KEY) is False

    def test_read_and_write_config(self):
        assert self.instance.read_config(SECRET_KEY) == {"name": "senna", "level": 3}
        assert self.instance.read_config(OTHER_KEY) is False
        assert self.instance.read_config(OTHER_KEY, defaultValue={"level": 0}) == {"level": 0}

        assert self.instance.write_config({}, SECRET_KEY) == True
        assert self.instance.read_config(SECRET_KEY, defaultValue=None) == {}
        assert self.instance.configIsValid == True
        assert self.instance.configKeys == []

        for badConfig, badKey in [(["name"], SECRET_KEY), (None, SECRET_KEY), ({"name": 1}, "too short")]:
            assert self.instance.write_config(badConfig, badKey) == False
        self.instance.lock()
        assert self.instance.write_config({"name": 1}, SECRET_KEY) == False
        assert self.instance.read_config(SECRET_KEY) == {}
