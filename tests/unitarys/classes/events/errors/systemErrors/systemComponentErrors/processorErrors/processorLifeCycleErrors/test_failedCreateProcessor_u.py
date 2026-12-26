"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCreateProcessor import *

class Test_failedCreateProcessor_u(unittest.TestCase):
    """
        testing class of the FailedCreateProcessor

            attribute:
                failedCreateProcessor: class to test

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

    def build_failedCreateProcessor(self, readOnly: bool = False):
        return FailedCreateProcessor(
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
            eventType="failedCreateProcessor",
            event="failed create processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCreateProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCreateProcessor",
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
            self.failedCreateProcessor = self.build_failedCreateProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCreateProcessor, FailedCreateProcessor)
        assert isinstance(self.failedCreateProcessor, ProcessorLifeCycleError)
        assert isinstance(self.failedCreateProcessor, ProcessorError)
        assert isinstance(self.failedCreateProcessor, ProcessorEvent)
        assert isinstance(self.failedCreateProcessor, FailedCreateSystemComponent)
        assert isinstance(self.failedCreateProcessor, SystemComponentLifeCycleError)
        assert isinstance(self.failedCreateProcessor, SystemComponentError)
        assert isinstance(self.failedCreateProcessor, SystemComponentEvent)
        assert isinstance(self.failedCreateProcessor, ClassLifeCycleError)
        assert isinstance(self.failedCreateProcessor, ClassLifeCycleEvent)
        assert isinstance(self.failedCreateProcessor, ClassError)
        assert isinstance(self.failedCreateProcessor, ClassEvent)
        assert isinstance(self.failedCreateProcessor, Error)
        assert isinstance(self.failedCreateProcessor, Event)
        assert isinstance(self.failedCreateProcessor, MainClass)
        assert isinstance(self.failedCreateProcessor, Exception)

        assert self.failedCreateProcessor.id == 1
        assert self.failedCreateProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedCreateProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedCreateProcessor.targetComponentName == "test component"
        assert self.failedCreateProcessor.targetComponentType == "graphicCard"
        assert self.failedCreateProcessor.targetSystemId == 7
        assert self.failedCreateProcessor.targetId == 42
        assert self.failedCreateProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCreateProcessor.targetClassName == "TestTarget"
        assert self.failedCreateProcessor.targetClassId == 10
        assert self.failedCreateProcessor.targetClassCode == 256
        assert self.failedCreateProcessor.eventType == "failedCreateProcessor"
        assert self.failedCreateProcessor.event == "failed create processor"
        assert self.failedCreateProcessor.classType == "FailedCreateProcessor"
        assert self.failedCreateProcessor.className == "FailedCreateProcessor"
        assert self.failedCreateProcessor.isConform == True

    def test_creation(self):
        defaultFailedCreateProcessor = FailedCreateProcessor()
        assert defaultFailedCreateProcessor.id == 0
        assert defaultFailedCreateProcessor.readOnly == True
        assert defaultFailedCreateProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedCreateProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedCreateProcessor.targetComponentName == ""
        assert defaultFailedCreateProcessor.targetComponentType == ""
        assert defaultFailedCreateProcessor.targetSystemId == 0
        assert defaultFailedCreateProcessor.targetId == 0
        assert defaultFailedCreateProcessor.targetClassUuid == ""
        assert defaultFailedCreateProcessor.targetClassName == ""
        assert defaultFailedCreateProcessor.targetClassId == 0
        assert defaultFailedCreateProcessor.targetClassCode == 0
        assert defaultFailedCreateProcessor.eventType == "processorLifeCycleError"
        assert defaultFailedCreateProcessor.event == "failed create processor"
        assert defaultFailedCreateProcessor.eventCode == 500
        assert defaultFailedCreateProcessor.eventLevel == 2
        assert defaultFailedCreateProcessor.classType == "FailedCreateProcessor"
        assert defaultFailedCreateProcessor.className == "FailedCreateProcessor"
        assert defaultFailedCreateProcessor.isConform == True

        with self.assertRaises(FailedCreateProcessor):
            raise defaultFailedCreateProcessor
        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultFailedCreateProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedCreateProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedCreateProcessor
        with self.assertRaises(FailedCreateSystemComponent):
            raise defaultFailedCreateProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCreateProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCreateProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCreateProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCreateProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCreateProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedCreateProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedCreateProcessor
        with self.assertRaises(Error):
            raise defaultFailedCreateProcessor
        with self.assertRaises(Event):
            raise defaultFailedCreateProcessor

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
                FailedCreateProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCreateProcessor.to_dict()
        createdFailedCreateProcessor = FailedCreateProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedCreateProcessor, FailedCreateProcessor)
        assert createdFailedCreateProcessor == self.failedCreateProcessor
        assert createdFailedCreateProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCreateProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCreateProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCreateProcessor = FailedCreateProcessor.__init_from_json__(self.failedCreateProcessor.to_json())
        assert isinstance(createdFailedCreateProcessor, FailedCreateProcessor)
        assert createdFailedCreateProcessor == self.failedCreateProcessor

        with self.assertRaises(TypeError):
            FailedCreateProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCreateProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCreateProcessor = FailedCreateProcessor.__init_from_bytes__(self.failedCreateProcessor.to_bytes())
        assert isinstance(createdFailedCreateProcessor, FailedCreateProcessor)
        assert createdFailedCreateProcessor == self.failedCreateProcessor

        with self.assertRaises(TypeError):
            FailedCreateProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCreateProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCreateProcessor, attributeName, newValue)
            assert getattr(self.failedCreateProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCreateProcessor, attributeName, badValue)
            assert getattr(self.failedCreateProcessor, attributeName) == newValue

            self.failedCreateProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCreateProcessor, attributeName, newValue)
            self.failedCreateProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCreateProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedCreateProcessor, attributeName)
            setattr(self.failedCreateProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedCreateProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedCreateProcessor.check_attributes_conformity() == False
            assert self.failedCreateProcessor.isConform == False
            assert str(self.failedCreateProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedCreateProcessor, f"_{attributeName}", value)
            assert getattr(self.failedCreateProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedCreateProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCreateProcessor.set_target_from_instance(source) == True
        assert self.failedCreateProcessor.targetId == 55
        assert self.failedCreateProcessor.targetClassUuid == source.uuid
        assert self.failedCreateProcessor.targetClassName == source.className
        assert self.failedCreateProcessor.targetClassId == 12
        assert self.failedCreateProcessor.targetClassCode == 0x120
        assert self.failedCreateProcessor.targetComponentName == source.componentName
        assert self.failedCreateProcessor.targetComponentType == source.componentType
        assert self.failedCreateProcessor.targetSystemId == source.systemId
        assert self.failedCreateProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCreateProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCreateProcessor.set_target_from_instance(badSource) == False
        assert self.failedCreateProcessor.targetId == 55

        source._componentName = 123
        assert self.failedCreateProcessor.set_target_from_instance(source) == False

        self.failedCreateProcessor.lock()
        assert self.failedCreateProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCreateProcessor.set_target_from_component(source) == True
        assert self.failedCreateProcessor.targetId == 55
        assert self.failedCreateProcessor.targetClassUuid == source.uuid
        assert self.failedCreateProcessor.targetClassName == source.className
        assert self.failedCreateProcessor.targetClassId == 12
        assert self.failedCreateProcessor.targetClassCode == 0x120
        assert self.failedCreateProcessor.targetComponentName == source.componentName
        assert self.failedCreateProcessor.targetComponentType == source.componentType
        assert self.failedCreateProcessor.targetSystemId == source.systemId
        assert self.failedCreateProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCreateProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCreateProcessor.set_target_from_component(badSource) == False
        assert self.failedCreateProcessor.targetId == 55

        source._componentName = 123
        assert self.failedCreateProcessor.set_target_from_component(source) == False

        self.failedCreateProcessor.lock()
        assert self.failedCreateProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCreateProcessor.update({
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
        assert self.failedCreateProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedCreateProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedCreateProcessor.targetComponentName == "new component"
        assert self.failedCreateProcessor.targetComponentType == "soundCard"
        assert self.failedCreateProcessor.targetSystemId == 8
        assert self.failedCreateProcessor.targetId == 43
        assert self.failedCreateProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedCreateProcessor.targetClassName == "NewTarget"
        assert self.failedCreateProcessor.targetClassId == 11
        assert self.failedCreateProcessor.targetClassCode == 257
        assert self.failedCreateProcessor.description == "updated"

        assert self.failedCreateProcessor.update({"unknownKey": 1}) == False
        assert self.failedCreateProcessor.update("not_a_dict") == False
        assert self.failedCreateProcessor.update({"readOnly": True}) == True
        assert self.failedCreateProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCreateProcessor.to_dict()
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
        assert data["checksum"] == self.failedCreateProcessor.checksum
        assert "checksum" not in self.failedCreateProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCreateProcessor(readOnly=False)
        assert target.from_dict(self.failedCreateProcessor.to_dict()) == True
        assert target == self.failedCreateProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCreateProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCreateProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCreateProcessor)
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
        assert self.failedCreateProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCreateProcessor.uuid == "restored-uuid"
        assert self.failedCreateProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCreateProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCreateProcessor.checksum
        assert self.failedCreateProcessor.restore_identity({}) == False
        assert self.failedCreateProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCreateProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCreateProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCreateProcessor.clone()
            assert clone.uuid != self.failedCreateProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCreateProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCreateProcessor = self.build_failedCreateProcessor(readOnly=True)
        assert lockedFailedCreateProcessor.unlock() == True
        assert lockedFailedCreateProcessor.instanceVersion == 2
        assert lockedFailedCreateProcessor.unlock() == False
        assert lockedFailedCreateProcessor.instanceVersion == 2
