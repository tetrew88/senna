"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorComparisonEvent import *

class Test_processorComparisonEvent_u(unittest.TestCase):
    """
        testing class of the ProcessorComparisonEvent

            attribute:
                processorComparisonEvent: class to test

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

    def build_processorComparisonEvent(self, readOnly: bool = False):
        return ProcessorComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="processorComparisonEvent",
            event="processor comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorComparisonEvent",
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
            self.processorComparisonEvent = self.build_processorComparisonEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorComparisonEvent, ProcessorComparisonEvent)
        assert isinstance(self.processorComparisonEvent, ProcessorEvent)
        assert isinstance(self.processorComparisonEvent, SystemComponentComparisonEvent)
        assert isinstance(self.processorComparisonEvent, SystemComponentEvent)
        assert isinstance(self.processorComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.processorComparisonEvent, ClassEvent)
        assert isinstance(self.processorComparisonEvent, Event)
        assert isinstance(self.processorComparisonEvent, MainClass)
        assert isinstance(self.processorComparisonEvent, Exception)

        assert self.processorComparisonEvent.id == 1
        assert self.processorComparisonEvent.comparedId == 50
        assert self.processorComparisonEvent.comparedClassUuid == "test-compared-uuid"
        assert self.processorComparisonEvent.comparedClassName == "TestCompared"
        assert self.processorComparisonEvent.comparedClassId == 14
        assert self.processorComparisonEvent.comparedClassCode == 320
        assert self.processorComparisonEvent.targetProcessorCurrentFrequency == 3600.0
        assert self.processorComparisonEvent.targetProcessorUsagePercentage == 12.5
        assert self.processorComparisonEvent.targetComponentName == "test component"
        assert self.processorComparisonEvent.targetComponentType == "graphicCard"
        assert self.processorComparisonEvent.targetSystemId == 7
        assert self.processorComparisonEvent.targetId == 42
        assert self.processorComparisonEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.processorComparisonEvent.targetClassName == "TestTarget"
        assert self.processorComparisonEvent.targetClassId == 10
        assert self.processorComparisonEvent.targetClassCode == 256
        assert self.processorComparisonEvent.eventType == "processorComparisonEvent"
        assert self.processorComparisonEvent.event == "processor comparison event"
        assert self.processorComparisonEvent.classType == "ProcessorComparisonEvent"
        assert self.processorComparisonEvent.className == "ProcessorComparisonEvent"
        assert self.processorComparisonEvent.isConform == True

    def test_creation(self):
        defaultProcessorComparisonEvent = ProcessorComparisonEvent()
        assert defaultProcessorComparisonEvent.id == 0
        assert defaultProcessorComparisonEvent.readOnly == True
        assert defaultProcessorComparisonEvent.comparedId == 0
        assert defaultProcessorComparisonEvent.comparedClassUuid == ""
        assert defaultProcessorComparisonEvent.comparedClassName == ""
        assert defaultProcessorComparisonEvent.comparedClassId == 0
        assert defaultProcessorComparisonEvent.comparedClassCode == 0
        assert defaultProcessorComparisonEvent.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorComparisonEvent.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorComparisonEvent.targetComponentName == ""
        assert defaultProcessorComparisonEvent.targetComponentType == ""
        assert defaultProcessorComparisonEvent.targetSystemId == 0
        assert defaultProcessorComparisonEvent.targetId == 0
        assert defaultProcessorComparisonEvent.targetClassUuid == ""
        assert defaultProcessorComparisonEvent.targetClassName == ""
        assert defaultProcessorComparisonEvent.targetClassId == 0
        assert defaultProcessorComparisonEvent.targetClassCode == 0
        assert defaultProcessorComparisonEvent.eventType == "processorComparisonEvent"
        assert defaultProcessorComparisonEvent.event == "processor comparison event"
        assert defaultProcessorComparisonEvent.eventCode == 0
        assert defaultProcessorComparisonEvent.eventLevel == 0
        assert defaultProcessorComparisonEvent.classType == "ProcessorComparisonEvent"
        assert defaultProcessorComparisonEvent.className == "ProcessorComparisonEvent"
        assert defaultProcessorComparisonEvent.isConform == True

        with self.assertRaises(ProcessorComparisonEvent):
            raise defaultProcessorComparisonEvent
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorComparisonEvent
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultProcessorComparisonEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultProcessorComparisonEvent
        with self.assertRaises(ClassEvent):
            raise defaultProcessorComparisonEvent
        with self.assertRaises(Event):
            raise defaultProcessorComparisonEvent

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                ProcessorComparisonEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorComparisonEvent.to_dict()
        createdProcessorComparisonEvent = ProcessorComparisonEvent.__init_from_dict__(validDict)
        assert isinstance(createdProcessorComparisonEvent, ProcessorComparisonEvent)
        assert createdProcessorComparisonEvent == self.processorComparisonEvent
        assert createdProcessorComparisonEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorComparisonEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorComparisonEvent = ProcessorComparisonEvent.__init_from_json__(self.processorComparisonEvent.to_json())
        assert isinstance(createdProcessorComparisonEvent, ProcessorComparisonEvent)
        assert createdProcessorComparisonEvent == self.processorComparisonEvent

        with self.assertRaises(TypeError):
            ProcessorComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorComparisonEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorComparisonEvent = ProcessorComparisonEvent.__init_from_bytes__(self.processorComparisonEvent.to_bytes())
        assert isinstance(createdProcessorComparisonEvent, ProcessorComparisonEvent)
        assert createdProcessorComparisonEvent == self.processorComparisonEvent

        with self.assertRaises(TypeError):
            ProcessorComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorComparisonEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.processorComparisonEvent, attributeName, newValue)
            assert getattr(self.processorComparisonEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorComparisonEvent, attributeName, badValue)
            assert getattr(self.processorComparisonEvent, attributeName) == newValue

            self.processorComparisonEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorComparisonEvent, attributeName, newValue)
            self.processorComparisonEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorComparisonEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.processorComparisonEvent, attributeName)
            setattr(self.processorComparisonEvent, f"_{attributeName}", badValue)
            assert getattr(self.processorComparisonEvent, f"check_{attributeName}_conformity")() == False
            assert self.processorComparisonEvent.check_attributes_conformity() == False
            assert self.processorComparisonEvent.isConform == False
            assert str(self.processorComparisonEvent) == NOT_CONFORM_TEXT

            setattr(self.processorComparisonEvent, f"_{attributeName}", value)
            assert getattr(self.processorComparisonEvent, f"check_{attributeName}_conformity")() == True
            assert self.processorComparisonEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorComparisonEvent.set_target_from_instance(source) == True
        assert self.processorComparisonEvent.targetId == 55
        assert self.processorComparisonEvent.targetClassUuid == source.uuid
        assert self.processorComparisonEvent.targetClassName == source.className
        assert self.processorComparisonEvent.targetClassId == 12
        assert self.processorComparisonEvent.targetClassCode == 0x120
        assert self.processorComparisonEvent.targetComponentName == source.componentName
        assert self.processorComparisonEvent.targetComponentType == source.componentType
        assert self.processorComparisonEvent.targetSystemId == source.systemId
        assert self.processorComparisonEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorComparisonEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorComparisonEvent.set_target_from_instance(badSource) == False
        assert self.processorComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.processorComparisonEvent.set_target_from_instance(source) == False

        self.processorComparisonEvent.lock()
        assert self.processorComparisonEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorComparisonEvent.set_target_from_component(source) == True
        assert self.processorComparisonEvent.targetId == 55
        assert self.processorComparisonEvent.targetClassUuid == source.uuid
        assert self.processorComparisonEvent.targetClassName == source.className
        assert self.processorComparisonEvent.targetClassId == 12
        assert self.processorComparisonEvent.targetClassCode == 0x120
        assert self.processorComparisonEvent.targetComponentName == source.componentName
        assert self.processorComparisonEvent.targetComponentType == source.componentType
        assert self.processorComparisonEvent.targetSystemId == source.systemId
        assert self.processorComparisonEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorComparisonEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorComparisonEvent.set_target_from_component(badSource) == False
        assert self.processorComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.processorComparisonEvent.set_target_from_component(source) == False

        self.processorComparisonEvent.lock()
        assert self.processorComparisonEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorComparisonEvent.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.processorComparisonEvent.comparedId == 51
        assert self.processorComparisonEvent.comparedClassUuid == "new-compared-uuid"
        assert self.processorComparisonEvent.comparedClassName == "NewCompared"
        assert self.processorComparisonEvent.comparedClassId == 15
        assert self.processorComparisonEvent.comparedClassCode == 321
        assert self.processorComparisonEvent.targetProcessorCurrentFrequency == 4200.5
        assert self.processorComparisonEvent.targetProcessorUsagePercentage == 95.5
        assert self.processorComparisonEvent.targetComponentName == "new component"
        assert self.processorComparisonEvent.targetComponentType == "soundCard"
        assert self.processorComparisonEvent.targetSystemId == 8
        assert self.processorComparisonEvent.targetId == 43
        assert self.processorComparisonEvent.targetClassUuid == "new-target-uuid"
        assert self.processorComparisonEvent.targetClassName == "NewTarget"
        assert self.processorComparisonEvent.targetClassId == 11
        assert self.processorComparisonEvent.targetClassCode == 257
        assert self.processorComparisonEvent.description == "updated"

        assert self.processorComparisonEvent.update({"unknownKey": 1}) == False
        assert self.processorComparisonEvent.update("not_a_dict") == False
        assert self.processorComparisonEvent.update({"readOnly": True}) == True
        assert self.processorComparisonEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorComparisonEvent.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.processorComparisonEvent.checksum
        assert "checksum" not in self.processorComparisonEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorComparisonEvent(readOnly=False)
        assert target.from_dict(self.processorComparisonEvent.to_dict()) == True
        assert target == self.processorComparisonEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorComparisonEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorComparisonEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorComparisonEvent)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.processorComparisonEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorComparisonEvent.uuid == "restored-uuid"
        assert self.processorComparisonEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorComparisonEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorComparisonEvent.checksum
        assert self.processorComparisonEvent.restore_identity({}) == False
        assert self.processorComparisonEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorComparisonEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorComparisonEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorComparisonEvent.clone()
            assert clone.uuid != self.processorComparisonEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorComparisonEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorComparisonEvent = self.build_processorComparisonEvent(readOnly=True)
        assert lockedProcessorComparisonEvent.unlock() == True
        assert lockedProcessorComparisonEvent.instanceVersion == 2
        assert lockedProcessorComparisonEvent.unlock() == False
        assert lockedProcessorComparisonEvent.instanceVersion == 2
