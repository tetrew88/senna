"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolLoaded import *

class Test_toolLoaded_u(unittest.TestCase):
    """
        testing class of the ToolLoaded

            attribute:
                toolLoaded: class to test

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
        self.toolLoaded = ToolLoaded(
            id=1,
            storageName="sqlite_store",
            storageAction="load",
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
            event="tool loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolLoaded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolLoaded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolLoadedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolLoaded, ToolLoaded)
        assert isinstance(self.toolLoaded, ToolStorageEvent)
        assert isinstance(self.toolLoaded, ClassStorageEvent)
        assert isinstance(self.toolLoaded, ToolEvent)
        assert isinstance(self.toolLoaded, ClassEvent)
        assert isinstance(self.toolLoaded, Event)
        assert isinstance(self.toolLoaded, MainClass)
        assert isinstance(self.toolLoaded, Exception)

        assert self.toolLoaded.id == 1
        assert self.toolLoaded.storageName == "sqlite_store"
        assert self.toolLoaded.storageAction == "load"
        assert self.toolLoaded.targetToolId == 100
        assert self.toolLoaded.targetToolType == "systemTool"
        assert self.toolLoaded.targetToolName == "system scanner"
        assert self.toolLoaded.targetToolVersion == "2.0.1"
        assert self.toolLoaded.targetId == 42
        assert self.toolLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.toolLoaded.eventType == "toolStorageEvent"
        assert self.toolLoaded.event == "tool loaded"
        assert self.toolLoaded.classType == "ToolLoaded"
        assert self.toolLoaded.className == "ToolLoaded"
        assert self.toolLoaded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ToolLoaded(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "load"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "toolStorageEvent"
        assert defaultEvt.event == "tool loaded"
        assert defaultEvt.classType == "ToolLoaded"
        assert defaultEvt.isConform == True

        with self.assertRaises(ToolLoaded):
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
            ToolLoaded(storageName=123)
        with self.assertRaises(TypeError):
            ToolLoaded(storageAction=123)
        with self.assertRaises(TypeError):
            ToolLoaded(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolLoaded.to_dict()
        createdEvent = ToolLoaded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolLoaded)
        assert isinstance(createdEvent, ToolStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolLoaded.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolLoaded.to_json()
        createdEvent = ToolLoaded.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolLoaded)
        assert isinstance(createdEvent, ToolStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolLoaded.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolLoaded.to_bytes()
        createdEvent = ToolLoaded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolLoaded)
        assert isinstance(createdEvent, ToolStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolLoaded.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolLoaded.set_target_from_tool, self.toolLoaded.set_target_from_instance):
            self.toolLoaded.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolLoaded.targetId == 55
            assert self.toolLoaded.targetClassUuid == sourceTool.uuid
            assert self.toolLoaded.targetClassName == "CustomTool"
            assert self.toolLoaded.targetClassId == 12
            assert self.toolLoaded.targetClassCode == 0x120
            assert self.toolLoaded.targetToolId == 77
            assert self.toolLoaded.targetToolType == "customTool"
            assert self.toolLoaded.targetToolName == "custom scanner"
            assert self.toolLoaded.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolLoaded.targetId == 55
            assert self.toolLoaded.targetToolId == 77

        self.toolLoaded.lock()
        assert self.toolLoaded.set_target_from_tool(sourceTool) == False
        assert self.toolLoaded.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolLoaded.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolLoaded.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolLoaded.targetToolId == 88
        assert self.toolLoaded.targetToolType == "updatedTool"
        assert self.toolLoaded.targetToolName == "updated name"
        assert self.toolLoaded.targetToolVersion == "2.0.4"
        assert self.toolLoaded.targetId == 43
        assert self.toolLoaded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolLoaded(
            storageName="_identity",
            storageAction="load_identity",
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
            event="tool loaded_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolLoaded_identity",
            description="instance of tool loaded event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolLoaded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool loaded event_identity",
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
                ToolLoaded.__init_from_dict__(instance.to_dict()),
                ToolLoaded.__init_from_json__(instance.to_json()),
                ToolLoaded.__init_from_bytes__(instance.to_bytes())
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
