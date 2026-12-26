"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolExpired import *

class Test_toolExpired_u(unittest.TestCase):
    """
        testing class of the ToolExpired

            attribute:
                toolExpired: class to test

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
        self.toolExpired = ToolExpired(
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
            eventType="toolExpired",
            event="tool expired",
            subEvent="ttlElapsed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolExpired",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolExpired",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolExpiredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolExpired, ToolExpired)
        assert isinstance(self.toolExpired, ToolLifeCycleEvent)
        assert isinstance(self.toolExpired, ClassLifeCycleEvent)
        assert isinstance(self.toolExpired, ToolEvent)
        assert isinstance(self.toolExpired, ClassEvent)
        assert isinstance(self.toolExpired, Event)
        assert isinstance(self.toolExpired, MainClass)
        assert isinstance(self.toolExpired, Exception)

        assert self.toolExpired.id == 1
        assert self.toolExpired.targetToolId == 100
        assert self.toolExpired.targetToolType == "systemTool"
        assert self.toolExpired.targetToolName == "system scanner"
        assert self.toolExpired.targetToolVersion == "2.0.1"
        assert self.toolExpired.targetId == 42
        assert self.toolExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.toolExpired.targetClassName == "TestTargetTool"
        assert self.toolExpired.targetClassId == 10
        assert self.toolExpired.targetClassCode == 0x100
        assert self.toolExpired.eventType == "toolExpired"
        assert self.toolExpired.event == "tool expired"
        assert self.toolExpired.classType == "ToolExpired"
        assert self.toolExpired.className == "ToolExpired"
        assert self.toolExpired.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolExpired = ToolExpired(readOnly=False)
        assert defaultToolExpired.id == 0
        assert defaultToolExpired.targetId == 0
        assert defaultToolExpired.targetClassUuid == ""
        assert defaultToolExpired.eventType == "toolLifeCycleEvent"
        assert defaultToolExpired.event == "tool expired"
        assert defaultToolExpired.classType == "ToolExpired"
        assert defaultToolExpired.className == "ToolExpired"
        assert defaultToolExpired.isConform == True

        with self.assertRaises(ToolExpired):
            raise defaultToolExpired
        with self.assertRaises(ToolLifeCycleEvent):
            raise defaultToolExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultToolExpired
        with self.assertRaises(ToolEvent):
            raise defaultToolExpired
        with self.assertRaises(ClassEvent):
            raise defaultToolExpired
        with self.assertRaises(Event):
            raise defaultToolExpired

        with self.assertRaises(TypeError):
            ToolExpired(id="bad_int")
        with self.assertRaises(TypeError):
            ToolExpired(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolExpired(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolExpired.to_dict()
        createdEvent = ToolExpired.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolExpired)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "toolExpired"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolExpired.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolExpired.to_json()
        createdEvent = ToolExpired.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolExpired)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolExpired.id
        assert createdEvent.targetId == self.toolExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolExpired.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolExpired.to_bytes()
        createdEvent = ToolExpired.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolExpired)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert createdEvent.id == self.toolExpired.id
        assert createdEvent.targetId == self.toolExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolExpired.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolExpired.set_target_from_tool, self.toolExpired.set_target_from_instance):
            self.toolExpired.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolExpired.targetId == 55
            assert self.toolExpired.targetClassUuid == sourceTool.uuid
            assert self.toolExpired.targetClassName == "CustomTool"
            assert self.toolExpired.targetClassId == 12
            assert self.toolExpired.targetClassCode == 0x120
            assert self.toolExpired.targetToolId == 77
            assert self.toolExpired.targetToolType == "customTool"
            assert self.toolExpired.targetToolName == "custom scanner"
            assert self.toolExpired.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolExpired.targetId == 55
            assert self.toolExpired.targetToolId == 77

        self.toolExpired.lock()
        assert self.toolExpired.set_target_from_tool(sourceTool) == False
        assert self.toolExpired.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolExpired.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolExpired.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolExpired.targetToolId == 88
        assert self.toolExpired.targetToolType == "updatedTool"
        assert self.toolExpired.targetToolName == "updated name"
        assert self.toolExpired.targetToolVersion == "2.0.4"
        assert self.toolExpired.targetId == 43
        assert self.toolExpired.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolExpired(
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
            event="tool expired_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolExpired_identity",
            description="instance of tool expired event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolExpired_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool expired event_identity",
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
                ToolExpired.__init_from_dict__(instance.to_dict()),
                ToolExpired.__init_from_json__(instance.to_json()),
                ToolExpired.__init_from_bytes__(instance.to_bytes())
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
