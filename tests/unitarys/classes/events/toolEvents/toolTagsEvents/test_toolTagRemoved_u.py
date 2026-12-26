"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagRemoved import *

class Test_toolTagRemoved_u(unittest.TestCase):
    """
        testing class of the ToolTagRemoved

            attribute:
                toolTagRemoved: class to test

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
        self.toolTagRemoved = ToolTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="toolTagRemoved",
            event="tool tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolTagRemoved, ToolTagRemoved)
        assert isinstance(self.toolTagRemoved, ToolTagsEvent)
        assert isinstance(self.toolTagRemoved, ClassTagsEvent)
        assert isinstance(self.toolTagRemoved, ToolEvent)
        assert isinstance(self.toolTagRemoved, ClassEvent)
        assert isinstance(self.toolTagRemoved, Event)
        assert isinstance(self.toolTagRemoved, MainClass)
        assert isinstance(self.toolTagRemoved, Exception)

        assert self.toolTagRemoved.id == 1
        assert self.toolTagRemoved.targetTag == "deprecated_tag"
        assert self.toolTagRemoved.tagAction == "removed"
        assert self.toolTagRemoved.targetToolId == 100
        assert self.toolTagRemoved.targetToolType == "systemTool"
        assert self.toolTagRemoved.targetToolName == "system scanner"
        assert self.toolTagRemoved.targetToolVersion == "2.0.1"
        assert self.toolTagRemoved.targetId == 42
        assert self.toolTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.toolTagRemoved.targetClassName == "TestTargetTool"
        assert self.toolTagRemoved.targetClassId == 10
        assert self.toolTagRemoved.targetClassCode == 0x100
        assert self.toolTagRemoved.eventType == "toolTagRemoved"
        assert self.toolTagRemoved.event == "tool tag removed"
        assert self.toolTagRemoved.classType == "ToolTagRemoved"
        assert self.toolTagRemoved.className == "ToolTagRemoved"
        assert self.toolTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolTagRemoved = ToolTagRemoved(readOnly=False)
        assert defaultToolTagRemoved.id == 0
        assert defaultToolTagRemoved.targetTag == ""
        assert defaultToolTagRemoved.tagAction == "removed"
        assert defaultToolTagRemoved.targetId == 0
        assert defaultToolTagRemoved.targetClassUuid == ""
        assert defaultToolTagRemoved.eventType == "toolTagsEvent"
        assert defaultToolTagRemoved.event == "tool tag removed"
        assert defaultToolTagRemoved.classType == "ToolTagRemoved"
        assert defaultToolTagRemoved.className == "ToolTagRemoved"
        assert defaultToolTagRemoved.isConform == True

        with self.assertRaises(ToolTagRemoved):
            raise defaultToolTagRemoved

        with self.assertRaises(ToolTagsEvent):
            raise defaultToolTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultToolTagRemoved
        with self.assertRaises(ToolEvent):
            raise defaultToolTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultToolTagRemoved

        with self.assertRaises(Event):
            raise defaultToolTagRemoved

        with self.assertRaises(TypeError):
            ToolTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            ToolTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            ToolTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolTagRemoved.to_dict()
        createdEvent = ToolTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolTagRemoved)
        assert isinstance(createdEvent, ToolTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "toolTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ToolTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolTagRemoved.to_json()
        createdEvent = ToolTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolTagRemoved)
        assert isinstance(createdEvent, ToolTagsEvent)
        assert createdEvent.id == self.toolTagRemoved.id
        assert createdEvent.targetTag == self.toolTagRemoved.targetTag
        assert createdEvent.tagAction == self.toolTagRemoved.tagAction
        assert createdEvent.targetId == self.toolTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ToolTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolTagRemoved.to_bytes()
        createdEvent = ToolTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolTagRemoved)
        assert isinstance(createdEvent, ToolTagsEvent)
        assert createdEvent.id == self.toolTagRemoved.id
        assert createdEvent.targetTag == self.toolTagRemoved.targetTag
        assert createdEvent.tagAction == self.toolTagRemoved.tagAction
        assert createdEvent.targetId == self.toolTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ToolTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolTagRemoved.set_target_from_tool, self.toolTagRemoved.set_target_from_instance):
            self.toolTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolTagRemoved.targetId == 55
            assert self.toolTagRemoved.targetClassUuid == sourceTool.uuid
            assert self.toolTagRemoved.targetClassName == "CustomTool"
            assert self.toolTagRemoved.targetClassId == 12
            assert self.toolTagRemoved.targetClassCode == 0x120
            assert self.toolTagRemoved.targetToolId == 77
            assert self.toolTagRemoved.targetToolType == "customTool"
            assert self.toolTagRemoved.targetToolName == "custom scanner"
            assert self.toolTagRemoved.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolTagRemoved.targetId == 55
            assert self.toolTagRemoved.targetToolId == 77

        self.toolTagRemoved.lock()
        assert self.toolTagRemoved.set_target_from_tool(sourceTool) == False
        assert self.toolTagRemoved.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolTagRemoved.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolTagRemoved.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolTagRemoved.targetToolId == 88
        assert self.toolTagRemoved.targetToolType == "updatedTool"
        assert self.toolTagRemoved.targetToolName == "updated name"
        assert self.toolTagRemoved.targetToolVersion == "2.0.4"
        assert self.toolTagRemoved.targetId == 43
        assert self.toolTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            eventType="toolTagsEvent_identity",
            event="tool tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolTagRemoved_identity",
            description="instance of tool tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool tag removed event_identity",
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
                ToolTagRemoved.__init_from_dict__(instance.to_dict()),
                ToolTagRemoved.__init_from_json__(instance.to_json()),
                ToolTagRemoved.__init_from_bytes__(instance.to_bytes())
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
