"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.systemToolEvents.operatingSystemToolEvents.operatingSystemToolEvent import *

class Test_operatingSystemToolEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemToolEvent

            attribute:
                operatingSystemToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    operatingSystemValue
                    operatingSystemAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_operatingSystemValue_conformity
                        check_operatingSystemAction_conformity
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
        self.operatingSystemToolEvent = OperatingSystemToolEvent(
            id=1,
            operatingSystemValue="release",
            operatingSystemAction="read",
            targetToolId=100,
            targetToolType="operatingSystemTool",
            targetToolName="os manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="operatingSystemToolEvent",
            event="operating system tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="OperatingSystemToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="OperatingSystemToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["operatingSystemToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.operatingSystemToolEvent, OperatingSystemToolEvent)
        assert isinstance(self.operatingSystemToolEvent, ToolEvent)
        assert isinstance(self.operatingSystemToolEvent, ClassEvent)
        assert isinstance(self.operatingSystemToolEvent, Event)
        assert isinstance(self.operatingSystemToolEvent, MainClass)
        assert isinstance(self.operatingSystemToolEvent, Exception)

        assert self.operatingSystemToolEvent.id == 1
        assert self.operatingSystemToolEvent.operatingSystemValue == "release"
        assert self.operatingSystemToolEvent.operatingSystemAction == "read"
        assert self.operatingSystemToolEvent.targetToolId == 100
        assert self.operatingSystemToolEvent.targetToolType == "operatingSystemTool"
        assert self.operatingSystemToolEvent.targetToolName == "os manager"
        assert self.operatingSystemToolEvent.targetToolVersion == "2.0.1"
        assert self.operatingSystemToolEvent.targetId == 42
        assert self.operatingSystemToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemToolEvent.eventType == "operatingSystemToolEvent"
        assert self.operatingSystemToolEvent.event == "operating system tool event"
        assert self.operatingSystemToolEvent.classType == "OperatingSystemToolEvent"
        assert self.operatingSystemToolEvent.className == "OperatingSystemToolEvent"
        assert self.operatingSystemToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = OperatingSystemToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.operatingSystemValue == ""
        assert defaultEvt.operatingSystemAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "operatingSystemToolEvent"
        assert defaultEvt.event == "operating system tool event"
        assert defaultEvt.classType == "OperatingSystemToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(OperatingSystemToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            OperatingSystemToolEvent(operatingSystemValue=123)
        with self.assertRaises(TypeError):
            OperatingSystemToolEvent(operatingSystemAction=123)
        with self.assertRaises(TypeError):
            OperatingSystemToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.operatingSystemToolEvent.to_dict()
        createdEvent = OperatingSystemToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, OperatingSystemToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.operatingSystemValue == "release"
        assert createdEvent.operatingSystemAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            OperatingSystemToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemToolEvent.__init_from_dict__({"operatingSystemValue": "release"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.operatingSystemToolEvent.to_json()
        createdEvent = OperatingSystemToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, OperatingSystemToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.operatingSystemValue == "release"
        assert createdEvent.operatingSystemAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            OperatingSystemToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemToolEvent.__init_from_json__(json.dumps({"operatingSystemValue": "release"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.operatingSystemToolEvent.to_bytes()
        createdEvent = OperatingSystemToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, OperatingSystemToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.operatingSystemValue == "release"
        assert createdEvent.operatingSystemAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            OperatingSystemToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemToolEvent.__init_from_bytes__(json.dumps({"operatingSystemValue": "release"}).encode(BYTES_ENCODING))


    ###properties###
    def test_operatingSystemValue(self):
        assert self.operatingSystemToolEvent.operatingSystemValue == "release"

    def test_operatingSystemValue_setter(self):
        self.operatingSystemToolEvent.operatingSystemValue = "updated"
        assert self.operatingSystemToolEvent.operatingSystemValue == "updated"

        self.operatingSystemToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.operatingSystemToolEvent.operatingSystemValue = "blocked"
        self.operatingSystemToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.operatingSystemToolEvent.operatingSystemValue = 123

    def test_operatingSystemAction(self):
        assert self.operatingSystemToolEvent.operatingSystemAction == "read"

    def test_operatingSystemAction_setter(self):
        self.operatingSystemToolEvent.operatingSystemAction = "updated"
        assert self.operatingSystemToolEvent.operatingSystemAction == "updated"

        self.operatingSystemToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.operatingSystemToolEvent.operatingSystemAction = "blocked"
        self.operatingSystemToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.operatingSystemToolEvent.operatingSystemAction = 123

    ###methods###
    """check methods"""
    def test_check_operatingSystemValue_conformity(self):
        assert self.operatingSystemToolEvent.check_operatingSystemValue_conformity() == True
        with mock.patch.object(self.operatingSystemToolEvent, "_operatingSystemValue", new=123):
            assert self.operatingSystemToolEvent.check_operatingSystemValue_conformity() == False
            assert self.operatingSystemToolEvent.check_attributes_conformity() == False
            assert self.operatingSystemToolEvent.to_dict() == {}
            assert str(self.operatingSystemToolEvent) == "class not conform"

    def test_check_operatingSystemAction_conformity(self):
        assert self.operatingSystemToolEvent.check_operatingSystemAction_conformity() == True
        with mock.patch.object(self.operatingSystemToolEvent, "_operatingSystemAction", new=123):
            assert self.operatingSystemToolEvent.check_operatingSystemAction_conformity() == False
            assert self.operatingSystemToolEvent.check_attributes_conformity() == False
            assert self.operatingSystemToolEvent.to_dict() == {}
            assert str(self.operatingSystemToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.operatingSystemToolEvent.check_attributes_conformity() == True

        with patch.object(ToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.operatingSystemToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "operatingSystemValue": "updated_operatingSystemValue",
            "operatingSystemAction": "updated_operatingSystemAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.operatingSystemToolEvent.update(updateData) == True
        assert self.operatingSystemToolEvent.id == 99
        assert self.operatingSystemToolEvent.operatingSystemValue == "updated_operatingSystemValue"
        assert self.operatingSystemToolEvent.operatingSystemAction == "updated_operatingSystemAction"
        assert self.operatingSystemToolEvent.targetId == 88

        assert self.operatingSystemToolEvent.update(False) == False
        assert self.operatingSystemToolEvent.update({"unknownOnly": 123}) == False

        self.operatingSystemToolEvent._readOnly = True
        assert self.operatingSystemToolEvent.update(updateData) == False
        self.operatingSystemToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.operatingSystemToolEvent.to_dict()
        assert data["operatingSystemValue"] == "release"
        assert data["operatingSystemAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.operatingSystemToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.operatingSystemToolEvent.to_dict()
        data["operatingSystemValue"] = "loaded_operatingSystemValue"
        data["operatingSystemAction"] = "loaded_operatingSystemAction"
        assert self.operatingSystemToolEvent.from_dict(data) == True
        assert self.operatingSystemToolEvent.operatingSystemValue == "loaded_operatingSystemValue"
        assert self.operatingSystemToolEvent.operatingSystemAction == "loaded_operatingSystemAction"

        assert self.operatingSystemToolEvent.from_dict(False) == False
        assert self.operatingSystemToolEvent.from_dict({"bad": "dict"}) == False

        self.operatingSystemToolEvent._readOnly = True
        assert self.operatingSystemToolEvent.from_dict(data) == False
        self.operatingSystemToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.operatingSystemToolEvent)
        assert "id: 1" in strOutput
        assert "operatingSystemValue: release" in strOutput
        assert "operatingSystemAction: read" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = OperatingSystemTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.operatingSystemToolEvent.set_target_from_tool, self.operatingSystemToolEvent.set_target_from_instance):
            self.operatingSystemToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.operatingSystemToolEvent.targetId == 55
            assert self.operatingSystemToolEvent.targetClassUuid == sourceTool.uuid
            assert self.operatingSystemToolEvent.targetClassName == "CustomTool"
            assert self.operatingSystemToolEvent.targetClassId == 12
            assert self.operatingSystemToolEvent.targetClassCode == 0x120
            assert self.operatingSystemToolEvent.targetToolId == 77
            assert self.operatingSystemToolEvent.targetToolType == "customTool"
            assert self.operatingSystemToolEvent.targetToolName == "custom scanner"
            assert self.operatingSystemToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.operatingSystemToolEvent.targetId == 55
            assert self.operatingSystemToolEvent.targetToolId == 77

        self.operatingSystemToolEvent.lock()
        assert self.operatingSystemToolEvent.set_target_from_tool(sourceTool) == False
        assert self.operatingSystemToolEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.operatingSystemToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "operatingSystemTool"
        assert data["targetToolName"] == "os manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = OperatingSystemToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "operatingSystemTool"
        assert rebuilt.targetToolName == "os manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.operatingSystemToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.operatingSystemToolEvent.targetToolId == 88
        assert self.operatingSystemToolEvent.targetToolType == "updatedTool"
        assert self.operatingSystemToolEvent.targetToolName == "updated name"
        assert self.operatingSystemToolEvent.targetToolVersion == "2.0.4"
        assert self.operatingSystemToolEvent.targetId == 43
        assert self.operatingSystemToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return OperatingSystemToolEvent(
            operatingSystemValue="_identity",
            operatingSystemAction="_identity",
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
            eventType="operatingSystemToolEvent_identity",
            event="operating system tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="OperatingSystemToolEvent_identity",
            description="instance of operating system tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="OperatingSystemToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an operating system tool event_identity",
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
                OperatingSystemToolEvent.__init_from_dict__(instance.to_dict()),
                OperatingSystemToolEvent.__init_from_json__(instance.to_json()),
                OperatingSystemToolEvent.__init_from_bytes__(instance.to_bytes())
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
