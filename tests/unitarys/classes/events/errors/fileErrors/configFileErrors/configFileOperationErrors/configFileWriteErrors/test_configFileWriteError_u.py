"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.configFileWriteError import *

class Test_configFileWriteError_u(unittest.TestCase):
    """
        testing class of the ConfigFileWriteError

            attribute:
                configFileWriteError: class to test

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
        self.configFileWriteError = ConfigFileWriteError(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.toml",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileWriteError",
            event="config file write error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileWriteError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileWriteError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWriteErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileWriteError, ConfigFileWriteError)
        assert isinstance(self.configFileWriteError, FileWriteEvent)
        assert isinstance(self.configFileWriteError, FileOperationError)
        assert isinstance(self.configFileWriteError, FileOperationEvent)
        assert isinstance(self.configFileWriteError, ConfigFileError)
        assert isinstance(self.configFileWriteError, ConfigFileEvent)
        assert isinstance(self.configFileWriteError, ClassError)
        assert isinstance(self.configFileWriteError, ClassEvent)
        assert isinstance(self.configFileWriteError, Error)
        assert isinstance(self.configFileWriteError, Event)
        assert isinstance(self.configFileWriteError, MainClass)
        assert isinstance(self.configFileWriteError, Exception)

        assert self.configFileWriteError.id == 1
        assert self.configFileWriteError.targetFilePath == "data/report.toml"
        assert self.configFileWriteError.fileAction == "write"
        assert self.configFileWriteError.targetId == 42
        assert self.configFileWriteError.eventType == "configFileWriteError"
        assert self.configFileWriteError.event == "config file write error"
        assert self.configFileWriteError.eventCode == 500
        assert self.configFileWriteError.classType == "ConfigFileWriteError"
        assert self.configFileWriteError.className == "ConfigFileWriteError"
        assert self.configFileWriteError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileWriteError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileWriteError"
        assert defaultErr.event == "config file write error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileWriteError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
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
            ConfigFileWriteError(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileWriteError(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileWriteError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileWriteError.to_dict()
        createdError = ConfigFileWriteError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.fileAction == "write"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileWriteError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileWriteError.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileWriteError.to_json()
        createdError = ConfigFileWriteError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileWriteError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileWriteError.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileWriteError.to_bytes()
        createdError = ConfigFileWriteError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileWriteError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileWriteError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileWriteError.set_target_from_file, self.configFileWriteError.set_target_from_instance):
            self.configFileWriteError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileWriteError.targetId == 55
            assert self.configFileWriteError.targetClassUuid == sourceFile.uuid
            assert self.configFileWriteError.targetClassName == "CustomFile"
            assert self.configFileWriteError.targetClassId == 12
            assert self.configFileWriteError.targetClassCode == 0x120
            assert self.configFileWriteError.targetFileSize == sourceFile.fileSize
            assert self.configFileWriteError.targetFilePath == sourceFile.filePath
            assert self.configFileWriteError.targetFileName == sourceFile.fileName
            assert self.configFileWriteError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileWriteError.lock()
        assert self.configFileWriteError.set_target_from_file(sourceFile) == False
        assert self.configFileWriteError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileWriteError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileWriteError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileWriteError.update({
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
        assert self.configFileWriteError.targetFileSize == 88
        assert self.configFileWriteError.targetFilePath == "data/updated.toml"
        assert self.configFileWriteError.targetFileName == "updated.toml"
        assert self.configFileWriteError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileWriteError.targetId == 43
        assert self.configFileWriteError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileWriteError(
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
            eventType="fileWriteError_identity",
            event="config file write error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileWriteError_identity",
            description="instance of config file write error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file write error_identity",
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
                ConfigFileWriteError.__init_from_dict__(instance.to_dict()),
                ConfigFileWriteError.__init_from_json__(instance.to_json()),
                ConfigFileWriteError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileWriteError, FileEvent)
        assert isinstance(self.configFileWriteError, FileError)
        assert isinstance(self.configFileWriteError, FileOperationEvent)
        assert isinstance(self.configFileWriteError, FileOperationError)
        assert isinstance(self.configFileWriteError, FileWriteEvent)
        assert isinstance(self.configFileWriteError, FileWriteError)
        assert isinstance(self.configFileWriteError, ConfigFileEvent)
        assert isinstance(self.configFileWriteError, ConfigFileError)
        assert isinstance(self.configFileWriteError, ConfigFileOperationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileWriteError.set_target_from_file, self.configFileWriteError.set_target_from_instance):
            self.configFileWriteError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileWriteError.targetClassUuid == sourceFile.uuid
            assert self.configFileWriteError.targetFilePath == sourceFile.filePath
            assert self.configFileWriteError.targetConfigIsValid == True
            assert self.configFileWriteError.targetConfigFormat == "toml"
            assert self.configFileWriteError.targetConfigIsComplete == True

            checksum = self.configFileWriteError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileWriteError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileWriteError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileWriteError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileWriteError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileWriteError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileWriteError, attrName, newValue)
            assert getattr(self.configFileWriteError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileWriteError, attrName, badValue)

            assert getattr(self.configFileWriteError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileWriteError, attrName)
            assert getattr(self.configFileWriteError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileWriteError, f"_{attrName}", badValue)
            assert getattr(self.configFileWriteError, f"check_{attrName}_conformity")() == False
            assert self.configFileWriteError.check_attributes_conformity() == False
            assert self.configFileWriteError.to_dict() == {}
            assert str(self.configFileWriteError) == "class not conform"

            setattr(self.configFileWriteError, f"_{attrName}", goodValue)
            assert self.configFileWriteError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileWriteError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileWriteError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileWriteError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileWriteError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileWriteError.to_dict()
        checksum = self.configFileWriteError.checksum

        assert self.configFileWriteError.update("not_a_dict") == False
        assert self.configFileWriteError.update({"unknownKey": 1}) == False
        assert self.configFileWriteError.from_dict("not_a_dict") == False
        assert self.configFileWriteError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileWriteError.checksum == checksum

        with mock.patch.object(FileWriteError, "to_dict", return_value=False):
            assert self.configFileWriteError.to_dict() == {}
        with mock.patch.object(FileWriteError, "from_dict", return_value=False):
            assert self.configFileWriteError.from_dict(data) == False
        with mock.patch.object(FileWriteError, "check_attributes_conformity", return_value=False):
            assert self.configFileWriteError.check_attributes_conformity() == False

        self.configFileWriteError.lock()
        assert self.configFileWriteError.update({"targetConfigIsValid": False}) == False
        assert self.configFileWriteError.from_dict(data) == False