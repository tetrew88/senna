"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedCopyConfigFile import *

class Test_failedCopyConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedCopyConfigFile

            attribute:
                failedCopyConfigFile: class to test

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
        self.failedCopyConfigFile = FailedCopyConfigFile(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="copy",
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
            event="failed copy config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCopyConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCopyConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCopyFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCopyConfigFile, FailedCopyConfigFile)
        assert isinstance(self.failedCopyConfigFile, FileManipulationError)
        assert isinstance(self.failedCopyConfigFile, FileManipulationEvent)
        assert isinstance(self.failedCopyConfigFile, FileOperationError)
        assert isinstance(self.failedCopyConfigFile, FileOperationEvent)
        assert isinstance(self.failedCopyConfigFile, ConfigFileError)
        assert isinstance(self.failedCopyConfigFile, ConfigFileEvent)
        assert isinstance(self.failedCopyConfigFile, ClassError)
        assert isinstance(self.failedCopyConfigFile, ClassEvent)
        assert isinstance(self.failedCopyConfigFile, Error)
        assert isinstance(self.failedCopyConfigFile, Event)
        assert isinstance(self.failedCopyConfigFile, MainClass)
        assert isinstance(self.failedCopyConfigFile, Exception)

        assert self.failedCopyConfigFile.id == 1
        assert self.failedCopyConfigFile.targetFilePath == "data/report.toml"
        assert self.failedCopyConfigFile.fileAction == "copy"
        assert self.failedCopyConfigFile.destinationPath == "data/archive/report.toml"
        assert self.failedCopyConfigFile.targetId == 42
        assert self.failedCopyConfigFile.eventType == "configFileManipulationError"
        assert self.failedCopyConfigFile.event == "failed copy config file"
        assert self.failedCopyConfigFile.eventCode == 500
        assert self.failedCopyConfigFile.classType == "FailedCopyConfigFile"
        assert self.failedCopyConfigFile.className == "FailedCopyConfigFile"
        assert self.failedCopyConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCopyConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "copy"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileManipulationError"
        assert defaultErr.event == "failed copy config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCopyConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCopyConfigFile):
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
            FailedCopyConfigFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedCopyConfigFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedCopyConfigFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedCopyConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCopyConfigFile.to_dict()
        createdError = FailedCopyConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCopyConfigFile)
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
        assert createdError.fileAction == "copy"
        assert createdError.destinationPath == "data/archive/report.toml"
        assert createdError.eventType == "configFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCopyConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCopyConfigFile.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCopyConfigFile.to_json()
        createdError = FailedCopyConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCopyConfigFile)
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
            FailedCopyConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCopyConfigFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCopyConfigFile.to_bytes()
        createdError = FailedCopyConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCopyConfigFile)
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
            FailedCopyConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCopyConfigFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCopyConfigFile.set_target_from_file, self.failedCopyConfigFile.set_target_from_instance):
            self.failedCopyConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCopyConfigFile.targetId == 55
            assert self.failedCopyConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCopyConfigFile.targetClassName == "CustomFile"
            assert self.failedCopyConfigFile.targetClassId == 12
            assert self.failedCopyConfigFile.targetClassCode == 0x120
            assert self.failedCopyConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedCopyConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCopyConfigFile.targetFileName == sourceFile.fileName
            assert self.failedCopyConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedCopyConfigFile.lock()
        assert self.failedCopyConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedCopyConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCopyConfigFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCopyConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCopyConfigFile.update({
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
        assert self.failedCopyConfigFile.targetFileSize == 88
        assert self.failedCopyConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedCopyConfigFile.targetFileName == "updated.toml"
        assert self.failedCopyConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCopyConfigFile.targetId == 43
        assert self.failedCopyConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCopyConfigFile(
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
            event="failed copy file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCopyFile_identity",
            description="instance of failed copy config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCopyFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed copy config file error_identity",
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
                FailedCopyConfigFile.__init_from_dict__(instance.to_dict()),
                FailedCopyConfigFile.__init_from_json__(instance.to_json()),
                FailedCopyConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCopyConfigFile, FileEvent)
        assert isinstance(self.failedCopyConfigFile, FileError)
        assert isinstance(self.failedCopyConfigFile, FileOperationEvent)
        assert isinstance(self.failedCopyConfigFile, FileOperationError)
        assert isinstance(self.failedCopyConfigFile, FileManipulationEvent)
        assert isinstance(self.failedCopyConfigFile, FileManipulationError)
        assert isinstance(self.failedCopyConfigFile, FailedCopyFile)
        assert isinstance(self.failedCopyConfigFile, ConfigFileEvent)
        assert isinstance(self.failedCopyConfigFile, ConfigFileError)
        assert isinstance(self.failedCopyConfigFile, ConfigFileOperationError)
        assert isinstance(self.failedCopyConfigFile, ConfigFileManipulationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedCopyConfigFile.set_target_from_file, self.failedCopyConfigFile.set_target_from_instance):
            self.failedCopyConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCopyConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCopyConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCopyConfigFile.targetConfigIsValid == True
            assert self.failedCopyConfigFile.targetConfigFormat == "toml"
            assert self.failedCopyConfigFile.targetConfigIsComplete == True

            checksum = self.failedCopyConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCopyConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCopyConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCopyConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCopyConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCopyConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCopyConfigFile, attrName, newValue)
            assert getattr(self.failedCopyConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCopyConfigFile, attrName, badValue)

            assert getattr(self.failedCopyConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCopyConfigFile, attrName)
            assert getattr(self.failedCopyConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCopyConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedCopyConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedCopyConfigFile.check_attributes_conformity() == False
            assert self.failedCopyConfigFile.to_dict() == {}
            assert str(self.failedCopyConfigFile) == "class not conform"

            setattr(self.failedCopyConfigFile, f"_{attrName}", goodValue)
            assert self.failedCopyConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCopyConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCopyConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCopyConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCopyConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCopyConfigFile.to_dict()
        checksum = self.failedCopyConfigFile.checksum

        assert self.failedCopyConfigFile.update("not_a_dict") == False
        assert self.failedCopyConfigFile.update({"unknownKey": 1}) == False
        assert self.failedCopyConfigFile.from_dict("not_a_dict") == False
        assert self.failedCopyConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCopyConfigFile.checksum == checksum

        with mock.patch.object(FailedCopyFile, "to_dict", return_value=False):
            assert self.failedCopyConfigFile.to_dict() == {}
        with mock.patch.object(FailedCopyFile, "from_dict", return_value=False):
            assert self.failedCopyConfigFile.from_dict(data) == False
        with mock.patch.object(FailedCopyFile, "check_attributes_conformity", return_value=False):
            assert self.failedCopyConfigFile.check_attributes_conformity() == False

        self.failedCopyConfigFile.lock()
        assert self.failedCopyConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedCopyConfigFile.from_dict(data) == False