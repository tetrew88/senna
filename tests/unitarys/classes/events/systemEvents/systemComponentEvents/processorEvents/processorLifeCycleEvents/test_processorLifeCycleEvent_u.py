"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorLifeCycleEvent import *

class Test_processorLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorLifeCycleEvent

            attribute:
                processorLifeCycleEvent: class to test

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

    def build_processorLifeCycleEvent(self, readOnly: bool = False):
        return ProcessorLifeCycleEvent(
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
            eventType="processorLifeCycleEvent",
            event="processor life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLifeCycleEvent",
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
            self.processorLifeCycleEvent = self.build_processorLifeCycleEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorLifeCycleEvent, ProcessorLifeCycleEvent)
        assert isinstance(self.processorLifeCycleEvent, ProcessorEvent)
        assert isinstance(self.processorLifeCycleEvent, SystemComponentLifeCycleEvent)
        assert isinstance(self.processorLifeCycleEvent, SystemComponentEvent)
        assert isinstance(self.processorLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.processorLifeCycleEvent, ClassEvent)
        assert isinstance(self.processorLifeCycleEvent, Event)
        assert isinstance(self.processorLifeCycleEvent, MainClass)
        assert isinstance(self.processorLifeCycleEvent, Exception)

        assert self.processorLifeCycleEvent.id == 1
        assert self.processorLifeCycleEvent.targetProcessorCurrentFrequency == 3600.0
        assert self.processorLifeCycleEvent.targetProcessorUsagePercentage == 12.5
        assert self.processorLifeCycleEvent.targetComponentName == "test component"
        assert self.processorLifeCycleEvent.targetComponentType == "graphicCard"
        assert self.processorLifeCycleEvent.targetSystemId == 7
        assert self.processorLifeCycleEvent.targetId == 42
        assert self.processorLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorLifeCycleEvent.targetClassName == "TestTarget"
        assert self.processorLifeCycleEvent.targetClassId == 10
        assert self.processorLifeCycleEvent.targetClassCode == 256
        assert self.processorLifeCycleEvent.eventType == "processorLifeCycleEvent"
        assert self.processorLifeCycleEvent.event == "processor life cycle event"
        assert self.processorLifeCycleEvent.classType == "ProcessorLifeCycleEvent"
        assert self.processorLifeCycleEvent.className == "ProcessorLifeCycleEvent"
        assert self.processorLifeCycleEvent.isConform == True

    def test_creation(self):
        defaultProcessorLifeCycleEvent = ProcessorLifeCycleEvent()
        assert defaultProcessorLifeCycleEvent.id == 0
        assert defaultProcessorLifeCycleEvent.readOnly == True
        assert defaultProcessorLifeCycleEvent.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorLifeCycleEvent.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorLifeCycleEvent.targetComponentName == ""
        assert defaultProcessorLifeCycleEvent.targetComponentType == ""
        assert defaultProcessorLifeCycleEvent.targetSystemId == 0
        assert defaultProcessorLifeCycleEvent.targetId == 0
        assert defaultProcessorLifeCycleEvent.targetClassUuid == ""
        assert defaultProcessorLifeCycleEvent.targetClassName == ""
        assert defaultProcessorLifeCycleEvent.targetClassId == 0
        assert defaultProcessorLifeCycleEvent.targetClassCode == 0
        assert defaultProcessorLifeCycleEvent.eventType == "processorLifeCycleEvent"
        assert defaultProcessorLifeCycleEvent.event == "processor life cycle event"
        assert defaultProcessorLifeCycleEvent.eventCode == 0
        assert defaultProcessorLifeCycleEvent.eventLevel == 0
        assert defaultProcessorLifeCycleEvent.classType == "ProcessorLifeCycleEvent"
        assert defaultProcessorLifeCycleEvent.className == "ProcessorLifeCycleEvent"
        assert defaultProcessorLifeCycleEvent.isConform == True

        with self.assertRaises(ProcessorLifeCycleEvent):
            raise defaultProcessorLifeCycleEvent
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorLifeCycleEvent
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultProcessorLifeCycleEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise defaultProcessorLifeCycleEvent
        with self.assertRaises(Event):
            raise defaultProcessorLifeCycleEvent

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
                ProcessorLifeCycleEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorLifeCycleEvent.to_dict()
        createdProcessorLifeCycleEvent = ProcessorLifeCycleEvent.__init_from_dict__(validDict)
        assert isinstance(createdProcessorLifeCycleEvent, ProcessorLifeCycleEvent)
        assert createdProcessorLifeCycleEvent == self.processorLifeCycleEvent
        assert createdProcessorLifeCycleEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorLifeCycleEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorLifeCycleEvent = ProcessorLifeCycleEvent.__init_from_json__(self.processorLifeCycleEvent.to_json())
        assert isinstance(createdProcessorLifeCycleEvent, ProcessorLifeCycleEvent)
        assert createdProcessorLifeCycleEvent == self.processorLifeCycleEvent

        with self.assertRaises(TypeError):
            ProcessorLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorLifeCycleEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorLifeCycleEvent = ProcessorLifeCycleEvent.__init_from_bytes__(self.processorLifeCycleEvent.to_bytes())
        assert isinstance(createdProcessorLifeCycleEvent, ProcessorLifeCycleEvent)
        assert createdProcessorLifeCycleEvent == self.processorLifeCycleEvent

        with self.assertRaises(TypeError):
            ProcessorLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorLifeCycleEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorLifeCycleEvent, attributeName, newValue)
            assert getattr(self.processorLifeCycleEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorLifeCycleEvent, attributeName, badValue)
            assert getattr(self.processorLifeCycleEvent, attributeName) == newValue

            self.processorLifeCycleEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorLifeCycleEvent, attributeName, newValue)
            self.processorLifeCycleEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorLifeCycleEvent.check_attributes_conformity() == True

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
            value = getattr(self.processorLifeCycleEvent, attributeName)
            setattr(self.processorLifeCycleEvent, f"_{attributeName}", badValue)
            assert getattr(self.processorLifeCycleEvent, f"check_{attributeName}_conformity")() == False
            assert self.processorLifeCycleEvent.check_attributes_conformity() == False
            assert self.processorLifeCycleEvent.isConform == False
            assert str(self.processorLifeCycleEvent) == NOT_CONFORM_TEXT

            setattr(self.processorLifeCycleEvent, f"_{attributeName}", value)
            assert getattr(self.processorLifeCycleEvent, f"check_{attributeName}_conformity")() == True
            assert self.processorLifeCycleEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorLifeCycleEvent.set_target_from_instance(source) == True
        assert self.processorLifeCycleEvent.targetId == 55
        assert self.processorLifeCycleEvent.targetClassUuid == source.uuid
        assert self.processorLifeCycleEvent.targetClassName == source.className
        assert self.processorLifeCycleEvent.targetClassId == 12
        assert self.processorLifeCycleEvent.targetClassCode == 0x120
        assert self.processorLifeCycleEvent.targetComponentName == source.componentName
        assert self.processorLifeCycleEvent.targetComponentType == source.componentType
        assert self.processorLifeCycleEvent.targetSystemId == source.systemId
        assert self.processorLifeCycleEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLifeCycleEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLifeCycleEvent.set_target_from_instance(badSource) == False
        assert self.processorLifeCycleEvent.targetId == 55

        source._componentName = 123
        assert self.processorLifeCycleEvent.set_target_from_instance(source) == False

        self.processorLifeCycleEvent.lock()
        assert self.processorLifeCycleEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorLifeCycleEvent.set_target_from_component(source) == True
        assert self.processorLifeCycleEvent.targetId == 55
        assert self.processorLifeCycleEvent.targetClassUuid == source.uuid
        assert self.processorLifeCycleEvent.targetClassName == source.className
        assert self.processorLifeCycleEvent.targetClassId == 12
        assert self.processorLifeCycleEvent.targetClassCode == 0x120
        assert self.processorLifeCycleEvent.targetComponentName == source.componentName
        assert self.processorLifeCycleEvent.targetComponentType == source.componentType
        assert self.processorLifeCycleEvent.targetSystemId == source.systemId
        assert self.processorLifeCycleEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLifeCycleEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLifeCycleEvent.set_target_from_component(badSource) == False
        assert self.processorLifeCycleEvent.targetId == 55

        source._componentName = 123
        assert self.processorLifeCycleEvent.set_target_from_component(source) == False

        self.processorLifeCycleEvent.lock()
        assert self.processorLifeCycleEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorLifeCycleEvent.update({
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
        assert self.processorLifeCycleEvent.targetProcessorCurrentFrequency == 4200.5
        assert self.processorLifeCycleEvent.targetProcessorUsagePercentage == 95.5
        assert self.processorLifeCycleEvent.targetComponentName == "new component"
        assert self.processorLifeCycleEvent.targetComponentType == "soundCard"
        assert self.processorLifeCycleEvent.targetSystemId == 8
        assert self.processorLifeCycleEvent.targetId == 43
        assert self.processorLifeCycleEvent.targetClassUuid == "new-target-uuid"
        assert self.processorLifeCycleEvent.targetClassName == "NewTarget"
        assert self.processorLifeCycleEvent.targetClassId == 11
        assert self.processorLifeCycleEvent.targetClassCode == 257
        assert self.processorLifeCycleEvent.description == "updated"

        assert self.processorLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.processorLifeCycleEvent.update("not_a_dict") == False
        assert self.processorLifeCycleEvent.update({"readOnly": True}) == True
        assert self.processorLifeCycleEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorLifeCycleEvent.to_dict()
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
        assert data["checksum"] == self.processorLifeCycleEvent.checksum
        assert "checksum" not in self.processorLifeCycleEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorLifeCycleEvent(readOnly=False)
        assert target.from_dict(self.processorLifeCycleEvent.to_dict()) == True
        assert target == self.processorLifeCycleEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorLifeCycleEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorLifeCycleEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorLifeCycleEvent)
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
        assert self.processorLifeCycleEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorLifeCycleEvent.uuid == "restored-uuid"
        assert self.processorLifeCycleEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorLifeCycleEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorLifeCycleEvent.checksum
        assert self.processorLifeCycleEvent.restore_identity({}) == False
        assert self.processorLifeCycleEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorLifeCycleEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorLifeCycleEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorLifeCycleEvent.clone()
            assert clone.uuid != self.processorLifeCycleEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorLifeCycleEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorLifeCycleEvent = self.build_processorLifeCycleEvent(readOnly=True)
        assert lockedProcessorLifeCycleEvent.unlock() == True
        assert lockedProcessorLifeCycleEvent.instanceVersion == 2
        assert lockedProcessorLifeCycleEvent.unlock() == False
        assert lockedProcessorLifeCycleEvent.instanceVersion == 2
