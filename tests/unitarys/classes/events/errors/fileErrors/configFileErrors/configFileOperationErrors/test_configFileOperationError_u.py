"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileOperationError import *

class Test_configFileOperationError_u(unittest.TestCase):
    """
        testing class of the ConfigFileOperationError

            attribute:
                configFileOperationError: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileOperationError = ConfigFileOperationError(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.toml",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileOperationError",
            event="config file operation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileOperationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileOperationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileOperationError, ConfigFileOperationError)
        assert isinstance(self.configFileOperationError, FileOperationEvent)
        assert isinstance(self.configFileOperationError, ConfigFileError)
        assert isinstance(self.configFileOperationError, ConfigFileEvent)
        assert isinstance(self.configFileOperationError, ClassError)
        assert isinstance(self.configFileOperationError, ClassEvent)
        assert isinstance(self.configFileOperationError, Error)
        assert isinstance(self.configFileOperationError, Event)
        assert isinstance(self.configFileOperationError, MainClass)
        assert isinstance(self.configFileOperationError, Exception)

        assert self.configFileOperationError.id == 1
        assert self.configFileOperationError.targetFilePath == "data/report.toml"
        assert self.configFileOperationError.fileAction == "read"
        assert self.configFileOperationError.targetId == 42
        assert self.configFileOperationError.eventType == "configFileOperationError"
        assert self.configFileOperationError.event == "config file operation error"
        assert self.configFileOperationError.eventCode == 500
        assert self.configFileOperationError.classType == "ConfigFileOperationError"
        assert self.configFileOperationError.className == "ConfigFileOperationError"
        assert self.configFileOperationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileOperationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileOperationError"
        assert defaultErr.event == "config file operation error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "ConfigFileOperationError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            ConfigFileOperationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileOperationError(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileOperationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileOperationError.to_dict()
        createdError = ConfigFileOperationError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "configFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileOperationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileOperationError.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileOperationError.to_json()
        createdError = ConfigFileOperationError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileOperationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileOperationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileOperationError.to_bytes()
        createdError = ConfigFileOperationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileOperationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileOperationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileOperationError.set_target_from_file, self.configFileOperationError.set_target_from_instance):
            self.configFileOperationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileOperationError.targetId == 55
            assert self.configFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.configFileOperationError.targetClassName == "CustomFile"
            assert self.configFileOperationError.targetClassId == 12
            assert self.configFileOperationError.targetClassCode == 0x120
            assert self.configFileOperationError.targetFileSize == sourceFile.fileSize
            assert self.configFileOperationError.targetFilePath == sourceFile.filePath
            assert self.configFileOperationError.targetFileName == sourceFile.fileName
            assert self.configFileOperationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileOperationError.lock()
        assert self.configFileOperationError.set_target_from_file(sourceFile) == False
        assert self.configFileOperationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileOperationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileOperationError.update({
            "targetFileSize": 88,
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.configFileOperationError.targetFileSize == 88
        assert self.configFileOperationError.targetFilePath == "data/updated.toml"
        assert self.configFileOperationError.targetFileName == "updated.toml"
        assert self.configFileOperationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileOperationError.targetId == 43
        assert self.configFileOperationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileOperationError(
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileOperationError_identity",
            event="config file operation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileOperationError_identity",
            description="instance of config file operation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file operation error_identity",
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
                ConfigFileOperationError.__init_from_dict__(instance.to_dict()),
                ConfigFileOperationError.__init_from_json__(instance.to_json()),
                ConfigFileOperationError.__init_from_bytes__(instance.to_bytes())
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

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileOperationError, FileEvent)
        assert isinstance(self.configFileOperationError, FileError)
        assert isinstance(self.configFileOperationError, FileOperationEvent)
        assert isinstance(self.configFileOperationError, FileOperationError)
        assert isinstance(self.configFileOperationError, ConfigFileEvent)
        assert isinstance(self.configFileOperationError, ConfigFileError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileOperationError.set_target_from_file, self.configFileOperationError.set_target_from_instance):
            self.configFileOperationError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.configFileOperationError.targetFilePath == sourceFile.filePath
            assert self.configFileOperationError.targetConfigIsValid == True
            assert self.configFileOperationError.targetConfigFormat == "toml"
            assert self.configFileOperationError.targetConfigIsComplete == True

            checksum = self.configFileOperationError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileOperationError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileOperationError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileOperationError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileOperationError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileOperationError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileOperationError, attrName, newValue)
            assert getattr(self.configFileOperationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileOperationError, attrName, badValue)

            assert getattr(self.configFileOperationError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileOperationError, attrName)
            assert getattr(self.configFileOperationError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileOperationError, f"_{attrName}", badValue)
            assert getattr(self.configFileOperationError, f"check_{attrName}_conformity")() == False
            assert self.configFileOperationError.check_attributes_conformity() == False
            assert self.configFileOperationError.to_dict() == {}
            assert str(self.configFileOperationError) == "class not conform"

            setattr(self.configFileOperationError, f"_{attrName}", goodValue)
            assert self.configFileOperationError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileOperationError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileOperationError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileOperationError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileOperationError.to_dict()
        checksum = self.configFileOperationError.checksum

        assert self.configFileOperationError.update("not_a_dict") == False
        assert self.configFileOperationError.update({"unknownKey": 1}) == False
        assert self.configFileOperationError.from_dict("not_a_dict") == False
        assert self.configFileOperationError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileOperationError.checksum == checksum

        with mock.patch.object(FileOperationError, "to_dict", return_value=False):
            assert self.configFileOperationError.to_dict() == {}
        with mock.patch.object(FileOperationError, "from_dict", return_value=False):
            assert self.configFileOperationError.from_dict(data) == False
        with mock.patch.object(FileOperationError, "check_attributes_conformity", return_value=False):
            assert self.configFileOperationError.check_attributes_conformity() == False

        self.configFileOperationError.lock()
        assert self.configFileOperationError.update({"targetConfigIsValid": False}) == False
        assert self.configFileOperationError.from_dict(data) == False