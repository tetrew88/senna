"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolSourceNameUpdated import *

class Test_toolSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the ToolSourceNameUpdated

            attribute:
                toolSourceNameUpdated: class to test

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
        self.toolSourceNameUpdated = ToolSourceNameUpdated(
            id=1,
            metadataField="sourceName",
            modifiedKeys=[],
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
            event="tool source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolSourceNameUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolSourceNameUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolSourceNameUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolSourceNameUpdated, ToolSourceNameUpdated)
        assert isinstance(self.toolSourceNameUpdated, ToolMetadataEvent)
        assert isinstance(self.toolSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.toolSourceNameUpdated, ToolEvent)
        assert isinstance(self.toolSourceNameUpdated, ClassEvent)
        assert isinstance(self.toolSourceNameUpdated, Event)
        assert isinstance(self.toolSourceNameUpdated, MainClass)
        assert isinstance(self.toolSourceNameUpdated, Exception)

        assert self.toolSourceNameUpdated.id == 1
        assert self.toolSourceNameUpdated.metadataField == "sourceName"
        assert self.toolSourceNameUpdated.modifiedKeys == []
        assert self.toolSourceNameUpdated.targetToolId == 100
        assert self.toolSourceNameUpdated.targetToolType == "systemTool"
        assert self.toolSourceNameUpdated.targetToolName == "system scanner"
        assert self.toolSourceNameUpdated.targetToolVersion == "2.0.1"
        assert self.toolSourceNameUpdated.targetId == 42
        assert self.toolSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.toolSourceNameUpdated.eventType == "toolMetadataEvent"
        assert self.toolSourceNameUpdated.event == "tool source name updated"
        assert self.toolSourceNameUpdated.classType == "ToolSourceNameUpdated"
        assert self.toolSourceNameUpdated.className == "ToolSourceNameUpdated"
        assert self.toolSourceNameUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolSourceNameUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "sourceName"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolMetadataEvent"
        assert defaultEvt.event == "tool source name updated"
        assert defaultEvt.classType == "ToolSourceNameUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolSourceNameUpdated):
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
            ToolSourceNameUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ToolSourceNameUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ToolSourceNameUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolSourceNameUpdated.to_dict()
        createdEvent = ToolSourceNameUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolSourceNameUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolSourceNameUpdated.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolSourceNameUpdated.to_json()
        createdEvent = ToolSourceNameUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolSourceNameUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolSourceNameUpdated.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolSourceNameUpdated.to_bytes()
        createdEvent = ToolSourceNameUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolSourceNameUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolSourceNameUpdated.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolSourceNameUpdated.set_target_from_tool, self.toolSourceNameUpdated.set_target_from_instance):
            self.toolSourceNameUpdated.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolSourceNameUpdated.targetId == 55
            assert self.toolSourceNameUpdated.targetClassUuid == sourceTool.uuid
            assert self.toolSourceNameUpdated.targetClassName == "CustomTool"
            assert self.toolSourceNameUpdated.targetClassId == 12
            assert self.toolSourceNameUpdated.targetClassCode == 0x120
            assert self.toolSourceNameUpdated.targetToolId == 77
            assert self.toolSourceNameUpdated.targetToolType == "customTool"
            assert self.toolSourceNameUpdated.targetToolName == "custom scanner"
            assert self.toolSourceNameUpdated.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolSourceNameUpdated.targetId == 55
            assert self.toolSourceNameUpdated.targetToolId == 77

        self.toolSourceNameUpdated.lock()
        assert self.toolSourceNameUpdated.set_target_from_tool(sourceTool) == False
        assert self.toolSourceNameUpdated.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolSourceNameUpdated.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolSourceNameUpdated.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolSourceNameUpdated.targetToolId == 88
        assert self.toolSourceNameUpdated.targetToolType == "updatedTool"
        assert self.toolSourceNameUpdated.targetToolName == "updated name"
        assert self.toolSourceNameUpdated.targetToolVersion == "2.0.4"
        assert self.toolSourceNameUpdated.targetId == 43
        assert self.toolSourceNameUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolSourceNameUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="sourceName_identity",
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
            event="tool source name updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolSourceNameUpdated_identity",
            description="instance of tool source name updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolSourceNameUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool source name updated event_identity",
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
                ToolSourceNameUpdated.__init_from_dict__(instance.to_dict()),
                ToolSourceNameUpdated.__init_from_json__(instance.to_json()),
                ToolSourceNameUpdated.__init_from_bytes__(instance.to_bytes())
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
