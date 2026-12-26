"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolInspected import *

class Test_toolInspected_u(unittest.TestCase):
    """
        testing class of the ToolInspected

            attribute:
                toolInspected: class to test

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
        self.toolInspected = ToolInspected(
            id=1,
            accessorName="debug_console",
            accessType="inspect",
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
            eventType="toolAccessEvent",
            event="tool inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolInspected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolInspected",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolInspected, ToolInspected)
        assert isinstance(self.toolInspected, ToolAccessEvent)
        assert isinstance(self.toolInspected, ClassAccessEvent)
        assert isinstance(self.toolInspected, ToolEvent)
        assert isinstance(self.toolInspected, ClassEvent)
        assert isinstance(self.toolInspected, Event)
        assert isinstance(self.toolInspected, MainClass)
        assert isinstance(self.toolInspected, Exception)

        assert self.toolInspected.id == 1
        assert self.toolInspected.accessorName == "debug_console"
        assert self.toolInspected.accessType == "inspect"
        assert self.toolInspected.targetToolId == 100
        assert self.toolInspected.targetToolType == "systemTool"
        assert self.toolInspected.targetToolName == "system scanner"
        assert self.toolInspected.targetToolVersion == "2.0.1"
        assert self.toolInspected.targetId == 42
        assert self.toolInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.toolInspected.eventType == "toolAccessEvent"
        assert self.toolInspected.event == "tool inspected"
        assert self.toolInspected.classType == "ToolInspected"
        assert self.toolInspected.className == "ToolInspected"
        assert self.toolInspected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolInspected(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "inspect"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolAccessEvent"
        assert defaultEvt.event == "tool inspected"
        assert defaultEvt.classType == "ToolInspected"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolInspected):
            raise defaultEvt
        with self.assertRaises(ToolAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolInspected(accessorName=123)
        with self.assertRaises(TypeError):
            ToolInspected(accessType=123)
        with self.assertRaises(TypeError):
            ToolInspected(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolInspected.to_dict()
        createdEvent = ToolInspected.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolInspected)
        assert isinstance(createdEvent, ToolAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolInspected.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolInspected.to_json()
        createdEvent = ToolInspected.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolInspected)
        assert isinstance(createdEvent, ToolAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolInspected.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolInspected.to_bytes()
        createdEvent = ToolInspected.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolInspected)
        assert isinstance(createdEvent, ToolAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolInspected.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolInspected.set_target_from_tool, self.toolInspected.set_target_from_instance):
            self.toolInspected.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolInspected.targetId == 55
            assert self.toolInspected.targetClassUuid == sourceTool.uuid
            assert self.toolInspected.targetClassName == "CustomTool"
            assert self.toolInspected.targetClassId == 12
            assert self.toolInspected.targetClassCode == 0x120
            assert self.toolInspected.targetToolId == 77
            assert self.toolInspected.targetToolType == "customTool"
            assert self.toolInspected.targetToolName == "custom scanner"
            assert self.toolInspected.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolInspected.targetId == 55
            assert self.toolInspected.targetToolId == 77

        self.toolInspected.lock()
        assert self.toolInspected.set_target_from_tool(sourceTool) == False
        assert self.toolInspected.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolInspected.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolInspected.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolInspected.targetToolId == 88
        assert self.toolInspected.targetToolType == "updatedTool"
        assert self.toolInspected.targetToolName == "updated name"
        assert self.toolInspected.targetToolVersion == "2.0.4"
        assert self.toolInspected.targetId == 43
        assert self.toolInspected.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolInspected(
            accessorName="_identity",
            accessType="inspect_identity",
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
            eventType="toolAccessEvent_identity",
            event="tool inspected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolInspected_identity",
            description="instance of tool inspected event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool inspected event_identity",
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
                ToolInspected.__init_from_dict__(instance.to_dict()),
                ToolInspected.__init_from_json__(instance.to_json()),
                ToolInspected.__init_from_bytes__(instance.to_bytes())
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
