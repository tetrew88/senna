"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.invalidJsonFileData import *

class Test_invalidJsonFileData_u(unittest.TestCase):
    """
        testing class of the InvalidJsonFileData

            attribute:
                invalidJsonFileData: class to test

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
        self.invalidJsonFileData = InvalidJsonFileData(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileWriteError",
            event="invalid json file data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidJsonFileData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonFileData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedWriteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidJsonFileData, InvalidJsonFileData)
        assert isinstance(self.invalidJsonFileData, JsonFileWriteError)
        assert isinstance(self.invalidJsonFileData, FileWriteEvent)
        assert isinstance(self.invalidJsonFileData, FileOperationError)
        assert isinstance(self.invalidJsonFileData, FileOperationEvent)
        assert isinstance(self.invalidJsonFileData, JsonFileError)
        assert isinstance(self.invalidJsonFileData, JsonFileEvent)
        assert isinstance(self.invalidJsonFileData, ClassError)
        assert isinstance(self.invalidJsonFileData, ClassEvent)
        assert isinstance(self.invalidJsonFileData, Error)
        assert isinstance(self.invalidJsonFileData, Event)
        assert isinstance(self.invalidJsonFileData, MainClass)
        assert isinstance(self.invalidJsonFileData, Exception)

        assert self.invalidJsonFileData.id == 1
        assert self.invalidJsonFileData.targetFilePath == "data/report.json"
        assert self.invalidJsonFileData.fileAction == "write"
        assert self.invalidJsonFileData.targetId == 42
        assert self.invalidJsonFileData.eventType == "jsonFileWriteError"
        assert self.invalidJsonFileData.event == "invalid json file data"
        assert self.invalidJsonFileData.eventCode == 422
        assert self.invalidJsonFileData.classType == "InvalidJsonFileData"
        assert self.invalidJsonFileData.className == "InvalidJsonFileData"
        assert self.invalidJsonFileData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonFileData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileWriteError"
        assert defaultErr.event == "invalid json file data"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidJsonFileData"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonFileData):
            raise defaultErr
        with self.assertRaises(JsonFileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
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
            InvalidJsonFileData(targetFilePath=123)
        with self.assertRaises(TypeError):
            InvalidJsonFileData(fileAction=123)
        with self.assertRaises(TypeError):
            InvalidJsonFileData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonFileData.to_dict()
        createdError = InvalidJsonFileData.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonFileData)
        assert isinstance(createdError, JsonFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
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
        assert createdError.fileAction == "write"
        assert createdError.eventType == "jsonFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFileData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFileData.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidJsonFileData.to_json()
        createdError = InvalidJsonFileData.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidJsonFileData)
        assert isinstance(createdError, JsonFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFileData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFileData.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidJsonFileData.to_bytes()
        createdError = InvalidJsonFileData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidJsonFileData)
        assert isinstance(createdError, JsonFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, JsonFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonFileData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidJsonFileData.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidJsonFileData.set_target_from_file, self.invalidJsonFileData.set_target_from_instance):
            self.invalidJsonFileData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonFileData.targetId == 55
            assert self.invalidJsonFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonFileData.targetClassName == "CustomFile"
            assert self.invalidJsonFileData.targetClassId == 12
            assert self.invalidJsonFileData.targetClassCode == 0x120
            assert self.invalidJsonFileData.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonFileData.targetFilePath == sourceFile.filePath
            assert self.invalidJsonFileData.targetFileName == sourceFile.fileName
            assert self.invalidJsonFileData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.invalidJsonFileData.lock()
        assert self.invalidJsonFileData.set_target_from_file(sourceFile) == False
        assert self.invalidJsonFileData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonFileData.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonFileData.update({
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
        assert self.invalidJsonFileData.targetFileSize == 88
        assert self.invalidJsonFileData.targetFilePath == "data/updated.json"
        assert self.invalidJsonFileData.targetFileName == "updated.json"
        assert self.invalidJsonFileData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonFileData.targetId == 43
        assert self.invalidJsonFileData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonFileData(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of invalid json file data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid json file data error_identity",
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
                InvalidJsonFileData.__init_from_dict__(instance.to_dict()),
                InvalidJsonFileData.__init_from_json__(instance.to_json()),
                InvalidJsonFileData.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidJsonFileData, FileEvent)
        assert isinstance(self.invalidJsonFileData, FileError)
        assert isinstance(self.invalidJsonFileData, FileOperationEvent)
        assert isinstance(self.invalidJsonFileData, FileOperationError)
        assert isinstance(self.invalidJsonFileData, FileWriteEvent)
        assert isinstance(self.invalidJsonFileData, FileWriteError)
        assert isinstance(self.invalidJsonFileData, JsonFileEvent)
        assert isinstance(self.invalidJsonFileData, JsonFileError)
        assert isinstance(self.invalidJsonFileData, JsonFileOperationError)
        assert isinstance(self.invalidJsonFileData, JsonFileWriteError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.invalidJsonFileData.set_target_from_file, self.invalidJsonFileData.set_target_from_instance):
            self.invalidJsonFileData.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonFileData.targetFilePath == sourceFile.filePath
            assert self.invalidJsonFileData.targetJsonIsValid == True
            assert self.invalidJsonFileData.targetJsonRootType == "object"
            assert self.invalidJsonFileData.targetJsonLength == 2

            checksum = self.invalidJsonFileData.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonFileData.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonFileData()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonFileData(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonFileData(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonFileData(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonFileData, attrName, newValue)
            assert getattr(self.invalidJsonFileData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonFileData, attrName, badValue)

            assert getattr(self.invalidJsonFileData, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonFileData, attrName)
            assert getattr(self.invalidJsonFileData, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonFileData, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonFileData, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonFileData.check_attributes_conformity() == False
            assert self.invalidJsonFileData.to_dict() == {}
            assert str(self.invalidJsonFileData) == "class not conform"

            setattr(self.invalidJsonFileData, f"_{attrName}", goodValue)
            assert self.invalidJsonFileData.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonFileData.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonFileData.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonFileData
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)
