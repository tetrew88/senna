"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolLifeCycleEvent import *

class Test_toolLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the ToolLifeCycleEvent

            attribute:
                toolLifeCycleEvent: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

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
        self.toolLifeCycleEvent = ToolLifeCycleEvent(
            id=1,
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
            eventType="toolLifeCycleEvent",
            event="tool life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolLifeCycleEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolLifeCycleEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolLifeCycleEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolLifeCycleEvent, ToolLifeCycleEvent)
        assert isinstance(self.toolLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.toolLifeCycleEvent, ToolEvent)
        assert isinstance(self.toolLifeCycleEvent, ClassEvent)
        assert isinstance(self.toolLifeCycleEvent, Event)
        assert isinstance(self.toolLifeCycleEvent, MainClass)
        assert isinstance(self.toolLifeCycleEvent, Exception)

        assert self.toolLifeCycleEvent.id == 1
        assert self.toolLifeCycleEvent.targetToolId == 100
        assert self.toolLifeCycleEvent.targetToolType == "systemTool"
        assert self.toolLifeCycleEvent.targetToolName == "system scanner"
        assert self.toolLifeCycleEvent.targetToolVersion == "2.0.1"
        assert self.toolLifeCycleEvent.targetId == 42
        assert self.toolLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.toolLifeCycleEvent.targetClassName == "TestTargetTool"
        assert self.toolLifeCycleEvent.targetClassId == 10
        assert self.toolLifeCycleEvent.targetClassCode == 0x100
        assert self.toolLifeCycleEvent.eventType == "toolLifeCycleEvent"
        assert self.toolLifeCycleEvent.event == "tool life cycle event"
        assert self.toolLifeCycleEvent.classType == "ToolLifeCycleEvent"
        assert self.toolLifeCycleEvent.className == "ToolLifeCycleEvent"
        assert self.toolLifeCycleEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ToolLifeCycleEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.targetClassUuid == ""
        assert defaultEvent.eventType == "toolLifeCycleEvent"
        assert defaultEvent.event == "tool life cycle event"
        assert defaultEvent.classType == "ToolLifeCycleEvent"
        assert defaultEvent.className == "ToolLifeCycleEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ToolLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ToolEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ToolLifeCycleEvent(id="bad_int")
        with self.assertRaises(TypeError):
            ToolLifeCycleEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolLifeCycleEvent(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolLifeCycleEvent.to_dict()
        createdEvent = ToolLifeCycleEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "toolLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolLifeCycleEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolLifeCycleEvent.to_json()
        createdEvent = ToolLifeCycleEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.toolLifeCycleEvent.id
        assert createdEvent.targetId == self.toolLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolLifeCycleEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolLifeCycleEvent.to_bytes()
        createdEvent = ToolLifeCycleEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.toolLifeCycleEvent.id
        assert createdEvent.targetId == self.toolLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolLifeCycleEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolLifeCycleEvent.set_target_from_tool, self.toolLifeCycleEvent.set_target_from_instance):
            self.toolLifeCycleEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolLifeCycleEvent.targetId == 55
            assert self.toolLifeCycleEvent.targetClassUuid == sourceTool.uuid
            assert self.toolLifeCycleEvent.targetClassName == "CustomTool"
            assert self.toolLifeCycleEvent.targetClassId == 12
            assert self.toolLifeCycleEvent.targetClassCode == 0x120
            assert self.toolLifeCycleEvent.targetToolId == 77
            assert self.toolLifeCycleEvent.targetToolType == "customTool"
            assert self.toolLifeCycleEvent.targetToolName == "custom scanner"
            assert self.toolLifeCycleEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolLifeCycleEvent.targetId == 55
            assert self.toolLifeCycleEvent.targetToolId == 77

        self.toolLifeCycleEvent.lock()
        assert self.toolLifeCycleEvent.set_target_from_tool(sourceTool) == False
        assert self.toolLifeCycleEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolLifeCycleEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolLifeCycleEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolLifeCycleEvent.targetToolId == 88
        assert self.toolLifeCycleEvent.targetToolType == "updatedTool"
        assert self.toolLifeCycleEvent.targetToolName == "updated name"
        assert self.toolLifeCycleEvent.targetToolVersion == "2.0.4"
        assert self.toolLifeCycleEvent.targetId == 43
        assert self.toolLifeCycleEvent.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolLifeCycleEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolLifeCycleEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolLifeCycleEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolLifeCycleEvent(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolLifeCycleEvent, attrName, new=badValue):
                assert self.toolLifeCycleEvent.check_attributes_conformity() == False
                assert self.toolLifeCycleEvent.to_dict() == {}
                assert str(self.toolLifeCycleEvent) == "class not conform"

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolLifeCycleEvent.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolLifeCycleEvent)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolLifeCycleEvent(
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
            eventType="toolLifeCycleEvent_identity",
            event="tool life cycle event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolLifeCycleEvent_identity",
            description="instance of tool life cycle event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolLifeCycleEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool life cycle event_identity",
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
                ToolLifeCycleEvent.__init_from_dict__(instance.to_dict()),
                ToolLifeCycleEvent.__init_from_json__(instance.to_json()),
                ToolLifeCycleEvent.__init_from_bytes__(instance.to_bytes())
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
