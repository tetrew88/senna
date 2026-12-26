"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerializationEvent import *

class Test_processorSerializationEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorSerializationEvent

            attribute:
                processorSerializationEvent: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_processorSerializationEvent(self, readOnly: bool = False):
        return ProcessorSerializationEvent(
            id=1,
            serializationFormat="json",
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="processorSerializationEvent",
            event="processor serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.processorSerializationEvent = self.build_processorSerializationEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorSerializationEvent, ProcessorSerializationEvent)
        assert isinstance(self.processorSerializationEvent, ProcessorEvent)
        assert isinstance(self.processorSerializationEvent, SystemComponentSerializationEvent)
        assert isinstance(self.processorSerializationEvent, SystemComponentEvent)
        assert isinstance(self.processorSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.processorSerializationEvent, ClassEvent)
        assert isinstance(self.processorSerializationEvent, Event)
        assert isinstance(self.processorSerializationEvent, MainClass)
        assert isinstance(self.processorSerializationEvent, Exception)

        assert self.processorSerializationEvent.id == 1
        assert self.processorSerializationEvent.serializationFormat == "json"
        assert self.processorSerializationEvent.targetProcessorCurrentFrequency == 3600.0
        assert self.processorSerializationEvent.targetProcessorUsagePercentage == 12.5
        assert self.processorSerializationEvent.targetComponentName == "test component"
        assert self.processorSerializationEvent.targetComponentType == "graphicCard"
        assert self.processorSerializationEvent.targetSystemId == 7
        assert self.processorSerializationEvent.targetId == 42
        assert self.processorSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorSerializationEvent.targetClassName == "TestTarget"
        assert self.processorSerializationEvent.targetClassId == 10
        assert self.processorSerializationEvent.targetClassCode == 256
        assert self.processorSerializationEvent.eventType == "processorSerializationEvent"
        assert self.processorSerializationEvent.event == "processor serialization event"
        assert self.processorSerializationEvent.classType == "ProcessorSerializationEvent"
        assert self.processorSerializationEvent.className == "ProcessorSerializationEvent"
        assert self.processorSerializationEvent.isConform == True

    def test_creation(self):
        defaultProcessorSerializationEvent = ProcessorSerializationEvent()
        assert defaultProcessorSerializationEvent.id == 0
        assert defaultProcessorSerializationEvent.readOnly == True
        assert defaultProcessorSerializationEvent.serializationFormat == "json"
        assert defaultProcessorSerializationEvent.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorSerializationEvent.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorSerializationEvent.targetComponentName == ""
        assert defaultProcessorSerializationEvent.targetComponentType == ""
        assert defaultProcessorSerializationEvent.targetSystemId == 0
        assert defaultProcessorSerializationEvent.targetId == 0
        assert defaultProcessorSerializationEvent.targetClassUuid == ""
        assert defaultProcessorSerializationEvent.targetClassName == ""
        assert defaultProcessorSerializationEvent.targetClassId == 0
        assert defaultProcessorSerializationEvent.targetClassCode == 0
        assert defaultProcessorSerializationEvent.eventType == "processorSerializationEvent"
        assert defaultProcessorSerializationEvent.event == "processor serialization event"
        assert defaultProcessorSerializationEvent.eventCode == 0
        assert defaultProcessorSerializationEvent.eventLevel == 0
        assert defaultProcessorSerializationEvent.classType == "ProcessorSerializationEvent"
        assert defaultProcessorSerializationEvent.className == "ProcessorSerializationEvent"
        assert defaultProcessorSerializationEvent.isConform == True

        with self.assertRaises(ProcessorSerializationEvent):
            raise defaultProcessorSerializationEvent
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorSerializationEvent
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultProcessorSerializationEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultProcessorSerializationEvent
        with self.assertRaises(ClassEvent):
            raise defaultProcessorSerializationEvent
        with self.assertRaises(Event):
            raise defaultProcessorSerializationEvent

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                ProcessorSerializationEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorSerializationEvent.to_dict()
        createdProcessorSerializationEvent = ProcessorSerializationEvent.__init_from_dict__(validDict)
        assert isinstance(createdProcessorSerializationEvent, ProcessorSerializationEvent)
        assert createdProcessorSerializationEvent == self.processorSerializationEvent
        assert createdProcessorSerializationEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorSerializationEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorSerializationEvent = ProcessorSerializationEvent.__init_from_json__(self.processorSerializationEvent.to_json())
        assert isinstance(createdProcessorSerializationEvent, ProcessorSerializationEvent)
        assert createdProcessorSerializationEvent == self.processorSerializationEvent

        with self.assertRaises(TypeError):
            ProcessorSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorSerializationEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorSerializationEvent = ProcessorSerializationEvent.__init_from_bytes__(self.processorSerializationEvent.to_bytes())
        assert isinstance(createdProcessorSerializationEvent, ProcessorSerializationEvent)
        assert createdProcessorSerializationEvent == self.processorSerializationEvent

        with self.assertRaises(TypeError):
            ProcessorSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorSerializationEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
            ("targetProcessorCurrentFrequency", 4200.5, "bad_float"),
            ("targetProcessorUsagePercentage", 95.5, "bad_float"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.processorSerializationEvent, attributeName, newValue)
            assert getattr(self.processorSerializationEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorSerializationEvent, attributeName, badValue)
            assert getattr(self.processorSerializationEvent, attributeName) == newValue

            self.processorSerializationEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorSerializationEvent, attributeName, newValue)
            self.processorSerializationEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorSerializationEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.processorSerializationEvent, attributeName)
            setattr(self.processorSerializationEvent, f"_{attributeName}", badValue)
            assert getattr(self.processorSerializationEvent, f"check_{attributeName}_conformity")() == False
            assert self.processorSerializationEvent.check_attributes_conformity() == False
            assert self.processorSerializationEvent.isConform == False
            assert str(self.processorSerializationEvent) == NOT_CONFORM_TEXT

            setattr(self.processorSerializationEvent, f"_{attributeName}", value)
            assert getattr(self.processorSerializationEvent, f"check_{attributeName}_conformity")() == True
            assert self.processorSerializationEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorSerializationEvent.set_target_from_instance(source) == True
        assert self.processorSerializationEvent.targetId == 55
        assert self.processorSerializationEvent.targetClassUuid == source.uuid
        assert self.processorSerializationEvent.targetClassName == source.className
        assert self.processorSerializationEvent.targetClassId == 12
        assert self.processorSerializationEvent.targetClassCode == 0x120
        assert self.processorSerializationEvent.targetComponentName == source.componentName
        assert self.processorSerializationEvent.targetComponentType == source.componentType
        assert self.processorSerializationEvent.targetSystemId == source.systemId
        assert self.processorSerializationEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerializationEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSerializationEvent.set_target_from_instance(badSource) == False
        assert self.processorSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.processorSerializationEvent.set_target_from_instance(source) == False

        self.processorSerializationEvent.lock()
        assert self.processorSerializationEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorSerializationEvent.set_target_from_component(source) == True
        assert self.processorSerializationEvent.targetId == 55
        assert self.processorSerializationEvent.targetClassUuid == source.uuid
        assert self.processorSerializationEvent.targetClassName == source.className
        assert self.processorSerializationEvent.targetClassId == 12
        assert self.processorSerializationEvent.targetClassCode == 0x120
        assert self.processorSerializationEvent.targetComponentName == source.componentName
        assert self.processorSerializationEvent.targetComponentType == source.componentType
        assert self.processorSerializationEvent.targetSystemId == source.systemId
        assert self.processorSerializationEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerializationEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSerializationEvent.set_target_from_component(badSource) == False
        assert self.processorSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.processorSerializationEvent.set_target_from_component(source) == False

        self.processorSerializationEvent.lock()
        assert self.processorSerializationEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorSerializationEvent.update({
            "serializationFormat": "bytes",
            "targetProcessorCurrentFrequency": 4200.5,
            "targetProcessorUsagePercentage": 95.5,
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.processorSerializationEvent.serializationFormat == "bytes"
        assert self.processorSerializationEvent.targetProcessorCurrentFrequency == 4200.5
        assert self.processorSerializationEvent.targetProcessorUsagePercentage == 95.5
        assert self.processorSerializationEvent.targetComponentName == "new component"
        assert self.processorSerializationEvent.targetComponentType == "soundCard"
        assert self.processorSerializationEvent.targetSystemId == 8
        assert self.processorSerializationEvent.targetId == 43
        assert self.processorSerializationEvent.targetClassUuid == "new-target-uuid"
        assert self.processorSerializationEvent.targetClassName == "NewTarget"
        assert self.processorSerializationEvent.targetClassId == 11
        assert self.processorSerializationEvent.targetClassCode == 257
        assert self.processorSerializationEvent.description == "updated"

        assert self.processorSerializationEvent.update({"unknownKey": 1}) == False
        assert self.processorSerializationEvent.update("not_a_dict") == False
        assert self.processorSerializationEvent.update({"readOnly": True}) == True
        assert self.processorSerializationEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorSerializationEvent.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetProcessorCurrentFrequency"] == 3600.0
        assert data["targetProcessorUsagePercentage"] == 12.5
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.processorSerializationEvent.checksum
        assert "checksum" not in self.processorSerializationEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorSerializationEvent(readOnly=False)
        assert target.from_dict(self.processorSerializationEvent.to_dict()) == True
        assert target == self.processorSerializationEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorSerializationEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorSerializationEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorSerializationEvent)
        assert "serializationFormat: json" in text
        assert "targetProcessorCurrentFrequency: 3600.0" in text
        assert "targetProcessorUsagePercentage: 12.5" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.processorSerializationEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorSerializationEvent.uuid == "restored-uuid"
        assert self.processorSerializationEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorSerializationEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorSerializationEvent.checksum
        assert self.processorSerializationEvent.restore_identity({}) == False
        assert self.processorSerializationEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorSerializationEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorSerializationEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorSerializationEvent.clone()
            assert clone.uuid != self.processorSerializationEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorSerializationEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorSerializationEvent = self.build_processorSerializationEvent(readOnly=True)
        assert lockedProcessorSerializationEvent.unlock() == True
        assert lockedProcessorSerializationEvent.instanceVersion == 2
        assert lockedProcessorSerializationEvent.unlock() == False
        assert lockedProcessorSerializationEvent.instanceVersion == 2
