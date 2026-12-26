"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolUnlocked import *

class Test_toolUnlocked_u(unittest.TestCase):
    """
        testing class of the ToolUnlocked

            attribute:
                toolUnlocked: class to test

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
        self.toolUnlocked = ToolUnlocked(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            eventType="toolUnlocked",
            event="tool unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolUnlocked, ToolUnlocked)
        assert isinstance(self.toolUnlocked, ToolStateChanged)
        assert isinstance(self.toolUnlocked, ToolStateEvent)
        assert isinstance(self.toolUnlocked, ClassStateEvent)
        assert isinstance(self.toolUnlocked, ToolEvent)
        assert isinstance(self.toolUnlocked, ClassEvent)
        assert isinstance(self.toolUnlocked, Event)
        assert isinstance(self.toolUnlocked, MainClass)
        assert isinstance(self.toolUnlocked, Exception)

        assert self.toolUnlocked.id == 1
        assert self.toolUnlocked.stateName == "readOnly"
        assert self.toolUnlocked.oldState == "True"
        assert self.toolUnlocked.newState == "False"
        assert self.toolUnlocked.targetToolId == 100
        assert self.toolUnlocked.targetToolType == "systemTool"
        assert self.toolUnlocked.targetToolName == "system scanner"
        assert self.toolUnlocked.targetToolVersion == "2.0.1"
        assert self.toolUnlocked.targetId == 42
        assert self.toolUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.toolUnlocked.targetClassName == "TestTargetTool"
        assert self.toolUnlocked.targetClassId == 10
        assert self.toolUnlocked.targetClassCode == 0x100
        assert self.toolUnlocked.eventType == "toolUnlocked"
        assert self.toolUnlocked.event == "tool unlocked"
        assert self.toolUnlocked.classType == "ToolUnlocked"
        assert self.toolUnlocked.className == "ToolUnlocked"
        assert self.toolUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultToolUnlocked = ToolUnlocked(readOnly=False)
        assert defaultToolUnlocked.id == 0
        assert defaultToolUnlocked.stateName == "readOnly"
        assert defaultToolUnlocked.oldState == "True"
        assert defaultToolUnlocked.newState == "False"
        assert defaultToolUnlocked.targetId == 0
        assert defaultToolUnlocked.targetClassUuid == ""
        assert defaultToolUnlocked.eventType == "toolStateEvent"
        assert defaultToolUnlocked.event == "tool unlocked"
        assert defaultToolUnlocked.classType == "ToolUnlocked"
        assert defaultToolUnlocked.className == "ToolUnlocked"
        assert defaultToolUnlocked.isConform == True

        with self.assertRaises(ToolUnlocked):
            raise defaultToolUnlocked
        with self.assertRaises(ToolStateChanged):
            raise defaultToolUnlocked
        with self.assertRaises(ToolStateEvent):
            raise defaultToolUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultToolUnlocked
        with self.assertRaises(ToolEvent):
            raise defaultToolUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultToolUnlocked
        with self.assertRaises(Event):
            raise defaultToolUnlocked

        with self.assertRaises(TypeError):
            ToolUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            ToolUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            ToolUnlocked(newState=123)
        with self.assertRaises(TypeError):
            ToolUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolUnlocked.to_dict()
        createdEvent = ToolUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolUnlocked)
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
        assert createdEvent.eventType == "toolUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolUnlocked.to_json()
        createdEvent = ToolUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolUnlocked)
        assert isinstance(createdEvent, ToolStateChanged)
        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.id == self.toolUnlocked.id
        assert createdEvent.stateName == self.toolUnlocked.stateName
        assert createdEvent.oldState == self.toolUnlocked.oldState
        assert createdEvent.newState == self.toolUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolUnlocked.to_bytes()
        createdEvent = ToolUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolUnlocked)
        assert isinstance(createdEvent, ToolStateChanged)
        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.id == self.toolUnlocked.id
        assert createdEvent.stateName == self.toolUnlocked.stateName
        assert createdEvent.oldState == self.toolUnlocked.oldState
        assert createdEvent.newState == self.toolUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolUnlocked.set_target_from_tool, self.toolUnlocked.set_target_from_instance):
            self.toolUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolUnlocked.targetId == 55
            assert self.toolUnlocked.targetClassUuid == sourceTool.uuid
            assert self.toolUnlocked.targetClassName == "CustomTool"
            assert self.toolUnlocked.targetClassId == 12
            assert self.toolUnlocked.targetClassCode == 0x120
            assert self.toolUnlocked.targetToolId == 77
            assert self.toolUnlocked.targetToolType == "customTool"
            assert self.toolUnlocked.targetToolName == "custom scanner"
            assert self.toolUnlocked.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolUnlocked.targetId == 55
            assert self.toolUnlocked.targetToolId == 77

        self.toolUnlocked.lock()
        assert self.toolUnlocked.set_target_from_tool(sourceTool) == False
        assert self.toolUnlocked.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolUnlocked.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolUnlocked.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolUnlocked.targetToolId == 88
        assert self.toolUnlocked.targetToolType == "updatedTool"
        assert self.toolUnlocked.targetToolName == "updated name"
        assert self.toolUnlocked.targetToolVersion == "2.0.4"
        assert self.toolUnlocked.targetId == 43
        assert self.toolUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="tool unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolUnlocked_identity",
            description="instance of tool unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool unlocked event_identity",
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
                ToolUnlocked.__init_from_dict__(instance.to_dict()),
                ToolUnlocked.__init_from_json__(instance.to_json()),
                ToolUnlocked.__init_from_bytes__(instance.to_bytes())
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
