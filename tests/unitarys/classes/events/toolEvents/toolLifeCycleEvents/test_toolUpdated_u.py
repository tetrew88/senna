"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolUpdated import *

class Test_toolUpdated_u(unittest.TestCase):
    """
        testing class of the ToolUpdated

            attribute:
                toolUpdated: class to test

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
        self.toolUpdated = ToolUpdated(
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
            event="tool updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolUpdated, ToolUpdated)
        assert isinstance(self.toolUpdated, ToolLifeCycleEvent)
        assert isinstance(self.toolUpdated, ClassLifeCycleEvent)
        assert isinstance(self.toolUpdated, ToolEvent)
        assert isinstance(self.toolUpdated, ClassEvent)
        assert isinstance(self.toolUpdated, Event)
        assert isinstance(self.toolUpdated, MainClass)
        assert isinstance(self.toolUpdated, Exception)

        assert self.toolUpdated.id == 1
        assert self.toolUpdated.targetToolId == 100
        assert self.toolUpdated.targetToolType == "systemTool"
        assert self.toolUpdated.targetToolName == "system scanner"
        assert self.toolUpdated.targetToolVersion == "2.0.1"
        assert self.toolUpdated.targetId == 42
        assert self.toolUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.toolUpdated.targetClassName == "TestTargetTool"
        assert self.toolUpdated.targetClassId == 10
        assert self.toolUpdated.targetClassCode == 0x100
        assert self.toolUpdated.eventType == "toolLifeCycleEvent"
        assert self.toolUpdated.event == "tool updated"
        assert self.toolUpdated.classType == "ToolUpdated"
        assert self.toolUpdated.className == "ToolUpdated"
        assert self.toolUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolUpdated = ToolUpdated(readOnly=False)
        assert defaultToolUpdated.id == 0
        assert defaultToolUpdated.targetId == 0
        assert defaultToolUpdated.targetClassUuid == ""
        assert defaultToolUpdated.eventType == "toolLifeCycleEvent"
        assert defaultToolUpdated.event == "tool updated"
        assert defaultToolUpdated.classType == "ToolUpdated"
        assert defaultToolUpdated.className == "ToolUpdated"
        assert defaultToolUpdated.isConform == True

        with self.assertRaises(ToolUpdated):
            raise defaultToolUpdated
        with self.assertRaises(ToolLifeCycleEvent):
            raise defaultToolUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultToolUpdated
        with self.assertRaises(ToolEvent):
            raise defaultToolUpdated
        with self.assertRaises(ClassEvent):
            raise defaultToolUpdated
        with self.assertRaises(Event):
            raise defaultToolUpdated

        with self.assertRaises(TypeError):
            ToolUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            ToolUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolUpdated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolUpdated.to_dict()
        createdEvent = ToolUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolUpdated)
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
            ToolUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolUpdated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolUpdated.to_json()
        createdEvent = ToolUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolUpdated)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolUpdated.id
        assert createdEvent.targetId == self.toolUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolUpdated.to_bytes()
        createdEvent = ToolUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolUpdated)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolUpdated.id
        assert createdEvent.targetId == self.toolUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolUpdated.set_target_from_tool, self.toolUpdated.set_target_from_instance):
            self.toolUpdated.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolUpdated.targetId == 55
            assert self.toolUpdated.targetClassUuid == sourceTool.uuid
            assert self.toolUpdated.targetClassName == "CustomTool"
            assert self.toolUpdated.targetClassId == 12
            assert self.toolUpdated.targetClassCode == 0x120
            assert self.toolUpdated.targetToolId == 77
            assert self.toolUpdated.targetToolType == "customTool"
            assert self.toolUpdated.targetToolName == "custom scanner"
            assert self.toolUpdated.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolUpdated.targetId == 55
            assert self.toolUpdated.targetToolId == 77

        self.toolUpdated.lock()
        assert self.toolUpdated.set_target_from_tool(sourceTool) == False
        assert self.toolUpdated.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolUpdated.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolUpdated.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolUpdated.targetToolId == 88
        assert self.toolUpdated.targetToolType == "updatedTool"
        assert self.toolUpdated.targetToolName == "updated name"
        assert self.toolUpdated.targetToolVersion == "2.0.4"
        assert self.toolUpdated.targetId == 43
        assert self.toolUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolUpdated(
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
            event="tool updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolUpdated_identity",
            description="instance of tool updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool updated event_identity",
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
                ToolUpdated.__init_from_dict__(instance.to_dict()),
                ToolUpdated.__init_from_json__(instance.to_json()),
                ToolUpdated.__init_from_bytes__(instance.to_bytes())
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
