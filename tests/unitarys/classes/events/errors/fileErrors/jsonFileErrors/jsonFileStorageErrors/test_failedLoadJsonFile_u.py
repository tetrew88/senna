"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedLoadJsonFile import *

class Test_failedLoadJsonFile_u(unittest.TestCase):
    """
        testing class of the FailedLoadJsonFile

            attribute:
                failedLoadJsonFile: class to test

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
        self.failedLoadJsonFile = FailedLoadJsonFile(
            id=1,
            storageName="local_sqlite",
            storageAction="load",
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
            event="failed load json file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLoadJsonFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLoadJsonFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLoadFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLoadJsonFile, FailedLoadJsonFile)
        assert isinstance(self.failedLoadJsonFile, FileStorageError)
        assert isinstance(self.failedLoadJsonFile, ClassStorageError)
        assert isinstance(self.failedLoadJsonFile, ClassStorageEvent)
        assert isinstance(self.failedLoadJsonFile, ClassError)
        assert isinstance(self.failedLoadJsonFile, JsonFileError)
        assert isinstance(self.failedLoadJsonFile, JsonFileEvent)
        assert isinstance(self.failedLoadJsonFile, ClassEvent)
        assert isinstance(self.failedLoadJsonFile, Error)
        assert isinstance(self.failedLoadJsonFile, Event)
        assert isinstance(self.failedLoadJsonFile, MainClass)
        assert isinstance(self.failedLoadJsonFile, Exception)

        assert self.failedLoadJsonFile.id == 1
        assert self.failedLoadJsonFile.storageName == "local_sqlite"
        assert self.failedLoadJsonFile.storageAction == "load"
        assert self.failedLoadJsonFile.targetId == 42
        assert self.failedLoadJsonFile.eventType == "jsonFileStorageError"
        assert self.failedLoadJsonFile.event == "failed load json file"
        assert self.failedLoadJsonFile.eventCode == 500
        assert self.failedLoadJsonFile.classType == "FailedLoadJsonFile"
        assert self.failedLoadJsonFile.className == "FailedLoadJsonFile"
        assert self.failedLoadJsonFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLoadJsonFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "load"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStorageError"
        assert defaultErr.event == "failed load json file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLoadJsonFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLoadJsonFile):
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
            FailedLoadJsonFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedLoadJsonFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedLoadJsonFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLoadJsonFile.to_dict()
        createdError = FailedLoadJsonFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLoadJsonFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "load"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadJsonFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadJsonFile.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLoadJsonFile.to_json()
        createdError = FailedLoadJsonFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLoadJsonFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadJsonFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadJsonFile.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLoadJsonFile.to_bytes()
        createdError = FailedLoadJsonFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLoadJsonFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadJsonFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadJsonFile.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLoadJsonFile.set_target_from_file, self.failedLoadJsonFile.set_target_from_instance):
            self.failedLoadJsonFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedLoadJsonFile.targetId == 55
            assert self.failedLoadJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedLoadJsonFile.targetClassName == "CustomFile"
            assert self.failedLoadJsonFile.targetClassId == 12
            assert self.failedLoadJsonFile.targetClassCode == 0x120
            assert self.failedLoadJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedLoadJsonFile.targetFileName == sourceFile.fileName
            assert self.failedLoadJsonFile.targetFileSize == sourceFile.fileSize
            assert self.failedLoadJsonFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedLoadJsonFile.targetId == 55
            assert self.failedLoadJsonFile.targetFileSize == sourceFile.fileSize

        self.failedLoadJsonFile.lock()
        assert self.failedLoadJsonFile.set_target_from_file(sourceFile) == False
        assert self.failedLoadJsonFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedLoadJsonFile.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedLoadJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedLoadJsonFile.update({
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
        assert self.failedLoadJsonFile.targetFilePath == "data/updated.json"
        assert self.failedLoadJsonFile.targetFileName == "updated.json"
        assert self.failedLoadJsonFile.targetFileSize == 88
        assert self.failedLoadJsonFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedLoadJsonFile.targetId == 43
        assert self.failedLoadJsonFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLoadJsonFile(
            storageName="_identity",
            storageAction="load_identity",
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
            event="failed load file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedLoadFile_identity",
            description="instance of failed load json file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLoadFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed load json file error_identity",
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
                FailedLoadJsonFile.__init_from_dict__(instance.to_dict()),
                FailedLoadJsonFile.__init_from_json__(instance.to_json()),
                FailedLoadJsonFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedLoadJsonFile, FileEvent)
        assert isinstance(self.failedLoadJsonFile, FileError)
        assert isinstance(self.failedLoadJsonFile, FileStorageError)
        assert isinstance(self.failedLoadJsonFile, FailedLoadFile)
        assert isinstance(self.failedLoadJsonFile, JsonFileEvent)
        assert isinstance(self.failedLoadJsonFile, JsonFileError)
        assert isinstance(self.failedLoadJsonFile, JsonFileStorageError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedLoadJsonFile.set_target_from_file, self.failedLoadJsonFile.set_target_from_instance):
            self.failedLoadJsonFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedLoadJsonFile.targetClassUuid == sourceFile.uuid
            assert self.failedLoadJsonFile.targetFilePath == sourceFile.filePath
            assert self.failedLoadJsonFile.targetJsonIsValid == True
            assert self.failedLoadJsonFile.targetJsonRootType == "object"
            assert self.failedLoadJsonFile.targetJsonLength == 2

            checksum = self.failedLoadJsonFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLoadJsonFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedLoadJsonFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedLoadJsonFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLoadJsonFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedLoadJsonFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedLoadJsonFile, attrName, newValue)
            assert getattr(self.failedLoadJsonFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadJsonFile, attrName, badValue)

            assert getattr(self.failedLoadJsonFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedLoadJsonFile, attrName)
            assert getattr(self.failedLoadJsonFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLoadJsonFile, f"_{attrName}", badValue)
            assert getattr(self.failedLoadJsonFile, f"check_{attrName}_conformity")() == False
            assert self.failedLoadJsonFile.check_attributes_conformity() == False
            assert self.failedLoadJsonFile.to_dict() == {}
            assert str(self.failedLoadJsonFile) == "class not conform"

            setattr(self.failedLoadJsonFile, f"_{attrName}", goodValue)
            assert self.failedLoadJsonFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedLoadJsonFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedLoadJsonFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedLoadJsonFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLoadJsonFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedLoadJsonFile.to_dict()
        checksum = self.failedLoadJsonFile.checksum

        assert self.failedLoadJsonFile.update("not_a_dict") == False
        assert self.failedLoadJsonFile.update({"unknownKey": 1}) == False
        assert self.failedLoadJsonFile.from_dict("not_a_dict") == False
        assert self.failedLoadJsonFile.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedLoadJsonFile.checksum == checksum

        with mock.patch.object(FailedLoadFile, "to_dict", return_value=False):
            assert self.failedLoadJsonFile.to_dict() == {}
        with mock.patch.object(FailedLoadFile, "from_dict", return_value=False):
            assert self.failedLoadJsonFile.from_dict(data) == False
        with mock.patch.object(FailedLoadFile, "check_attributes_conformity", return_value=False):
            assert self.failedLoadJsonFile.check_attributes_conformity() == False

        self.failedLoadJsonFile.lock()
        assert self.failedLoadJsonFile.update({"targetJsonIsValid": False}) == False
        assert self.failedLoadJsonFile.from_dict(data) == False
