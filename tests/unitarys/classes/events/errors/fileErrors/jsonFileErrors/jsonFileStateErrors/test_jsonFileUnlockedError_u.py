"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileUnlockedError import *

class Test_jsonFileUnlockedError_u(unittest.TestCase):
    """
        testing class of the JsonFileUnlockedError

            attribute:
                jsonFileUnlockedError: class to test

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
        self.jsonFileUnlockedError = JsonFileUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="jsonFileStateError",
            event="json file unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileUnlockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileUnlockedError, JsonFileUnlockedError)
        assert isinstance(self.jsonFileUnlockedError, FileStateError)
        assert isinstance(self.jsonFileUnlockedError, ClassStateError)
        assert isinstance(self.jsonFileUnlockedError, ClassStateEvent)
        assert isinstance(self.jsonFileUnlockedError, ClassError)
        assert isinstance(self.jsonFileUnlockedError, JsonFileError)
        assert isinstance(self.jsonFileUnlockedError, JsonFileEvent)
        assert isinstance(self.jsonFileUnlockedError, ClassEvent)
        assert isinstance(self.jsonFileUnlockedError, Error)
        assert isinstance(self.jsonFileUnlockedError, Event)
        assert isinstance(self.jsonFileUnlockedError, MainClass)
        assert isinstance(self.jsonFileUnlockedError, Exception)

        assert self.jsonFileUnlockedError.id == 1
        assert self.jsonFileUnlockedError.stateName == "readOnly"
        assert self.jsonFileUnlockedError.oldState == "False"
        assert self.jsonFileUnlockedError.newState == "True"
        assert self.jsonFileUnlockedError.targetId == 42
        assert self.jsonFileUnlockedError.eventType == "jsonFileStateError"
        assert self.jsonFileUnlockedError.event == "json file unlocked error"
        assert self.jsonFileUnlockedError.eventCode == 409
        assert self.jsonFileUnlockedError.classType == "JsonFileUnlockedError"
        assert self.jsonFileUnlockedError.className == "JsonFileUnlockedError"
        assert self.jsonFileUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStateError"
        assert defaultErr.event == "json file unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonFileUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileUnlockedError):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            JsonFileUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            JsonFileUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileUnlockedError.to_dict()
        createdError = JsonFileUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileUnlockedError.to_json()
        createdError = JsonFileUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileUnlockedError.to_bytes()
        createdError = JsonFileUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileUnlockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileUnlockedError.set_target_from_file, self.jsonFileUnlockedError.set_target_from_instance):
            self.jsonFileUnlockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileUnlockedError.targetId == 55
            assert self.jsonFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileUnlockedError.targetClassName == "CustomFile"
            assert self.jsonFileUnlockedError.targetClassId == 12
            assert self.jsonFileUnlockedError.targetClassCode == 0x120
            assert self.jsonFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.jsonFileUnlockedError.targetFileName == sourceFile.fileName
            assert self.jsonFileUnlockedError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileUnlockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileUnlockedError.targetId == 55
            assert self.jsonFileUnlockedError.targetFileSize == sourceFile.fileSize

        self.jsonFileUnlockedError.lock()
        assert self.jsonFileUnlockedError.set_target_from_file(sourceFile) == False
        assert self.jsonFileUnlockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileUnlockedError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileUnlockedError.update({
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
        assert self.jsonFileUnlockedError.targetFilePath == "data/updated.json"
        assert self.jsonFileUnlockedError.targetFileName == "updated.json"
        assert self.jsonFileUnlockedError.targetFileSize == 88
        assert self.jsonFileUnlockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileUnlockedError.targetId == 43
        assert self.jsonFileUnlockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileUnlockedError(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="json file unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileUnlockedError_identity",
            description="instance of json file unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file unlocked error_identity",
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
                JsonFileUnlockedError.__init_from_dict__(instance.to_dict()),
                JsonFileUnlockedError.__init_from_json__(instance.to_json()),
                JsonFileUnlockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileUnlockedError, FileEvent)
        assert isinstance(self.jsonFileUnlockedError, FileError)
        assert isinstance(self.jsonFileUnlockedError, FileStateError)
        assert isinstance(self.jsonFileUnlockedError, FileUnlockedError)
        assert isinstance(self.jsonFileUnlockedError, JsonFileEvent)
        assert isinstance(self.jsonFileUnlockedError, JsonFileError)
        assert isinstance(self.jsonFileUnlockedError, JsonFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileUnlockedError.set_target_from_file, self.jsonFileUnlockedError.set_target_from_instance):
            self.jsonFileUnlockedError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileUnlockedError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileUnlockedError.targetFilePath == sourceFile.filePath
            assert self.jsonFileUnlockedError.targetJsonIsValid == True
            assert self.jsonFileUnlockedError.targetJsonRootType == "object"
            assert self.jsonFileUnlockedError.targetJsonLength == 2

            checksum = self.jsonFileUnlockedError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileUnlockedError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileUnlockedError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileUnlockedError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileUnlockedError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileUnlockedError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileUnlockedError, attrName, newValue)
            assert getattr(self.jsonFileUnlockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileUnlockedError, attrName, badValue)

            assert getattr(self.jsonFileUnlockedError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileUnlockedError, attrName)
            assert getattr(self.jsonFileUnlockedError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileUnlockedError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileUnlockedError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileUnlockedError.check_attributes_conformity() == False
            assert self.jsonFileUnlockedError.to_dict() == {}
            assert str(self.jsonFileUnlockedError) == "class not conform"

            setattr(self.jsonFileUnlockedError, f"_{attrName}", goodValue)
            assert self.jsonFileUnlockedError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileUnlockedError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileUnlockedError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileUnlockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileUnlockedError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileUnlockedError.to_dict()
        checksum = self.jsonFileUnlockedError.checksum

        assert self.jsonFileUnlockedError.update("not_a_dict") == False
        assert self.jsonFileUnlockedError.update({"unknownKey": 1}) == False
        assert self.jsonFileUnlockedError.from_dict("not_a_dict") == False
        assert self.jsonFileUnlockedError.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileUnlockedError.checksum == checksum

        with mock.patch.object(FileUnlockedError, "to_dict", return_value=False):
            assert self.jsonFileUnlockedError.to_dict() == {}
        with mock.patch.object(FileUnlockedError, "from_dict", return_value=False):
            assert self.jsonFileUnlockedError.from_dict(data) == False
        with mock.patch.object(FileUnlockedError, "check_attributes_conformity", return_value=False):
            assert self.jsonFileUnlockedError.check_attributes_conformity() == False

        self.jsonFileUnlockedError.lock()
        assert self.jsonFileUnlockedError.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileUnlockedError.from_dict(data) == False
