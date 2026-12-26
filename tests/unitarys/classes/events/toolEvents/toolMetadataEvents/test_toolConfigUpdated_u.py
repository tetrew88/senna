"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolConfigUpdated import *

class Test_toolConfigUpdated_u(unittest.TestCase):
    """
        testing class of the ToolConfigUpdated

            attribute:
                toolConfigUpdated: class to test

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
        self.toolConfigUpdated = ToolConfigUpdated(
            id=1,
            metadataField="toolConfig",
            modifiedKeys=["timeout", "retries"],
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
            eventType="toolMetadataEvent",
            event="tool config updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolConfigUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolConfigUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolConfigUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolConfigUpdated, ToolConfigUpdated)
        assert isinstance(self.toolConfigUpdated, ToolMetadataEvent)
        assert isinstance(self.toolConfigUpdated, ClassMetadataEvent)
        assert isinstance(self.toolConfigUpdated, ToolEvent)
        assert isinstance(self.toolConfigUpdated, ClassEvent)
        assert isinstance(self.toolConfigUpdated, Event)
        assert isinstance(self.toolConfigUpdated, MainClass)
        assert isinstance(self.toolConfigUpdated, Exception)

        assert self.toolConfigUpdated.id == 1
        assert self.toolConfigUpdated.metadataField == "toolConfig"
        assert self.toolConfigUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.toolConfigUpdated.targetToolId == 100
        assert self.toolConfigUpdated.targetToolType == "systemTool"
        assert self.toolConfigUpdated.targetToolName == "system scanner"
        assert self.toolConfigUpdated.targetToolVersion == "2.0.1"
        assert self.toolConfigUpdated.targetId == 42
        assert self.toolConfigUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.toolConfigUpdated.targetClassName == "TestTargetTool"
        assert self.toolConfigUpdated.targetClassId == 10
        assert self.toolConfigUpdated.targetClassCode == 0x100
        assert self.toolConfigUpdated.eventType == "toolMetadataEvent"
        assert self.toolConfigUpdated.event == "tool config updated"
        assert self.toolConfigUpdated.classType == "ToolConfigUpdated"
        assert self.toolConfigUpdated.className == "ToolConfigUpdated"
        assert self.toolConfigUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolConfigUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "toolConfig"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "toolMetadataEvent"
        assert defaultEvt.event == "tool config updated"
        assert defaultEvt.classType == "ToolConfigUpdated"
        assert defaultEvt.className == "ToolConfigUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolConfigUpdated):
            raise defaultEvt
        with self.assertRaises(ToolMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolConfigUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ToolConfigUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ToolConfigUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolConfigUpdated.to_dict()
        createdEvent = ToolConfigUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolConfigUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "toolMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolConfigUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolConfigUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolConfigUpdated.to_json()
        createdEvent = ToolConfigUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolConfigUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert createdEvent.id == self.toolConfigUpdated.id
        assert createdEvent.metadataField == self.toolConfigUpdated.metadataField
        assert createdEvent.modifiedKeys == self.toolConfigUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolConfigUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolConfigUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolConfigUpdated.to_bytes()
        createdEvent = ToolConfigUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolConfigUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert createdEvent.id == self.toolConfigUpdated.id
        assert createdEvent.metadataField == self.toolConfigUpdated.metadataField
        assert createdEvent.modifiedKeys == self.toolConfigUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolConfigUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolConfigUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolConfigUpdated.set_target_from_tool, self.toolConfigUpdated.set_target_from_instance):
            self.toolConfigUpdated.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolConfigUpdated.targetId == 55
            assert self.toolConfigUpdated.targetClassUuid == sourceTool.uuid
            assert self.toolConfigUpdated.targetClassName == "CustomTool"
            assert self.toolConfigUpdated.targetClassId == 12
            assert self.toolConfigUpdated.targetClassCode == 0x120
            assert self.toolConfigUpdated.targetToolId == 77
            assert self.toolConfigUpdated.targetToolType == "customTool"
            assert self.toolConfigUpdated.targetToolName == "custom scanner"
            assert self.toolConfigUpdated.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolConfigUpdated.targetId == 55
            assert self.toolConfigUpdated.targetToolId == 77

        self.toolConfigUpdated.lock()
        assert self.toolConfigUpdated.set_target_from_tool(sourceTool) == False
        assert self.toolConfigUpdated.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolConfigUpdated.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolConfigUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolConfigUpdated.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolConfigUpdated.targetToolId == 88
        assert self.toolConfigUpdated.targetToolType == "updatedTool"
        assert self.toolConfigUpdated.targetToolName == "updated name"
        assert self.toolConfigUpdated.targetToolVersion == "2.0.4"
        assert self.toolConfigUpdated.targetId == 43
        assert self.toolConfigUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolConfigUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="toolConfig_identity",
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
            eventType="toolMetadataEvent_identity",
            event="tool config updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolConfigUpdated_identity",
            description="instance of tool config updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolConfigUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool config updated event_identity",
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
                ToolConfigUpdated.__init_from_dict__(instance.to_dict()),
                ToolConfigUpdated.__init_from_json__(instance.to_json()),
                ToolConfigUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
