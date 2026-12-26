"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.timeToolEvents.timeToolEvent import *

class Test_timeToolEvent_u(unittest.TestCase):
    """
        testing class of the TimeToolEvent

            attribute:
                timeToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    timeValue
                    timeAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_timeValue_conformity
                        check_timeAction_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.timeToolEvent = TimeToolEvent(
            id=1,
            timeValue="2026-12-26T14:30:00",
            timeAction="convert",
            targetToolId=100,
            targetToolType="timeTool",
            targetToolName="time manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="timeToolEvent",
            event="time tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="TimeToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="TimeToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["timeToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.timeToolEvent, TimeToolEvent)
        assert isinstance(self.timeToolEvent, ToolEvent)
        assert isinstance(self.timeToolEvent, ClassEvent)
        assert isinstance(self.timeToolEvent, Event)
        assert isinstance(self.timeToolEvent, MainClass)
        assert isinstance(self.timeToolEvent, Exception)

        assert self.timeToolEvent.id == 1
        assert self.timeToolEvent.timeValue == "2026-12-26T14:30:00"
        assert self.timeToolEvent.timeAction == "convert"
        assert self.timeToolEvent.targetToolId == 100
        assert self.timeToolEvent.targetToolType == "timeTool"
        assert self.timeToolEvent.targetToolName == "time manager"
        assert self.timeToolEvent.targetToolVersion == "2.0.1"
        assert self.timeToolEvent.targetId == 42
        assert self.timeToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.timeToolEvent.eventType == "timeToolEvent"
        assert self.timeToolEvent.event == "time tool event"
        assert self.timeToolEvent.classType == "TimeToolEvent"
        assert self.timeToolEvent.className == "TimeToolEvent"
        assert self.timeToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = TimeToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.timeValue == ""
        assert defaultEvt.timeAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "timeToolEvent"
        assert defaultEvt.event == "time tool event"
        assert defaultEvt.classType == "TimeToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(TimeToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            TimeToolEvent(timeValue=123)
        with self.assertRaises(TypeError):
            TimeToolEvent(timeAction=123)
        with self.assertRaises(TypeError):
            TimeToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.timeToolEvent.to_dict()
        createdEvent = TimeToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, TimeToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.timeValue == "2026-12-26T14:30:00"
        assert createdEvent.timeAction == "convert"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            TimeToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            TimeToolEvent.__init_from_dict__({"timeValue": "2026-12-26T14:30:00"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.timeToolEvent.to_json()
        createdEvent = TimeToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, TimeToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.timeValue == "2026-12-26T14:30:00"
        assert createdEvent.timeAction == "convert"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            TimeToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            TimeToolEvent.__init_from_json__(json.dumps({"timeValue": "2026-12-26T14:30:00"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.timeToolEvent.to_bytes()
        createdEvent = TimeToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, TimeToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.timeValue == "2026-12-26T14:30:00"
        assert createdEvent.timeAction == "convert"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            TimeToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            TimeToolEvent.__init_from_bytes__(json.dumps({"timeValue": "2026-12-26T14:30:00"}).encode(BYTES_ENCODING))


    ###properties###
    def test_timeValue(self):
        assert self.timeToolEvent.timeValue == "2026-12-26T14:30:00"

    def test_timeValue_setter(self):
        self.timeToolEvent.timeValue = "updated"
        assert self.timeToolEvent.timeValue == "updated"

        self.timeToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.timeToolEvent.timeValue = "blocked"
        self.timeToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.timeToolEvent.timeValue = 123

    def test_timeAction(self):
        assert self.timeToolEvent.timeAction == "convert"

    def test_timeAction_setter(self):
        self.timeToolEvent.timeAction = "updated"
        assert self.timeToolEvent.timeAction == "updated"

        self.timeToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.timeToolEvent.timeAction = "blocked"
        self.timeToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.timeToolEvent.timeAction = 123

    ###methods###
    """check methods"""
    def test_check_timeValue_conformity(self):
        assert self.timeToolEvent.check_timeValue_conformity() == True
        with mock.patch.object(self.timeToolEvent, "_timeValue", new=123):
            assert self.timeToolEvent.check_timeValue_conformity() == False
            assert self.timeToolEvent.check_attributes_conformity() == False
            assert self.timeToolEvent.to_dict() == {}
            assert str(self.timeToolEvent) == "class not conform"

    def test_check_timeAction_conformity(self):
        assert self.timeToolEvent.check_timeAction_conformity() == True
        with mock.patch.object(self.timeToolEvent, "_timeAction", new=123):
            assert self.timeToolEvent.check_timeAction_conformity() == False
            assert self.timeToolEvent.check_attributes_conformity() == False
            assert self.timeToolEvent.to_dict() == {}
            assert str(self.timeToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.timeToolEvent.check_attributes_conformity() == True

        with patch.object(ToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.timeToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "timeValue": "updated_timeValue",
            "timeAction": "updated_timeAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.timeToolEvent.update(updateData) == True
        assert self.timeToolEvent.id == 99
        assert self.timeToolEvent.timeValue == "updated_timeValue"
        assert self.timeToolEvent.timeAction == "updated_timeAction"
        assert self.timeToolEvent.targetId == 88

        assert self.timeToolEvent.update(False) == False
        assert self.timeToolEvent.update({"unknownOnly": 123}) == False

        self.timeToolEvent._readOnly = True
        assert self.timeToolEvent.update(updateData) == False
        self.timeToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.timeToolEvent.to_dict()
        assert data["timeValue"] == "2026-12-26T14:30:00"
        assert data["timeAction"] == "convert"
        assert "checksum" in data
        assert "checksum" not in self.timeToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.timeToolEvent.to_dict()
        data["timeValue"] = "loaded_timeValue"
        data["timeAction"] = "loaded_timeAction"
        assert self.timeToolEvent.from_dict(data) == True
        assert self.timeToolEvent.timeValue == "loaded_timeValue"
        assert self.timeToolEvent.timeAction == "loaded_timeAction"

        assert self.timeToolEvent.from_dict(False) == False
        assert self.timeToolEvent.from_dict({"bad": "dict"}) == False

        self.timeToolEvent._readOnly = True
        assert self.timeToolEvent.from_dict(data) == False
        self.timeToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.timeToolEvent)
        assert "id: 1" in strOutput
        assert "timeValue: 2026-12-26T14:30:00" in strOutput
        assert "timeAction: convert" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = TimeTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.timeToolEvent.set_target_from_tool, self.timeToolEvent.set_target_from_instance):
            self.timeToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.timeToolEvent.targetId == 55
            assert self.timeToolEvent.targetClassUuid == sourceTool.uuid
            assert self.timeToolEvent.targetClassName == "CustomTool"
            assert self.timeToolEvent.targetClassId == 12
            assert self.timeToolEvent.targetClassCode == 0x120
            assert self.timeToolEvent.targetToolId == 77
            assert self.timeToolEvent.targetToolType == "customTool"
            assert self.timeToolEvent.targetToolName == "custom scanner"
            assert self.timeToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.timeToolEvent.targetId == 55
            assert self.timeToolEvent.targetToolId == 77

        self.timeToolEvent.lock()
        assert self.timeToolEvent.set_target_from_tool(sourceTool) == False
        assert self.timeToolEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.timeToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "timeTool"
        assert data["targetToolName"] == "time manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = TimeToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "timeTool"
        assert rebuilt.targetToolName == "time manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.timeToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.timeToolEvent.targetToolId == 88
        assert self.timeToolEvent.targetToolType == "updatedTool"
        assert self.timeToolEvent.targetToolName == "updated name"
        assert self.timeToolEvent.targetToolVersion == "2.0.4"
        assert self.timeToolEvent.targetId == 43
        assert self.timeToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return TimeToolEvent(
            timeValue="_identity",
            timeAction="_identity",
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
            eventType="timeToolEvent_identity",
            event="time tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="TimeToolEvent_identity",
            description="instance of time tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="TimeToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a time tool event_identity",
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
                TimeToolEvent.__init_from_dict__(instance.to_dict()),
                TimeToolEvent.__init_from_json__(instance.to_json()),
                TimeToolEvent.__init_from_bytes__(instance.to_bytes())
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
