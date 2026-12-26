"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolDeserialized import *

class Test_toolDeserialized_u(unittest.TestCase):
    """
        testing class of the ToolDeserialized

            attribute:
                toolDeserialized: class to test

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
        self.toolDeserialized = ToolDeserialized(
            id=1,
            serializationFormat="json",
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
            eventType="toolDeserialized",
            event="tool deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolDeserialized, ToolDeserialized)
        assert isinstance(self.toolDeserialized, ToolSerializationEvent)
        assert isinstance(self.toolDeserialized, ClassSerializationEvent)
        assert isinstance(self.toolDeserialized, ToolEvent)
        assert isinstance(self.toolDeserialized, ClassEvent)
        assert isinstance(self.toolDeserialized, Event)
        assert isinstance(self.toolDeserialized, MainClass)
        assert isinstance(self.toolDeserialized, Exception)

        assert self.toolDeserialized.id == 1
        assert self.toolDeserialized.serializationFormat == "json"
        assert self.toolDeserialized.targetToolId == 100
        assert self.toolDeserialized.targetToolType == "systemTool"
        assert self.toolDeserialized.targetToolName == "system scanner"
        assert self.toolDeserialized.targetToolVersion == "2.0.1"
        assert self.toolDeserialized.targetId == 42
        assert self.toolDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.toolDeserialized.targetClassName == "TestTargetTool"
        assert self.toolDeserialized.targetClassId == 10
        assert self.toolDeserialized.targetClassCode == 0x100
        assert self.toolDeserialized.eventType == "toolDeserialized"
        assert self.toolDeserialized.event == "tool deserialized"
        assert self.toolDeserialized.classType == "ToolDeserialized"
        assert self.toolDeserialized.className == "ToolDeserialized"
        assert self.toolDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolDeserialized = ToolDeserialized(readOnly=False)
        assert defaultToolDeserialized.id == 0
        assert defaultToolDeserialized.serializationFormat == "json"
        assert defaultToolDeserialized.targetId == 0
        assert defaultToolDeserialized.targetClassUuid == ""
        assert defaultToolDeserialized.eventType == "toolSerializationEvent"
        assert defaultToolDeserialized.event == "tool deserialized"
        assert defaultToolDeserialized.classType == "ToolDeserialized"
        assert defaultToolDeserialized.className == "ToolDeserialized"
        assert defaultToolDeserialized.isConform == True

        with self.assertRaises(ToolDeserialized):
            raise defaultToolDeserialized
        with self.assertRaises(ToolSerializationEvent):
            raise defaultToolDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultToolDeserialized
        with self.assertRaises(ToolEvent):
            raise defaultToolDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultToolDeserialized
        with self.assertRaises(Event):
            raise defaultToolDeserialized

        with self.assertRaises(TypeError):
            ToolDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            ToolDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolDeserialized.to_dict()
        createdEvent = ToolDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolDeserialized)
        assert isinstance(createdEvent, ToolSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "toolDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolDeserialized.to_json()
        createdEvent = ToolDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolDeserialized)
        assert isinstance(createdEvent, ToolSerializationEvent)
        assert createdEvent.id == self.toolDeserialized.id
        assert createdEvent.serializationFormat == self.toolDeserialized.serializationFormat
        assert createdEvent.targetId == self.toolDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolDeserialized.to_bytes()
        createdEvent = ToolDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolDeserialized)
        assert isinstance(createdEvent, ToolSerializationEvent)
        assert createdEvent.id == self.toolDeserialized.id
        assert createdEvent.serializationFormat == self.toolDeserialized.serializationFormat
        assert createdEvent.targetId == self.toolDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolDeserialized.set_target_from_tool, self.toolDeserialized.set_target_from_instance):
            self.toolDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolDeserialized.targetId == 55
            assert self.toolDeserialized.targetClassUuid == sourceTool.uuid
            assert self.toolDeserialized.targetClassName == "CustomTool"
            assert self.toolDeserialized.targetClassId == 12
            assert self.toolDeserialized.targetClassCode == 0x120
            assert self.toolDeserialized.targetToolId == 77
            assert self.toolDeserialized.targetToolType == "customTool"
            assert self.toolDeserialized.targetToolName == "custom scanner"
            assert self.toolDeserialized.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolDeserialized.targetId == 55
            assert self.toolDeserialized.targetToolId == 77

        self.toolDeserialized.lock()
        assert self.toolDeserialized.set_target_from_tool(sourceTool) == False
        assert self.toolDeserialized.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolDeserialized.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolDeserialized.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolDeserialized.targetToolId == 88
        assert self.toolDeserialized.targetToolType == "updatedTool"
        assert self.toolDeserialized.targetToolName == "updated name"
        assert self.toolDeserialized.targetToolVersion == "2.0.4"
        assert self.toolDeserialized.targetId == 43
        assert self.toolDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolDeserialized(
            serializationFormat="json_identity",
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
            eventType="toolSerializationEvent_identity",
            event="tool deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolDeserialized_identity",
            description="instance of tool deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool deserialized event_identity",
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
                ToolDeserialized.__init_from_dict__(instance.to_dict()),
                ToolDeserialized.__init_from_json__(instance.to_json()),
                ToolDeserialized.__init_from_bytes__(instance.to_bytes())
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
