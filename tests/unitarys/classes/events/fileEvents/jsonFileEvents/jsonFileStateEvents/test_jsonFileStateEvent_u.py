"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileStateEvent import *

class Test_jsonFileStateEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileStateEvent

            attribute:
                jsonFileStateEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stateName
                    oldState
                    newState

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stateName_conformity
                        check_oldState_conformity
                        check_newState_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileStateEvent = JsonFileStateEvent(
            id=1,
            stateName="isActive",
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
            eventType="jsonFileStateEvent",
            event="json file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileStateEvent, JsonFileStateEvent)
        assert isinstance(self.jsonFileStateEvent, ClassStateEvent)
        assert isinstance(self.jsonFileStateEvent, JsonFileEvent)
        assert isinstance(self.jsonFileStateEvent, ClassEvent)
        assert isinstance(self.jsonFileStateEvent, Event)
        assert isinstance(self.jsonFileStateEvent, MainClass)
        assert isinstance(self.jsonFileStateEvent, Exception)

        assert self.jsonFileStateEvent.id == 1
        assert self.jsonFileStateEvent.stateName == "isActive"
        assert self.jsonFileStateEvent.oldState == "False"
        assert self.jsonFileStateEvent.newState == "True"
        assert self.jsonFileStateEvent.targetFilePath == "data/report.json"
        assert self.jsonFileStateEvent.targetFileName == "report.json"
        assert self.jsonFileStateEvent.targetFileSize == 100
        assert self.jsonFileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileStateEvent.targetId == 42
        assert self.jsonFileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileStateEvent.eventType == "jsonFileStateEvent"
        assert self.jsonFileStateEvent.classType == "JsonFileStateEvent"
        assert self.jsonFileStateEvent.className == "JsonFileStateEvent"
        assert self.jsonFileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonFileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonFileStateEvent"
        assert defaultEvent.event == "json file state event"
        assert defaultEvent.classType == "JsonFileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonFileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(JsonFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonFileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            JsonFileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileStateEvent.to_dict()
        createdEvent = JsonFileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileStateEvent.to_json()
        createdEvent = JsonFileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileStateEvent)
        assert createdEvent.stateName == self.jsonFileStateEvent.stateName
        assert createdEvent.oldState == self.jsonFileStateEvent.oldState
        assert createdEvent.newState == self.jsonFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileStateEvent.to_bytes()
        createdEvent = JsonFileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileStateEvent)
        assert createdEvent.stateName == self.jsonFileStateEvent.stateName
        assert createdEvent.oldState == self.jsonFileStateEvent.oldState
        assert createdEvent.newState == self.jsonFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.jsonFileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.jsonFileStateEvent.stateName = "readOnly"
        assert self.jsonFileStateEvent.stateName == "readOnly"

        self.jsonFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileStateEvent.stateName = "blocked"
        self.jsonFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.jsonFileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.jsonFileStateEvent.oldState = "1"
        assert self.jsonFileStateEvent.oldState == "1"

        self.jsonFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileStateEvent.oldState = "blocked"
        self.jsonFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileStateEvent.oldState = 123

    def test_newState(self):
        assert self.jsonFileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.jsonFileStateEvent.newState = "3"
        assert self.jsonFileStateEvent.newState == "3"

        self.jsonFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileStateEvent.newState = "blocked"
        self.jsonFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.jsonFileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.jsonFileStateEvent, "_stateName", new=123):
            assert self.jsonFileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.jsonFileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.jsonFileStateEvent, "_oldState", new=123):
            assert self.jsonFileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.jsonFileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.jsonFileStateEvent, "_newState", new=123):
            assert self.jsonFileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileStateEvent.check_attributes_conformity() == False

        with patch.object(self.jsonFileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.jsonFileStateEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stateName": "classLevel",
            "oldState": "1",
            "newState": "3",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileStateEvent.update(updateData) == True
        assert self.jsonFileStateEvent.id == 99
        assert self.jsonFileStateEvent.stateName == "classLevel"
        assert self.jsonFileStateEvent.oldState == "1"
        assert self.jsonFileStateEvent.newState == "3"
        assert self.jsonFileStateEvent.targetId == 88

        assert self.jsonFileStateEvent.update(False) == False
        assert self.jsonFileStateEvent.update({"unknownOnly": 123}) == False

        self.jsonFileStateEvent._readOnly = True
        assert self.jsonFileStateEvent.update(updateData) == False
        self.jsonFileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonFileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileStateEvent, 'check_conformity', return_value=False):
            assert self.jsonFileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.jsonFileStateEvent.from_dict(data) == True
        assert self.jsonFileStateEvent.stateName == "priority"
        assert self.jsonFileStateEvent.oldState == "0"
        assert self.jsonFileStateEvent.newState == "2"

        assert self.jsonFileStateEvent.from_dict(False) == False
        assert self.jsonFileStateEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileStateEvent._readOnly = True
        assert self.jsonFileStateEvent.from_dict(data) == False
        self.jsonFileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonFileStateEvent, 'check_conformity', return_value=False):
            assert str(self.jsonFileStateEvent) == "class not conform"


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

        for setTarget in (self.jsonFileStateEvent.set_target_from_file, self.jsonFileStateEvent.set_target_from_instance):
            self.jsonFileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStateEvent.targetId == 55
            assert self.jsonFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStateEvent.targetClassName == "CustomFile"
            assert self.jsonFileStateEvent.targetClassId == 12
            assert self.jsonFileStateEvent.targetClassCode == 0x120
            assert self.jsonFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileStateEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileStateEvent.targetId == 55
            assert self.jsonFileStateEvent.targetFileSize == sourceFile.fileSize

        self.jsonFileStateEvent.lock()
        assert self.jsonFileStateEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileStateEvent.update({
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
        assert self.jsonFileStateEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileStateEvent.targetFileName == "updated.json"
        assert self.jsonFileStateEvent.targetFileSize == 88
        assert self.jsonFileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileStateEvent.targetId == 43
        assert self.jsonFileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileStateEvent, attrName, new=badValue):
                assert self.jsonFileStateEvent.check_attributes_conformity() == False
                assert self.jsonFileStateEvent.to_dict() == {}
                assert str(self.jsonFileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileStateEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileStateEvent(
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
            eventType="fileStateEvent_identity",
            event="json file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of json file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file state event_identity",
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
                JsonFileStateEvent.__init_from_dict__(instance.to_dict()),
                JsonFileStateEvent.__init_from_json__(instance.to_json()),
                JsonFileStateEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileStateEvent, FileEvent)
        assert isinstance(self.jsonFileStateEvent, FileStateEvent)
        assert isinstance(self.jsonFileStateEvent, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileStateEvent.set_target_from_file, self.jsonFileStateEvent.set_target_from_instance):
            self.jsonFileStateEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileStateEvent.targetJsonIsValid == True
            assert self.jsonFileStateEvent.targetJsonRootType == "object"
            assert self.jsonFileStateEvent.targetJsonLength == 2

            checksum = self.jsonFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileStateEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileStateEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileStateEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileStateEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileStateEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileStateEvent, attrName, newValue)
            assert getattr(self.jsonFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileStateEvent, attrName, badValue)

            assert getattr(self.jsonFileStateEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileStateEvent, attrName)
            assert getattr(self.jsonFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileStateEvent.check_attributes_conformity() == False
            assert self.jsonFileStateEvent.to_dict() == {}
            assert str(self.jsonFileStateEvent) == "class not conform"

            setattr(self.jsonFileStateEvent, f"_{attrName}", goodValue)
            assert self.jsonFileStateEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileStateEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileStateEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileStateEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileStateEvent.to_dict()
        checksum = self.jsonFileStateEvent.checksum

        assert self.jsonFileStateEvent.update("not_a_dict") == False
        assert self.jsonFileStateEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileStateEvent.from_dict("not_a_dict") == False
        assert self.jsonFileStateEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileStateEvent.checksum == checksum

        with mock.patch.object(FileStateEvent, "to_dict", return_value=False):
            assert self.jsonFileStateEvent.to_dict() == {}
        with mock.patch.object(FileStateEvent, "from_dict", return_value=False):
            assert self.jsonFileStateEvent.from_dict(data) == False
        with mock.patch.object(FileStateEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileStateEvent.check_attributes_conformity() == False

        self.jsonFileStateEvent.lock()
        assert self.jsonFileStateEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileStateEvent.from_dict(data) == False
