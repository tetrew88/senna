"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.failedDeserializeJsonFile import *

class Test_failedDeserializeJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeJsonFile

            attribute:
                failedDeserializeJsonFile: class to test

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
        self.failedDeserializeJsonFile = FailedDeserializeJsonFile(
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
            event="failed deserialize json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeserializeJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeserializeJsonFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeserializeFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeJsonFile, FailedDeserializeJsonFile)
        assert isinstance(self.failedDeserializeJsonFile, FileSerializationError)
        assert isinstance(self.failedDeserializeJsonFile, ClassSerializationError)
        assert isinstance(self.failedDeserializeJsonFile, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeJsonFile, ClassError)
        assert isinstance(self.failedDeserializeJsonFile, JsonFileError)
        assert isinstance(self.failedDeserializeJsonFile, JsonFileEvent)
        assert isinstance(self.failedDeserializeJsonFile, ClassEvent)
        assert isinstance(self.failedDeserializeJsonFile, Error)
        assert isinstance(self.failedDeserializeJsonFile, Event)
        assert isinstance(self.failedDeserializeJsonFile, MainClass)
        assert isinstance(self.failedDeserializeJsonFile, Exception)

        assert self.failedDeserializeJsonFile.id == 1
        assert self.failedDeserializeJsonFile.serializationFormat == "json"
        assert self.failedDeserializeJsonFile.targetId == 42
        assert self.failedDeserializeJsonFile.eventType == "jsonFileSerializationError"
        assert self.failedDeserializeJsonFile.event == "failed deserialize json file"
        assert self.failedDeserializeJsonFile.eventCode == 422
        assert self.failedDeserializeJsonFile.classType == "FailedDeserializeJsonFile"
        assert self.failedDeserializeJsonFile.className == "FailedDeserializeJsonFile"
        assert self.failedDeserializeJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeserializeJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileSerializationError"
        assert defaultErr.event == "failed deserialize json file"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeserializeJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeserializeJsonFile):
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
            FailedDeserializeJsonFile(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeJsonFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeJsonFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeJsonFile.to_dict()
        createdError = FailedDeserializeJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeserializeJsonFile)
        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeJsonFile.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeserializeJsonFile.to_json()
        createdError = FailedDeserializeJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeserializeJsonFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeJsonFile.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeserializeJsonFile.to_bytes()
        createdError = FailedDeserializeJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeserializeJsonFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeJsonFile.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDeserializeJsonFile.set_target_from_file, self.failedDeserializeJsonFile.set_target_from_instance):
            self.failedDeserializeJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeJsonFile.targetId == 55
            assert self.failedDeserializeJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeJsonFile.targetClassName == "CustomFile"
            assert self.failedDeserializeJsonFile.targetClassId == 12
            assert self.failedDeserializeJsonFile.targetClassCode == 0x120
            assert self.failedDeserializeJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeJsonFile.targetFileName == sourceFile.fileName
            assert self.failedDeserializeJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeserializeJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedDeserializeJsonFile.targetId == 55
            assert self.failedDeserializeJsonFile.targetFileSize == sourceFile.fileSize

        self.failedDeserializeJsonFile.lock()
        assert self.failedDeserializeJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedDeserializeJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeserializeJsonFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeserializeJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeserializeJsonFile.update({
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
        assert self.failedDeserializeJsonFile.targetFilePath == "data/updated.json"
        assert self.failedDeserializeJsonFile.targetFileName == "updated.json"
        assert self.failedDeserializeJsonFile.targetFileSize == 88
        assert self.failedDeserializeJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeserializeJsonFile.targetId == 43
        assert self.failedDeserializeJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeserializeJsonFile(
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
            event="failed deserialize file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeserializeFile_identity",
            description="instance of failed deserialize json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeserializeFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed deserialize json file error_identity",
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
                FailedDeserializeJsonFile.__init_from_dict__(instance.to_dict()),
                FailedDeserializeJsonFile.__init_from_json__(instance.to_json()),
                FailedDeserializeJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedDeserializeJsonFile, FileEvent)
        assert isinstance(self.failedDeserializeJsonFile, FileError)
        assert isinstance(self.failedDeserializeJsonFile, FileSerializationError)
        assert isinstance(self.failedDeserializeJsonFile, FailedDeserializeFile)
        assert isinstance(self.failedDeserializeJsonFile, JsonFileEvent)
        assert isinstance(self.failedDeserializeJsonFile, JsonFileError)
        assert isinstance(self.failedDeserializeJsonFile, JsonFileSerializationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedDeserializeJsonFile.set_target_from_file, self.failedDeserializeJsonFile.set_target_from_instance):
            self.failedDeserializeJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeJsonFile.targetJsonIsValid == True
            assert self.failedDeserializeJsonFile.targetJsonRootType == "object"
            assert self.failedDeserializeJsonFile.targetJsonLength == 2

            checksum = self.failedDeserializeJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeserializeJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedDeserializeJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedDeserializeJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeserializeJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedDeserializeJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedDeserializeJsonFile, attrName, newValue)
            assert getattr(self.failedDeserializeJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeJsonFile, attrName, badValue)

            assert getattr(self.failedDeserializeJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedDeserializeJsonFile, attrName)
            assert getattr(self.failedDeserializeJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeserializeJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeserializeJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeserializeJsonFile.check_attributes_conformity() == False
            assert self.failedDeserializeJsonFile.to_dict() == {}
            assert str(self.failedDeserializeJsonFile) == "class not conform"

            setattr(self.failedDeserializeJsonFile, f"_{attrName}", goodValue)
            assert self.failedDeserializeJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedDeserializeJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedDeserializeJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedDeserializeJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeserializeJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedDeserializeJsonFile.to_dict()
        checksum = self.failedDeserializeJsonFile.checksum

        assert self.failedDeserializeJsonFile.update("not_a_dict") == False
        assert self.failedDeserializeJsonFile.update({"unknownKey": 1}) == False
        assert self.failedDeserializeJsonFile.from_dict("not_a_dict") == False
        assert self.failedDeserializeJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedDeserializeJsonFile.checksum == checksum

        with mock.patch.object(FailedDeserializeFile, "to_dict", return_value=False):
            assert self.failedDeserializeJsonFile.to_dict() == {}
        with mock.patch.object(FailedDeserializeFile, "from_dict", return_value=False):
            assert self.failedDeserializeJsonFile.from_dict(data) == False
        with mock.patch.object(FailedDeserializeFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeserializeJsonFile.check_attributes_conformity() == False

        self.failedDeserializeJsonFile.lock()
        assert self.failedDeserializeJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedDeserializeJsonFile.from_dict(data) == False
