"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolStateEvent import *

class Test_toolStateEvent_u(unittest.TestCase):
    """
        testing class of the ToolStateEvent

            attribute:
                toolStateEvent: class to test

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

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolStateEvent = ToolStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system scanner",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="toolStateEvent",
            event="tool state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolStateEvent, ToolStateEvent)
        assert isinstance(self.toolStateEvent, ClassStateEvent)
        assert isinstance(self.toolStateEvent, ToolEvent)
        assert isinstance(self.toolStateEvent, ClassEvent)
        assert isinstance(self.toolStateEvent, Event)
        assert isinstance(self.toolStateEvent, MainClass)
        assert isinstance(self.toolStateEvent, Exception)

        assert self.toolStateEvent.id == 1
        assert self.toolStateEvent.stateName == "isActive"
        assert self.toolStateEvent.oldState == "False"
        assert self.toolStateEvent.newState == "True"
        assert self.toolStateEvent.targetToolId == 100
        assert self.toolStateEvent.targetToolType == "systemTool"
        assert self.toolStateEvent.targetToolName == "system scanner"
        assert self.toolStateEvent.targetToolVersion == "2.0.1"
        assert self.toolStateEvent.targetId == 42
        assert self.toolStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.toolStateEvent.eventType == "toolStateEvent"
        assert self.toolStateEvent.classType == "ToolStateEvent"
        assert self.toolStateEvent.className == "ToolStateEvent"
        assert self.toolStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ToolStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "toolStateEvent"
        assert defaultEvent.event == "tool state event"
        assert defaultEvent.classType == "ToolStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ToolStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(ToolEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ToolStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            ToolStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            ToolStateEvent(newState=123)
        with self.assertRaises(TypeError):
            ToolStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolStateEvent.to_dict()
        createdEvent = ToolStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolStateEvent.to_json()
        createdEvent = ToolStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.stateName == self.toolStateEvent.stateName
        assert createdEvent.oldState == self.toolStateEvent.oldState
        assert createdEvent.newState == self.toolStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolStateEvent.to_bytes()
        createdEvent = ToolStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.stateName == self.toolStateEvent.stateName
        assert createdEvent.oldState == self.toolStateEvent.oldState
        assert createdEvent.newState == self.toolStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.toolStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.toolStateEvent.stateName = "readOnly"
        assert self.toolStateEvent.stateName == "readOnly"

        self.toolStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolStateEvent.stateName = "blocked"
        self.toolStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolStateEvent.stateName = 123

    def test_oldState(self):
        assert self.toolStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.toolStateEvent.oldState = "1"
        assert self.toolStateEvent.oldState == "1"

        self.toolStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolStateEvent.oldState = "blocked"
        self.toolStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolStateEvent.oldState = 123

    def test_newState(self):
        assert self.toolStateEvent.newState == "True"

    def test_newState_setter(self):
        self.toolStateEvent.newState = "3"
        assert self.toolStateEvent.newState == "3"

        self.toolStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolStateEvent.newState = "blocked"
        self.toolStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.toolStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.toolStateEvent, "_stateName", new=123):
            assert self.toolStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.toolStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.toolStateEvent, "_oldState", new=123):
            assert self.toolStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.toolStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.toolStateEvent, "_newState", new=123):
            assert self.toolStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolStateEvent.check_attributes_conformity() == False

        with patch.object(self.toolStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.toolStateEvent.check_attributes_conformity() == False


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

        assert self.toolStateEvent.update(updateData) == True
        assert self.toolStateEvent.id == 99
        assert self.toolStateEvent.stateName == "classLevel"
        assert self.toolStateEvent.oldState == "1"
        assert self.toolStateEvent.newState == "3"
        assert self.toolStateEvent.targetId == 88

        assert self.toolStateEvent.update(False) == False
        assert self.toolStateEvent.update({"unknownOnly": 123}) == False

        self.toolStateEvent._readOnly = True
        assert self.toolStateEvent.update(updateData) == False
        self.toolStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.toolStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.toolStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolStateEvent, 'check_conformity', return_value=False):
            assert self.toolStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.toolStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.toolStateEvent.from_dict(data) == True
        assert self.toolStateEvent.stateName == "priority"
        assert self.toolStateEvent.oldState == "0"
        assert self.toolStateEvent.newState == "2"

        assert self.toolStateEvent.from_dict(False) == False
        assert self.toolStateEvent.from_dict({"bad": "dict"}) == False

        self.toolStateEvent._readOnly = True
        assert self.toolStateEvent.from_dict(data) == False
        self.toolStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.toolStateEvent, 'check_conformity', return_value=False):
            assert str(self.toolStateEvent) == "class not conform"


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = Tool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.toolStateEvent.set_target_from_tool, self.toolStateEvent.set_target_from_instance):
            self.toolStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolStateEvent.targetId == 55
            assert self.toolStateEvent.targetClassUuid == sourceTool.uuid
            assert self.toolStateEvent.targetClassName == "CustomTool"
            assert self.toolStateEvent.targetClassId == 12
            assert self.toolStateEvent.targetClassCode == 0x120
            assert self.toolStateEvent.targetToolId == 77
            assert self.toolStateEvent.targetToolType == "customTool"
            assert self.toolStateEvent.targetToolName == "custom scanner"
            assert self.toolStateEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolStateEvent.targetId == 55
            assert self.toolStateEvent.targetToolId == 77

        self.toolStateEvent.lock()
        assert self.toolStateEvent.set_target_from_tool(sourceTool) == False
        assert self.toolStateEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolStateEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolStateEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolStateEvent.targetToolId == 88
        assert self.toolStateEvent.targetToolType == "updatedTool"
        assert self.toolStateEvent.targetToolName == "updated name"
        assert self.toolStateEvent.targetToolVersion == "2.0.4"
        assert self.toolStateEvent.targetId == 43
        assert self.toolStateEvent.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolStateEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolStateEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolStateEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolStateEvent(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolStateEvent, attrName, new=badValue):
                assert self.toolStateEvent.check_attributes_conformity() == False
                assert self.toolStateEvent.to_dict() == {}
                assert str(self.toolStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolStateEvent.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolStateEvent)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="toolStateEvent_identity",
            event="tool state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolStateEvent_identity",
            description="instance of tool state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool state event_identity",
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
                ToolStateEvent.__init_from_dict__(instance.to_dict()),
                ToolStateEvent.__init_from_json__(instance.to_json()),
                ToolStateEvent.__init_from_bytes__(instance.to_bytes())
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
