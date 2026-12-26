"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.configFileManipulationError import *

class Test_configFileManipulationError_u(unittest.TestCase):
    """
        testing class of the ConfigFileManipulationError

            attribute:
                configFileManipulationError: class to test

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
        self.configFileManipulationError = ConfigFileManipulationError(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="move",
            destinationPath="data/archive/report.toml",
            targetFileSize=100,
            targetFileName="report.toml",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileManipulationError",
            event="config file manipulation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileManipulationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileManipulationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileManipulationError, ConfigFileManipulationError)
        assert isinstance(self.configFileManipulationError, FileManipulationEvent)
        assert isinstance(self.configFileManipulationError, FileOperationError)
        assert isinstance(self.configFileManipulationError, FileOperationEvent)
        assert isinstance(self.configFileManipulationError, ConfigFileError)
        assert isinstance(self.configFileManipulationError, ConfigFileEvent)
        assert isinstance(self.configFileManipulationError, ClassError)
        assert isinstance(self.configFileManipulationError, ClassEvent)
        assert isinstance(self.configFileManipulationError, Error)
        assert isinstance(self.configFileManipulationError, Event)
        assert isinstance(self.configFileManipulationError, MainClass)
        assert isinstance(self.configFileManipulationError, Exception)

        assert self.configFileManipulationError.id == 1
        assert self.configFileManipulationError.targetFilePath == "data/report.toml"
        assert self.configFileManipulationError.fileAction == "move"
        assert self.configFileManipulationError.destinationPath == "data/archive/report.toml"
        assert self.configFileManipulationError.targetId == 42
        assert self.configFileManipulationError.eventType == "configFileManipulationError"
        assert self.configFileManipulationError.event == "config file manipulation error"
        assert self.configFileManipulationError.eventCode == 500
        assert self.configFileManipulationError.classType == "ConfigFileManipulationError"
        assert self.configFileManipulationError.className == "ConfigFileManipulationError"
        assert self.configFileManipulationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileManipulationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileManipulationError"
        assert defaultErr.event == "config file manipulation error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ConfigFileManipulationError"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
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
            ConfigFileManipulationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileManipulationError(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileManipulationError(destinationPath=123)
        with self.assertRaises(TypeError):
            ConfigFileManipulationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileManipulationError.to_dict()
        createdError = ConfigFileManipulationError.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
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
        assert createdError.fileAction == "move"
        assert createdError.destinationPath == "data/archive/report.toml"
        assert createdError.eventType == "configFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileManipulationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileManipulationError.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileManipulationError.to_json()
        createdError = ConfigFileManipulationError.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileManipulationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileManipulationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileManipulationError.to_bytes()
        createdError = ConfigFileManipulationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileManipulationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileManipulationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileManipulationError.set_target_from_file, self.configFileManipulationError.set_target_from_instance):
            self.configFileManipulationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileManipulationError.targetId == 55
            assert self.configFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.configFileManipulationError.targetClassName == "CustomFile"
            assert self.configFileManipulationError.targetClassId == 12
            assert self.configFileManipulationError.targetClassCode == 0x120
            assert self.configFileManipulationError.targetFileSize == sourceFile.fileSize
            assert self.configFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.configFileManipulationError.targetFileName == sourceFile.fileName
            assert self.configFileManipulationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileManipulationError.lock()
        assert self.configFileManipulationError.set_target_from_file(sourceFile) == False
        assert self.configFileManipulationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileManipulationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileManipulationError.update({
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
        assert self.configFileManipulationError.targetFileSize == 88
        assert self.configFileManipulationError.targetFilePath == "data/updated.toml"
        assert self.configFileManipulationError.targetFileName == "updated.toml"
        assert self.configFileManipulationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileManipulationError.targetId == 43
        assert self.configFileManipulationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileManipulationError(
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationError_identity",
            event="config file manipulation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileManipulationError_identity",
            description="instance of config file manipulation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file manipulation error_identity",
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
                ConfigFileManipulationError.__init_from_dict__(instance.to_dict()),
                ConfigFileManipulationError.__init_from_json__(instance.to_json()),
                ConfigFileManipulationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileManipulationError, FileEvent)
        assert isinstance(self.configFileManipulationError, FileError)
        assert isinstance(self.configFileManipulationError, FileOperationEvent)
        assert isinstance(self.configFileManipulationError, FileOperationError)
        assert isinstance(self.configFileManipulationError, FileManipulationEvent)
        assert isinstance(self.configFileManipulationError, FileManipulationError)
        assert isinstance(self.configFileManipulationError, ConfigFileEvent)
        assert isinstance(self.configFileManipulationError, ConfigFileError)
        assert isinstance(self.configFileManipulationError, ConfigFileOperationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileManipulationError.set_target_from_file, self.configFileManipulationError.set_target_from_instance):
            self.configFileManipulationError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.configFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.configFileManipulationError.targetConfigIsValid == True
            assert self.configFileManipulationError.targetConfigFormat == "toml"
            assert self.configFileManipulationError.targetConfigIsComplete == True

            checksum = self.configFileManipulationError.checksum
            assert setTarget(basicFile) == False
            assert self.configFileManipulationError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileManipulationError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileManipulationError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileManipulationError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileManipulationError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileManipulationError, attrName, newValue)
            assert getattr(self.configFileManipulationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileManipulationError, attrName, badValue)

            assert getattr(self.configFileManipulationError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileManipulationError, attrName)
            assert getattr(self.configFileManipulationError, f"check_{attrName}_conformity")() == True

            setattr(self.configFileManipulationError, f"_{attrName}", badValue)
            assert getattr(self.configFileManipulationError, f"check_{attrName}_conformity")() == False
            assert self.configFileManipulationError.check_attributes_conformity() == False
            assert self.configFileManipulationError.to_dict() == {}
            assert str(self.configFileManipulationError) == "class not conform"

            setattr(self.configFileManipulationError, f"_{attrName}", goodValue)
            assert self.configFileManipulationError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileManipulationError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileManipulationError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileManipulationError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileManipulationError.to_dict()
        checksum = self.configFileManipulationError.checksum

        assert self.configFileManipulationError.update("not_a_dict") == False
        assert self.configFileManipulationError.update({"unknownKey": 1}) == False
        assert self.configFileManipulationError.from_dict("not_a_dict") == False
        assert self.configFileManipulationError.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileManipulationError.checksum == checksum

        with mock.patch.object(FileManipulationError, "to_dict", return_value=False):
            assert self.configFileManipulationError.to_dict() == {}
        with mock.patch.object(FileManipulationError, "from_dict", return_value=False):
            assert self.configFileManipulationError.from_dict(data) == False
        with mock.patch.object(FileManipulationError, "check_attributes_conformity", return_value=False):
            assert self.configFileManipulationError.check_attributes_conformity() == False

        self.configFileManipulationError.lock()
        assert self.configFileManipulationError.update({"targetConfigIsValid": False}) == False
        assert self.configFileManipulationError.from_dict(data) == False