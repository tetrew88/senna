"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.jsonFileStorageError import *

class Test_jsonFileStorageError_u(unittest.TestCase):
    """
        testing class of the JsonFileStorageError

            attribute:
                jsonFileStorageError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileStorageError = JsonFileStorageError(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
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
            event="json file storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileStorageError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileStorageError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileStorageError, JsonFileStorageError)
        assert isinstance(self.jsonFileStorageError, ClassStorageError)
        assert isinstance(self.jsonFileStorageError, ClassStorageEvent)
        assert isinstance(self.jsonFileStorageError, ClassError)
        assert isinstance(self.jsonFileStorageError, JsonFileError)
        assert isinstance(self.jsonFileStorageError, JsonFileEvent)
        assert isinstance(self.jsonFileStorageError, ClassEvent)
        assert isinstance(self.jsonFileStorageError, Error)
        assert isinstance(self.jsonFileStorageError, Event)
        assert isinstance(self.jsonFileStorageError, MainClass)
        assert isinstance(self.jsonFileStorageError, Exception)

        assert self.jsonFileStorageError.id == 1
        assert self.jsonFileStorageError.storageName == "local_sqlite"
        assert self.jsonFileStorageError.storageAction == "save"
        assert self.jsonFileStorageError.targetId == 42
        assert self.jsonFileStorageError.eventType == "jsonFileStorageError"
        assert self.jsonFileStorageError.event == "json file storage error"
        assert self.jsonFileStorageError.eventCode == 500
        assert self.jsonFileStorageError.classType == "JsonFileStorageError"
        assert self.jsonFileStorageError.className == "JsonFileStorageError"
        assert self.jsonFileStorageError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileStorageError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStorageError"
        assert defaultErr.event == "json file storage error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonFileStorageError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileStorageError):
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
            JsonFileStorageError(storageName=123)
        with self.assertRaises(TypeError):
            JsonFileStorageError(storageAction=123)
        with self.assertRaises(TypeError):
            JsonFileStorageError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileStorageError.to_dict()
        createdError = JsonFileStorageError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileStorageError)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassStorageEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileStorageError.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileStorageError.to_json()
        createdError = JsonFileStorageError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileStorageError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileStorageError.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileStorageError.to_bytes()
        createdError = JsonFileStorageError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileStorageError)
        assert isinstance(createdError, JsonFileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileStorageError.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileStorageError.set_target_from_file, self.jsonFileStorageError.set_target_from_instance):
            self.jsonFileStorageError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStorageError.targetId == 55
            assert self.jsonFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStorageError.targetClassName == "CustomFile"
            assert self.jsonFileStorageError.targetClassId == 12
            assert self.jsonFileStorageError.targetClassCode == 0x120
            assert self.jsonFileStorageError.targetFilePath == sourceFile.filePath
            assert self.jsonFileStorageError.targetFileName == sourceFile.fileName
            assert self.jsonFileStorageError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileStorageError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileStorageError.targetId == 55
            assert self.jsonFileStorageError.targetFileSize == sourceFile.fileSize

        self.jsonFileStorageError.lock()
        assert self.jsonFileStorageError.set_target_from_file(sourceFile) == False
        assert self.jsonFileStorageError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileStorageError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileStorageError.update({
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
        assert self.jsonFileStorageError.targetFilePath == "data/updated.json"
        assert self.jsonFileStorageError.targetFileName == "updated.json"
        assert self.jsonFileStorageError.targetFileSize == 88
        assert self.jsonFileStorageError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileStorageError.targetId == 43
        assert self.jsonFileStorageError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileStorageError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileStorageError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileStorageError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileStorageError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileStorageError, attrName, new=badValue):
                assert self.jsonFileStorageError.check_attributes_conformity() == False
                assert self.jsonFileStorageError.to_dict() == {}
                assert str(self.jsonFileStorageError) == "class not conform"

        with patch.object(ClassStorageError, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileStorageError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileStorageError)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonFileStorageError.to_dict()
        checksum = self.jsonFileStorageError.checksum

        assert self.jsonFileStorageError.update(False) == False
        assert self.jsonFileStorageError.update({"unknownOnly": 123}) == False
        assert self.jsonFileStorageError.from_dict(False) == False
        assert self.jsonFileStorageError.from_dict({"bad": "dict"}) == False

        with patch.object(FileStorageError, 'from_dict', return_value=False):
            assert self.jsonFileStorageError.from_dict(data) == False

        with patch.object(FileStorageError, 'to_dict', return_value=False):
            assert self.jsonFileStorageError.to_dict() == {}

        assert self.jsonFileStorageError.checksum == checksum

        self.jsonFileStorageError.lock()
        checksum = self.jsonFileStorageError.checksum
        assert self.jsonFileStorageError.update({"targetFileSize": 999}) == False
        assert self.jsonFileStorageError.from_dict(data) == False
        assert self.jsonFileStorageError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileStorageError(
            storageName="_identity",
            storageAction="_identity",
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
            event="json file storage error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileStorageError_identity",
            description="instance of json file storage error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json file storage error of the core_identity",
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
                JsonFileStorageError.__init_from_dict__(instance.to_dict()),
                JsonFileStorageError.__init_from_json__(instance.to_json()),
                JsonFileStorageError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileStorageError, FileEvent)
        assert isinstance(self.jsonFileStorageError, FileError)
        assert isinstance(self.jsonFileStorageError, FileStorageError)
        assert isinstance(self.jsonFileStorageError, JsonFileEvent)
        assert isinstance(self.jsonFileStorageError, JsonFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileStorageError.set_target_from_file, self.jsonFileStorageError.set_target_from_instance):
            self.jsonFileStorageError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStorageError.targetFilePath == sourceFile.filePath
            assert self.jsonFileStorageError.targetJsonIsValid == True
            assert self.jsonFileStorageError.targetJsonRootType == "object"
            assert self.jsonFileStorageError.targetJsonLength == 2

            checksum = self.jsonFileStorageError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileStorageError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileStorageError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileStorageError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileStorageError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileStorageError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileStorageError, attrName, newValue)
            assert getattr(self.jsonFileStorageError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileStorageError, attrName, badValue)

            assert getattr(self.jsonFileStorageError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileStorageError, attrName)
            assert getattr(self.jsonFileStorageError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileStorageError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileStorageError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileStorageError.check_attributes_conformity() == False
            assert self.jsonFileStorageError.to_dict() == {}
            assert str(self.jsonFileStorageError) == "class not conform"

            setattr(self.jsonFileStorageError, f"_{attrName}", goodValue)
            assert self.jsonFileStorageError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileStorageError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileStorageError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileStorageError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileStorageError.to_dict()
        checksum = self.jsonFileStorageError.checksum

        assert self.jsonFileStorageError.update("not_a_dict") == False
        assert self.jsonFileStorageError.update({"unknownKey": 1}) == False
        assert self.jsonFileStorageError.from_dict("not_a_dict") == False
        assert self.jsonFileStorageError.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileStorageError.checksum == checksum

        with mock.patch.object(FileStorageError, "to_dict", return_value=False):
            assert self.jsonFileStorageError.to_dict() == {}
        with mock.patch.object(FileStorageError, "from_dict", return_value=False):
            assert self.jsonFileStorageError.from_dict(data) == False
        with mock.patch.object(FileStorageError, "check_attributes_conformity", return_value=False):
            assert self.jsonFileStorageError.check_attributes_conformity() == False

        self.jsonFileStorageError.lock()
        assert self.jsonFileStorageError.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileStorageError.from_dict(data) == False
