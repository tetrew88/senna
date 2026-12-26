"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolTimeToLiveResetted import *

class Test_toolTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the ToolTimeToLiveResetted

            attribute:
                toolTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolTimeToLiveResetted = ToolTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            event="tool time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolTimeToLiveResetted, ToolTimeToLiveResetted)
        assert isinstance(self.toolTimeToLiveResetted, ToolTimeToLiveUpdated)
        assert isinstance(self.toolTimeToLiveResetted, ToolLifeCycleEvent)
        assert isinstance(self.toolTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.toolTimeToLiveResetted, ToolEvent)
        assert isinstance(self.toolTimeToLiveResetted, ClassEvent)
        assert isinstance(self.toolTimeToLiveResetted, Event)
        assert isinstance(self.toolTimeToLiveResetted, MainClass)
        assert isinstance(self.toolTimeToLiveResetted, Exception)

        assert self.toolTimeToLiveResetted.id == 1
        assert self.toolTimeToLiveResetted.oldTimeToLive == 120
        assert self.toolTimeToLiveResetted.newTimeToLive == 120
        assert self.toolTimeToLiveResetted.targetToolId == 100
        assert self.toolTimeToLiveResetted.targetToolType == "systemTool"
        assert self.toolTimeToLiveResetted.targetToolName == "system scanner"
        assert self.toolTimeToLiveResetted.targetToolVersion == "2.0.1"
        assert self.toolTimeToLiveResetted.targetId == 42
        assert self.toolTimeToLiveResetted.eventType == "toolLifeCycleEvent"
        assert self.toolTimeToLiveResetted.event == "tool time to live resetted"
        assert self.toolTimeToLiveResetted.classType == "ToolTimeToLiveResetted"
        assert self.toolTimeToLiveResetted.className == "ToolTimeToLiveResetted"
        assert self.toolTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolLifeCycleEvent"
        assert defaultEvt.event == "tool time to live resetted"
        assert defaultEvt.classType == "ToolTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(ToolTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(ToolLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ToolTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ToolTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolTimeToLiveResetted.to_dict()
        createdEvent = ToolTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolTimeToLiveResetted)
        assert isinstance(createdEvent, ToolTimeToLiveUpdated)
        assert isinstance(createdEvent, ToolLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolTimeToLiveResetted.to_json()
        createdEvent = ToolTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolTimeToLiveResetted)
        assert isinstance(createdEvent, ToolTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolTimeToLiveResetted.to_bytes()
        createdEvent = ToolTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolTimeToLiveResetted)
        assert isinstance(createdEvent, ToolTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = Tool(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.toolTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.toolTimeToLiveResetted.targetId == 77
        assert self.toolTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.toolTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.toolTimeToLiveResetted.oldTimeToLive == 3600
        assert self.toolTimeToLiveResetted.newTimeToLive == 3600

        assert self.toolTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.toolTimeToLiveResetted._readOnly = True
        assert self.toolTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.toolTimeToLiveResetted._readOnly = False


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
            toolVersion="2.0.2",
            timeToLive=3600
        )

        for setTarget in (self.toolTimeToLiveResetted.set_target_from_tool, self.toolTimeToLiveResetted.set_target_from_instance):
            self.toolTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolTimeToLiveResetted.targetId == 55
            assert self.toolTimeToLiveResetted.targetClassUuid == sourceTool.uuid
            assert self.toolTimeToLiveResetted.targetClassName == "CustomTool"
            assert self.toolTimeToLiveResetted.targetClassId == 12
            assert self.toolTimeToLiveResetted.targetClassCode == 0x120
            assert self.toolTimeToLiveResetted.targetToolId == 77
            assert self.toolTimeToLiveResetted.targetToolType == "customTool"
            assert self.toolTimeToLiveResetted.targetToolName == "custom scanner"
            assert self.toolTimeToLiveResetted.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolTimeToLiveResetted.targetId == 55
            assert self.toolTimeToLiveResetted.targetToolId == 77
            assert self.toolTimeToLiveResetted.oldTimeToLive == 3600
            assert self.toolTimeToLiveResetted.newTimeToLive == 3600

        self.toolTimeToLiveResetted.lock()
        assert self.toolTimeToLiveResetted.set_target_from_tool(sourceTool) == False
        assert self.toolTimeToLiveResetted.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolTimeToLiveResetted.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolTimeToLiveResetted.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolTimeToLiveResetted.targetToolId == 88
        assert self.toolTimeToLiveResetted.targetToolType == "updatedTool"
        assert self.toolTimeToLiveResetted.targetToolName == "updated name"
        assert self.toolTimeToLiveResetted.targetToolVersion == "2.0.4"
        assert self.toolTimeToLiveResetted.targetId == 43
        assert self.toolTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            event="tool time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolTimeToLiveResetted_identity",
            description="instance of tool time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool time to live resetted event_identity",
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
                ToolTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                ToolTimeToLiveResetted.__init_from_json__(instance.to_json()),
                ToolTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
