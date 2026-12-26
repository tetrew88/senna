"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.systemToolEvents.ramToolEvents.ramToolEvent import *

class Test_ramToolEvent_u(unittest.TestCase):
    """
        testing class of the RamToolEvent

            attribute:
                ramToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    ramValue
                    ramAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_ramValue_conformity
                        check_ramAction_conformity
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
        self.ramToolEvent = RamToolEvent(
            id=1,
            ramValue="available memory",
            ramAction="read",
            targetToolId=100,
            targetToolType="ramTool",
            targetToolName="ram manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="ramToolEvent",
            event="ram tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="RamToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="RamToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["ramToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.ramToolEvent, RamToolEvent)
        assert isinstance(self.ramToolEvent, ToolEvent)
        assert isinstance(self.ramToolEvent, ClassEvent)
        assert isinstance(self.ramToolEvent, Event)
        assert isinstance(self.ramToolEvent, MainClass)
        assert isinstance(self.ramToolEvent, Exception)

        assert self.ramToolEvent.id == 1
        assert self.ramToolEvent.ramValue == "available memory"
        assert self.ramToolEvent.ramAction == "read"
        assert self.ramToolEvent.targetToolId == 100
        assert self.ramToolEvent.targetToolType == "ramTool"
        assert self.ramToolEvent.targetToolName == "ram manager"
        assert self.ramToolEvent.targetToolVersion == "2.0.1"
        assert self.ramToolEvent.targetId == 42
        assert self.ramToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramToolEvent.eventType == "ramToolEvent"
        assert self.ramToolEvent.event == "ram tool event"
        assert self.ramToolEvent.classType == "RamToolEvent"
        assert self.ramToolEvent.className == "RamToolEvent"
        assert self.ramToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = RamToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.ramValue == ""
        assert defaultEvt.ramAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "ramToolEvent"
        assert defaultEvt.event == "ram tool event"
        assert defaultEvt.classType == "RamToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(RamToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            RamToolEvent(ramValue=123)
        with self.assertRaises(TypeError):
            RamToolEvent(ramAction=123)
        with self.assertRaises(TypeError):
            RamToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.ramToolEvent.to_dict()
        createdEvent = RamToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, RamToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.ramValue == "available memory"
        assert createdEvent.ramAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            RamToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamToolEvent.__init_from_dict__({"ramValue": "available memory"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.ramToolEvent.to_json()
        createdEvent = RamToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, RamToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.ramValue == "available memory"
        assert createdEvent.ramAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            RamToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamToolEvent.__init_from_json__(json.dumps({"ramValue": "available memory"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.ramToolEvent.to_bytes()
        createdEvent = RamToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, RamToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.ramValue == "available memory"
        assert createdEvent.ramAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            RamToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamToolEvent.__init_from_bytes__(json.dumps({"ramValue": "available memory"}).encode(BYTES_ENCODING))


    ###properties###
    def test_ramValue(self):
        assert self.ramToolEvent.ramValue == "available memory"

    def test_ramValue_setter(self):
        self.ramToolEvent.ramValue = "updated"
        assert self.ramToolEvent.ramValue == "updated"

        self.ramToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.ramToolEvent.ramValue = "blocked"
        self.ramToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.ramToolEvent.ramValue = 123

    def test_ramAction(self):
        assert self.ramToolEvent.ramAction == "read"

    def test_ramAction_setter(self):
        self.ramToolEvent.ramAction = "updated"
        assert self.ramToolEvent.ramAction == "updated"

        self.ramToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.ramToolEvent.ramAction = "blocked"
        self.ramToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.ramToolEvent.ramAction = 123

    ###methods###
    """check methods"""
    def test_check_ramValue_conformity(self):
        assert self.ramToolEvent.check_ramValue_conformity() == True
        with mock.patch.object(self.ramToolEvent, "_ramValue", new=123):
            assert self.ramToolEvent.check_ramValue_conformity() == False
            assert self.ramToolEvent.check_attributes_conformity() == False
            assert self.ramToolEvent.to_dict() == {}
            assert str(self.ramToolEvent) == "class not conform"

    def test_check_ramAction_conformity(self):
        assert self.ramToolEvent.check_ramAction_conformity() == True
        with mock.patch.object(self.ramToolEvent, "_ramAction", new=123):
            assert self.ramToolEvent.check_ramAction_conformity() == False
            assert self.ramToolEvent.check_attributes_conformity() == False
            assert self.ramToolEvent.to_dict() == {}
            assert str(self.ramToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.ramToolEvent.check_attributes_conformity() == True

        with patch.object(ToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.ramToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "ramValue": "updated_ramValue",
            "ramAction": "updated_ramAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.ramToolEvent.update(updateData) == True
        assert self.ramToolEvent.id == 99
        assert self.ramToolEvent.ramValue == "updated_ramValue"
        assert self.ramToolEvent.ramAction == "updated_ramAction"
        assert self.ramToolEvent.targetId == 88

        assert self.ramToolEvent.update(False) == False
        assert self.ramToolEvent.update({"unknownOnly": 123}) == False

        self.ramToolEvent._readOnly = True
        assert self.ramToolEvent.update(updateData) == False
        self.ramToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.ramToolEvent.to_dict()
        assert data["ramValue"] == "available memory"
        assert data["ramAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.ramToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.ramToolEvent.to_dict()
        data["ramValue"] = "loaded_ramValue"
        data["ramAction"] = "loaded_ramAction"
        assert self.ramToolEvent.from_dict(data) == True
        assert self.ramToolEvent.ramValue == "loaded_ramValue"
        assert self.ramToolEvent.ramAction == "loaded_ramAction"

        assert self.ramToolEvent.from_dict(False) == False
        assert self.ramToolEvent.from_dict({"bad": "dict"}) == False

        self.ramToolEvent._readOnly = True
        assert self.ramToolEvent.from_dict(data) == False
        self.ramToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.ramToolEvent)
        assert "id: 1" in strOutput
        assert "ramValue: available memory" in strOutput
        assert "ramAction: read" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = RamTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.ramToolEvent.set_target_from_tool, self.ramToolEvent.set_target_from_instance):
            self.ramToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.ramToolEvent.targetId == 55
            assert self.ramToolEvent.targetClassUuid == sourceTool.uuid
            assert self.ramToolEvent.targetClassName == "CustomTool"
            assert self.ramToolEvent.targetClassId == 12
            assert self.ramToolEvent.targetClassCode == 0x120
            assert self.ramToolEvent.targetToolId == 77
            assert self.ramToolEvent.targetToolType == "customTool"
            assert self.ramToolEvent.targetToolName == "custom scanner"
            assert self.ramToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.ramToolEvent.targetId == 55
            assert self.ramToolEvent.targetToolId == 77

        self.ramToolEvent.lock()
        assert self.ramToolEvent.set_target_from_tool(sourceTool) == False
        assert self.ramToolEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.ramToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "ramTool"
        assert data["targetToolName"] == "ram manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = RamToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "ramTool"
        assert rebuilt.targetToolName == "ram manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.ramToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.ramToolEvent.targetToolId == 88
        assert self.ramToolEvent.targetToolType == "updatedTool"
        assert self.ramToolEvent.targetToolName == "updated name"
        assert self.ramToolEvent.targetToolVersion == "2.0.4"
        assert self.ramToolEvent.targetId == 43
        assert self.ramToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return RamToolEvent(
            ramValue="_identity",
            ramAction="_identity",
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
            eventType="ramToolEvent_identity",
            event="ram tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="RamToolEvent_identity",
            description="instance of ram tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="RamToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a ram tool event_identity",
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
                RamToolEvent.__init_from_dict__(instance.to_dict()),
                RamToolEvent.__init_from_json__(instance.to_json()),
                RamToolEvent.__init_from_bytes__(instance.to_bytes())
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
