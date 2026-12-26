"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedChangeJsonFileState import *

class Test_failedChangeJsonFileState_u(unittest.TestCase):
    """
        testing class of the FailedChangeJsonFileState

            attribute:
                failedChangeJsonFileState: class to test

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
        self.failedChangeJsonFileState = FailedChangeJsonFileState(
            id=1,
            stateName="isActive",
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
            event="failed change json file state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeJsonFileState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeJsonFileState",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeFileStateTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeJsonFileState, FailedChangeJsonFileState)
        assert isinstance(self.failedChangeJsonFileState, FileStateError)
        assert isinstance(self.failedChangeJsonFileState, ClassStateError)
        assert isinstance(self.failedChangeJsonFileState, ClassStateEvent)
        assert isinstance(self.failedChangeJsonFileState, ClassError)
        assert isinstance(self.failedChangeJsonFileState, JsonFileError)
        assert isinstance(self.failedChangeJsonFileState, JsonFileEvent)
        assert isinstance(self.failedChangeJsonFileState, ClassEvent)
        assert isinstance(self.failedChangeJsonFileState, Error)
        assert isinstance(self.failedChangeJsonFileState, Event)
        assert isinstance(self.failedChangeJsonFileState, MainClass)
        assert isinstance(self.failedChangeJsonFileState, Exception)

        assert self.failedChangeJsonFileState.id == 1
        assert self.failedChangeJsonFileState.stateName == "isActive"
        assert self.failedChangeJsonFileState.oldState == "True"
        assert self.failedChangeJsonFileState.newState == "False"
        assert self.failedChangeJsonFileState.targetId == 42
        assert self.failedChangeJsonFileState.eventType == "jsonFileStateError"
        assert self.failedChangeJsonFileState.event == "failed change json file state"
        assert self.failedChangeJsonFileState.eventCode == 500
        assert self.failedChangeJsonFileState.classType == "FailedChangeJsonFileState"
        assert self.failedChangeJsonFileState.className == "FailedChangeJsonFileState"
        assert self.failedChangeJsonFileState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeJsonFileState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileStateError"
        assert defaultErr.event == "failed change json file state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeJsonFileState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeJsonFileState):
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
            FailedChangeJsonFileState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonFileState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonFileState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonFileState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeJsonFileState.to_dict()
        createdError = FailedChangeJsonFileState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeJsonFileState)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonFileState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonFileState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeJsonFileState.to_json()
        createdError = FailedChangeJsonFileState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeJsonFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonFileState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonFileState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeJsonFileState.to_bytes()
        createdError = FailedChangeJsonFileState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeJsonFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonFileState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonFileState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeJsonFileState.set_target_from_file, self.failedChangeJsonFileState.set_target_from_instance):
            self.failedChangeJsonFileState.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonFileState.targetId == 55
            assert self.failedChangeJsonFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonFileState.targetClassName == "CustomFile"
            assert self.failedChangeJsonFileState.targetClassId == 12
            assert self.failedChangeJsonFileState.targetClassCode == 0x120
            assert self.failedChangeJsonFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonFileState.targetFileName == sourceFile.fileName
            assert self.failedChangeJsonFileState.targetFileSize == sourceFile.fileSize
            assert self.failedChangeJsonFileState.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeJsonFileState.targetId == 55
            assert self.failedChangeJsonFileState.targetFileSize == sourceFile.fileSize

        self.failedChangeJsonFileState.lock()
        assert self.failedChangeJsonFileState.set_target_from_file(sourceFile) == False
        assert self.failedChangeJsonFileState.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeJsonFileState.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeJsonFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeJsonFileState.update({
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
        assert self.failedChangeJsonFileState.targetFilePath == "data/updated.json"
        assert self.failedChangeJsonFileState.targetFileName == "updated.json"
        assert self.failedChangeJsonFileState.targetFileSize == 88
        assert self.failedChangeJsonFileState.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeJsonFileState.targetId == 43
        assert self.failedChangeJsonFileState.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeJsonFileState(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="failed change json file state_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFileState_identity",
            description="instance of failed change json file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFileState_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change json file state error_identity",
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
                FailedChangeJsonFileState.__init_from_dict__(instance.to_dict()),
                FailedChangeJsonFileState.__init_from_json__(instance.to_json()),
                FailedChangeJsonFileState.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeJsonFileState, FileEvent)
        assert isinstance(self.failedChangeJsonFileState, FileError)
        assert isinstance(self.failedChangeJsonFileState, FileStateError)
        assert isinstance(self.failedChangeJsonFileState, FailedChangeFileState)
        assert isinstance(self.failedChangeJsonFileState, JsonFileEvent)
        assert isinstance(self.failedChangeJsonFileState, JsonFileError)
        assert isinstance(self.failedChangeJsonFileState, JsonFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedChangeJsonFileState.set_target_from_file, self.failedChangeJsonFileState.set_target_from_instance):
            self.failedChangeJsonFileState.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonFileState.targetJsonIsValid == True
            assert self.failedChangeJsonFileState.targetJsonRootType == "object"
            assert self.failedChangeJsonFileState.targetJsonLength == 2

            checksum = self.failedChangeJsonFileState.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeJsonFileState.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedChangeJsonFileState()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedChangeJsonFileState(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeJsonFileState(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonFileState(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedChangeJsonFileState, attrName, newValue)
            assert getattr(self.failedChangeJsonFileState, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeJsonFileState, attrName, badValue)

            assert getattr(self.failedChangeJsonFileState, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedChangeJsonFileState, attrName)
            assert getattr(self.failedChangeJsonFileState, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeJsonFileState, f"_{attrName}", badValue)
            assert getattr(self.failedChangeJsonFileState, f"check_{attrName}_conformity")() == False
            assert self.failedChangeJsonFileState.check_attributes_conformity() == False
            assert self.failedChangeJsonFileState.to_dict() == {}
            assert str(self.failedChangeJsonFileState) == "class not conform"

            setattr(self.failedChangeJsonFileState, f"_{attrName}", goodValue)
            assert self.failedChangeJsonFileState.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedChangeJsonFileState.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedChangeJsonFileState.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedChangeJsonFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeJsonFileState
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.failedChangeJsonFileState.to_dict()
        checksum = self.failedChangeJsonFileState.checksum

        assert self.failedChangeJsonFileState.update("not_a_dict") == False
        assert self.failedChangeJsonFileState.update({"unknownKey": 1}) == False
        assert self.failedChangeJsonFileState.from_dict("not_a_dict") == False
        assert self.failedChangeJsonFileState.from_dict({"targetJsonIsValid": False}) == False
        assert self.failedChangeJsonFileState.checksum == checksum

        with mock.patch.object(FailedChangeFileState, "to_dict", return_value=False):
            assert self.failedChangeJsonFileState.to_dict() == {}
        with mock.patch.object(FailedChangeFileState, "from_dict", return_value=False):
            assert self.failedChangeJsonFileState.from_dict(data) == False
        with mock.patch.object(FailedChangeFileState, "check_attributes_conformity", return_value=False):
            assert self.failedChangeJsonFileState.check_attributes_conformity() == False

        self.failedChangeJsonFileState.lock()
        assert self.failedChangeJsonFileState.update({"targetJsonIsValid": False}) == False
        assert self.failedChangeJsonFileState.from_dict(data) == False
