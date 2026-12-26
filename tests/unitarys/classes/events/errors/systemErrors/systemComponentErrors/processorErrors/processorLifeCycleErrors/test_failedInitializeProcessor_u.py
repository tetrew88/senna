"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedInitializeProcessor import *

class Test_failedInitializeProcessor_u(unittest.TestCase):
    """
        testing class of the FailedInitializeProcessor

            attribute:
                failedInitializeProcessor: class to test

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

    def build_failedInitializeProcessor(self, readOnly: bool = False):
        return FailedInitializeProcessor(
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
            eventType="failedInitializeProcessor",
            event="failed initialize processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeProcessor",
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
            self.failedInitializeProcessor = self.build_failedInitializeProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInitializeProcessor, FailedInitializeProcessor)
        assert isinstance(self.failedInitializeProcessor, ProcessorLifeCycleError)
        assert isinstance(self.failedInitializeProcessor, ProcessorError)
        assert isinstance(self.failedInitializeProcessor, ProcessorEvent)
        assert isinstance(self.failedInitializeProcessor, FailedInitializeSystemComponent)
        assert isinstance(self.failedInitializeProcessor, SystemComponentLifeCycleError)
        assert isinstance(self.failedInitializeProcessor, SystemComponentError)
        assert isinstance(self.failedInitializeProcessor, SystemComponentEvent)
        assert isinstance(self.failedInitializeProcessor, ClassLifeCycleError)
        assert isinstance(self.failedInitializeProcessor, ClassLifeCycleEvent)
        assert isinstance(self.failedInitializeProcessor, ClassError)
        assert isinstance(self.failedInitializeProcessor, ClassEvent)
        assert isinstance(self.failedInitializeProcessor, Error)
        assert isinstance(self.failedInitializeProcessor, Event)
        assert isinstance(self.failedInitializeProcessor, MainClass)
        assert isinstance(self.failedInitializeProcessor, Exception)

        assert self.failedInitializeProcessor.id == 1
        assert self.failedInitializeProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedInitializeProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedInitializeProcessor.targetComponentName == "test component"
        assert self.failedInitializeProcessor.targetComponentType == "graphicCard"
        assert self.failedInitializeProcessor.targetSystemId == 7
        assert self.failedInitializeProcessor.targetId == 42
        assert self.failedInitializeProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInitializeProcessor.targetClassName == "TestTarget"
        assert self.failedInitializeProcessor.targetClassId == 10
        assert self.failedInitializeProcessor.targetClassCode == 256
        assert self.failedInitializeProcessor.eventType == "failedInitializeProcessor"
        assert self.failedInitializeProcessor.event == "failed initialize processor"
        assert self.failedInitializeProcessor.classType == "FailedInitializeProcessor"
        assert self.failedInitializeProcessor.className == "FailedInitializeProcessor"
        assert self.failedInitializeProcessor.isConform == True

    def test_creation(self):
        defaultFailedInitializeProcessor = FailedInitializeProcessor()
        assert defaultFailedInitializeProcessor.id == 0
        assert defaultFailedInitializeProcessor.readOnly == True
        assert defaultFailedInitializeProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedInitializeProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedInitializeProcessor.targetComponentName == ""
        assert defaultFailedInitializeProcessor.targetComponentType == ""
        assert defaultFailedInitializeProcessor.targetSystemId == 0
        assert defaultFailedInitializeProcessor.targetId == 0
        assert defaultFailedInitializeProcessor.targetClassUuid == ""
        assert defaultFailedInitializeProcessor.targetClassName == ""
        assert defaultFailedInitializeProcessor.targetClassId == 0
        assert defaultFailedInitializeProcessor.targetClassCode == 0
        assert defaultFailedInitializeProcessor.eventType == "processorLifeCycleError"
        assert defaultFailedInitializeProcessor.event == "failed initialize processor"
        assert defaultFailedInitializeProcessor.eventCode == 500
        assert defaultFailedInitializeProcessor.eventLevel == 2
        assert defaultFailedInitializeProcessor.classType == "FailedInitializeProcessor"
        assert defaultFailedInitializeProcessor.className == "FailedInitializeProcessor"
        assert defaultFailedInitializeProcessor.isConform == True

        with self.assertRaises(FailedInitializeProcessor):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(FailedInitializeSystemComponent):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(Error):
            raise defaultFailedInitializeProcessor
        with self.assertRaises(Event):
            raise defaultFailedInitializeProcessor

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
                FailedInitializeProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInitializeProcessor.to_dict()
        createdFailedInitializeProcessor = FailedInitializeProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedInitializeProcessor, FailedInitializeProcessor)
        assert createdFailedInitializeProcessor == self.failedInitializeProcessor
        assert createdFailedInitializeProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInitializeProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInitializeProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInitializeProcessor = FailedInitializeProcessor.__init_from_json__(self.failedInitializeProcessor.to_json())
        assert isinstance(createdFailedInitializeProcessor, FailedInitializeProcessor)
        assert createdFailedInitializeProcessor == self.failedInitializeProcessor

        with self.assertRaises(TypeError):
            FailedInitializeProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInitializeProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInitializeProcessor = FailedInitializeProcessor.__init_from_bytes__(self.failedInitializeProcessor.to_bytes())
        assert isinstance(createdFailedInitializeProcessor, FailedInitializeProcessor)
        assert createdFailedInitializeProcessor == self.failedInitializeProcessor

        with self.assertRaises(TypeError):
            FailedInitializeProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInitializeProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInitializeProcessor, attributeName, newValue)
            assert getattr(self.failedInitializeProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInitializeProcessor, attributeName, badValue)
            assert getattr(self.failedInitializeProcessor, attributeName) == newValue

            self.failedInitializeProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInitializeProcessor, attributeName, newValue)
            self.failedInitializeProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInitializeProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedInitializeProcessor, attributeName)
            setattr(self.failedInitializeProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedInitializeProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedInitializeProcessor.check_attributes_conformity() == False
            assert self.failedInitializeProcessor.isConform == False
            assert str(self.failedInitializeProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedInitializeProcessor, f"_{attributeName}", value)
            assert getattr(self.failedInitializeProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedInitializeProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInitializeProcessor.set_target_from_instance(source) == True
        assert self.failedInitializeProcessor.targetId == 55
        assert self.failedInitializeProcessor.targetClassUuid == source.uuid
        assert self.failedInitializeProcessor.targetClassName == source.className
        assert self.failedInitializeProcessor.targetClassId == 12
        assert self.failedInitializeProcessor.targetClassCode == 0x120
        assert self.failedInitializeProcessor.targetComponentName == source.componentName
        assert self.failedInitializeProcessor.targetComponentType == source.componentType
        assert self.failedInitializeProcessor.targetSystemId == source.systemId
        assert self.failedInitializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedInitializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedInitializeProcessor.set_target_from_instance(badSource) == False
        assert self.failedInitializeProcessor.targetId == 55

        source._componentName = 123
        assert self.failedInitializeProcessor.set_target_from_instance(source) == False

        self.failedInitializeProcessor.lock()
        assert self.failedInitializeProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInitializeProcessor.set_target_from_component(source) == True
        assert self.failedInitializeProcessor.targetId == 55
        assert self.failedInitializeProcessor.targetClassUuid == source.uuid
        assert self.failedInitializeProcessor.targetClassName == source.className
        assert self.failedInitializeProcessor.targetClassId == 12
        assert self.failedInitializeProcessor.targetClassCode == 0x120
        assert self.failedInitializeProcessor.targetComponentName == source.componentName
        assert self.failedInitializeProcessor.targetComponentType == source.componentType
        assert self.failedInitializeProcessor.targetSystemId == source.systemId
        assert self.failedInitializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedInitializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedInitializeProcessor.set_target_from_component(badSource) == False
        assert self.failedInitializeProcessor.targetId == 55

        source._componentName = 123
        assert self.failedInitializeProcessor.set_target_from_component(source) == False

        self.failedInitializeProcessor.lock()
        assert self.failedInitializeProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInitializeProcessor.update({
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
        assert self.failedInitializeProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedInitializeProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedInitializeProcessor.targetComponentName == "new component"
        assert self.failedInitializeProcessor.targetComponentType == "soundCard"
        assert self.failedInitializeProcessor.targetSystemId == 8
        assert self.failedInitializeProcessor.targetId == 43
        assert self.failedInitializeProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedInitializeProcessor.targetClassName == "NewTarget"
        assert self.failedInitializeProcessor.targetClassId == 11
        assert self.failedInitializeProcessor.targetClassCode == 257
        assert self.failedInitializeProcessor.description == "updated"

        assert self.failedInitializeProcessor.update({"unknownKey": 1}) == False
        assert self.failedInitializeProcessor.update("not_a_dict") == False
        assert self.failedInitializeProcessor.update({"readOnly": True}) == True
        assert self.failedInitializeProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInitializeProcessor.to_dict()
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
        assert data["checksum"] == self.failedInitializeProcessor.checksum
        assert "checksum" not in self.failedInitializeProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInitializeProcessor(readOnly=False)
        assert target.from_dict(self.failedInitializeProcessor.to_dict()) == True
        assert target == self.failedInitializeProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInitializeProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInitializeProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInitializeProcessor)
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
        assert self.failedInitializeProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInitializeProcessor.uuid == "restored-uuid"
        assert self.failedInitializeProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInitializeProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInitializeProcessor.checksum
        assert self.failedInitializeProcessor.restore_identity({}) == False
        assert self.failedInitializeProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInitializeProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInitializeProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInitializeProcessor.clone()
            assert clone.uuid != self.failedInitializeProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInitializeProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInitializeProcessor = self.build_failedInitializeProcessor(readOnly=True)
        assert lockedFailedInitializeProcessor.unlock() == True
        assert lockedFailedInitializeProcessor.instanceVersion == 2
        assert lockedFailedInitializeProcessor.unlock() == False
        assert lockedFailedInitializeProcessor.instanceVersion == 2
