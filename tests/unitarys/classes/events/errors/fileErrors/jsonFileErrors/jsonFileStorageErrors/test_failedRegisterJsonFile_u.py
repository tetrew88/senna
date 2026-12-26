"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedRegisterJsonFile import *

class Test_failedRegisterJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedRegisterJsonFile

            attribute:
                failedRegisterJsonFile: class to test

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
        self.failedRegisterJsonFile = FailedRegisterJsonFile(
            id=1,
            storageName="core_registry",
            storageAction="register",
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
            eventType="jsonFileStorageError",
            event="failed register json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRegisterJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRegisterJsonFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRegisterFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRegisterJsonFile, FailedRegisterJsonFile)
        assert isinstance(self.failedRegisterJsonFile, FileStorageError)
        assert isinstance(self.failedRegisterJsonFile, ClassStorageError)
        assert isinstance(self.failedRegisterJsonFile, ClassStorageEvent)
        assert isinstance(self.failedRegisterJsonFile, ClassError)
        assert isinstance(self.failedRegisterJsonFile, JsonFileError)
        assert isinstance(self.failedRegisterJsonFile, JsonFileEvent)
        assert isinstance(self.failedRegisterJsonFile, ClassEvent)
        assert isinstance(self.failedRegisterJsonFile, Error)
        assert isinstance(self.failedRegisterJsonFile, Event)
        assert isinstance(self.failedRegisterJsonFile, MainClass)
        assert isinstance(self.failedRegisterJsonFile, Exception)

        assert self.failedRegisterJsonFile.id == 1
        assert self.failedRegisterJsonFile.storageName == "core_registry"
        assert self.failedRegisterJsonFile.storageAction == "register"
        assert self.failedRegisterJsonFile.targetId == 42
        assert self.failedRegisterJsonFile.eventType == "jsonFileStorageError"
        assert self.failedRegisterJsonFile.event == "failed register json file"
        assert self.failedRegisterJsonFile.eventCode == 500
        assert self.failedRegisterJsonFile.classType == "FailedRegisterJsonFile"
        assert self.failedRegisterJsonFile.className == "FailedRegisterJsonFile"
        assert self.failedRegisterJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRegisterJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "register"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStorageError"
        assert defaultErr.event == "failed register json file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRegisterJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRegisterJsonFile):
            raise defaultErr
        with self.assertRaises(FileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            FailedRegisterJsonFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedRegisterJsonFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedRegisterJsonFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRegisterJsonFile.to_dict()
        createdError = FailedRegisterJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRegisterJsonFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "register"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterJsonFile.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRegisterJsonFile.to_json()
        createdError = FailedRegisterJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRegisterJsonFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterJsonFile.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRegisterJsonFile.to_bytes()
        createdError = FailedRegisterJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRegisterJsonFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterJsonFile.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRegisterJsonFile.set_target_from_file, self.failedRegisterJsonFile.set_target_from_instance):
            self.failedRegisterJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRegisterJsonFile.targetId == 55
            assert self.failedRegisterJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedRegisterJsonFile.targetClassName == "CustomFile"
            assert self.failedRegisterJsonFile.targetClassId == 12
            assert self.failedRegisterJsonFile.targetClassCode == 0x120
            assert self.failedRegisterJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedRegisterJsonFile.targetFileName == sourceFile.fileName
            assert self.failedRegisterJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedRegisterJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedRegisterJsonFile.targetId == 55
            assert self.failedRegisterJsonFile.targetFileSize == sourceFile.fileSize

        self.failedRegisterJsonFile.lock()
        assert self.failedRegisterJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedRegisterJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRegisterJsonFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRegisterJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRegisterJsonFile.update({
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
        assert self.failedRegisterJsonFile.targetFilePath == "data/updated.json"
        assert self.failedRegisterJsonFile.targetFileName == "updated.json"
        assert self.failedRegisterJsonFile.targetFileSize == 88
        assert self.failedRegisterJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRegisterJsonFile.targetId == 43
        assert self.failedRegisterJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRegisterJsonFile(
            storageName="_identity",
            storageAction="register_identity",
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
            eventType="fileStorageError_identity",
            event="failed register file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRegisterFile_identity",
            description="instance of failed register json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRegisterFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed register json file error_identity",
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
                FailedRegisterJsonFile.__init_from_dict__(instance.to_dict()),
                FailedRegisterJsonFile.__init_from_json__(instance.to_json()),
                FailedRegisterJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRegisterJsonFile, FileEvent)
        assert isinstance(self.failedRegisterJsonFile, FileError)
        assert isinstance(self.failedRegisterJsonFile, FileStorageError)
        assert isinstance(self.failedRegisterJsonFile, FailedRegisterFile)
        assert isinstance(self.failedRegisterJsonFile, JsonFileEvent)
        assert isinstance(self.failedRegisterJsonFile, JsonFileError)
        assert isinstance(self.failedRegisterJsonFile, JsonFileStorageError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedRegisterJsonFile.set_target_from_file, self.failedRegisterJsonFile.set_target_from_instance):
            self.failedRegisterJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedRegisterJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedRegisterJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedRegisterJsonFile.targetJsonIsValid == True
            assert self.failedRegisterJsonFile.targetJsonRootType == "object"
            assert self.failedRegisterJsonFile.targetJsonLength == 2

            checksum = self.failedRegisterJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRegisterJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedRegisterJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedRegisterJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRegisterJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedRegisterJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedRegisterJsonFile, attrName, newValue)
            assert getattr(self.failedRegisterJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterJsonFile, attrName, badValue)

            assert getattr(self.failedRegisterJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedRegisterJsonFile, attrName)
            assert getattr(self.failedRegisterJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRegisterJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedRegisterJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedRegisterJsonFile.check_attributes_conformity() == False
            assert self.failedRegisterJsonFile.to_dict() == {}
            assert str(self.failedRegisterJsonFile) == "class not conform"

            setattr(self.failedRegisterJsonFile, f"_{attrName}", goodValue)
            assert self.failedRegisterJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedRegisterJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedRegisterJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedRegisterJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRegisterJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedRegisterJsonFile.to_dict()
        checksum = self.failedRegisterJsonFile.checksum

        assert self.failedRegisterJsonFile.update("not_a_dict") == False
        assert self.failedRegisterJsonFile.update({"unknownKey": 1}) == False
        assert self.failedRegisterJsonFile.from_dict("not_a_dict") == False
        assert self.failedRegisterJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedRegisterJsonFile.checksum == checksum

        with mock.patch.object(FailedRegisterFile, "to_dict", return_value=False):
            assert self.failedRegisterJsonFile.to_dict() == {}
        with mock.patch.object(FailedRegisterFile, "from_dict", return_value=False):
            assert self.failedRegisterJsonFile.from_dict(data) == False
        with mock.patch.object(FailedRegisterFile, "check_attributes_conformity", return_value=False):
            assert self.failedRegisterJsonFile.check_attributes_conformity() == False

        self.failedRegisterJsonFile.lock()
        assert self.failedRegisterJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedRegisterJsonFile.from_dict(data) == False
