"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolSerializationEvent import *

class Test_toolSerializationEvent_u(unittest.TestCase):
    """
        testing class of the ToolSerializationEvent

            attribute:
                toolSerializationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    serializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_serializationFormat_conformity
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
        self.toolSerializationEvent = ToolSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="toolSerializationEvent",
            event="tool serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ToolSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolSerializationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolSerializationEvent, ToolSerializationEvent)
        assert isinstance(self.toolSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.toolSerializationEvent, ToolEvent)
        assert isinstance(self.toolSerializationEvent, ClassEvent)
        assert isinstance(self.toolSerializationEvent, Event)
        assert isinstance(self.toolSerializationEvent, MainClass)
        assert isinstance(self.toolSerializationEvent, Exception)

        assert self.toolSerializationEvent.id == 1
        assert self.toolSerializationEvent.serializationFormat == "json"
        assert self.toolSerializationEvent.targetToolId == 100
        assert self.toolSerializationEvent.targetToolType == "systemTool"
        assert self.toolSerializationEvent.targetToolName == "system scanner"
        assert self.toolSerializationEvent.targetToolVersion == "2.0.1"
        assert self.toolSerializationEvent.targetId == 42
        assert self.toolSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.toolSerializationEvent.eventType == "toolSerializationEvent"
        assert self.toolSerializationEvent.classType == "ToolSerializationEvent"
        assert self.toolSerializationEvent.className == "ToolSerializationEvent"
        assert self.toolSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ToolSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "toolSerializationEvent"
        assert defaultEvent.event == "tool serialization event"
        assert defaultEvent.classType == "ToolSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ToolSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ToolEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ToolSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            ToolSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolSerializationEvent.to_dict()
        createdEvent = ToolSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ToolSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolSerializationEvent.to_json()
        createdEvent = ToolSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ToolSerializationEvent)
        assert createdEvent.serializationFormat == self.toolSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolSerializationEvent.to_bytes()
        createdEvent = ToolSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ToolSerializationEvent)
        assert createdEvent.serializationFormat == self.toolSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ToolSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.toolSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.toolSerializationEvent.serializationFormat = "bytes"
        assert self.toolSerializationEvent.serializationFormat == "bytes"

        self.toolSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.toolSerializationEvent.serializationFormat = "dict"
        self.toolSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.toolSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.toolSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.toolSerializationEvent, "_serializationFormat", new=123):
            assert self.toolSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.toolSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.toolSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.toolSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.toolSerializationEvent.update(updateData) == True
        assert self.toolSerializationEvent.id == 99
        assert self.toolSerializationEvent.serializationFormat == "bytes"
        assert self.toolSerializationEvent.targetId == 88

        assert self.toolSerializationEvent.update(False) == False
        assert self.toolSerializationEvent.update({"unknownOnly": 123}) == False

        self.toolSerializationEvent._readOnly = True
        assert self.toolSerializationEvent.update(updateData) == False
        self.toolSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.toolSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.toolSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.toolSerializationEvent, 'check_conformity', return_value=False):
            assert self.toolSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.toolSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.toolSerializationEvent.from_dict(data) == True
        assert self.toolSerializationEvent.serializationFormat == "dict"
        assert self.toolSerializationEvent.targetId == 77

        assert self.toolSerializationEvent.from_dict(False) == False
        assert self.toolSerializationEvent.from_dict({"bad": "dict"}) == False

        self.toolSerializationEvent._readOnly = True
        assert self.toolSerializationEvent.from_dict(data) == False
        self.toolSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.toolSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.toolSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.toolSerializationEvent) == "class not conform"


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

        for setTarget in (self.toolSerializationEvent.set_target_from_tool, self.toolSerializationEvent.set_target_from_instance):
            self.toolSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolSerializationEvent.targetId == 55
            assert self.toolSerializationEvent.targetClassUuid == sourceTool.uuid
            assert self.toolSerializationEvent.targetClassName == "CustomTool"
            assert self.toolSerializationEvent.targetClassId == 12
            assert self.toolSerializationEvent.targetClassCode == 0x120
            assert self.toolSerializationEvent.targetToolId == 77
            assert self.toolSerializationEvent.targetToolType == "customTool"
            assert self.toolSerializationEvent.targetToolName == "custom scanner"
            assert self.toolSerializationEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolSerializationEvent.targetId == 55
            assert self.toolSerializationEvent.targetToolId == 77

        self.toolSerializationEvent.lock()
        assert self.toolSerializationEvent.set_target_from_tool(sourceTool) == False
        assert self.toolSerializationEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolSerializationEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolSerializationEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolSerializationEvent.targetToolId == 88
        assert self.toolSerializationEvent.targetToolType == "updatedTool"
        assert self.toolSerializationEvent.targetToolName == "updated name"
        assert self.toolSerializationEvent.targetToolVersion == "2.0.4"
        assert self.toolSerializationEvent.targetId == 43
        assert self.toolSerializationEvent.readOnly == True


    def test_target_tool_creation(self):
        with self.assertRaises(TypeError):
            ToolSerializationEvent(targetToolId="bad_int")
        with self.assertRaises(TypeError):
            ToolSerializationEvent(targetToolType=123)
        with self.assertRaises(TypeError):
            ToolSerializationEvent(targetToolName=123)
        with self.assertRaises(TypeError):
            ToolSerializationEvent(targetToolVersion=123)


    def test_target_tool_conformity(self):
        for attrName, badValue in [
            ("_targetToolId", "bad"),
            ("_targetToolType", 123),
            ("_targetToolName", 123),
            ("_targetToolVersion", 123),
        ]:
            with patch.object(self.toolSerializationEvent, attrName, new=badValue):
                assert self.toolSerializationEvent.check_attributes_conformity() == False
                assert self.toolSerializationEvent.to_dict() == {}
                assert str(self.toolSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.toolSerializationEvent.check_attributes_conformity() == False


    def test_target_tool_str(self):
        strOutput = str(self.toolSerializationEvent)
        assert "targetToolId: 100" in strOutput
        assert "targetToolType: systemTool" in strOutput
        assert "targetToolName: system scanner" in strOutput
        assert "targetToolVersion: 2.0.1" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolSerializationEvent(
            serializationFormat="json_identity",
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
            eventType="toolSerializationEvent_identity",
            event="tool serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolSerializationEvent_identity",
            description="instance of tool serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool serialization event_identity",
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
                ToolSerializationEvent.__init_from_dict__(instance.to_dict()),
                ToolSerializationEvent.__init_from_json__(instance.to_json()),
                ToolSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
