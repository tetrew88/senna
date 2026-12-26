"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileStateEvent import *

class Test_jsonConfigFileStateEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileStateEvent

            attribute:
                jsonConfigFileStateEvent: class to test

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
        self.jsonConfigFileStateEvent = JsonConfigFileStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="jsonConfigFileStateEvent",
            event="json config file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileStateEvent",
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
        assert isinstance(self.jsonConfigFileStateEvent, JsonConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileStateEvent, ClassStateEvent)
        assert isinstance(self.jsonConfigFileStateEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileStateEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileStateEvent, Event)
        assert isinstance(self.jsonConfigFileStateEvent, MainClass)
        assert isinstance(self.jsonConfigFileStateEvent, Exception)

        assert self.jsonConfigFileStateEvent.id == 1
        assert self.jsonConfigFileStateEvent.stateName == "isActive"
        assert self.jsonConfigFileStateEvent.oldState == "False"
        assert self.jsonConfigFileStateEvent.newState == "True"
        assert self.jsonConfigFileStateEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileStateEvent.targetFileName == "report.json"
        assert self.jsonConfigFileStateEvent.targetFileSize == 100
        assert self.jsonConfigFileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileStateEvent.targetId == 42
        assert self.jsonConfigFileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileStateEvent.eventType == "jsonConfigFileStateEvent"
        assert self.jsonConfigFileStateEvent.classType == "JsonConfigFileStateEvent"
        assert self.jsonConfigFileStateEvent.className == "JsonConfigFileStateEvent"
        assert self.jsonConfigFileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonConfigFileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonConfigFileStateEvent"
        assert defaultEvent.event == "json config file state event"
        assert defaultEvent.classType == "JsonConfigFileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonConfigFileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileStateEvent.to_dict()
        createdEvent = JsonConfigFileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileStateEvent.to_json()
        createdEvent = JsonConfigFileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileStateEvent)
        assert createdEvent.stateName == self.jsonConfigFileStateEvent.stateName
        assert createdEvent.oldState == self.jsonConfigFileStateEvent.oldState
        assert createdEvent.newState == self.jsonConfigFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileStateEvent.to_bytes()
        createdEvent = JsonConfigFileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileStateEvent)
        assert createdEvent.stateName == self.jsonConfigFileStateEvent.stateName
        assert createdEvent.oldState == self.jsonConfigFileStateEvent.oldState
        assert createdEvent.newState == self.jsonConfigFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.jsonConfigFileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.jsonConfigFileStateEvent.stateName = "readOnly"
        assert self.jsonConfigFileStateEvent.stateName == "readOnly"

        self.jsonConfigFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileStateEvent.stateName = "blocked"
        self.jsonConfigFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.jsonConfigFileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.jsonConfigFileStateEvent.oldState = "1"
        assert self.jsonConfigFileStateEvent.oldState == "1"

        self.jsonConfigFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileStateEvent.oldState = "blocked"
        self.jsonConfigFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileStateEvent.oldState = 123

    def test_newState(self):
        assert self.jsonConfigFileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.jsonConfigFileStateEvent.newState = "3"
        assert self.jsonConfigFileStateEvent.newState == "3"

        self.jsonConfigFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileStateEvent.newState = "blocked"
        self.jsonConfigFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.jsonConfigFileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.jsonConfigFileStateEvent, "_stateName", new=123):
            assert self.jsonConfigFileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.jsonConfigFileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.jsonConfigFileStateEvent, "_oldState", new=123):
            assert self.jsonConfigFileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.jsonConfigFileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.jsonConfigFileStateEvent, "_newState", new=123):
            assert self.jsonConfigFileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileStateEvent.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.jsonConfigFileStateEvent.check_attributes_conformity() == False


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

        assert self.jsonConfigFileStateEvent.update(updateData) == True
        assert self.jsonConfigFileStateEvent.id == 99
        assert self.jsonConfigFileStateEvent.stateName == "classLevel"
        assert self.jsonConfigFileStateEvent.oldState == "1"
        assert self.jsonConfigFileStateEvent.newState == "3"
        assert self.jsonConfigFileStateEvent.targetId == 88

        assert self.jsonConfigFileStateEvent.update(False) == False
        assert self.jsonConfigFileStateEvent.update({"unknownOnly": 123}) == False

        self.jsonConfigFileStateEvent._readOnly = True
        assert self.jsonConfigFileStateEvent.update(updateData) == False
        self.jsonConfigFileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileStateEvent, 'check_conformity', return_value=False):
            assert self.jsonConfigFileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.jsonConfigFileStateEvent.from_dict(data) == True
        assert self.jsonConfigFileStateEvent.stateName == "priority"
        assert self.jsonConfigFileStateEvent.oldState == "0"
        assert self.jsonConfigFileStateEvent.newState == "2"

        assert self.jsonConfigFileStateEvent.from_dict(False) == False
        assert self.jsonConfigFileStateEvent.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileStateEvent._readOnly = True
        assert self.jsonConfigFileStateEvent.from_dict(data) == False
        self.jsonConfigFileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonConfigFileStateEvent, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileStateEvent) == "class not conform"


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

        for setTarget in (self.jsonConfigFileStateEvent.set_target_from_file, self.jsonConfigFileStateEvent.set_target_from_instance):
            self.jsonConfigFileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStateEvent.targetId == 55
            assert self.jsonConfigFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStateEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileStateEvent.targetClassId == 12
            assert self.jsonConfigFileStateEvent.targetClassCode == 0x120
            assert self.jsonConfigFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStateEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileStateEvent.targetId == 55
            assert self.jsonConfigFileStateEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileStateEvent.lock()
        assert self.jsonConfigFileStateEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileStateEvent.update({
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
        assert self.jsonConfigFileStateEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileStateEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileStateEvent.targetFileSize == 88
        assert self.jsonConfigFileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileStateEvent.targetId == 43
        assert self.jsonConfigFileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileStateEvent, attrName, new=badValue):
                assert self.jsonConfigFileStateEvent.check_attributes_conformity() == False
                assert self.jsonConfigFileStateEvent.to_dict() == {}
                assert str(self.jsonConfigFileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileStateEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileStateEvent(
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
            eventType="fileStateEvent_identity",
            event="json config file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of json config file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file state event_identity",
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
                JsonConfigFileStateEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileStateEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileStateEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileStateEvent, FileEvent)
        assert isinstance(self.jsonConfigFileStateEvent, FileStateEvent)
        assert isinstance(self.jsonConfigFileStateEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileStateEvent, JsonFileStateEvent)
        assert isinstance(self.jsonConfigFileStateEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileStateEvent, ConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileStateEvent, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileStateEvent.set_target_from_file, self.jsonConfigFileStateEvent.set_target_from_instance):
            self.jsonConfigFileStateEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStateEvent.targetJsonIsValid == True
            assert self.jsonConfigFileStateEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileStateEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileStateEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileStateEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileStateEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileStateEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileStateEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileStateEvent, attrName)
            assert getattr(self.jsonConfigFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileStateEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileStateEvent.to_dict() == {}
            assert str(self.jsonConfigFileStateEvent) == "class not conform"

            setattr(self.jsonConfigFileStateEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileStateEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileStateEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileStateEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileStateEvent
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

        for setTarget in (self.jsonConfigFileStateEvent.set_target_from_file, self.jsonConfigFileStateEvent.set_target_from_instance):
            self.jsonConfigFileStateEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStateEvent.targetConfigIsValid == True
            assert self.jsonConfigFileStateEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileStateEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileStateEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileStateEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileStateEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileStateEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileStateEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileStateEvent, attrName)
            assert getattr(self.jsonConfigFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileStateEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileStateEvent.to_dict() == {}
            assert str(self.jsonConfigFileStateEvent) == "class not conform"

            setattr(self.jsonConfigFileStateEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileStateEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileStateEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileStateEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileStateEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileStateEvent.to_dict()
        checksum = self.jsonConfigFileStateEvent.checksum

        assert self.jsonConfigFileStateEvent.update("not_a_dict") == False
        assert self.jsonConfigFileStateEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileStateEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileStateEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileStateEvent.checksum == checksum

        with mock.patch.object(JsonFileStateEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileStateEvent.to_dict() == {}
        with mock.patch.object(JsonFileStateEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileStateEvent.from_dict(data) == False
        with mock.patch.object(JsonFileStateEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileStateEvent.check_attributes_conformity() == False

        self.jsonConfigFileStateEvent.lock()
        assert self.jsonConfigFileStateEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileStateEvent.from_dict(data) == False