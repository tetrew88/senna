"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolConformityChecked import *

class Test_toolConformityChecked_u(unittest.TestCase):
    """
        testing class of the ToolConformityChecked

            attribute:
                toolConformityChecked: class to test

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
        self.toolConformityChecked = ToolConformityChecked(
            id=1,
            stateName="isConform",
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
            eventType="toolStateEvent",
            event="tool conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolConformityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolConformityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolConformityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolConformityChecked, ToolConformityChecked)
        assert isinstance(self.toolConformityChecked, ToolStateChanged)
        assert isinstance(self.toolConformityChecked, ToolStateEvent)
        assert isinstance(self.toolConformityChecked, ClassStateEvent)
        assert isinstance(self.toolConformityChecked, ToolEvent)
        assert isinstance(self.toolConformityChecked, ClassEvent)
        assert isinstance(self.toolConformityChecked, Event)
        assert isinstance(self.toolConformityChecked, MainClass)
        assert isinstance(self.toolConformityChecked, Exception)

        assert self.toolConformityChecked.id == 1
        assert self.toolConformityChecked.stateName == "isConform"
        assert self.toolConformityChecked.oldState == "False"
        assert self.toolConformityChecked.newState == "True"
        assert self.toolConformityChecked.targetToolId == 100
        assert self.toolConformityChecked.targetToolType == "systemTool"
        assert self.toolConformityChecked.targetToolName == "system scanner"
        assert self.toolConformityChecked.targetToolVersion == "2.0.1"
        assert self.toolConformityChecked.targetId == 42
        assert self.toolConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.toolConformityChecked.eventType == "toolStateEvent"
        assert self.toolConformityChecked.event == "tool conformity checked"
        assert self.toolConformityChecked.classType == "ToolConformityChecked"
        assert self.toolConformityChecked.className == "ToolConformityChecked"
        assert self.toolConformityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolConformityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "isConform"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolStateEvent"
        assert defaultEvt.event == "tool conformity checked"
        assert defaultEvt.classType == "ToolConformityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolConformityChecked):
            raise defaultEvt
        with self.assertRaises(ToolStateChanged):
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
            ToolConformityChecked(stateName=123)
        with self.assertRaises(TypeError):
            ToolConformityChecked(oldState=123)
        with self.assertRaises(TypeError):
            ToolConformityChecked(newState=123)
        with self.assertRaises(TypeError):
            ToolConformityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolConformityChecked.to_dict()
        createdEvent = ToolConformityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolConformityChecked)
        assert isinstance(createdEvent, ToolStateChanged)
        assert isinstance(createdEvent, ToolStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "isConform"
        assert createdEvent.oldState == "False"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolConformityChecked.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolConformityChecked.to_json()
        createdEvent = ToolConformityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolConformityChecked)
        assert isinstance(createdEvent, ToolStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolConformityChecked.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolConformityChecked.to_bytes()
        createdEvent = ToolConformityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolConformityChecked)
        assert isinstance(createdEvent, ToolStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolConformityChecked.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolConformityChecked.set_target_from_tool, self.toolConformityChecked.set_target_from_instance):
            self.toolConformityChecked.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolConformityChecked.targetId == 55
            assert self.toolConformityChecked.targetClassUuid == sourceTool.uuid
            assert self.toolConformityChecked.targetClassName == "CustomTool"
            assert self.toolConformityChecked.targetClassId == 12
            assert self.toolConformityChecked.targetClassCode == 0x120
            assert self.toolConformityChecked.targetToolId == 77
            assert self.toolConformityChecked.targetToolType == "customTool"
            assert self.toolConformityChecked.targetToolName == "custom scanner"
            assert self.toolConformityChecked.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolConformityChecked.targetId == 55
            assert self.toolConformityChecked.targetToolId == 77

        self.toolConformityChecked.lock()
        assert self.toolConformityChecked.set_target_from_tool(sourceTool) == False
        assert self.toolConformityChecked.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolConformityChecked.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolConformityChecked.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolConformityChecked.targetToolId == 88
        assert self.toolConformityChecked.targetToolType == "updatedTool"
        assert self.toolConformityChecked.targetToolName == "updated name"
        assert self.toolConformityChecked.targetToolVersion == "2.0.4"
        assert self.toolConformityChecked.targetId == 43
        assert self.toolConformityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolConformityChecked(
            stateName="isConform_identity",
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
            event="tool conformity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolConformityChecked_identity",
            description="instance of tool conformity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolConformityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool conformity checked event_identity",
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
                ToolConformityChecked.__init_from_dict__(instance.to_dict()),
                ToolConformityChecked.__init_from_json__(instance.to_json()),
                ToolConformityChecked.__init_from_bytes__(instance.to_bytes())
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
