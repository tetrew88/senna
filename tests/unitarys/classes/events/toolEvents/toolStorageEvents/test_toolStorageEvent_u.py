"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolStorageEvent import *

class Test_toolStorageEvent_u(unittest.TestCase):
    """
        testing class of the ToolStorageEvent

            attribute:
                toolStorageEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    storageName
                    storageAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_storageName_conformity
                        check_storageAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.toolStorageEvent = ToolStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            event="tool storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolStorageEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolStorageEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolStorageEvent, ToolStorageEvent)
        assert isinstance(self.toolStorageEvent, ClassStorageEvent)
        assert isinstance(self.toolStorageEvent, ToolEvent)
        assert isinstance(self.toolStorageEvent, ClassEvent)
        assert isinstance(self.toolStorageEvent, Event)
        assert isinstance(self.toolStorageEvent, MainClass)
        assert isinstance(self.toolStorageEvent, Exception)

        assert self.toolStorageEvent.id == 1
        assert self.toolStorageEvent.storageName == "memory_registry"
        assert self.toolStorageEvent.storageAction == "register"
        assert self.toolStorageEvent.targetToolId == 100
        assert self.toolStorageEvent.targetToolType == "systemTool"
        assert self.toolStorageEvent.targetToolName == "system scanner"
        assert self.toolStorageEvent.targetToolVersion == "2.0.1"
        assert self.toolStorageEvent.targetId == 42
        assert self.toolStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.toolStorageEvent.eventType == "toolStorageEvent"
        assert self.toolStorageEvent.classType == "ToolStorageEvent"
        assert self.toolStorageEvent.className == "ToolStorageEvent"
        assert self.toolStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ToolStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "toolStorageEvent"
        assert defaultEvent.event == "tool storage event"
        assert defaultEvent.classType == "ToolStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ToolStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(ToolEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ToolStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            ToolStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            ToolStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolStorageEvent.to_dict()
        createdEvent = ToolStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolStorageEvent.to_json()
        createdEvent = ToolStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolStorageEvent)
        assert createdEvent.storageName == self.toolStorageEvent.storageName
        assert createdEvent.storageAction == self.toolStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolStorageEvent.to_bytes()
        createdEvent = ToolStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolStorageEvent)
        assert createdEvent.storageName == self.toolStorageEvent.storageName
        assert createdEvent.storageAction == self.toolStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.toolStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.toolStorageEvent.storageName = "sqlite_db"
        assert self.toolStorageEvent.storageName == "sqlite_db"

        self.toolStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolStorageEvent.storageName = "blocked"
        self.toolStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.toolStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.toolStorageEvent.storageAction = "save"
        assert self.toolStorageEvent.storageAction == "save"

        self.toolStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolStorageEvent.storageAction = "blocked"
        self.toolStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.toolStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.toolStorageEvent, "_storageName", new=123):
            assert self.toolStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.toolStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.toolStorageEvent, "_storageAction", new=123):
            assert self.toolStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolStorageEvent.check_attributes_conformity() == False

        with patch.object(self.toolStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.toolStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolStorageEvent.update(updateData) == True
        assert self.toolStorageEvent.id == 99
        assert self.toolStorageEvent.storageName == "redis_cache"
        assert self.toolStorageEvent.storageAction == "load"
        assert self.toolStorageEvent.targetId == 88

        assert self.toolStorageEvent.update(False) == False
        assert self.toolStorageEvent.update({"unknownOnly": 123}) == False

        self.toolStorageEvent._readOnly = True
        assert self.toolStorageEvent.update(updateData) == False
        self.toolStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.toolStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.toolStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolStorageEvent, 'check_conformity', return_value=False):
            assert self.toolStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.toolStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.toolStorageEvent.from_dict(data) == True
        assert self.toolStorageEvent.storageName == "file_store"
        assert self.toolStorageEvent.storageAction == "save"

        assert self.toolStorageEvent.from_dict(False) == False
        assert self.toolStorageEvent.from_dict({"bad": "dict"}) == False

        self.toolStorageEvent._readOnly = True
        assert self.toolStorageEvent.from_dict(data) == False
        self.toolStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.toolStorageEvent, 'check_conformity', return_value=False):
            assert str(self.toolStorageEvent) == "class not conform"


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

        for setTarget in (self.toolStorageEvent.set_target_from_tool, self.toolStorageEvent.set_target_from_instance):
            self.toolStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolStorageEvent.targetId == 55
            assert self.toolStorageEvent.targetClassUuid == sourceTool.uuid
            assert self.toolStorageEvent.targetClassName == "CustomTool"
            assert self.toolStorageEvent.targetClassId == 12
            assert self.toolStorageEvent.targetClassCode == 0x120
            assert self.toolStorageEvent.targetToolId == 77
            assert self.toolStorageEvent.targetToolType == "customTool"
            assert self.toolStorageEvent.targetToolName == "custom scanner"
            assert self.toolStorageEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolStorageEvent.targetId == 55
            assert self.toolStorageEvent.targetToolId == 77

        self.toolStorageEvent.lock()
        assert self.toolStorageEvent.set_target_from_tool(sourceTool) == False
        assert self.toolStorageEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolStorageEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolStorageEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolStorageEvent.targetToolId == 88
        assert self.toolStorageEvent.targetToolType == "updatedTool"
        assert self.toolStorageEvent.targetToolName == "updated name"
        assert self.toolStorageEvent.targetToolVersion == "2.0.4"
        assert self.toolStorageEvent.targetId == 43
        assert self.toolStorageEvent.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolStorageEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolStorageEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolStorageEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolStorageEvent(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolStorageEvent, attrName, new=badValue):
                assert self.toolStorageEvent.check_attributes_conformity() == False
                assert self.toolStorageEvent.to_dict() == {}
                assert str(self.toolStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolStorageEvent.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolStorageEvent)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolStorageEvent(
            storageName="_identity",
            storageAction="_identity",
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
            event="tool storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolStorageEvent_identity",
            description="instance of tool storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool storage event_identity",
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
                ToolStorageEvent.__init_from_dict__(instance.to_dict()),
                ToolStorageEvent.__init_from_json__(instance.to_json()),
                ToolStorageEvent.__init_from_bytes__(instance.to_bytes())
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
