"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.configFileMetadataError import *

class Test_configFileMetadataError_u(unittest.TestCase):
    """
        testing class of the ConfigFileMetadataError

            attribute:
                configFileMetadataError: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileMetadataError = ConfigFileMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileMetadataError",
            event="config file metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileMetadataError, ConfigFileMetadataError)
        assert isinstance(self.configFileMetadataError, ClassMetadataError)
        assert isinstance(self.configFileMetadataError, ClassMetadataEvent)
        assert isinstance(self.configFileMetadataError, ClassError)
        assert isinstance(self.configFileMetadataError, ConfigFileError)
        assert isinstance(self.configFileMetadataError, ConfigFileEvent)
        assert isinstance(self.configFileMetadataError, ClassEvent)
        assert isinstance(self.configFileMetadataError, Error)
        assert isinstance(self.configFileMetadataError, Event)
        assert isinstance(self.configFileMetadataError, MainClass)
        assert isinstance(self.configFileMetadataError, Exception)

        assert self.configFileMetadataError.id == 1
        assert self.configFileMetadataError.metadataField == "description"
        assert self.configFileMetadataError.modifiedKeys == ["description"]
        assert self.configFileMetadataError.targetId == 42
        assert self.configFileMetadataError.eventType == "configFileMetadataError"
        assert self.configFileMetadataError.event == "config file metadata error"
        assert self.configFileMetadataError.eventCode == 500
        assert self.configFileMetadataError.classType == "ConfigFileMetadataError"
        assert self.configFileMetadataError.className == "ConfigFileMetadataError"
        assert self.configFileMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileMetadataError"
        assert defaultErr.event == "config file metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileMetadataError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            ConfigFileMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            ConfigFileMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ConfigFileMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileMetadataError.to_dict()
        createdError = ConfigFileMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileMetadataError.to_json()
        createdError = ConfigFileMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileMetadataError)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileMetadataError.to_bytes()
        createdError = ConfigFileMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileMetadataError)
        assert isinstance(createdError, ConfigFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "configFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.configFileMetadataError.set_target_from_file, self.configFileMetadataError.set_target_from_instance):
            self.configFileMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileMetadataError.targetId == 55
            assert self.configFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.configFileMetadataError.targetClassName == "CustomFile"
            assert self.configFileMetadataError.targetClassId == 12
            assert self.configFileMetadataError.targetClassCode == 0x120
            assert self.configFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.configFileMetadataError.targetFileName == sourceFile.fileName
            assert self.configFileMetadataError.targetFileSize == sourceFile.fileSize
            assert self.configFileMetadataError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileMetadataError.targetId == 55
            assert self.configFileMetadataError.targetFileSize == sourceFile.fileSize

        self.configFileMetadataError.lock()
        assert self.configFileMetadataError.set_target_from_file(sourceFile) == False
        assert self.configFileMetadataError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileMetadataError.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileMetadataError.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.configFileMetadataError.targetFilePath == "data/updated.toml"
        assert self.configFileMetadataError.targetFileName == "updated.toml"
        assert self.configFileMetadataError.targetFileSize == 88
        assert self.configFileMetadataError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileMetadataError.targetId == 43
        assert self.configFileMetadataError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileMetadataError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileMetadataError(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileMetadataError(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileMetadataError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileMetadataError, attrName, new=badValue):
                assert self.configFileMetadataError.check_attributes_conformity() == False
                assert self.configFileMetadataError.to_dict() == {}
                assert str(self.configFileMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.configFileMetadataError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileMetadataError)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.configFileMetadataError.to_dict()
        checksum = self.configFileMetadataError.checksum

        assert self.configFileMetadataError.update(False) == False
        assert self.configFileMetadataError.update({"unknownOnly": 123}) == False
        assert self.configFileMetadataError.from_dict(False) == False
        assert self.configFileMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(FileMetadataError, 'from_dict', return_value=False):
            assert self.configFileMetadataError.from_dict(data) == False

        with patch.object(FileMetadataError, 'to_dict', return_value=False):
            assert self.configFileMetadataError.to_dict() == {}

        assert self.configFileMetadataError.checksum == checksum

        self.configFileMetadataError.lock()
        checksum = self.configFileMetadataError.checksum
        assert self.configFileMetadataError.update({"targetFileSize": 999}) == False
        assert self.configFileMetadataError.from_dict(data) == False
        assert self.configFileMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileMetadataError(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileMetadataError_identity",
            event="config file metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileMetadataError_identity",
            description="instance of config file metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all config file metadata error of the core_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                ConfigFileMetadataError.__init_from_dict__(instance.to_dict()),
                ConfigFileMetadataError.__init_from_json__(instance.to_json()),
                ConfigFileMetadataError.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileMetadataError, FileEvent)
        assert isinstance(self.configFileMetadataError, FileError)
        assert isinstance(self.configFileMetadataError, FileMetadataError)
        assert isinstance(self.configFileMetadataError, ConfigFileEvent)
        assert isinstance(self.configFileMetadataError, ConfigFileError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileMetadataError.set_target_from_file, self.configFileMetadataError.set_target_from_instance):
            self.configFileMetadataError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.configFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.configFileMetadataError.targetConfigIsValid == True
            assert self.configFileMetadataError.targetConfigFormat == "toml"
            assert self.configFileMetadataError.targetConfigIsComplete == True

            checksum = self.configFileMetadataError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileMetadataError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileMetadataError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileMetadataError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileMetadataError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileMetadataError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileMetadataError, attrName, newValue)
            assert getattr(self.configFileMetadataError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileMetadataError, attrName, badValue)

            assert getattr(self.configFileMetadataError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileMetadataError, attrName)
            assert getattr(self.configFileMetadataError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileMetadataError, f"_{attrName}", badValue)
            assert getattr(self.configFileMetadataError, f"check_{attrName}_conformity")() == False
            assert self.configFileMetadataError.check_attributes_conformity() == False
            assert self.configFileMetadataError.to_dict() == {}
            assert str(self.configFileMetadataError) == "class not conform"

            setattr(self.configFileMetadataError, f"_{attrName}", goodValue)
            assert self.configFileMetadataError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileMetadataError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileMetadataError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileMetadataError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileMetadataError.to_dict()
        checksum = self.configFileMetadataError.checksum

        assert self.configFileMetadataError.update("not_a_dict") == False
        assert self.configFileMetadataError.update({"unknownKey": 1}) == False
        assert self.configFileMetadataError.from_dict("not_a_dict") == False
        assert self.configFileMetadataError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileMetadataError.checksum == checksum

        with mock.patch.object(FileMetadataError, "to_dict", return_value=False):
            assert self.configFileMetadataError.to_dict() == {}
        with mock.patch.object(FileMetadataError, "from_dict", return_value=False):
            assert self.configFileMetadataError.from_dict(data) == False
        with mock.patch.object(FileMetadataError, "check_attributes_conformity", return_value=False):
            assert self.configFileMetadataError.check_attributes_conformity() == False

        self.configFileMetadataError.lock()
        assert self.configFileMetadataError.update({"targetConfigIsValid": False}) == False
        assert self.configFileMetadataError.from_dict(data) == False