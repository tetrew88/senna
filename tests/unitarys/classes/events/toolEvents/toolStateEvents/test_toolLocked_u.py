"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolLocked import *

class Test_toolLocked_u(unittest.TestCase):
    """
        testing class of the ToolLocked

            attribute:
                toolLocked: class to test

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
        self.toolLocked = ToolLocked(
            id=1,
            stateName="readOnly",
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
            eventType="toolLocked",
            event="tool locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolLocked, ToolLocked)
        assert isinstance(self.toolLocked, ToolStateChanged)
        assert isinstance(self.toolLocked, ToolStateEvent)
        assert isinstance(self.toolLocked, ClassStateEvent)
        assert isinstance(self.toolLocked, ToolEvent)
        assert isinstance(self.toolLocked, ClassEvent)
        assert isinstance(self.toolLocked, Event)
        assert isinstance(self.toolLocked, MainClass)
        assert isinstance(self.toolLocked, Exception)

        assert self.toolLocked.id == 1
        assert self.toolLocked.stateName == "readOnly"
        assert self.toolLocked.oldState == "False"
        assert self.toolLocked.newState == "True"
        assert self.toolLocked.targetToolId == 100
        assert self.toolLocked.targetToolType == "systemTool"
        assert self.toolLocked.targetToolName == "system scanner"
        assert self.toolLocked.targetToolVersion == "2.0.1"
        assert self.toolLocked.targetId == 42
        assert self.toolLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.toolLocked.targetClassName == "TestTargetTool"
        assert self.toolLocked.targetClassId == 10
        assert self.toolLocked.targetClassCode == 0x100
        assert self.toolLocked.eventType == "toolLocked"
        assert self.toolLocked.event == "tool locked"
        assert self.toolLocked.classType == "ToolLocked"
        assert self.toolLocked.className == "ToolLocked"
        assert self.toolLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolLocked = ToolLocked(readOnly=False)
        assert defaultToolLocked.id == 0
        assert defaultToolLocked.stateName == "readOnly"
        assert defaultToolLocked.oldState == "False"
        assert defaultToolLocked.newState == "True"
        assert defaultToolLocked.targetId == 0
        assert defaultToolLocked.targetClassUuid == ""
        assert defaultToolLocked.eventType == "toolStateEvent"
        assert defaultToolLocked.event == "tool locked"
        assert defaultToolLocked.classType == "ToolLocked"
        assert defaultToolLocked.className == "ToolLocked"
        assert defaultToolLocked.isConform == True

        with self.assertRaises(ToolLocked):
            raise defaultToolLocked
        with self.assertRaises(ToolStateChanged):
            raise defaultToolLocked
        with self.assertRaises(ToolStateEvent):
            raise defaultToolLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultToolLocked
        with self.assertRaises(ToolEvent):
            raise defaultToolLocked
        with self.assertRaises(ClassEvent):
            raise defaultToolLocked
        with self.assertRaises(Event):
            raise defaultToolLocked

        with self.assertRaises(TypeError):
            ToolLocked(stateName=123)
        with self.assertRaises(TypeError):
            ToolLocked(oldState=123)
        with self.assertRaises(TypeError):
            ToolLocked(newState=123)
        with self.assertRaises(TypeError):
            ToolLocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolLocked.to_dict()
        createdEvent = ToolLocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolLocked)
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
        assert createdEvent.eventType == "toolLocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolLocked.to_json()
        createdEvent = ToolLocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolLocked)
        assert isinstance(createdEvent, ToolStateChanged)
        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.id == self.toolLocked.id
        assert createdEvent.stateName == self.toolLocked.stateName
        assert createdEvent.oldState == self.toolLocked.oldState
        assert createdEvent.newState == self.toolLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolLocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolLocked.to_bytes()
        createdEvent = ToolLocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolLocked)
        assert isinstance(createdEvent, ToolStateChanged)
        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.id == self.toolLocked.id
        assert createdEvent.stateName == self.toolLocked.stateName
        assert createdEvent.oldState == self.toolLocked.oldState
        assert createdEvent.newState == self.toolLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolLocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolLocked.set_target_from_tool, self.toolLocked.set_target_from_instance):
            self.toolLocked.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolLocked.targetId == 55
            assert self.toolLocked.targetClassUuid == sourceTool.uuid
            assert self.toolLocked.targetClassName == "CustomTool"
            assert self.toolLocked.targetClassId == 12
            assert self.toolLocked.targetClassCode == 0x120
            assert self.toolLocked.targetToolId == 77
            assert self.toolLocked.targetToolType == "customTool"
            assert self.toolLocked.targetToolName == "custom scanner"
            assert self.toolLocked.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolLocked.targetId == 55
            assert self.toolLocked.targetToolId == 77

        self.toolLocked.lock()
        assert self.toolLocked.set_target_from_tool(sourceTool) == False
        assert self.toolLocked.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolLocked.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolLocked.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolLocked.targetToolId == 88
        assert self.toolLocked.targetToolType == "updatedTool"
        assert self.toolLocked.targetToolName == "updated name"
        assert self.toolLocked.targetToolVersion == "2.0.4"
        assert self.toolLocked.targetId == 43
        assert self.toolLocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolLocked(
            stateName="readOnly_identity",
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
            event="tool locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolLocked_identity",
            description="instance of tool locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool locked event_identity",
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
                ToolLocked.__init_from_dict__(instance.to_dict()),
                ToolLocked.__init_from_json__(instance.to_json()),
                ToolLocked.__init_from_bytes__(instance.to_bytes())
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
