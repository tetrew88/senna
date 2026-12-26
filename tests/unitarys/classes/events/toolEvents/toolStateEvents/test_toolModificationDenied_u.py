"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolModificationDenied import *

class Test_toolModificationDenied_u(unittest.TestCase):
    """
        testing class of the ToolModificationDenied

            attribute:
                toolModificationDenied: class to test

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
        self.toolModificationDenied = ToolModificationDenied(
            id=1,
            stateName="readOnly",
            oldState="True",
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
            eventType="toolStateEvent",
            event="tool modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolModificationDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolModificationDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolModificationDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolModificationDenied, ToolModificationDenied)
        assert isinstance(self.toolModificationDenied, ToolStateEvent)
        assert isinstance(self.toolModificationDenied, ClassStateEvent)
        assert isinstance(self.toolModificationDenied, ToolEvent)
        assert isinstance(self.toolModificationDenied, ClassEvent)
        assert isinstance(self.toolModificationDenied, Event)
        assert isinstance(self.toolModificationDenied, MainClass)
        assert isinstance(self.toolModificationDenied, Exception)

        assert self.toolModificationDenied.id == 1
        assert self.toolModificationDenied.stateName == "readOnly"
        assert self.toolModificationDenied.oldState == "True"
        assert self.toolModificationDenied.newState == "True"
        assert self.toolModificationDenied.targetToolId == 100
        assert self.toolModificationDenied.targetToolType == "systemTool"
        assert self.toolModificationDenied.targetToolName == "system scanner"
        assert self.toolModificationDenied.targetToolVersion == "2.0.1"
        assert self.toolModificationDenied.targetId == 42
        assert self.toolModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.toolModificationDenied.eventType == "toolStateEvent"
        assert self.toolModificationDenied.event == "tool modification denied"
        assert self.toolModificationDenied.classType == "ToolModificationDenied"
        assert self.toolModificationDenied.className == "ToolModificationDenied"
        assert self.toolModificationDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolModificationDenied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "True"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolStateEvent"
        assert defaultEvt.event == "tool modification denied"
        assert defaultEvt.eventLevel == 2
        assert defaultEvt.classType == "ToolModificationDenied"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolModificationDenied):
            raise defaultEvt
        with self.assertRaises(ToolStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolModificationDenied(stateName=123)
        with self.assertRaises(TypeError):
            ToolModificationDenied(oldState=123)
        with self.assertRaises(TypeError):
            ToolModificationDenied(newState=123)
        with self.assertRaises(TypeError):
            ToolModificationDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolModificationDenied.to_dict()
        createdEvent = ToolModificationDenied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolModificationDenied)
        assert isinstance(createdEvent, ToolStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.oldState == "True"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolModificationDenied.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolModificationDenied.to_json()
        createdEvent = ToolModificationDenied.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolModificationDenied)
        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolModificationDenied.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolModificationDenied.to_bytes()
        createdEvent = ToolModificationDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolModificationDenied)
        assert isinstance(createdEvent, ToolStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolModificationDenied.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolModificationDenied.set_target_from_tool, self.toolModificationDenied.set_target_from_instance):
            self.toolModificationDenied.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolModificationDenied.targetId == 55
            assert self.toolModificationDenied.targetClassUuid == sourceTool.uuid
            assert self.toolModificationDenied.targetClassName == "CustomTool"
            assert self.toolModificationDenied.targetClassId == 12
            assert self.toolModificationDenied.targetClassCode == 0x120
            assert self.toolModificationDenied.targetToolId == 77
            assert self.toolModificationDenied.targetToolType == "customTool"
            assert self.toolModificationDenied.targetToolName == "custom scanner"
            assert self.toolModificationDenied.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolModificationDenied.targetId == 55
            assert self.toolModificationDenied.targetToolId == 77

        self.toolModificationDenied.lock()
        assert self.toolModificationDenied.set_target_from_tool(sourceTool) == False
        assert self.toolModificationDenied.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolModificationDenied.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolModificationDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolModificationDenied.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolModificationDenied.targetToolId == 88
        assert self.toolModificationDenied.targetToolType == "updatedTool"
        assert self.toolModificationDenied.targetToolName == "updated name"
        assert self.toolModificationDenied.targetToolVersion == "2.0.4"
        assert self.toolModificationDenied.targetId == 43
        assert self.toolModificationDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolModificationDenied(
            stateName="readOnly_identity",
            oldState="True_identity",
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
            event="tool modification denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolModificationDenied_identity",
            description="instance of tool modification denied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolModificationDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool modification denied event_identity",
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
                ToolModificationDenied.__init_from_dict__(instance.to_dict()),
                ToolModificationDenied.__init_from_json__(instance.to_json()),
                ToolModificationDenied.__init_from_bytes__(instance.to_bytes())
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
