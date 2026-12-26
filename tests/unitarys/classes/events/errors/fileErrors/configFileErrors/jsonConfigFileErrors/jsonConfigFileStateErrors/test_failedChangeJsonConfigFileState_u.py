"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedChangeJsonConfigFileState import *

class Test_failedChangeJsonConfigFileState_u(unittest.TestCase):
    """
        testing class of the FailedChangeJsonConfigFileState

            attribute:
                failedChangeJsonConfigFileState: class to test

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
        self.failedChangeJsonConfigFileState = FailedChangeJsonConfigFileState(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileStateError",
            event="failed change json config file state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeJsonConfigFileState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeJsonConfigFileState",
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
        assert isinstance(self.failedChangeJsonConfigFileState, FailedChangeJsonConfigFileState)
        assert isinstance(self.failedChangeJsonConfigFileState, FileStateError)
        assert isinstance(self.failedChangeJsonConfigFileState, ClassStateError)
        assert isinstance(self.failedChangeJsonConfigFileState, ClassStateEvent)
        assert isinstance(self.failedChangeJsonConfigFileState, ClassError)
        assert isinstance(self.failedChangeJsonConfigFileState, JsonConfigFileError)
        assert isinstance(self.failedChangeJsonConfigFileState, JsonConfigFileEvent)
        assert isinstance(self.failedChangeJsonConfigFileState, ClassEvent)
        assert isinstance(self.failedChangeJsonConfigFileState, Error)
        assert isinstance(self.failedChangeJsonConfigFileState, Event)
        assert isinstance(self.failedChangeJsonConfigFileState, MainClass)
        assert isinstance(self.failedChangeJsonConfigFileState, Exception)

        assert self.failedChangeJsonConfigFileState.id == 1
        assert self.failedChangeJsonConfigFileState.stateName == "isActive"
        assert self.failedChangeJsonConfigFileState.oldState == "True"
        assert self.failedChangeJsonConfigFileState.newState == "False"
        assert self.failedChangeJsonConfigFileState.targetId == 42
        assert self.failedChangeJsonConfigFileState.eventType == "jsonConfigFileStateError"
        assert self.failedChangeJsonConfigFileState.event == "failed change json config file state"
        assert self.failedChangeJsonConfigFileState.eventCode == 500
        assert self.failedChangeJsonConfigFileState.classType == "FailedChangeJsonConfigFileState"
        assert self.failedChangeJsonConfigFileState.className == "FailedChangeJsonConfigFileState"
        assert self.failedChangeJsonConfigFileState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeJsonConfigFileState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileStateError"
        assert defaultErr.event == "failed change json config file state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeJsonConfigFileState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeJsonConfigFileState):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeJsonConfigFileState.to_dict()
        createdError = FailedChangeJsonConfigFileState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeJsonConfigFileState)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonConfigFileState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeJsonConfigFileState.to_json()
        createdError = FailedChangeJsonConfigFileState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeJsonConfigFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonConfigFileState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeJsonConfigFileState.to_bytes()
        createdError = FailedChangeJsonConfigFileState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeJsonConfigFileState)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "jsonConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeJsonConfigFileState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedChangeJsonConfigFileState.set_target_from_file, self.failedChangeJsonConfigFileState.set_target_from_instance):
            self.failedChangeJsonConfigFileState.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonConfigFileState.targetId == 55
            assert self.failedChangeJsonConfigFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonConfigFileState.targetClassName == "CustomFile"
            assert self.failedChangeJsonConfigFileState.targetClassId == 12
            assert self.failedChangeJsonConfigFileState.targetClassCode == 0x120
            assert self.failedChangeJsonConfigFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonConfigFileState.targetFileName == sourceFile.fileName
            assert self.failedChangeJsonConfigFileState.targetFileSize == sourceFile.fileSize
            assert self.failedChangeJsonConfigFileState.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedChangeJsonConfigFileState.targetId == 55
            assert self.failedChangeJsonConfigFileState.targetFileSize == sourceFile.fileSize

        self.failedChangeJsonConfigFileState.lock()
        assert self.failedChangeJsonConfigFileState.set_target_from_file(sourceFile) == False
        assert self.failedChangeJsonConfigFileState.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedChangeJsonConfigFileState.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedChangeJsonConfigFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedChangeJsonConfigFileState.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedChangeJsonConfigFileState.targetFilePath == "data/updated.json"
        assert self.failedChangeJsonConfigFileState.targetFileName == "updated.json"
        assert self.failedChangeJsonConfigFileState.targetFileSize == 88
        assert self.failedChangeJsonConfigFileState.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedChangeJsonConfigFileState.targetId == 43
        assert self.failedChangeJsonConfigFileState.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeJsonConfigFileState(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="failed change json config file state_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeFileState_identity",
            description="instance of failed change json config file state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeFileState_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change json config file state error_identity",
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
                FailedChangeJsonConfigFileState.__init_from_dict__(instance.to_dict()),
                FailedChangeJsonConfigFileState.__init_from_json__(instance.to_json()),
                FailedChangeJsonConfigFileState.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedChangeJsonConfigFileState, FileEvent)
        assert isinstance(self.failedChangeJsonConfigFileState, FileError)
        assert isinstance(self.failedChangeJsonConfigFileState, FileStateError)
        assert isinstance(self.failedChangeJsonConfigFileState, FailedChangeFileState)
        assert isinstance(self.failedChangeJsonConfigFileState, JsonFileEvent)
        assert isinstance(self.failedChangeJsonConfigFileState, JsonFileError)
        assert isinstance(self.failedChangeJsonConfigFileState, JsonFileStateError)
        assert isinstance(self.failedChangeJsonConfigFileState, FailedChangeJsonFileState)
        assert isinstance(self.failedChangeJsonConfigFileState, ConfigFileEvent)
        assert isinstance(self.failedChangeJsonConfigFileState, ConfigFileError)
        assert isinstance(self.failedChangeJsonConfigFileState, ConfigFileStateError)
        assert isinstance(self.failedChangeJsonConfigFileState, FailedChangeConfigFileState)
        assert isinstance(self.failedChangeJsonConfigFileState, JsonConfigFileEvent)
        assert isinstance(self.failedChangeJsonConfigFileState, JsonConfigFileError)
        assert isinstance(self.failedChangeJsonConfigFileState, JsonConfigFileStateError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedChangeJsonConfigFileState.set_target_from_file, self.failedChangeJsonConfigFileState.set_target_from_instance):
            self.failedChangeJsonConfigFileState.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonConfigFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonConfigFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonConfigFileState.targetJsonIsValid == True
            assert self.failedChangeJsonConfigFileState.targetJsonRootType == "object"
            assert self.failedChangeJsonConfigFileState.targetJsonLength == 2

            checksum = self.failedChangeJsonConfigFileState.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeJsonConfigFileState.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedChangeJsonConfigFileState()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedChangeJsonConfigFileState, attrName, newValue)
            assert getattr(self.failedChangeJsonConfigFileState, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeJsonConfigFileState, attrName, badValue)

            assert getattr(self.failedChangeJsonConfigFileState, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedChangeJsonConfigFileState, attrName)
            assert getattr(self.failedChangeJsonConfigFileState, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeJsonConfigFileState, f"_{attrName}", badValue)
            assert getattr(self.failedChangeJsonConfigFileState, f"check_{attrName}_conformity")() == False
            assert self.failedChangeJsonConfigFileState.check_attributes_conformity() == False
            assert self.failedChangeJsonConfigFileState.to_dict() == {}
            assert str(self.failedChangeJsonConfigFileState) == "class not conform"

            setattr(self.failedChangeJsonConfigFileState, f"_{attrName}", goodValue)
            assert self.failedChangeJsonConfigFileState.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedChangeJsonConfigFileState.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedChangeJsonConfigFileState.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedChangeJsonConfigFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeJsonConfigFileState
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.failedChangeJsonConfigFileState.set_target_from_file, self.failedChangeJsonConfigFileState.set_target_from_instance):
            self.failedChangeJsonConfigFileState.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedChangeJsonConfigFileState.targetClassUuid == sourceFile.uuid
            assert self.failedChangeJsonConfigFileState.targetFilePath == sourceFile.filePath
            assert self.failedChangeJsonConfigFileState.targetConfigIsValid == True
            assert self.failedChangeJsonConfigFileState.targetConfigFormat == "json"
            assert self.failedChangeJsonConfigFileState.targetConfigIsComplete == True

            checksum = self.failedChangeJsonConfigFileState.checksum
            assert setTarget(basicFile) == False
            assert self.failedChangeJsonConfigFileState.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedChangeJsonConfigFileState()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedChangeJsonConfigFileState(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedChangeJsonConfigFileState, attrName, newValue)
            assert getattr(self.failedChangeJsonConfigFileState, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeJsonConfigFileState, attrName, badValue)

            assert getattr(self.failedChangeJsonConfigFileState, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedChangeJsonConfigFileState, attrName)
            assert getattr(self.failedChangeJsonConfigFileState, f"check_{attrName}_conformity")() == True

            setattr(self.failedChangeJsonConfigFileState, f"_{attrName}", badValue)
            assert getattr(self.failedChangeJsonConfigFileState, f"check_{attrName}_conformity")() == False
            assert self.failedChangeJsonConfigFileState.check_attributes_conformity() == False
            assert self.failedChangeJsonConfigFileState.to_dict() == {}
            assert str(self.failedChangeJsonConfigFileState) == "class not conform"

            setattr(self.failedChangeJsonConfigFileState, f"_{attrName}", goodValue)
            assert self.failedChangeJsonConfigFileState.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedChangeJsonConfigFileState.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedChangeJsonConfigFileState.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedChangeJsonConfigFileState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedChangeJsonConfigFileState
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedChangeJsonConfigFileState.to_dict()
        checksum = self.failedChangeJsonConfigFileState.checksum

        assert self.failedChangeJsonConfigFileState.update("not_a_dict") == False
        assert self.failedChangeJsonConfigFileState.update({"unknownKey": 1}) == False
        assert self.failedChangeJsonConfigFileState.from_dict("not_a_dict") == False
        assert self.failedChangeJsonConfigFileState.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedChangeJsonConfigFileState.checksum == checksum

        with mock.patch.object(FailedChangeJsonFileState, "to_dict", return_value=False):
            assert self.failedChangeJsonConfigFileState.to_dict() == {}
        with mock.patch.object(FailedChangeJsonFileState, "from_dict", return_value=False):
            assert self.failedChangeJsonConfigFileState.from_dict(data) == False
        with mock.patch.object(FailedChangeJsonFileState, "check_attributes_conformity", return_value=False):
            assert self.failedChangeJsonConfigFileState.check_attributes_conformity() == False

        self.failedChangeJsonConfigFileState.lock()
        assert self.failedChangeJsonConfigFileState.update({"targetConfigIsValid": False}) == False
        assert self.failedChangeJsonConfigFileState.from_dict(data) == False