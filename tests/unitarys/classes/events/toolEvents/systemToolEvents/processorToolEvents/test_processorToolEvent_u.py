"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.systemToolEvents.processorToolEvents.processorToolEvent import *

class Test_processorToolEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorToolEvent

            attribute:
                processorToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    processorValue
                    processorAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_processorValue_conformity
                        check_processorAction_conformity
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
        self.processorToolEvent = ProcessorToolEvent(
            id=1,
            processorValue="usage",
            processorAction="measure",
            targetToolId=100,
            targetToolType="processorTool",
            targetToolName="processor manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="processorToolEvent",
            event="processor tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ProcessorToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ProcessorToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["processorToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.processorToolEvent, ProcessorToolEvent)
        assert isinstance(self.processorToolEvent, ToolEvent)
        assert isinstance(self.processorToolEvent, ClassEvent)
        assert isinstance(self.processorToolEvent, Event)
        assert isinstance(self.processorToolEvent, MainClass)
        assert isinstance(self.processorToolEvent, Exception)

        assert self.processorToolEvent.id == 1
        assert self.processorToolEvent.processorValue == "usage"
        assert self.processorToolEvent.processorAction == "measure"
        assert self.processorToolEvent.targetToolId == 100
        assert self.processorToolEvent.targetToolType == "processorTool"
        assert self.processorToolEvent.targetToolName == "processor manager"
        assert self.processorToolEvent.targetToolVersion == "2.0.1"
        assert self.processorToolEvent.targetId == 42
        assert self.processorToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorToolEvent.eventType == "processorToolEvent"
        assert self.processorToolEvent.event == "processor tool event"
        assert self.processorToolEvent.classType == "ProcessorToolEvent"
        assert self.processorToolEvent.className == "ProcessorToolEvent"
        assert self.processorToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ProcessorToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.processorValue == ""
        assert defaultEvt.processorAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "processorToolEvent"
        assert defaultEvt.event == "processor tool event"
        assert defaultEvt.classType == "ProcessorToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(ProcessorToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ProcessorToolEvent(processorValue=123)
        with self.assertRaises(TypeError):
            ProcessorToolEvent(processorAction=123)
        with self.assertRaises(TypeError):
            ProcessorToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.processorToolEvent.to_dict()
        createdEvent = ProcessorToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ProcessorToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.processorValue == "usage"
        assert createdEvent.processorAction == "measure"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ProcessorToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorToolEvent.__init_from_dict__({"processorValue": "usage"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.processorToolEvent.to_json()
        createdEvent = ProcessorToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ProcessorToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.processorValue == "usage"
        assert createdEvent.processorAction == "measure"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ProcessorToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorToolEvent.__init_from_json__(json.dumps({"processorValue": "usage"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.processorToolEvent.to_bytes()
        createdEvent = ProcessorToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ProcessorToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.processorValue == "usage"
        assert createdEvent.processorAction == "measure"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ProcessorToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorToolEvent.__init_from_bytes__(json.dumps({"processorValue": "usage"}).encode(BYTES_ENCODING))


    ###properties###
    def test_processorValue(self):
        assert self.processorToolEvent.processorValue == "usage"

    def test_processorValue_setter(self):
        self.processorToolEvent.processorValue = "updated"
        assert self.processorToolEvent.processorValue == "updated"

        self.processorToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.processorToolEvent.processorValue = "blocked"
        self.processorToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.processorToolEvent.processorValue = 123

    def test_processorAction(self):
        assert self.processorToolEvent.processorAction == "measure"

    def test_processorAction_setter(self):
        self.processorToolEvent.processorAction = "updated"
        assert self.processorToolEvent.processorAction == "updated"

        self.processorToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.processorToolEvent.processorAction = "blocked"
        self.processorToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.processorToolEvent.processorAction = 123

    ###methods###
    """check methods"""
    def test_check_processorValue_conformity(self):
        assert self.processorToolEvent.check_processorValue_conformity() == True
        with mock.patch.object(self.processorToolEvent, "_processorValue", new=123):
            assert self.processorToolEvent.check_processorValue_conformity() == False
            assert self.processorToolEvent.check_attributes_conformity() == False
            assert self.processorToolEvent.to_dict() == {}
            assert str(self.processorToolEvent) == "class not conform"

    def test_check_processorAction_conformity(self):
        assert self.processorToolEvent.check_processorAction_conformity() == True
        with mock.patch.object(self.processorToolEvent, "_processorAction", new=123):
            assert self.processorToolEvent.check_processorAction_conformity() == False
            assert self.processorToolEvent.check_attributes_conformity() == False
            assert self.processorToolEvent.to_dict() == {}
            assert str(self.processorToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.processorToolEvent.check_attributes_conformity() == True

        with patch.object(ToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.processorToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "processorValue": "updated_processorValue",
            "processorAction": "updated_processorAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.processorToolEvent.update(updateData) == True
        assert self.processorToolEvent.id == 99
        assert self.processorToolEvent.processorValue == "updated_processorValue"
        assert self.processorToolEvent.processorAction == "updated_processorAction"
        assert self.processorToolEvent.targetId == 88

        assert self.processorToolEvent.update(False) == False
        assert self.processorToolEvent.update({"unknownOnly": 123}) == False

        self.processorToolEvent._readOnly = True
        assert self.processorToolEvent.update(updateData) == False
        self.processorToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.processorToolEvent.to_dict()
        assert data["processorValue"] == "usage"
        assert data["processorAction"] == "measure"
        assert "checksum" in data
        assert "checksum" not in self.processorToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.processorToolEvent.to_dict()
        data["processorValue"] = "loaded_processorValue"
        data["processorAction"] = "loaded_processorAction"
        assert self.processorToolEvent.from_dict(data) == True
        assert self.processorToolEvent.processorValue == "loaded_processorValue"
        assert self.processorToolEvent.processorAction == "loaded_processorAction"

        assert self.processorToolEvent.from_dict(False) == False
        assert self.processorToolEvent.from_dict({"bad": "dict"}) == False

        self.processorToolEvent._readOnly = True
        assert self.processorToolEvent.from_dict(data) == False
        self.processorToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.processorToolEvent)
        assert "id: 1" in strOutput
        assert "processorValue: usage" in strOutput
        assert "processorAction: measure" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = ProcessorTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.processorToolEvent.set_target_from_tool, self.processorToolEvent.set_target_from_instance):
            self.processorToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.processorToolEvent.targetId == 55
            assert self.processorToolEvent.targetClassUuid == sourceTool.uuid
            assert self.processorToolEvent.targetClassName == "CustomTool"
            assert self.processorToolEvent.targetClassId == 12
            assert self.processorToolEvent.targetClassCode == 0x120
            assert self.processorToolEvent.targetToolId == 77
            assert self.processorToolEvent.targetToolType == "customTool"
            assert self.processorToolEvent.targetToolName == "custom scanner"
            assert self.processorToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.processorToolEvent.targetId == 55
            assert self.processorToolEvent.targetToolId == 77

        self.processorToolEvent.lock()
        assert self.processorToolEvent.set_target_from_tool(sourceTool) == False
        assert self.processorToolEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.processorToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "processorTool"
        assert data["targetToolName"] == "processor manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ProcessorToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "processorTool"
        assert rebuilt.targetToolName == "processor manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.processorToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.processorToolEvent.targetToolId == 88
        assert self.processorToolEvent.targetToolType == "updatedTool"
        assert self.processorToolEvent.targetToolName == "updated name"
        assert self.processorToolEvent.targetToolVersion == "2.0.4"
        assert self.processorToolEvent.targetId == 43
        assert self.processorToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ProcessorToolEvent(
            processorValue="_identity",
            processorAction="_identity",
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
            eventType="processorToolEvent_identity",
            event="processor tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ProcessorToolEvent_identity",
            description="instance of processor tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ProcessorToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a processor tool event_identity",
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
                ProcessorToolEvent.__init_from_dict__(instance.to_dict()),
                ProcessorToolEvent.__init_from_json__(instance.to_json()),
                ProcessorToolEvent.__init_from_bytes__(instance.to_bytes())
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
