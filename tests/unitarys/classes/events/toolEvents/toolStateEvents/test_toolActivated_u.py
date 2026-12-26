"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolActivated import *

class Test_toolActivated_u(unittest.TestCase):
    """
        testing class of the ToolActivated

            attribute:
                toolActivated: class to test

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
        self.toolActivated = ToolActivated(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="toolActivated",
            event="tool activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolActivated, ToolActivated)
        assert isinstance(self.toolActivated, ToolStateChanged)
        assert isinstance(self.toolActivated, ToolStateEvent)
        assert isinstance(self.toolActivated, ClassStateEvent)
        assert isinstance(self.toolActivated, ToolEvent)
        assert isinstance(self.toolActivated, ClassEvent)
        assert isinstance(self.toolActivated, Event)
        assert isinstance(self.toolActivated, MainClass)
        assert isinstance(self.toolActivated, Exception)

        assert self.toolActivated.id == 1
        assert self.toolActivated.stateName == "isActive"
        assert self.toolActivated.oldState == "False"
        assert self.toolActivated.newState == "True"
        assert self.toolActivated.targetToolId == 100
        assert self.toolActivated.targetToolType == "systemTool"
        assert self.toolActivated.targetToolName == "system scanner"
        assert self.toolActivated.targetToolVersion == "2.0.1"
        assert self.toolActivated.targetId == 42
        assert self.toolActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.toolActivated.targetClassName == "TestTargetTool"
        assert self.toolActivated.targetClassId == 10
        assert self.toolActivated.targetClassCode == 0x100
        assert self.toolActivated.eventType == "toolActivated"
        assert self.toolActivated.event == "tool activated"
        assert self.toolActivated.classType == "ToolActivated"
        assert self.toolActivated.className == "ToolActivated"
        assert self.toolActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolActivated = ToolActivated(readOnly=False)
        assert defaultToolActivated.id == 0
        assert defaultToolActivated.stateName == "isActive"
        assert defaultToolActivated.oldState == "False"
        assert defaultToolActivated.newState == "True"
        assert defaultToolActivated.targetId == 0
        assert defaultToolActivated.targetClassUuid == ""
        assert defaultToolActivated.eventType == "toolStateEvent"
        assert defaultToolActivated.event == "tool activated"
        assert defaultToolActivated.classType == "ToolActivated"
        assert defaultToolActivated.className == "ToolActivated"
        assert defaultToolActivated.isConform == True

        with self.assertRaises(ToolActivated):
            raise defaultToolActivated
        with self.assertRaises(ToolStateChanged):
            raise defaultToolActivated
        with self.assertRaises(ToolStateEvent):
            raise defaultToolActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultToolActivated
        with self.assertRaises(ToolEvent):
            raise defaultToolActivated
        with self.assertRaises(ClassEvent):
            raise defaultToolActivated
        with self.assertRaises(Event):
            raise defaultToolActivated

        with self.assertRaises(TypeError):
            ToolActivated(stateName=123)
        with self.assertRaises(TypeError):
            ToolActivated(oldState=123)
        with self.assertRaises(TypeError):
            ToolActivated(newState=123)
        with self.assertRaises(TypeError):
            ToolActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolActivated.to_dict()
        createdEvent = ToolActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolActivated)
        assert isinstance(createdEvent, ToolStateChanged)
        assert isinstance(createdEvent, ToolStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "toolActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolActivated.to_json()
        createdEvent = ToolActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolActivated)
        assert isinstance(createdEvent, ToolStateChanged)
        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.id == self.toolActivated.id
        assert createdEvent.stateName == self.toolActivated.stateName
        assert createdEvent.oldState == self.toolActivated.oldState
        assert createdEvent.newState == self.toolActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolActivated.to_bytes()
        createdEvent = ToolActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolActivated)
        assert isinstance(createdEvent, ToolStateChanged)
        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.id == self.toolActivated.id
        assert createdEvent.stateName == self.toolActivated.stateName
        assert createdEvent.oldState == self.toolActivated.oldState
        assert createdEvent.newState == self.toolActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolActivated.set_target_from_tool, self.toolActivated.set_target_from_instance):
            self.toolActivated.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolActivated.targetId == 55
            assert self.toolActivated.targetClassUuid == sourceTool.uuid
            assert self.toolActivated.targetClassName == "CustomTool"
            assert self.toolActivated.targetClassId == 12
            assert self.toolActivated.targetClassCode == 0x120
            assert self.toolActivated.targetToolId == 77
            assert self.toolActivated.targetToolType == "customTool"
            assert self.toolActivated.targetToolName == "custom scanner"
            assert self.toolActivated.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolActivated.targetId == 55
            assert self.toolActivated.targetToolId == 77

        self.toolActivated.lock()
        assert self.toolActivated.set_target_from_tool(sourceTool) == False
        assert self.toolActivated.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolActivated.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolActivated.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolActivated.targetToolId == 88
        assert self.toolActivated.targetToolType == "updatedTool"
        assert self.toolActivated.targetToolName == "updated name"
        assert self.toolActivated.targetToolVersion == "2.0.4"
        assert self.toolActivated.targetId == 43
        assert self.toolActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolActivated(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="toolStateEvent_identity",
            event="tool activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolActivated_identity",
            description="instance of tool activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool activated event_identity",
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
                ToolActivated.__init_from_dict__(instance.to_dict()),
                ToolActivated.__init_from_json__(instance.to_json()),
                ToolActivated.__init_from_bytes__(instance.to_bytes())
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
