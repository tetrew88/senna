"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.failedDeleteJsonFile import *

class Test_failedDeleteJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedDeleteJsonFile

            attribute:
                failedDeleteJsonFile: class to test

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
        self.failedDeleteJsonFile = FailedDeleteJsonFile(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="delete",
            destinationPath="",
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
            event="failed delete json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeleteJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeleteJsonFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeleteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeleteJsonFile, FailedDeleteJsonFile)
        assert isinstance(self.failedDeleteJsonFile, FileManipulationError)
        assert isinstance(self.failedDeleteJsonFile, FileManipulationEvent)
        assert isinstance(self.failedDeleteJsonFile, FileOperationError)
        assert isinstance(self.failedDeleteJsonFile, FileOperationEvent)
        assert isinstance(self.failedDeleteJsonFile, JsonFileError)
        assert isinstance(self.failedDeleteJsonFile, JsonFileEvent)
        assert isinstance(self.failedDeleteJsonFile, ClassError)
        assert isinstance(self.failedDeleteJsonFile, ClassEvent)
        assert isinstance(self.failedDeleteJsonFile, Error)
        assert isinstance(self.failedDeleteJsonFile, Event)
        assert isinstance(self.failedDeleteJsonFile, MainClass)
        assert isinstance(self.failedDeleteJsonFile, Exception)

        assert self.failedDeleteJsonFile.id == 1
        assert self.failedDeleteJsonFile.targetFilePath == "data/report.json"
        assert self.failedDeleteJsonFile.fileAction == "delete"
        assert self.failedDeleteJsonFile.destinationPath == ""
        assert self.failedDeleteJsonFile.targetId == 42
        assert self.failedDeleteJsonFile.eventType == "jsonFileManipulationError"
        assert self.failedDeleteJsonFile.event == "failed delete json file"
        assert self.failedDeleteJsonFile.eventCode == 500
        assert self.failedDeleteJsonFile.classType == "FailedDeleteJsonFile"
        assert self.failedDeleteJsonFile.className == "FailedDeleteJsonFile"
        assert self.failedDeleteJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeleteJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "delete"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileManipulationError"
        assert defaultErr.event == "failed delete json file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeleteJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeleteJsonFile):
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
            FailedDeleteJsonFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeleteJsonFile.to_dict()
        createdError = FailedDeleteJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeleteJsonFile)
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
        assert createdError.fileAction == "delete"
        assert createdError.destinationPath == ""
        assert createdError.eventType == "jsonFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeleteJsonFile.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeleteJsonFile.to_json()
        createdError = FailedDeleteJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeleteJsonFile)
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
            FailedDeleteJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeleteJsonFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeleteJsonFile.to_bytes()
        createdError = FailedDeleteJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeleteJsonFile)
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
            FailedDeleteJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeleteJsonFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDeleteJsonFile.set_target_from_file, self.failedDeleteJsonFile.set_target_from_instance):
            self.failedDeleteJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteJsonFile.targetId == 55
            assert self.failedDeleteJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteJsonFile.targetClassName == "CustomFile"
            assert self.failedDeleteJsonFile.targetClassId == 12
            assert self.failedDeleteJsonFile.targetClassCode == 0x120
            assert self.failedDeleteJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeleteJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteJsonFile.targetFileName == sourceFile.fileName
            assert self.failedDeleteJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedDeleteJsonFile.lock()
        assert self.failedDeleteJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedDeleteJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeleteJsonFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeleteJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeleteJsonFile.update({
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
        assert self.failedDeleteJsonFile.targetFileSize == 88
        assert self.failedDeleteJsonFile.targetFilePath == "data/updated.json"
        assert self.failedDeleteJsonFile.targetFileName == "updated.json"
        assert self.failedDeleteJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeleteJsonFile.targetId == 43
        assert self.failedDeleteJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeleteJsonFile(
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
            event="failed delete file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeleteFile_identity",
            description="instance of failed delete json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeleteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed delete json file error_identity",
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
                FailedDeleteJsonFile.__init_from_dict__(instance.to_dict()),
                FailedDeleteJsonFile.__init_from_json__(instance.to_json()),
                FailedDeleteJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedDeleteJsonFile, FileEvent)
        assert isinstance(self.failedDeleteJsonFile, FileError)
        assert isinstance(self.failedDeleteJsonFile, FileOperationEvent)
        assert isinstance(self.failedDeleteJsonFile, FileOperationError)
        assert isinstance(self.failedDeleteJsonFile, FileManipulationEvent)
        assert isinstance(self.failedDeleteJsonFile, FileManipulationError)
        assert isinstance(self.failedDeleteJsonFile, FailedDeleteFile)
        assert isinstance(self.failedDeleteJsonFile, JsonFileEvent)
        assert isinstance(self.failedDeleteJsonFile, JsonFileError)
        assert isinstance(self.failedDeleteJsonFile, JsonFileOperationError)
        assert isinstance(self.failedDeleteJsonFile, JsonFileManipulationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedDeleteJsonFile.set_target_from_file, self.failedDeleteJsonFile.set_target_from_instance):
            self.failedDeleteJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedDeleteJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeleteJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedDeleteJsonFile.targetJsonIsValid == True
            assert self.failedDeleteJsonFile.targetJsonRootType == "object"
            assert self.failedDeleteJsonFile.targetJsonLength == 2

            checksum = self.failedDeleteJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeleteJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedDeleteJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedDeleteJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeleteJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedDeleteJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedDeleteJsonFile, attrName, newValue)
            assert getattr(self.failedDeleteJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeleteJsonFile, attrName, badValue)

            assert getattr(self.failedDeleteJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedDeleteJsonFile, attrName)
            assert getattr(self.failedDeleteJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeleteJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeleteJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeleteJsonFile.check_attributes_conformity() == False
            assert self.failedDeleteJsonFile.to_dict() == {}
            assert str(self.failedDeleteJsonFile) == "class not conform"

            setattr(self.failedDeleteJsonFile, f"_{attrName}", goodValue)
            assert self.failedDeleteJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedDeleteJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedDeleteJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedDeleteJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeleteJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedDeleteJsonFile.to_dict()
        checksum = self.failedDeleteJsonFile.checksum

        assert self.failedDeleteJsonFile.update("not_a_dict") == False
        assert self.failedDeleteJsonFile.update({"unknownKey": 1}) == False
        assert self.failedDeleteJsonFile.from_dict("not_a_dict") == False
        assert self.failedDeleteJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedDeleteJsonFile.checksum == checksum

        with mock.patch.object(FailedDeleteFile, "to_dict", return_value=False):
            assert self.failedDeleteJsonFile.to_dict() == {}
        with mock.patch.object(FailedDeleteFile, "from_dict", return_value=False):
            assert self.failedDeleteJsonFile.from_dict(data) == False
        with mock.patch.object(FailedDeleteFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeleteJsonFile.check_attributes_conformity() == False

        self.failedDeleteJsonFile.lock()
        assert self.failedDeleteJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedDeleteJsonFile.from_dict(data) == False
