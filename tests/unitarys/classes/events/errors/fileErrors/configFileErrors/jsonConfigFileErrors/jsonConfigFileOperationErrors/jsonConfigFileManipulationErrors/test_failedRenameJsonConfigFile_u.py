"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedRenameJsonConfigFile import *

class Test_failedRenameJsonConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedRenameJsonConfigFile

            attribute:
                failedRenameJsonConfigFile: class to test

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
        self.failedRenameJsonConfigFile = FailedRenameJsonConfigFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="rename",
            destinationPath="data/archive/report.json",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileManipulationError",
            event="failed rename json config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRenameJsonConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRenameJsonConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRenameFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRenameJsonConfigFile, FailedRenameJsonConfigFile)
        assert isinstance(self.failedRenameJsonConfigFile, FileManipulationError)
        assert isinstance(self.failedRenameJsonConfigFile, FileManipulationEvent)
        assert isinstance(self.failedRenameJsonConfigFile, FileOperationError)
        assert isinstance(self.failedRenameJsonConfigFile, FileOperationEvent)
        assert isinstance(self.failedRenameJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedRenameJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedRenameJsonConfigFile, ClassError)
        assert isinstance(self.failedRenameJsonConfigFile, ClassEvent)
        assert isinstance(self.failedRenameJsonConfigFile, Error)
        assert isinstance(self.failedRenameJsonConfigFile, Event)
        assert isinstance(self.failedRenameJsonConfigFile, MainClass)
        assert isinstance(self.failedRenameJsonConfigFile, Exception)

        assert self.failedRenameJsonConfigFile.id == 1
        assert self.failedRenameJsonConfigFile.targetFilePath == "data/report.json"
        assert self.failedRenameJsonConfigFile.fileAction == "rename"
        assert self.failedRenameJsonConfigFile.destinationPath == "data/archive/report.json"
        assert self.failedRenameJsonConfigFile.targetId == 42
        assert self.failedRenameJsonConfigFile.eventType == "jsonConfigFileManipulationError"
        assert self.failedRenameJsonConfigFile.event == "failed rename json config file"
        assert self.failedRenameJsonConfigFile.eventCode == 500
        assert self.failedRenameJsonConfigFile.classType == "FailedRenameJsonConfigFile"
        assert self.failedRenameJsonConfigFile.className == "FailedRenameJsonConfigFile"
        assert self.failedRenameJsonConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRenameJsonConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "rename"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileManipulationError"
        assert defaultErr.event == "failed rename json config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRenameJsonConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRenameJsonConfigFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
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
            FailedRenameJsonConfigFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRenameJsonConfigFile.to_dict()
        createdError = FailedRenameJsonConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRenameJsonConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.fileAction == "rename"
        assert createdError.destinationPath == "data/archive/report.json"
        assert createdError.eventType == "jsonConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonConfigFile.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRenameJsonConfigFile.to_json()
        createdError = FailedRenameJsonConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRenameJsonConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonConfigFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRenameJsonConfigFile.to_bytes()
        createdError = FailedRenameJsonConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRenameJsonConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonConfigFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedRenameJsonConfigFile.set_target_from_file, self.failedRenameJsonConfigFile.set_target_from_instance):
            self.failedRenameJsonConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRenameJsonConfigFile.targetId == 55
            assert self.failedRenameJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameJsonConfigFile.targetClassName == "CustomFile"
            assert self.failedRenameJsonConfigFile.targetClassId == 12
            assert self.failedRenameJsonConfigFile.targetClassCode == 0x120
            assert self.failedRenameJsonConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedRenameJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameJsonConfigFile.targetFileName == sourceFile.fileName
            assert self.failedRenameJsonConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedRenameJsonConfigFile.lock()
        assert self.failedRenameJsonConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedRenameJsonConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRenameJsonConfigFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRenameJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRenameJsonConfigFile.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedRenameJsonConfigFile.targetFileSize == 88
        assert self.failedRenameJsonConfigFile.targetFilePath == "data/updated.json"
        assert self.failedRenameJsonConfigFile.targetFileName == "updated.json"
        assert self.failedRenameJsonConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRenameJsonConfigFile.targetId == 43
        assert self.failedRenameJsonConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRenameJsonConfigFile(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="failed rename file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRenameFile_identity",
            description="instance of failed rename json config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRenameFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rename json config file error_identity",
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
                FailedRenameJsonConfigFile.__init_from_dict__(instance.to_dict()),
                FailedRenameJsonConfigFile.__init_from_json__(instance.to_json()),
                FailedRenameJsonConfigFile.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedRenameJsonConfigFile, FileEvent)
        assert isinstance(self.failedRenameJsonConfigFile, FileError)
        assert isinstance(self.failedRenameJsonConfigFile, FileOperationEvent)
        assert isinstance(self.failedRenameJsonConfigFile, FileOperationError)
        assert isinstance(self.failedRenameJsonConfigFile, FileManipulationEvent)
        assert isinstance(self.failedRenameJsonConfigFile, FileManipulationError)
        assert isinstance(self.failedRenameJsonConfigFile, FailedRenameFile)
        assert isinstance(self.failedRenameJsonConfigFile, JsonFileEvent)
        assert isinstance(self.failedRenameJsonConfigFile, JsonFileError)
        assert isinstance(self.failedRenameJsonConfigFile, JsonFileOperationError)
        assert isinstance(self.failedRenameJsonConfigFile, JsonFileManipulationError)
        assert isinstance(self.failedRenameJsonConfigFile, FailedRenameJsonFile)
        assert isinstance(self.failedRenameJsonConfigFile, ConfigFileEvent)
        assert isinstance(self.failedRenameJsonConfigFile, ConfigFileError)
        assert isinstance(self.failedRenameJsonConfigFile, ConfigFileOperationError)
        assert isinstance(self.failedRenameJsonConfigFile, ConfigFileManipulationError)
        assert isinstance(self.failedRenameJsonConfigFile, FailedRenameConfigFile)
        assert isinstance(self.failedRenameJsonConfigFile, JsonConfigFileEvent)
        assert isinstance(self.failedRenameJsonConfigFile, JsonConfigFileError)
        assert isinstance(self.failedRenameJsonConfigFile, JsonConfigFileOperationError)
        assert isinstance(self.failedRenameJsonConfigFile, JsonConfigFileManipulationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedRenameJsonConfigFile.set_target_from_file, self.failedRenameJsonConfigFile.set_target_from_instance):
            self.failedRenameJsonConfigFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRenameJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameJsonConfigFile.targetJsonIsValid == True
            assert self.failedRenameJsonConfigFile.targetJsonRootType == "object"
            assert self.failedRenameJsonConfigFile.targetJsonLength == 2

            checksum = self.failedRenameJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRenameJsonConfigFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedRenameJsonConfigFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedRenameJsonConfigFile, attrName, newValue)
            assert getattr(self.failedRenameJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRenameJsonConfigFile, attrName, badValue)

            assert getattr(self.failedRenameJsonConfigFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedRenameJsonConfigFile, attrName)
            assert getattr(self.failedRenameJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRenameJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedRenameJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedRenameJsonConfigFile.check_attributes_conformity() == False
            assert self.failedRenameJsonConfigFile.to_dict() == {}
            assert str(self.failedRenameJsonConfigFile) == "class not conform"

            setattr(self.failedRenameJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedRenameJsonConfigFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedRenameJsonConfigFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedRenameJsonConfigFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedRenameJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRenameJsonConfigFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.failedRenameJsonConfigFile.set_target_from_file, self.failedRenameJsonConfigFile.set_target_from_instance):
            self.failedRenameJsonConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedRenameJsonConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameJsonConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameJsonConfigFile.targetConfigIsValid == True
            assert self.failedRenameJsonConfigFile.targetConfigFormat == "json"
            assert self.failedRenameJsonConfigFile.targetConfigIsComplete == True

            checksum = self.failedRenameJsonConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRenameJsonConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedRenameJsonConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedRenameJsonConfigFile, attrName, newValue)
            assert getattr(self.failedRenameJsonConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRenameJsonConfigFile, attrName, badValue)

            assert getattr(self.failedRenameJsonConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRenameJsonConfigFile, attrName)
            assert getattr(self.failedRenameJsonConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRenameJsonConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedRenameJsonConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedRenameJsonConfigFile.check_attributes_conformity() == False
            assert self.failedRenameJsonConfigFile.to_dict() == {}
            assert str(self.failedRenameJsonConfigFile) == "class not conform"

            setattr(self.failedRenameJsonConfigFile, f"_{attrName}", goodValue)
            assert self.failedRenameJsonConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedRenameJsonConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedRenameJsonConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedRenameJsonConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRenameJsonConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedRenameJsonConfigFile.to_dict()
        checksum = self.failedRenameJsonConfigFile.checksum

        assert self.failedRenameJsonConfigFile.update("not_a_dict") == False
        assert self.failedRenameJsonConfigFile.update({"unknownKey": 1}) == False
        assert self.failedRenameJsonConfigFile.from_dict("not_a_dict") == False
        assert self.failedRenameJsonConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedRenameJsonConfigFile.checksum == checksum

        with mock.patch.object(FailedRenameJsonFile, "to_dict", return_value=False):
            assert self.failedRenameJsonConfigFile.to_dict() == {}
        with mock.patch.object(FailedRenameJsonFile, "from_dict", return_value=False):
            assert self.failedRenameJsonConfigFile.from_dict(data) == False
        with mock.patch.object(FailedRenameJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedRenameJsonConfigFile.check_attributes_conformity() == False

        self.failedRenameJsonConfigFile.lock()
        assert self.failedRenameJsonConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedRenameJsonConfigFile.from_dict(data) == False