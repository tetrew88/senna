"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.failedRenameJsonFile import *

class Test_failedRenameJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedRenameJsonFile

            attribute:
                failedRenameJsonFile: class to test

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
        self.failedRenameJsonFile = FailedRenameJsonFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileManipulationError",
            event="failed rename json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRenameJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRenameJsonFile",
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
        assert isinstance(self.failedRenameJsonFile, FailedRenameJsonFile)
        assert isinstance(self.failedRenameJsonFile, FileManipulationError)
        assert isinstance(self.failedRenameJsonFile, FileManipulationEvent)
        assert isinstance(self.failedRenameJsonFile, FileOperationError)
        assert isinstance(self.failedRenameJsonFile, FileOperationEvent)
        assert isinstance(self.failedRenameJsonFile, JsonFileError)
        assert isinstance(self.failedRenameJsonFile, JsonFileEvent)
        assert isinstance(self.failedRenameJsonFile, ClassError)
        assert isinstance(self.failedRenameJsonFile, ClassEvent)
        assert isinstance(self.failedRenameJsonFile, Error)
        assert isinstance(self.failedRenameJsonFile, Event)
        assert isinstance(self.failedRenameJsonFile, MainClass)
        assert isinstance(self.failedRenameJsonFile, Exception)

        assert self.failedRenameJsonFile.id == 1
        assert self.failedRenameJsonFile.targetFilePath == "data/report.json"
        assert self.failedRenameJsonFile.fileAction == "rename"
        assert self.failedRenameJsonFile.destinationPath == "data/archive/report.json"
        assert self.failedRenameJsonFile.targetId == 42
        assert self.failedRenameJsonFile.eventType == "jsonFileManipulationError"
        assert self.failedRenameJsonFile.event == "failed rename json file"
        assert self.failedRenameJsonFile.eventCode == 500
        assert self.failedRenameJsonFile.classType == "FailedRenameJsonFile"
        assert self.failedRenameJsonFile.className == "FailedRenameJsonFile"
        assert self.failedRenameJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRenameJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "rename"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileManipulationError"
        assert defaultErr.event == "failed rename json file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRenameJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRenameJsonFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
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
            FailedRenameJsonFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRenameJsonFile.to_dict()
        createdError = FailedRenameJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRenameJsonFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.fileAction == "rename"
        assert createdError.destinationPath == "data/archive/report.json"
        assert createdError.eventType == "jsonFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonFile.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRenameJsonFile.to_json()
        createdError = FailedRenameJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRenameJsonFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRenameJsonFile.to_bytes()
        createdError = FailedRenameJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRenameJsonFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRenameJsonFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedRenameJsonFile.set_target_from_file, self.failedRenameJsonFile.set_target_from_instance):
            self.failedRenameJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRenameJsonFile.targetId == 55
            assert self.failedRenameJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameJsonFile.targetClassName == "CustomFile"
            assert self.failedRenameJsonFile.targetClassId == 12
            assert self.failedRenameJsonFile.targetClassCode == 0x120
            assert self.failedRenameJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedRenameJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameJsonFile.targetFileName == sourceFile.fileName
            assert self.failedRenameJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedRenameJsonFile.lock()
        assert self.failedRenameJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedRenameJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRenameJsonFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRenameJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRenameJsonFile.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedRenameJsonFile.targetFileSize == 88
        assert self.failedRenameJsonFile.targetFilePath == "data/updated.json"
        assert self.failedRenameJsonFile.targetFileName == "updated.json"
        assert self.failedRenameJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRenameJsonFile.targetId == 43
        assert self.failedRenameJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRenameJsonFile(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            description="instance of failed rename json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRenameFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rename json file error_identity",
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
                FailedRenameJsonFile.__init_from_dict__(instance.to_dict()),
                FailedRenameJsonFile.__init_from_json__(instance.to_json()),
                FailedRenameJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRenameJsonFile, FileEvent)
        assert isinstance(self.failedRenameJsonFile, FileError)
        assert isinstance(self.failedRenameJsonFile, FileOperationEvent)
        assert isinstance(self.failedRenameJsonFile, FileOperationError)
        assert isinstance(self.failedRenameJsonFile, FileManipulationEvent)
        assert isinstance(self.failedRenameJsonFile, FileManipulationError)
        assert isinstance(self.failedRenameJsonFile, FailedRenameFile)
        assert isinstance(self.failedRenameJsonFile, JsonFileEvent)
        assert isinstance(self.failedRenameJsonFile, JsonFileError)
        assert isinstance(self.failedRenameJsonFile, JsonFileOperationError)
        assert isinstance(self.failedRenameJsonFile, JsonFileManipulationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedRenameJsonFile.set_target_from_file, self.failedRenameJsonFile.set_target_from_instance):
            self.failedRenameJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRenameJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameJsonFile.targetJsonIsValid == True
            assert self.failedRenameJsonFile.targetJsonRootType == "object"
            assert self.failedRenameJsonFile.targetJsonLength == 2

            checksum = self.failedRenameJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRenameJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedRenameJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedRenameJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRenameJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedRenameJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedRenameJsonFile, attrName, newValue)
            assert getattr(self.failedRenameJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRenameJsonFile, attrName, badValue)

            assert getattr(self.failedRenameJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedRenameJsonFile, attrName)
            assert getattr(self.failedRenameJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRenameJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedRenameJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedRenameJsonFile.check_attributes_conformity() == False
            assert self.failedRenameJsonFile.to_dict() == {}
            assert str(self.failedRenameJsonFile) == "class not conform"

            setattr(self.failedRenameJsonFile, f"_{attrName}", goodValue)
            assert self.failedRenameJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedRenameJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedRenameJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedRenameJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRenameJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedRenameJsonFile.to_dict()
        checksum = self.failedRenameJsonFile.checksum

        assert self.failedRenameJsonFile.update("not_a_dict") == False
        assert self.failedRenameJsonFile.update({"unknownKey": 1}) == False
        assert self.failedRenameJsonFile.from_dict("not_a_dict") == False
        assert self.failedRenameJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedRenameJsonFile.checksum == checksum

        with mock.patch.object(FailedRenameFile, "to_dict", return_value=False):
            assert self.failedRenameJsonFile.to_dict() == {}
        with mock.patch.object(FailedRenameFile, "from_dict", return_value=False):
            assert self.failedRenameJsonFile.from_dict(data) == False
        with mock.patch.object(FailedRenameFile, "check_attributes_conformity", return_value=False):
            assert self.failedRenameJsonFile.check_attributes_conformity() == False

        self.failedRenameJsonFile.lock()
        assert self.failedRenameJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedRenameJsonFile.from_dict(data) == False
