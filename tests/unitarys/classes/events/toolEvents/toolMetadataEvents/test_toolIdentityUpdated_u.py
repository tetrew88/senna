"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolIdentityUpdated import *

class Test_toolIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the ToolIdentityUpdated

            attribute:
                toolIdentityUpdated: class to test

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
        self.toolIdentityUpdated = ToolIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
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
            event="tool identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolIdentityUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolIdentityUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolIdentityUpdated, ToolIdentityUpdated)
        assert isinstance(self.toolIdentityUpdated, ToolMetadataEvent)
        assert isinstance(self.toolIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.toolIdentityUpdated, ToolEvent)
        assert isinstance(self.toolIdentityUpdated, ClassEvent)
        assert isinstance(self.toolIdentityUpdated, Event)
        assert isinstance(self.toolIdentityUpdated, MainClass)
        assert isinstance(self.toolIdentityUpdated, Exception)

        assert self.toolIdentityUpdated.id == 1
        assert self.toolIdentityUpdated.metadataField == "identity"
        assert self.toolIdentityUpdated.modifiedKeys == ["className", "classCode"]
        assert self.toolIdentityUpdated.targetToolId == 100
        assert self.toolIdentityUpdated.targetToolType == "systemTool"
        assert self.toolIdentityUpdated.targetToolName == "system scanner"
        assert self.toolIdentityUpdated.targetToolVersion == "2.0.1"
        assert self.toolIdentityUpdated.targetId == 42
        assert self.toolIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.toolIdentityUpdated.eventType == "toolMetadataEvent"
        assert self.toolIdentityUpdated.event == "tool identity updated"
        assert self.toolIdentityUpdated.classType == "ToolIdentityUpdated"
        assert self.toolIdentityUpdated.className == "ToolIdentityUpdated"
        assert self.toolIdentityUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolIdentityUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "identity"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolMetadataEvent"
        assert defaultEvt.event == "tool identity updated"
        assert defaultEvt.classType == "ToolIdentityUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolIdentityUpdated):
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
            ToolIdentityUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ToolIdentityUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ToolIdentityUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolIdentityUpdated.to_dict()
        createdEvent = ToolIdentityUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolIdentityUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolIdentityUpdated.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolIdentityUpdated.to_json()
        createdEvent = ToolIdentityUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolIdentityUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolIdentityUpdated.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolIdentityUpdated.to_bytes()
        createdEvent = ToolIdentityUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolIdentityUpdated)
        assert isinstance(createdEvent, ToolMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolIdentityUpdated.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolIdentityUpdated.set_target_from_tool, self.toolIdentityUpdated.set_target_from_instance):
            self.toolIdentityUpdated.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolIdentityUpdated.targetId == 55
            assert self.toolIdentityUpdated.targetClassUuid == sourceTool.uuid
            assert self.toolIdentityUpdated.targetClassName == "CustomTool"
            assert self.toolIdentityUpdated.targetClassId == 12
            assert self.toolIdentityUpdated.targetClassCode == 0x120
            assert self.toolIdentityUpdated.targetToolId == 77
            assert self.toolIdentityUpdated.targetToolType == "customTool"
            assert self.toolIdentityUpdated.targetToolName == "custom scanner"
            assert self.toolIdentityUpdated.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolIdentityUpdated.targetId == 55
            assert self.toolIdentityUpdated.targetToolId == 77

        self.toolIdentityUpdated.lock()
        assert self.toolIdentityUpdated.set_target_from_tool(sourceTool) == False
        assert self.toolIdentityUpdated.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolIdentityUpdated.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolIdentityUpdated.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolIdentityUpdated.targetToolId == 88
        assert self.toolIdentityUpdated.targetToolType == "updatedTool"
        assert self.toolIdentityUpdated.targetToolName == "updated name"
        assert self.toolIdentityUpdated.targetToolVersion == "2.0.4"
        assert self.toolIdentityUpdated.targetId == 43
        assert self.toolIdentityUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolIdentityUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="identity_identity",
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
            event="tool identity updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolIdentityUpdated_identity",
            description="instance of tool identity updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolIdentityUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool identity updated event_identity",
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
                ToolIdentityUpdated.__init_from_dict__(instance.to_dict()),
                ToolIdentityUpdated.__init_from_json__(instance.to_json()),
                ToolIdentityUpdated.__init_from_bytes__(instance.to_bytes())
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
