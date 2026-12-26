"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.systemToolEvents.systemStockageToolEvents.systemStockageToolEvent import *

class Test_systemStockageToolEvent_u(unittest.TestCase):
    """
        testing class of the SystemStockageToolEvent

            attribute:
                systemStockageToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stockagePath
                    stockageAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stockagePath_conformity
                        check_stockageAction_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.systemStockageToolEvent = SystemStockageToolEvent(
            id=1,
            stockagePath="C:/",
            stockageAction="search",
            targetToolId=100,
            targetToolType="systemStockageTool",
            targetToolName="stockage manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="systemStockageToolEvent",
            event="system stockage tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="SystemStockageToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="SystemStockageToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["systemStockageToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.systemStockageToolEvent, SystemStockageToolEvent)
        assert isinstance(self.systemStockageToolEvent, ToolEvent)
        assert isinstance(self.systemStockageToolEvent, ClassEvent)
        assert isinstance(self.systemStockageToolEvent, Event)
        assert isinstance(self.systemStockageToolEvent, MainClass)
        assert isinstance(self.systemStockageToolEvent, Exception)

        assert self.systemStockageToolEvent.id == 1
        assert self.systemStockageToolEvent.stockagePath == "C:/"
        assert self.systemStockageToolEvent.stockageAction == "search"
        assert self.systemStockageToolEvent.targetToolId == 100
        assert self.systemStockageToolEvent.targetToolType == "systemStockageTool"
        assert self.systemStockageToolEvent.targetToolName == "stockage manager"
        assert self.systemStockageToolEvent.targetToolVersion == "2.0.1"
        assert self.systemStockageToolEvent.targetId == 42
        assert self.systemStockageToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageToolEvent.eventType == "systemStockageToolEvent"
        assert self.systemStockageToolEvent.event == "system stockage tool event"
        assert self.systemStockageToolEvent.classType == "SystemStockageToolEvent"
        assert self.systemStockageToolEvent.className == "SystemStockageToolEvent"
        assert self.systemStockageToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = SystemStockageToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stockagePath == ""
        assert defaultEvt.stockageAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "systemStockageToolEvent"
        assert defaultEvt.event == "system stockage tool event"
        assert defaultEvt.classType == "SystemStockageToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(SystemStockageToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            SystemStockageToolEvent(stockagePath=123)
        with self.assertRaises(TypeError):
            SystemStockageToolEvent(stockageAction=123)
        with self.assertRaises(TypeError):
            SystemStockageToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.systemStockageToolEvent.to_dict()
        createdEvent = SystemStockageToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, SystemStockageToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stockagePath == "C:/"
        assert createdEvent.stockageAction == "search"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            SystemStockageToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageToolEvent.__init_from_dict__({"stockagePath": "C:/"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.systemStockageToolEvent.to_json()
        createdEvent = SystemStockageToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, SystemStockageToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.stockagePath == "C:/"
        assert createdEvent.stockageAction == "search"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            SystemStockageToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageToolEvent.__init_from_json__(json.dumps({"stockagePath": "C:/"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.systemStockageToolEvent.to_bytes()
        createdEvent = SystemStockageToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, SystemStockageToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.stockagePath == "C:/"
        assert createdEvent.stockageAction == "search"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            SystemStockageToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageToolEvent.__init_from_bytes__(json.dumps({"stockagePath": "C:/"}).encode(BYTES_ENCODING))


    ###properties###
    def test_stockagePath(self):
        assert self.systemStockageToolEvent.stockagePath == "C:/"

    def test_stockagePath_setter(self):
        self.systemStockageToolEvent.stockagePath = "updated"
        assert self.systemStockageToolEvent.stockagePath == "updated"

        self.systemStockageToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.systemStockageToolEvent.stockagePath = "blocked"
        self.systemStockageToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.systemStockageToolEvent.stockagePath = 123

    def test_stockageAction(self):
        assert self.systemStockageToolEvent.stockageAction == "search"

    def test_stockageAction_setter(self):
        self.systemStockageToolEvent.stockageAction = "updated"
        assert self.systemStockageToolEvent.stockageAction == "updated"

        self.systemStockageToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.systemStockageToolEvent.stockageAction = "blocked"
        self.systemStockageToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.systemStockageToolEvent.stockageAction = 123

    ###methods###
    """check methods"""
    def test_check_stockagePath_conformity(self):
        assert self.systemStockageToolEvent.check_stockagePath_conformity() == True
        with mock.patch.object(self.systemStockageToolEvent, "_stockagePath", new=123):
            assert self.systemStockageToolEvent.check_stockagePath_conformity() == False
            assert self.systemStockageToolEvent.check_attributes_conformity() == False
            assert self.systemStockageToolEvent.to_dict() == {}
            assert str(self.systemStockageToolEvent) == "class not conform"

    def test_check_stockageAction_conformity(self):
        assert self.systemStockageToolEvent.check_stockageAction_conformity() == True
        with mock.patch.object(self.systemStockageToolEvent, "_stockageAction", new=123):
            assert self.systemStockageToolEvent.check_stockageAction_conformity() == False
            assert self.systemStockageToolEvent.check_attributes_conformity() == False
            assert self.systemStockageToolEvent.to_dict() == {}
            assert str(self.systemStockageToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.systemStockageToolEvent.check_attributes_conformity() == True

        with patch.object(ToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.systemStockageToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stockagePath": "updated_stockagePath",
            "stockageAction": "updated_stockageAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.systemStockageToolEvent.update(updateData) == True
        assert self.systemStockageToolEvent.id == 99
        assert self.systemStockageToolEvent.stockagePath == "updated_stockagePath"
        assert self.systemStockageToolEvent.stockageAction == "updated_stockageAction"
        assert self.systemStockageToolEvent.targetId == 88

        assert self.systemStockageToolEvent.update(False) == False
        assert self.systemStockageToolEvent.update({"unknownOnly": 123}) == False

        self.systemStockageToolEvent._readOnly = True
        assert self.systemStockageToolEvent.update(updateData) == False
        self.systemStockageToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.systemStockageToolEvent.to_dict()
        assert data["stockagePath"] == "C:/"
        assert data["stockageAction"] == "search"
        assert "checksum" in data
        assert "checksum" not in self.systemStockageToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.systemStockageToolEvent.to_dict()
        data["stockagePath"] = "loaded_stockagePath"
        data["stockageAction"] = "loaded_stockageAction"
        assert self.systemStockageToolEvent.from_dict(data) == True
        assert self.systemStockageToolEvent.stockagePath == "loaded_stockagePath"
        assert self.systemStockageToolEvent.stockageAction == "loaded_stockageAction"

        assert self.systemStockageToolEvent.from_dict(False) == False
        assert self.systemStockageToolEvent.from_dict({"bad": "dict"}) == False

        self.systemStockageToolEvent._readOnly = True
        assert self.systemStockageToolEvent.from_dict(data) == False
        self.systemStockageToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.systemStockageToolEvent)
        assert "id: 1" in strOutput
        assert "stockagePath: C:/" in strOutput
        assert "stockageAction: search" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = SystemStockageTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.systemStockageToolEvent.set_target_from_tool, self.systemStockageToolEvent.set_target_from_instance):
            self.systemStockageToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.systemStockageToolEvent.targetId == 55
            assert self.systemStockageToolEvent.targetClassUuid == sourceTool.uuid
            assert self.systemStockageToolEvent.targetClassName == "CustomTool"
            assert self.systemStockageToolEvent.targetClassId == 12
            assert self.systemStockageToolEvent.targetClassCode == 0x120
            assert self.systemStockageToolEvent.targetToolId == 77
            assert self.systemStockageToolEvent.targetToolType == "customTool"
            assert self.systemStockageToolEvent.targetToolName == "custom scanner"
            assert self.systemStockageToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.systemStockageToolEvent.targetId == 55
            assert self.systemStockageToolEvent.targetToolId == 77

        self.systemStockageToolEvent.lock()
        assert self.systemStockageToolEvent.set_target_from_tool(sourceTool) == False
        assert self.systemStockageToolEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.systemStockageToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemStockageTool"
        assert data["targetToolName"] == "stockage manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = SystemStockageToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemStockageTool"
        assert rebuilt.targetToolName == "stockage manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.systemStockageToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.systemStockageToolEvent.targetToolId == 88
        assert self.systemStockageToolEvent.targetToolType == "updatedTool"
        assert self.systemStockageToolEvent.targetToolName == "updated name"
        assert self.systemStockageToolEvent.targetToolVersion == "2.0.4"
        assert self.systemStockageToolEvent.targetId == 43
        assert self.systemStockageToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return SystemStockageToolEvent(
            stockagePath="_identity",
            stockageAction="_identity",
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
            eventType="systemStockageToolEvent_identity",
            event="system stockage tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="SystemStockageToolEvent_identity",
            description="instance of system stockage tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="SystemStockageToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a system stockage tool event_identity",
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
                SystemStockageToolEvent.__init_from_dict__(instance.to_dict()),
                SystemStockageToolEvent.__init_from_json__(instance.to_json()),
                SystemStockageToolEvent.__init_from_bytes__(instance.to_bytes())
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
