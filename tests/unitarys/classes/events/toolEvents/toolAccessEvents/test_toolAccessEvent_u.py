"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolAccessEvent import *

class Test_toolAccessEvent_u(unittest.TestCase):
    """
        testing class of the ToolAccessEvent

            attribute:
                toolAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
        self.toolAccessEvent = ToolAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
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
            eventType="toolAccessEvent",
            event="tool access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolAccessEvent, ToolAccessEvent)
        assert isinstance(self.toolAccessEvent, ClassAccessEvent)
        assert isinstance(self.toolAccessEvent, ToolEvent)
        assert isinstance(self.toolAccessEvent, ClassEvent)
        assert isinstance(self.toolAccessEvent, Event)
        assert isinstance(self.toolAccessEvent, MainClass)
        assert isinstance(self.toolAccessEvent, Exception)

        assert self.toolAccessEvent.id == 1
        assert self.toolAccessEvent.accessorName == "audit_service"
        assert self.toolAccessEvent.accessType == "inspect"
        assert self.toolAccessEvent.targetToolId == 100
        assert self.toolAccessEvent.targetToolType == "systemTool"
        assert self.toolAccessEvent.targetToolName == "system scanner"
        assert self.toolAccessEvent.targetToolVersion == "2.0.1"
        assert self.toolAccessEvent.targetId == 42
        assert self.toolAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.toolAccessEvent.eventType == "toolAccessEvent"
        assert self.toolAccessEvent.classType == "ToolAccessEvent"
        assert self.toolAccessEvent.className == "ToolAccessEvent"
        assert self.toolAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ToolAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "toolAccessEvent"
        assert defaultEvent.event == "tool access event"
        assert defaultEvent.classType == "ToolAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ToolAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(ToolEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ToolAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            ToolAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            ToolAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolAccessEvent.to_dict()
        createdEvent = ToolAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolAccessEvent.to_json()
        createdEvent = ToolAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolAccessEvent)
        assert createdEvent.accessorName == self.toolAccessEvent.accessorName
        assert createdEvent.accessType == self.toolAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolAccessEvent.to_bytes()
        createdEvent = ToolAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolAccessEvent)
        assert createdEvent.accessorName == self.toolAccessEvent.accessorName
        assert createdEvent.accessType == self.toolAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.toolAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.toolAccessEvent.accessorName = "monitor_node"
        assert self.toolAccessEvent.accessorName == "monitor_node"

        self.toolAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolAccessEvent.accessorName = "blocked"
        self.toolAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.toolAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.toolAccessEvent.accessType = "verify"
        assert self.toolAccessEvent.accessType == "verify"

        self.toolAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolAccessEvent.accessType = "blocked"
        self.toolAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.toolAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.toolAccessEvent, "_accessorName", new=123):
            assert self.toolAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.toolAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.toolAccessEvent, "_accessType", new=123):
            assert self.toolAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolAccessEvent.check_attributes_conformity() == False

        with patch.object(self.toolAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.toolAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolAccessEvent.update(updateData) == True
        assert self.toolAccessEvent.id == 99
        assert self.toolAccessEvent.accessorName == "security_daemon"
        assert self.toolAccessEvent.accessType == "verify"
        assert self.toolAccessEvent.targetId == 88

        assert self.toolAccessEvent.update(False) == False
        assert self.toolAccessEvent.update({"unknownOnly": 123}) == False

        self.toolAccessEvent._readOnly = True
        assert self.toolAccessEvent.update(updateData) == False
        self.toolAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.toolAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.toolAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolAccessEvent, 'check_conformity', return_value=False):
            assert self.toolAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.toolAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.toolAccessEvent.from_dict(data) == True
        assert self.toolAccessEvent.accessorName == "cli_inspector"
        assert self.toolAccessEvent.accessType == "read"

        assert self.toolAccessEvent.from_dict(False) == False
        assert self.toolAccessEvent.from_dict({"bad": "dict"}) == False

        self.toolAccessEvent._readOnly = True
        assert self.toolAccessEvent.from_dict(data) == False
        self.toolAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.toolAccessEvent, 'check_conformity', return_value=False):
            assert str(self.toolAccessEvent) == "class not conform"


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

        for setTarget in (self.toolAccessEvent.set_target_from_tool, self.toolAccessEvent.set_target_from_instance):
            self.toolAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolAccessEvent.targetId == 55
            assert self.toolAccessEvent.targetClassUuid == sourceTool.uuid
            assert self.toolAccessEvent.targetClassName == "CustomTool"
            assert self.toolAccessEvent.targetClassId == 12
            assert self.toolAccessEvent.targetClassCode == 0x120
            assert self.toolAccessEvent.targetToolId == 77
            assert self.toolAccessEvent.targetToolType == "customTool"
            assert self.toolAccessEvent.targetToolName == "custom scanner"
            assert self.toolAccessEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolAccessEvent.targetId == 55
            assert self.toolAccessEvent.targetToolId == 77

        self.toolAccessEvent.lock()
        assert self.toolAccessEvent.set_target_from_tool(sourceTool) == False
        assert self.toolAccessEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolAccessEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolAccessEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolAccessEvent.targetToolId == 88
        assert self.toolAccessEvent.targetToolType == "updatedTool"
        assert self.toolAccessEvent.targetToolName == "updated name"
        assert self.toolAccessEvent.targetToolVersion == "2.0.4"
        assert self.toolAccessEvent.targetId == 43
        assert self.toolAccessEvent.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolAccessEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolAccessEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolAccessEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolAccessEvent(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolAccessEvent, attrName, new=badValue):
                assert self.toolAccessEvent.check_attributes_conformity() == False
                assert self.toolAccessEvent.to_dict() == {}
                assert str(self.toolAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolAccessEvent.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolAccessEvent)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="toolAccessEvent_identity",
            event="tool access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolAccessEvent_identity",
            description="instance of tool access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool access event_identity",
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
                ToolAccessEvent.__init_from_dict__(instance.to_dict()),
                ToolAccessEvent.__init_from_json__(instance.to_json()),
                ToolAccessEvent.__init_from_bytes__(instance.to_bytes())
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
