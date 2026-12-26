"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileLockedError import *

class Test_jsonFileLockedError_u(unittest.TestCase):
    """
        testing class of the JsonFileLockedError

            attribute:
                jsonFileLockedError: class to test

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
        self.jsonFileLockedError = JsonFileLockedError(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            event="json file locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=423,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileLockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileLockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileLockedError, JsonFileLockedError)
        assert isinstance(self.jsonFileLockedError, FileStateError)
        assert isinstance(self.jsonFileLockedError, ClassStateError)
        assert isinstance(self.jsonFileLockedError, ClassStateEvent)
        assert isinstance(self.jsonFileLockedError, ClassError)
        assert isinstance(self.jsonFileLockedError, JsonFileError)
        assert isinstance(self.jsonFileLockedError, JsonFileEvent)
        assert isinstance(self.jsonFileLockedError, ClassEvent)
        assert isinstance(self.jsonFileLockedError, Error)
        assert isinstance(self.jsonFileLockedError, Event)
        assert isinstance(self.jsonFileLockedError, MainClass)
        assert isinstance(self.jsonFileLockedError, Exception)

        assert self.jsonFileLockedError.id == 1
        assert self.jsonFileLockedError.stateName == "readOnly"
        assert self.jsonFileLockedError.oldState == "True"
        assert self.jsonFileLockedError.newState == "False"
        assert self.jsonFileLockedError.targetId == 42
        assert self.jsonFileLockedError.eventType == "jsonFileStateError"
        assert self.jsonFileLockedError.event == "json file locked error"
        assert self.jsonFileLockedError.eventCode == 423
        assert self.jsonFileLockedError.classType == "JsonFileLockedError"
        assert self.jsonFileLockedError.className == "JsonFileLockedError"
        assert self.jsonFileLockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileLockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStateError"
        assert defaultErr.event == "json file locked error"
        assert defaultErr.eventCode == 423
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonFileLockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileLockedError):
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
            JsonFileLockedError(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileLockedError(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileLockedError(newState=123)
        with self.assertRaises(TypeError):
            JsonFileLockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileLockedError.to_dict()
        createdError = JsonFileLockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileLockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileLockedError.to_json()
        createdError = JsonFileLockedError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileLockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileLockedError.to_bytes()
        createdError = JsonFileLockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileLockedError)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileLockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileLockedError.set_target_from_file, self.jsonFileLockedError.set_target_from_instance):
            self.jsonFileLockedError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileLockedError.targetId == 55
            assert self.jsonFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileLockedError.targetClassName == "CustomFile"
            assert self.jsonFileLockedError.targetClassId == 12
            assert self.jsonFileLockedError.targetClassCode == 0x120
            assert self.jsonFileLockedError.targetFilePath == sourceFile.filePath
            assert self.jsonFileLockedError.targetFileName == sourceFile.fileName
            assert self.jsonFileLockedError.targetFileSize == sourceFile.fileSize
            assert self.jsonFileLockedError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileLockedError.targetId == 55
            assert self.jsonFileLockedError.targetFileSize == sourceFile.fileSize

        self.jsonFileLockedError.lock()
        assert self.jsonFileLockedError.set_target_from_file(sourceFile) == False
        assert self.jsonFileLockedError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileLockedError.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileLockedError.update({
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
        assert self.jsonFileLockedError.targetFilePath == "data/updated.json"
        assert self.jsonFileLockedError.targetFileName == "updated.json"
        assert self.jsonFileLockedError.targetFileSize == 88
        assert self.jsonFileLockedError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileLockedError.targetId == 43
        assert self.jsonFileLockedError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileLockedError(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="json file locked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=424,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLockedError_identity",
            description="instance of json file locked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file locked error_identity",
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
                JsonFileLockedError.__init_from_dict__(instance.to_dict()),
                JsonFileLockedError.__init_from_json__(instance.to_json()),
                JsonFileLockedError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileLockedError, FileEvent)
        assert isinstance(self.jsonFileLockedError, FileError)
        assert isinstance(self.jsonFileLockedError, FileStateError)
        assert isinstance(self.jsonFileLockedError, FileLockedError)
        assert isinstance(self.jsonFileLockedError, JsonFileEvent)
        assert isinstance(self.jsonFileLockedError, JsonFileError)
        assert isinstance(self.jsonFileLockedError, JsonFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileLockedError.set_target_from_file, self.jsonFileLockedError.set_target_from_instance):
            self.jsonFileLockedError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileLockedError.targetClassUuid == sourceFile.uuid
            assert self.jsonFileLockedError.targetFilePath == sourceFile.filePath
            assert self.jsonFileLockedError.targetJsonIsValid == True
            assert self.jsonFileLockedError.targetJsonRootType == "object"
            assert self.jsonFileLockedError.targetJsonLength == 2

            checksum = self.jsonFileLockedError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileLockedError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileLockedError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileLockedError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileLockedError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileLockedError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileLockedError, attrName, newValue)
            assert getattr(self.jsonFileLockedError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileLockedError, attrName, badValue)

            assert getattr(self.jsonFileLockedError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileLockedError, attrName)
            assert getattr(self.jsonFileLockedError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileLockedError, f"_{attrName}", badValue)
            assert getattr(self.jsonFileLockedError, f"check_{attrName}_conformity")() == False
            assert self.jsonFileLockedError.check_attributes_conformity() == False
            assert self.jsonFileLockedError.to_dict() == {}
            assert str(self.jsonFileLockedError) == "class not conform"

            setattr(self.jsonFileLockedError, f"_{attrName}", goodValue)
            assert self.jsonFileLockedError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileLockedError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileLockedError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileLockedError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileLockedError
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileLockedError.to_dict()
        checksum = self.jsonFileLockedError.checksum

        assert self.jsonFileLockedError.update("not_a_dict") == False
        assert self.jsonFileLockedError.update({"unknownKey": 1}) == False
        assert self.jsonFileLockedError.from_dict("not_a_dict") == False
        assert self.jsonFileLockedError.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileLockedError.checksum == checksum

        with mock.patch.object(FileLockedError, "to_dict", return_value=False):
            assert self.jsonFileLockedError.to_dict() == {}
        with mock.patch.object(FileLockedError, "from_dict", return_value=False):
            assert self.jsonFileLockedError.from_dict(data) == False
        with mock.patch.object(FileLockedError, "check_attributes_conformity", return_value=False):
            assert self.jsonFileLockedError.check_attributes_conformity() == False

        self.jsonFileLockedError.lock()
        assert self.jsonFileLockedError.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileLockedError.from_dict(data) == False
