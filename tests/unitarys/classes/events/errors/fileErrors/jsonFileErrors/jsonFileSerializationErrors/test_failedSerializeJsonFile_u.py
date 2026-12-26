"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.failedSerializeJsonFile import *

class Test_failedSerializeJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedSerializeJsonFile

            attribute:
                failedSerializeJsonFile: class to test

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
        self.failedSerializeJsonFile = FailedSerializeJsonFile(
            id=1,
            serializationFormat="json",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileSerializationError",
            event="failed serialize json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSerializeJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSerializeJsonFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedSerializeFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedSerializeJsonFile, FailedSerializeJsonFile)
        assert isinstance(self.failedSerializeJsonFile, FileSerializationError)
        assert isinstance(self.failedSerializeJsonFile, ClassSerializationError)
        assert isinstance(self.failedSerializeJsonFile, ClassSerializationEvent)
        assert isinstance(self.failedSerializeJsonFile, ClassError)
        assert isinstance(self.failedSerializeJsonFile, JsonFileError)
        assert isinstance(self.failedSerializeJsonFile, JsonFileEvent)
        assert isinstance(self.failedSerializeJsonFile, ClassEvent)
        assert isinstance(self.failedSerializeJsonFile, Error)
        assert isinstance(self.failedSerializeJsonFile, Event)
        assert isinstance(self.failedSerializeJsonFile, MainClass)
        assert isinstance(self.failedSerializeJsonFile, Exception)

        assert self.failedSerializeJsonFile.id == 1
        assert self.failedSerializeJsonFile.serializationFormat == "json"
        assert self.failedSerializeJsonFile.targetId == 42
        assert self.failedSerializeJsonFile.eventType == "jsonFileSerializationError"
        assert self.failedSerializeJsonFile.event == "failed serialize json file"
        assert self.failedSerializeJsonFile.eventCode == 500
        assert self.failedSerializeJsonFile.classType == "FailedSerializeJsonFile"
        assert self.failedSerializeJsonFile.className == "FailedSerializeJsonFile"
        assert self.failedSerializeJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSerializeJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileSerializationError"
        assert defaultErr.event == "failed serialize json file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSerializeJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSerializeJsonFile):
            raise defaultErr
        with self.assertRaises(FileSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonFileError):
            raise defaultErr
        with self.assertRaises(JsonFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedSerializeJsonFile(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedSerializeJsonFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedSerializeJsonFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSerializeJsonFile.to_dict()
        createdError = FailedSerializeJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSerializeJsonFile)
        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeJsonFile.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSerializeJsonFile.to_json()
        createdError = FailedSerializeJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSerializeJsonFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeJsonFile.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSerializeJsonFile.to_bytes()
        createdError = FailedSerializeJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSerializeJsonFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeJsonFile.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedSerializeJsonFile.set_target_from_file, self.failedSerializeJsonFile.set_target_from_instance):
            self.failedSerializeJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedSerializeJsonFile.targetId == 55
            assert self.failedSerializeJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedSerializeJsonFile.targetClassName == "CustomFile"
            assert self.failedSerializeJsonFile.targetClassId == 12
            assert self.failedSerializeJsonFile.targetClassCode == 0x120
            assert self.failedSerializeJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedSerializeJsonFile.targetFileName == sourceFile.fileName
            assert self.failedSerializeJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedSerializeJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedSerializeJsonFile.targetId == 55
            assert self.failedSerializeJsonFile.targetFileSize == sourceFile.fileSize

        self.failedSerializeJsonFile.lock()
        assert self.failedSerializeJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedSerializeJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedSerializeJsonFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedSerializeJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedSerializeJsonFile.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedSerializeJsonFile.targetFilePath == "data/updated.json"
        assert self.failedSerializeJsonFile.targetFileName == "updated.json"
        assert self.failedSerializeJsonFile.targetFileSize == 88
        assert self.failedSerializeJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedSerializeJsonFile.targetId == 43
        assert self.failedSerializeJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedSerializeJsonFile(
            serializationFormat="json_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            eventType="fileSerializationError_identity",
            event="failed serialize file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedSerializeFile_identity",
            description="instance of failed serialize json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedSerializeFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed serialize json file error_identity",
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
                FailedSerializeJsonFile.__init_from_dict__(instance.to_dict()),
                FailedSerializeJsonFile.__init_from_json__(instance.to_json()),
                FailedSerializeJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedSerializeJsonFile, FileEvent)
        assert isinstance(self.failedSerializeJsonFile, FileError)
        assert isinstance(self.failedSerializeJsonFile, FileSerializationError)
        assert isinstance(self.failedSerializeJsonFile, FailedSerializeFile)
        assert isinstance(self.failedSerializeJsonFile, JsonFileEvent)
        assert isinstance(self.failedSerializeJsonFile, JsonFileError)
        assert isinstance(self.failedSerializeJsonFile, JsonFileSerializationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedSerializeJsonFile.set_target_from_file, self.failedSerializeJsonFile.set_target_from_instance):
            self.failedSerializeJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedSerializeJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedSerializeJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedSerializeJsonFile.targetJsonIsValid == True
            assert self.failedSerializeJsonFile.targetJsonRootType == "object"
            assert self.failedSerializeJsonFile.targetJsonLength == 2

            checksum = self.failedSerializeJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSerializeJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedSerializeJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedSerializeJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedSerializeJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedSerializeJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedSerializeJsonFile, attrName, newValue)
            assert getattr(self.failedSerializeJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeJsonFile, attrName, badValue)

            assert getattr(self.failedSerializeJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedSerializeJsonFile, attrName)
            assert getattr(self.failedSerializeJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSerializeJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedSerializeJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedSerializeJsonFile.check_attributes_conformity() == False
            assert self.failedSerializeJsonFile.to_dict() == {}
            assert str(self.failedSerializeJsonFile) == "class not conform"

            setattr(self.failedSerializeJsonFile, f"_{attrName}", goodValue)
            assert self.failedSerializeJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedSerializeJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedSerializeJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedSerializeJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSerializeJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedSerializeJsonFile.to_dict()
        checksum = self.failedSerializeJsonFile.checksum

        assert self.failedSerializeJsonFile.update("not_a_dict") == False
        assert self.failedSerializeJsonFile.update({"unknownKey": 1}) == False
        assert self.failedSerializeJsonFile.from_dict("not_a_dict") == False
        assert self.failedSerializeJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedSerializeJsonFile.checksum == checksum

        with mock.patch.object(FailedSerializeFile, "to_dict", return_value=False):
            assert self.failedSerializeJsonFile.to_dict() == {}
        with mock.patch.object(FailedSerializeFile, "from_dict", return_value=False):
            assert self.failedSerializeJsonFile.from_dict(data) == False
        with mock.patch.object(FailedSerializeFile, "check_attributes_conformity", return_value=False):
            assert self.failedSerializeJsonFile.check_attributes_conformity() == False

        self.failedSerializeJsonFile.lock()
        assert self.failedSerializeJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedSerializeJsonFile.from_dict(data) == False
