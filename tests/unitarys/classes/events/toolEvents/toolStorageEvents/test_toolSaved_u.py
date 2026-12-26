"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolSaved import *

class Test_toolSaved_u(unittest.TestCase):
    """
        testing class of the ToolSaved

            attribute:
                toolSaved: class to test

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
        self.toolSaved = ToolSaved(
            id=1,
            storageName="sqlite_store",
            storageAction="save",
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
            eventType="toolStorageEvent",
            event="tool saved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolSaved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolSaved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolSavedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolSaved, ToolSaved)
        assert isinstance(self.toolSaved, ToolStorageEvent)
        assert isinstance(self.toolSaved, ClassStorageEvent)
        assert isinstance(self.toolSaved, ToolEvent)
        assert isinstance(self.toolSaved, ClassEvent)
        assert isinstance(self.toolSaved, Event)
        assert isinstance(self.toolSaved, MainClass)
        assert isinstance(self.toolSaved, Exception)

        assert self.toolSaved.id == 1
        assert self.toolSaved.storageName == "sqlite_store"
        assert self.toolSaved.storageAction == "save"
        assert self.toolSaved.targetToolId == 100
        assert self.toolSaved.targetToolType == "systemTool"
        assert self.toolSaved.targetToolName == "system scanner"
        assert self.toolSaved.targetToolVersion == "2.0.1"
        assert self.toolSaved.targetId == 42
        assert self.toolSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.toolSaved.eventType == "toolStorageEvent"
        assert self.toolSaved.event == "tool saved"
        assert self.toolSaved.classType == "ToolSaved"
        assert self.toolSaved.className == "ToolSaved"
        assert self.toolSaved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolSaved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "save"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolStorageEvent"
        assert defaultEvt.event == "tool saved"
        assert defaultEvt.classType == "ToolSaved"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolSaved):
            raise defaultEvt
        with self.assertRaises(ToolStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ToolSaved(storageName=123)
        with self.assertRaises(TypeError):
            ToolSaved(storageAction=123)
        with self.assertRaises(TypeError):
            ToolSaved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolSaved.to_dict()
        createdEvent = ToolSaved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolSaved)
        assert isinstance(createdEvent, ToolStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolSaved.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolSaved.to_json()
        createdEvent = ToolSaved.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolSaved)
        assert isinstance(createdEvent, ToolStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolSaved.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolSaved.to_bytes()
        createdEvent = ToolSaved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolSaved)
        assert isinstance(createdEvent, ToolStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolSaved.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolSaved.set_target_from_tool, self.toolSaved.set_target_from_instance):
            self.toolSaved.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolSaved.targetId == 55
            assert self.toolSaved.targetClassUuid == sourceTool.uuid
            assert self.toolSaved.targetClassName == "CustomTool"
            assert self.toolSaved.targetClassId == 12
            assert self.toolSaved.targetClassCode == 0x120
            assert self.toolSaved.targetToolId == 77
            assert self.toolSaved.targetToolType == "customTool"
            assert self.toolSaved.targetToolName == "custom scanner"
            assert self.toolSaved.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolSaved.targetId == 55
            assert self.toolSaved.targetToolId == 77

        self.toolSaved.lock()
        assert self.toolSaved.set_target_from_tool(sourceTool) == False
        assert self.toolSaved.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolSaved.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolSaved.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolSaved.targetToolId == 88
        assert self.toolSaved.targetToolType == "updatedTool"
        assert self.toolSaved.targetToolName == "updated name"
        assert self.toolSaved.targetToolVersion == "2.0.4"
        assert self.toolSaved.targetId == 43
        assert self.toolSaved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolSaved(
            storageName="_identity",
            storageAction="save_identity",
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
            eventType="toolStorageEvent_identity",
            event="tool saved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolSaved_identity",
            description="instance of tool saved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolSaved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool saved event_identity",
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
                ToolSaved.__init_from_dict__(instance.to_dict()),
                ToolSaved.__init_from_json__(instance.to_json()),
                ToolSaved.__init_from_bytes__(instance.to_bytes())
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
