"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolCreated import *

class Test_toolCreated_u(unittest.TestCase):
    """
        testing class of the ToolCreated

            attribute:
                toolCreated: class to test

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
        self.toolCreated = ToolCreated(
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
            eventType="toolCreated",
            event="tool created",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolCreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolCreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolCreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolCreated, ToolCreated)
        assert isinstance(self.toolCreated, ToolLifeCycleEvent)
        assert isinstance(self.toolCreated, ClassLifeCycleEvent)
        assert isinstance(self.toolCreated, ToolEvent)
        assert isinstance(self.toolCreated, ClassEvent)
        assert isinstance(self.toolCreated, Event)
        assert isinstance(self.toolCreated, MainClass)
        assert isinstance(self.toolCreated, Exception)

        assert self.toolCreated.id == 1
        assert self.toolCreated.targetToolId == 100
        assert self.toolCreated.targetToolType == "systemTool"
        assert self.toolCreated.targetToolName == "system scanner"
        assert self.toolCreated.targetToolVersion == "2.0.1"
        assert self.toolCreated.targetId == 42
        assert self.toolCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.toolCreated.targetClassName == "TestTargetTool"
        assert self.toolCreated.targetClassId == 10
        assert self.toolCreated.targetClassCode == 0x100
        assert self.toolCreated.eventType == "toolCreated"
        assert self.toolCreated.event == "tool created"
        assert self.toolCreated.classType == "ToolCreated"
        assert self.toolCreated.className == "ToolCreated"
        assert self.toolCreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolCreated = ToolCreated(readOnly=False)
        assert defaultToolCreated.id == 0
        assert defaultToolCreated.targetId == 0
        assert defaultToolCreated.targetClassUuid == ""
        assert defaultToolCreated.eventType == "toolLifeCycleEvent"
        assert defaultToolCreated.event == "tool created"
        assert defaultToolCreated.classType == "ToolCreated"
        assert defaultToolCreated.className == "ToolCreated"
        assert defaultToolCreated.isConform == True

        with self.assertRaises(ToolCreated):
            raise defaultToolCreated
        with self.assertRaises(ToolLifeCycleEvent):
            raise defaultToolCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultToolCreated
        with self.assertRaises(ToolEvent):
            raise defaultToolCreated
        with self.assertRaises(ClassEvent):
            raise defaultToolCreated
        with self.assertRaises(Event):
            raise defaultToolCreated

        with self.assertRaises(TypeError):
            ToolCreated(id="bad_int")
        with self.assertRaises(TypeError):
            ToolCreated(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolCreated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolCreated.to_dict()
        createdEvent = ToolCreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolCreated)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "toolCreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolCreated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolCreated.to_json()
        createdEvent = ToolCreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolCreated)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolCreated.id
        assert createdEvent.targetId == self.toolCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolCreated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolCreated.to_bytes()
        createdEvent = ToolCreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolCreated)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolCreated.id
        assert createdEvent.targetId == self.toolCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolCreated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolCreated.set_target_from_tool, self.toolCreated.set_target_from_instance):
            self.toolCreated.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolCreated.targetId == 55
            assert self.toolCreated.targetClassUuid == sourceTool.uuid
            assert self.toolCreated.targetClassName == "CustomTool"
            assert self.toolCreated.targetClassId == 12
            assert self.toolCreated.targetClassCode == 0x120
            assert self.toolCreated.targetToolId == 77
            assert self.toolCreated.targetToolType == "customTool"
            assert self.toolCreated.targetToolName == "custom scanner"
            assert self.toolCreated.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolCreated.targetId == 55
            assert self.toolCreated.targetToolId == 77

        self.toolCreated.lock()
        assert self.toolCreated.set_target_from_tool(sourceTool) == False
        assert self.toolCreated.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolCreated.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolCreated.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolCreated.targetToolId == 88
        assert self.toolCreated.targetToolType == "updatedTool"
        assert self.toolCreated.targetToolName == "updated name"
        assert self.toolCreated.targetToolVersion == "2.0.4"
        assert self.toolCreated.targetId == 43
        assert self.toolCreated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolCreated(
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
            event="tool created_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolCreated_identity",
            description="instance of tool created event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolCreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool created event_identity",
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
                ToolCreated.__init_from_dict__(instance.to_dict()),
                ToolCreated.__init_from_json__(instance.to_json()),
                ToolCreated.__init_from_bytes__(instance.to_bytes())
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
