"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolDeleted import *

class Test_toolDeleted_u(unittest.TestCase):
    """
        testing class of the ToolDeleted

            attribute:
                toolDeleted: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolDeleted = ToolDeleted(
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
            event="tool deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolDeleted, ToolDeleted)
        assert isinstance(self.toolDeleted, ToolLifeCycleEvent)
        assert isinstance(self.toolDeleted, ClassLifeCycleEvent)
        assert isinstance(self.toolDeleted, ToolEvent)
        assert isinstance(self.toolDeleted, ClassEvent)
        assert isinstance(self.toolDeleted, Event)
        assert isinstance(self.toolDeleted, MainClass)
        assert isinstance(self.toolDeleted, Exception)

        assert self.toolDeleted.id == 1
        assert self.toolDeleted.targetToolId == 100
        assert self.toolDeleted.targetToolType == "systemTool"
        assert self.toolDeleted.targetToolName == "system scanner"
        assert self.toolDeleted.targetToolVersion == "2.0.1"
        assert self.toolDeleted.targetId == 42
        assert self.toolDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.toolDeleted.targetClassName == "TestTargetTool"
        assert self.toolDeleted.targetClassId == 10
        assert self.toolDeleted.targetClassCode == 0x100
        assert self.toolDeleted.eventType == "toolLifeCycleEvent"
        assert self.toolDeleted.event == "tool deleted"
        assert self.toolDeleted.classType == "ToolDeleted"
        assert self.toolDeleted.className == "ToolDeleted"
        assert self.toolDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolDeleted = ToolDeleted(readOnly=False)
        assert defaultToolDeleted.id == 0
        assert defaultToolDeleted.targetId == 0
        assert defaultToolDeleted.targetClassUuid == ""
        assert defaultToolDeleted.eventType == "toolLifeCycleEvent"
        assert defaultToolDeleted.event == "tool deleted"
        assert defaultToolDeleted.classType == "ToolDeleted"
        assert defaultToolDeleted.className == "ToolDeleted"
        assert defaultToolDeleted.isConform == True

        with self.assertRaises(ToolDeleted):
            raise defaultToolDeleted
        with self.assertRaises(ToolLifeCycleEvent):
            raise defaultToolDeleted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultToolDeleted
        with self.assertRaises(ToolEvent):
            raise defaultToolDeleted
        with self.assertRaises(ClassEvent):
            raise defaultToolDeleted
        with self.assertRaises(Event):
            raise defaultToolDeleted

        with self.assertRaises(TypeError):
            ToolDeleted(id="bad_int")
        with self.assertRaises(TypeError):
            ToolDeleted(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolDeleted(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolDeleted.to_dict()
        createdEvent = ToolDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolDeleted)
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
            ToolDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolDeleted.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolDeleted.to_json()
        createdEvent = ToolDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolDeleted)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolDeleted.id
        assert createdEvent.targetId == self.toolDeleted.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolDeleted.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolDeleted.to_bytes()
        createdEvent = ToolDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolDeleted)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolDeleted.id
        assert createdEvent.targetId == self.toolDeleted.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolDeleted.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolDeleted.set_target_from_tool, self.toolDeleted.set_target_from_instance):
            self.toolDeleted.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolDeleted.targetId == 55
            assert self.toolDeleted.targetClassUuid == sourceTool.uuid
            assert self.toolDeleted.targetClassName == "CustomTool"
            assert self.toolDeleted.targetClassId == 12
            assert self.toolDeleted.targetClassCode == 0x120
            assert self.toolDeleted.targetToolId == 77
            assert self.toolDeleted.targetToolType == "customTool"
            assert self.toolDeleted.targetToolName == "custom scanner"
            assert self.toolDeleted.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolDeleted.targetId == 55
            assert self.toolDeleted.targetToolId == 77

        self.toolDeleted.lock()
        assert self.toolDeleted.set_target_from_tool(sourceTool) == False
        assert self.toolDeleted.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolDeleted.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolDeleted.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolDeleted.targetToolId == 88
        assert self.toolDeleted.targetToolType == "updatedTool"
        assert self.toolDeleted.targetToolName == "updated name"
        assert self.toolDeleted.targetToolVersion == "2.0.4"
        assert self.toolDeleted.targetId == 43
        assert self.toolDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolDeleted(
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
            event="tool deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolDeleted_identity",
            description="instance of tool deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool deleted event_identity",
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
                ToolDeleted.__init_from_dict__(instance.to_dict()),
                ToolDeleted.__init_from_json__(instance.to_json()),
                ToolDeleted.__init_from_bytes__(instance.to_bytes())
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
