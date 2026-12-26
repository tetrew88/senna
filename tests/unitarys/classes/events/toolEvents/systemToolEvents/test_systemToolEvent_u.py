"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.systemToolEvents.systemToolEvent import *

class Test_systemToolEvent_u(unittest.TestCase):
    """
        testing class of the SystemToolEvent

            attribute:
                systemToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    systemValue
                    systemAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_systemValue_conformity
                        check_systemAction_conformity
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
        self.systemToolEvent = SystemToolEvent(
            id=1,
            systemValue="boot datetime",
            systemAction="read",
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="systemToolEvent",
            event="system tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="SystemToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="SystemToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["systemToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.systemToolEvent, SystemToolEvent)
        assert isinstance(self.systemToolEvent, ToolEvent)
        assert isinstance(self.systemToolEvent, ClassEvent)
        assert isinstance(self.systemToolEvent, Event)
        assert isinstance(self.systemToolEvent, MainClass)
        assert isinstance(self.systemToolEvent, Exception)

        assert self.systemToolEvent.id == 1
        assert self.systemToolEvent.systemValue == "boot datetime"
        assert self.systemToolEvent.systemAction == "read"
        assert self.systemToolEvent.targetToolId == 100
        assert self.systemToolEvent.targetToolType == "systemTool"
        assert self.systemToolEvent.targetToolName == "system manager"
        assert self.systemToolEvent.targetToolVersion == "2.0.1"
        assert self.systemToolEvent.targetId == 42
        assert self.systemToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemToolEvent.eventType == "systemToolEvent"
        assert self.systemToolEvent.event == "system tool event"
        assert self.systemToolEvent.classType == "SystemToolEvent"
        assert self.systemToolEvent.className == "SystemToolEvent"
        assert self.systemToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = SystemToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.systemValue == ""
        assert defaultEvt.systemAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "systemToolEvent"
        assert defaultEvt.event == "system tool event"
        assert defaultEvt.classType == "SystemToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(SystemToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            SystemToolEvent(systemValue=123)
        with self.assertRaises(TypeError):
            SystemToolEvent(systemAction=123)
        with self.assertRaises(TypeError):
            SystemToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.systemToolEvent.to_dict()
        createdEvent = SystemToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, SystemToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.systemValue == "boot datetime"
        assert createdEvent.systemAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            SystemToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemToolEvent.__init_from_dict__({"systemValue": "boot datetime"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.systemToolEvent.to_json()
        createdEvent = SystemToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, SystemToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.systemValue == "boot datetime"
        assert createdEvent.systemAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            SystemToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemToolEvent.__init_from_json__(json.dumps({"systemValue": "boot datetime"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.systemToolEvent.to_bytes()
        createdEvent = SystemToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, SystemToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.systemValue == "boot datetime"
        assert createdEvent.systemAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            SystemToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemToolEvent.__init_from_bytes__(json.dumps({"systemValue": "boot datetime"}).encode(BYTES_ENCODING))


    ###properties###
    def test_systemValue(self):
        assert self.systemToolEvent.systemValue == "boot datetime"

    def test_systemValue_setter(self):
        self.systemToolEvent.systemValue = "updated"
        assert self.systemToolEvent.systemValue == "updated"

        self.systemToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.systemToolEvent.systemValue = "blocked"
        self.systemToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.systemToolEvent.systemValue = 123

    def test_systemAction(self):
        assert self.systemToolEvent.systemAction == "read"

    def test_systemAction_setter(self):
        self.systemToolEvent.systemAction = "updated"
        assert self.systemToolEvent.systemAction == "updated"

        self.systemToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.systemToolEvent.systemAction = "blocked"
        self.systemToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.systemToolEvent.systemAction = 123

    ###methods###
    """check methods"""
    def test_check_systemValue_conformity(self):
        assert self.systemToolEvent.check_systemValue_conformity() == True
        with mock.patch.object(self.systemToolEvent, "_systemValue", new=123):
            assert self.systemToolEvent.check_systemValue_conformity() == False
            assert self.systemToolEvent.check_attributes_conformity() == False
            assert self.systemToolEvent.to_dict() == {}
            assert str(self.systemToolEvent) == "class not conform"

    def test_check_systemAction_conformity(self):
        assert self.systemToolEvent.check_systemAction_conformity() == True
        with mock.patch.object(self.systemToolEvent, "_systemAction", new=123):
            assert self.systemToolEvent.check_systemAction_conformity() == False
            assert self.systemToolEvent.check_attributes_conformity() == False
            assert self.systemToolEvent.to_dict() == {}
            assert str(self.systemToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.systemToolEvent.check_attributes_conformity() == True

        with patch.object(ToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.systemToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "systemValue": "updated_systemValue",
            "systemAction": "updated_systemAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.systemToolEvent.update(updateData) == True
        assert self.systemToolEvent.id == 99
        assert self.systemToolEvent.systemValue == "updated_systemValue"
        assert self.systemToolEvent.systemAction == "updated_systemAction"
        assert self.systemToolEvent.targetId == 88

        assert self.systemToolEvent.update(False) == False
        assert self.systemToolEvent.update({"unknownOnly": 123}) == False

        self.systemToolEvent._readOnly = True
        assert self.systemToolEvent.update(updateData) == False
        self.systemToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.systemToolEvent.to_dict()
        assert data["systemValue"] == "boot datetime"
        assert data["systemAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.systemToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.systemToolEvent.to_dict()
        data["systemValue"] = "loaded_systemValue"
        data["systemAction"] = "loaded_systemAction"
        assert self.systemToolEvent.from_dict(data) == True
        assert self.systemToolEvent.systemValue == "loaded_systemValue"
        assert self.systemToolEvent.systemAction == "loaded_systemAction"

        assert self.systemToolEvent.from_dict(False) == False
        assert self.systemToolEvent.from_dict({"bad": "dict"}) == False

        self.systemToolEvent._readOnly = True
        assert self.systemToolEvent.from_dict(data) == False
        self.systemToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.systemToolEvent)
        assert "id: 1" in strOutput
        assert "systemValue: boot datetime" in strOutput
        assert "systemAction: read" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = SystemTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.systemToolEvent.set_target_from_tool, self.systemToolEvent.set_target_from_instance):
            self.systemToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.systemToolEvent.targetId == 55
            assert self.systemToolEvent.targetClassUuid == sourceTool.uuid
            assert self.systemToolEvent.targetClassName == "CustomTool"
            assert self.systemToolEvent.targetClassId == 12
            assert self.systemToolEvent.targetClassCode == 0x120
            assert self.systemToolEvent.targetToolId == 77
            assert self.systemToolEvent.targetToolType == "customTool"
            assert self.systemToolEvent.targetToolName == "custom scanner"
            assert self.systemToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.systemToolEvent.targetId == 55
            assert self.systemToolEvent.targetToolId == 77

        self.systemToolEvent.lock()
        assert self.systemToolEvent.set_target_from_tool(sourceTool) == False
        assert self.systemToolEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.systemToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = SystemToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.systemToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.systemToolEvent.targetToolId == 88
        assert self.systemToolEvent.targetToolType == "updatedTool"
        assert self.systemToolEvent.targetToolName == "updated name"
        assert self.systemToolEvent.targetToolVersion == "2.0.4"
        assert self.systemToolEvent.targetId == 43
        assert self.systemToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return SystemToolEvent(
            systemValue="_identity",
            systemAction="_identity",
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
            eventType="systemToolEvent_identity",
            event="system tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="SystemToolEvent_identity",
            description="instance of system tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="SystemToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a system tool event_identity",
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
                SystemToolEvent.__init_from_dict__(instance.to_dict()),
                SystemToolEvent.__init_from_json__(instance.to_json()),
                SystemToolEvent.__init_from_bytes__(instance.to_bytes())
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
