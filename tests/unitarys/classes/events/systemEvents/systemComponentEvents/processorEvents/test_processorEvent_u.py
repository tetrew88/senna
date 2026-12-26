"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorEvent import *

class Test_processorEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorEvent

            attribute:
                processorEvent: class to test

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

    def build_processorEvent(self, readOnly: bool = False):
        return ProcessorEvent(
            id=1,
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
            eventType="processorEvent",
            event="processor event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorEvent",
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
            self.processorEvent = self.build_processorEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorEvent, ProcessorEvent)
        assert isinstance(self.processorEvent, SystemComponentEvent)
        assert isinstance(self.processorEvent, ClassEvent)
        assert isinstance(self.processorEvent, Event)
        assert isinstance(self.processorEvent, MainClass)
        assert isinstance(self.processorEvent, Exception)

        assert self.processorEvent.id == 1
        assert self.processorEvent.targetProcessorCurrentFrequency == 3600.0
        assert self.processorEvent.targetProcessorUsagePercentage == 12.5
        assert self.processorEvent.targetComponentName == "test component"
        assert self.processorEvent.targetComponentType == "graphicCard"
        assert self.processorEvent.targetSystemId == 7
        assert self.processorEvent.targetId == 42
        assert self.processorEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorEvent.targetClassName == "TestTarget"
        assert self.processorEvent.targetClassId == 10
        assert self.processorEvent.targetClassCode == 256
        assert self.processorEvent.eventType == "processorEvent"
        assert self.processorEvent.event == "processor event"
        assert self.processorEvent.classType == "ProcessorEvent"
        assert self.processorEvent.className == "ProcessorEvent"
        assert self.processorEvent.isConform == True

    def test_creation(self):
        defaultProcessorEvent = ProcessorEvent()
        assert defaultProcessorEvent.id == 0
        assert defaultProcessorEvent.readOnly == True
        assert defaultProcessorEvent.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorEvent.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorEvent.targetComponentName == ""
        assert defaultProcessorEvent.targetComponentType == ""
        assert defaultProcessorEvent.targetSystemId == 0
        assert defaultProcessorEvent.targetId == 0
        assert defaultProcessorEvent.targetClassUuid == ""
        assert defaultProcessorEvent.targetClassName == ""
        assert defaultProcessorEvent.targetClassId == 0
        assert defaultProcessorEvent.targetClassCode == 0
        assert defaultProcessorEvent.eventType == "processorEvent"
        assert defaultProcessorEvent.event == "processor event"
        assert defaultProcessorEvent.eventCode == 0
        assert defaultProcessorEvent.eventLevel == 0
        assert defaultProcessorEvent.classType == "ProcessorEvent"
        assert defaultProcessorEvent.className == "ProcessorEvent"
        assert defaultProcessorEvent.isConform == True

        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorEvent
        with self.assertRaises(ClassEvent):
            raise defaultProcessorEvent
        with self.assertRaises(Event):
            raise defaultProcessorEvent

        for attributeName, badValue in [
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
                ProcessorEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorEvent.to_dict()
        createdProcessorEvent = ProcessorEvent.__init_from_dict__(validDict)
        assert isinstance(createdProcessorEvent, ProcessorEvent)
        assert createdProcessorEvent == self.processorEvent
        assert createdProcessorEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorEvent = ProcessorEvent.__init_from_json__(self.processorEvent.to_json())
        assert isinstance(createdProcessorEvent, ProcessorEvent)
        assert createdProcessorEvent == self.processorEvent

        with self.assertRaises(TypeError):
            ProcessorEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorEvent = ProcessorEvent.__init_from_bytes__(self.processorEvent.to_bytes())
        assert isinstance(createdProcessorEvent, ProcessorEvent)
        assert createdProcessorEvent == self.processorEvent

        with self.assertRaises(TypeError):
            ProcessorEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.processorEvent, attributeName, newValue)
            assert getattr(self.processorEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorEvent, attributeName, badValue)
            assert getattr(self.processorEvent, attributeName) == newValue

            self.processorEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorEvent, attributeName, newValue)
            self.processorEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.processorEvent, attributeName)
            setattr(self.processorEvent, f"_{attributeName}", badValue)
            assert getattr(self.processorEvent, f"check_{attributeName}_conformity")() == False
            assert self.processorEvent.check_attributes_conformity() == False
            assert self.processorEvent.isConform == False
            assert str(self.processorEvent) == NOT_CONFORM_TEXT

            setattr(self.processorEvent, f"_{attributeName}", value)
            assert getattr(self.processorEvent, f"check_{attributeName}_conformity")() == True
            assert self.processorEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorEvent.set_target_from_instance(source) == True
        assert self.processorEvent.targetId == 55
        assert self.processorEvent.targetClassUuid == source.uuid
        assert self.processorEvent.targetClassName == source.className
        assert self.processorEvent.targetClassId == 12
        assert self.processorEvent.targetClassCode == 0x120
        assert self.processorEvent.targetComponentName == source.componentName
        assert self.processorEvent.targetComponentType == source.componentType
        assert self.processorEvent.targetSystemId == source.systemId
        assert self.processorEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorEvent.set_target_from_instance(badSource) == False
        assert self.processorEvent.targetId == 55

        source._componentName = 123
        assert self.processorEvent.set_target_from_instance(source) == False

        self.processorEvent.lock()
        assert self.processorEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorEvent.set_target_from_component(source) == True
        assert self.processorEvent.targetId == 55
        assert self.processorEvent.targetClassUuid == source.uuid
        assert self.processorEvent.targetClassName == source.className
        assert self.processorEvent.targetClassId == 12
        assert self.processorEvent.targetClassCode == 0x120
        assert self.processorEvent.targetComponentName == source.componentName
        assert self.processorEvent.targetComponentType == source.componentType
        assert self.processorEvent.targetSystemId == source.systemId
        assert self.processorEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorEvent.set_target_from_component(badSource) == False
        assert self.processorEvent.targetId == 55

        source._componentName = 123
        assert self.processorEvent.set_target_from_component(source) == False

        self.processorEvent.lock()
        assert self.processorEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorEvent.update({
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
        assert self.processorEvent.targetProcessorCurrentFrequency == 4200.5
        assert self.processorEvent.targetProcessorUsagePercentage == 95.5
        assert self.processorEvent.targetComponentName == "new component"
        assert self.processorEvent.targetComponentType == "soundCard"
        assert self.processorEvent.targetSystemId == 8
        assert self.processorEvent.targetId == 43
        assert self.processorEvent.targetClassUuid == "new-target-uuid"
        assert self.processorEvent.targetClassName == "NewTarget"
        assert self.processorEvent.targetClassId == 11
        assert self.processorEvent.targetClassCode == 257
        assert self.processorEvent.description == "updated"

        assert self.processorEvent.update({"unknownKey": 1}) == False
        assert self.processorEvent.update("not_a_dict") == False
        assert self.processorEvent.update({"readOnly": True}) == True
        assert self.processorEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorEvent.to_dict()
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
        assert data["checksum"] == self.processorEvent.checksum
        assert "checksum" not in self.processorEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorEvent(readOnly=False)
        assert target.from_dict(self.processorEvent.to_dict()) == True
        assert target == self.processorEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorEvent)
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
        assert self.processorEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorEvent.uuid == "restored-uuid"
        assert self.processorEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorEvent.checksum
        assert self.processorEvent.restore_identity({}) == False
        assert self.processorEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorEvent.clone()
            assert clone.uuid != self.processorEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorEvent = self.build_processorEvent(readOnly=True)
        assert lockedProcessorEvent.unlock() == True
        assert lockedProcessorEvent.instanceVersion == 2
        assert lockedProcessorEvent.unlock() == False
        assert lockedProcessorEvent.instanceVersion == 2
