"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedMoveConfigFile import *

class Test_failedMoveConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedMoveConfigFile

            attribute:
                failedMoveConfigFile: class to test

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
        self.failedMoveConfigFile = FailedMoveConfigFile(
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
            event="failed move config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedMoveConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedMoveConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedMoveFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedMoveConfigFile, FailedMoveConfigFile)
        assert isinstance(self.failedMoveConfigFile, FileManipulationError)
        assert isinstance(self.failedMoveConfigFile, FileManipulationEvent)
        assert isinstance(self.failedMoveConfigFile, FileOperationError)
        assert isinstance(self.failedMoveConfigFile, FileOperationEvent)
        assert isinstance(self.failedMoveConfigFile, ConfigFileError)
        assert isinstance(self.failedMoveConfigFile, ConfigFileEvent)
        assert isinstance(self.failedMoveConfigFile, ClassError)
        assert isinstance(self.failedMoveConfigFile, ClassEvent)
        assert isinstance(self.failedMoveConfigFile, Error)
        assert isinstance(self.failedMoveConfigFile, Event)
        assert isinstance(self.failedMoveConfigFile, MainClass)
        assert isinstance(self.failedMoveConfigFile, Exception)

        assert self.failedMoveConfigFile.id == 1
        assert self.failedMoveConfigFile.targetFilePath == "data/report.toml"
        assert self.failedMoveConfigFile.fileAction == "move"
        assert self.failedMoveConfigFile.destinationPath == "data/archive/report.toml"
        assert self.failedMoveConfigFile.targetId == 42
        assert self.failedMoveConfigFile.eventType == "configFileManipulationError"
        assert self.failedMoveConfigFile.event == "failed move config file"
        assert self.failedMoveConfigFile.eventCode == 500
        assert self.failedMoveConfigFile.classType == "FailedMoveConfigFile"
        assert self.failedMoveConfigFile.className == "FailedMoveConfigFile"
        assert self.failedMoveConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedMoveConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "move"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileManipulationError"
        assert defaultErr.event == "failed move config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedMoveConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedMoveConfigFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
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
            FailedMoveConfigFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedMoveConfigFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedMoveConfigFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedMoveConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedMoveConfigFile.to_dict()
        createdError = FailedMoveConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedMoveConfigFile)
        assert isinstance(createdError, FileManipulationError)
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
            FailedMoveConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedMoveConfigFile.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedMoveConfigFile.to_json()
        createdError = FailedMoveConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedMoveConfigFile)
        assert isinstance(createdError, FileManipulationError)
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
            FailedMoveConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedMoveConfigFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedMoveConfigFile.to_bytes()
        createdError = FailedMoveConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedMoveConfigFile)
        assert isinstance(createdError, FileManipulationError)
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
            FailedMoveConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedMoveConfigFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedMoveConfigFile.set_target_from_file, self.failedMoveConfigFile.set_target_from_instance):
            self.failedMoveConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedMoveConfigFile.targetId == 55
            assert self.failedMoveConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedMoveConfigFile.targetClassName == "CustomFile"
            assert self.failedMoveConfigFile.targetClassId == 12
            assert self.failedMoveConfigFile.targetClassCode == 0x120
            assert self.failedMoveConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedMoveConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedMoveConfigFile.targetFileName == sourceFile.fileName
            assert self.failedMoveConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedMoveConfigFile.lock()
        assert self.failedMoveConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedMoveConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedMoveConfigFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedMoveConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedMoveConfigFile.update({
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
        assert self.failedMoveConfigFile.targetFileSize == 88
        assert self.failedMoveConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedMoveConfigFile.targetFileName == "updated.toml"
        assert self.failedMoveConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedMoveConfigFile.targetId == 43
        assert self.failedMoveConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedMoveConfigFile(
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
            event="failed move file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedMoveFile_identity",
            description="instance of failed move config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedMoveFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed move config file error_identity",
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
                FailedMoveConfigFile.__init_from_dict__(instance.to_dict()),
                FailedMoveConfigFile.__init_from_json__(instance.to_json()),
                FailedMoveConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedMoveConfigFile, FileEvent)
        assert isinstance(self.failedMoveConfigFile, FileError)
        assert isinstance(self.failedMoveConfigFile, FileOperationEvent)
        assert isinstance(self.failedMoveConfigFile, FileOperationError)
        assert isinstance(self.failedMoveConfigFile, FileManipulationEvent)
        assert isinstance(self.failedMoveConfigFile, FileManipulationError)
        assert isinstance(self.failedMoveConfigFile, FailedMoveFile)
        assert isinstance(self.failedMoveConfigFile, ConfigFileEvent)
        assert isinstance(self.failedMoveConfigFile, ConfigFileError)
        assert isinstance(self.failedMoveConfigFile, ConfigFileOperationError)
        assert isinstance(self.failedMoveConfigFile, ConfigFileManipulationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedMoveConfigFile.set_target_from_file, self.failedMoveConfigFile.set_target_from_instance):
            self.failedMoveConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedMoveConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedMoveConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedMoveConfigFile.targetConfigIsValid == True
            assert self.failedMoveConfigFile.targetConfigFormat == "toml"
            assert self.failedMoveConfigFile.targetConfigIsComplete == True

            checksum = self.failedMoveConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedMoveConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedMoveConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedMoveConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedMoveConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedMoveConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedMoveConfigFile, attrName, newValue)
            assert getattr(self.failedMoveConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedMoveConfigFile, attrName, badValue)

            assert getattr(self.failedMoveConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedMoveConfigFile, attrName)
            assert getattr(self.failedMoveConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedMoveConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedMoveConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedMoveConfigFile.check_attributes_conformity() == False
            assert self.failedMoveConfigFile.to_dict() == {}
            assert str(self.failedMoveConfigFile) == "class not conform"

            setattr(self.failedMoveConfigFile, f"_{attrName}", goodValue)
            assert self.failedMoveConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedMoveConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedMoveConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedMoveConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedMoveConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedMoveConfigFile.to_dict()
        checksum = self.failedMoveConfigFile.checksum

        assert self.failedMoveConfigFile.update("not_a_dict") == False
        assert self.failedMoveConfigFile.update({"unknownKey": 1}) == False
        assert self.failedMoveConfigFile.from_dict("not_a_dict") == False
        assert self.failedMoveConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedMoveConfigFile.checksum == checksum

        with mock.patch.object(FailedMoveFile, "to_dict", return_value=False):
            assert self.failedMoveConfigFile.to_dict() == {}
        with mock.patch.object(FailedMoveFile, "from_dict", return_value=False):
            assert self.failedMoveConfigFile.from_dict(data) == False
        with mock.patch.object(FailedMoveFile, "check_attributes_conformity", return_value=False):
            assert self.failedMoveConfigFile.check_attributes_conformity() == False

        self.failedMoveConfigFile.lock()
        assert self.failedMoveConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedMoveConfigFile.from_dict(data) == False