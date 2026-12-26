"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessor import *

class Test_failedUpdateProcessor_u(unittest.TestCase):
    """
        testing class of the FailedUpdateProcessor

            attribute:
                failedUpdateProcessor: class to test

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

    def build_failedUpdateProcessor(self, readOnly: bool = False):
        return FailedUpdateProcessor(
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
            eventType="failedUpdateProcessor",
            event="failed update processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessor",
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
            self.failedUpdateProcessor = self.build_failedUpdateProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateProcessor, FailedUpdateProcessor)
        assert isinstance(self.failedUpdateProcessor, ProcessorLifeCycleError)
        assert isinstance(self.failedUpdateProcessor, ProcessorError)
        assert isinstance(self.failedUpdateProcessor, ProcessorEvent)
        assert isinstance(self.failedUpdateProcessor, FailedUpdateSystemComponent)
        assert isinstance(self.failedUpdateProcessor, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateProcessor, SystemComponentError)
        assert isinstance(self.failedUpdateProcessor, SystemComponentEvent)
        assert isinstance(self.failedUpdateProcessor, ClassLifeCycleError)
        assert isinstance(self.failedUpdateProcessor, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateProcessor, ClassError)
        assert isinstance(self.failedUpdateProcessor, ClassEvent)
        assert isinstance(self.failedUpdateProcessor, Error)
        assert isinstance(self.failedUpdateProcessor, Event)
        assert isinstance(self.failedUpdateProcessor, MainClass)
        assert isinstance(self.failedUpdateProcessor, Exception)

        assert self.failedUpdateProcessor.id == 1
        assert self.failedUpdateProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUpdateProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedUpdateProcessor.targetComponentName == "test component"
        assert self.failedUpdateProcessor.targetComponentType == "graphicCard"
        assert self.failedUpdateProcessor.targetSystemId == 7
        assert self.failedUpdateProcessor.targetId == 42
        assert self.failedUpdateProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateProcessor.targetClassName == "TestTarget"
        assert self.failedUpdateProcessor.targetClassId == 10
        assert self.failedUpdateProcessor.targetClassCode == 256
        assert self.failedUpdateProcessor.eventType == "failedUpdateProcessor"
        assert self.failedUpdateProcessor.event == "failed update processor"
        assert self.failedUpdateProcessor.classType == "FailedUpdateProcessor"
        assert self.failedUpdateProcessor.className == "FailedUpdateProcessor"
        assert self.failedUpdateProcessor.isConform == True

    def test_creation(self):
        defaultFailedUpdateProcessor = FailedUpdateProcessor()
        assert defaultFailedUpdateProcessor.id == 0
        assert defaultFailedUpdateProcessor.readOnly == True
        assert defaultFailedUpdateProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUpdateProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUpdateProcessor.targetComponentName == ""
        assert defaultFailedUpdateProcessor.targetComponentType == ""
        assert defaultFailedUpdateProcessor.targetSystemId == 0
        assert defaultFailedUpdateProcessor.targetId == 0
        assert defaultFailedUpdateProcessor.targetClassUuid == ""
        assert defaultFailedUpdateProcessor.targetClassName == ""
        assert defaultFailedUpdateProcessor.targetClassId == 0
        assert defaultFailedUpdateProcessor.targetClassCode == 0
        assert defaultFailedUpdateProcessor.eventType == "processorLifeCycleError"
        assert defaultFailedUpdateProcessor.event == "failed update processor"
        assert defaultFailedUpdateProcessor.eventCode == 500
        assert defaultFailedUpdateProcessor.eventLevel == 2
        assert defaultFailedUpdateProcessor.classType == "FailedUpdateProcessor"
        assert defaultFailedUpdateProcessor.className == "FailedUpdateProcessor"
        assert defaultFailedUpdateProcessor.isConform == True

        with self.assertRaises(FailedUpdateProcessor):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(FailedUpdateSystemComponent):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(Error):
            raise defaultFailedUpdateProcessor
        with self.assertRaises(Event):
            raise defaultFailedUpdateProcessor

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
                FailedUpdateProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateProcessor.to_dict()
        createdFailedUpdateProcessor = FailedUpdateProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateProcessor, FailedUpdateProcessor)
        assert createdFailedUpdateProcessor == self.failedUpdateProcessor
        assert createdFailedUpdateProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateProcessor = FailedUpdateProcessor.__init_from_json__(self.failedUpdateProcessor.to_json())
        assert isinstance(createdFailedUpdateProcessor, FailedUpdateProcessor)
        assert createdFailedUpdateProcessor == self.failedUpdateProcessor

        with self.assertRaises(TypeError):
            FailedUpdateProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateProcessor = FailedUpdateProcessor.__init_from_bytes__(self.failedUpdateProcessor.to_bytes())
        assert isinstance(createdFailedUpdateProcessor, FailedUpdateProcessor)
        assert createdFailedUpdateProcessor == self.failedUpdateProcessor

        with self.assertRaises(TypeError):
            FailedUpdateProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateProcessor, attributeName, newValue)
            assert getattr(self.failedUpdateProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateProcessor, attributeName, badValue)
            assert getattr(self.failedUpdateProcessor, attributeName) == newValue

            self.failedUpdateProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateProcessor, attributeName, newValue)
            self.failedUpdateProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateProcessor, attributeName)
            setattr(self.failedUpdateProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateProcessor.check_attributes_conformity() == False
            assert self.failedUpdateProcessor.isConform == False
            assert str(self.failedUpdateProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateProcessor, f"_{attributeName}", value)
            assert getattr(self.failedUpdateProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateProcessor.set_target_from_instance(source) == True
        assert self.failedUpdateProcessor.targetId == 55
        assert self.failedUpdateProcessor.targetClassUuid == source.uuid
        assert self.failedUpdateProcessor.targetClassName == source.className
        assert self.failedUpdateProcessor.targetClassId == 12
        assert self.failedUpdateProcessor.targetClassCode == 0x120
        assert self.failedUpdateProcessor.targetComponentName == source.componentName
        assert self.failedUpdateProcessor.targetComponentType == source.componentType
        assert self.failedUpdateProcessor.targetSystemId == source.systemId
        assert self.failedUpdateProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessor.set_target_from_instance(badSource) == False
        assert self.failedUpdateProcessor.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessor.set_target_from_instance(source) == False

        self.failedUpdateProcessor.lock()
        assert self.failedUpdateProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateProcessor.set_target_from_component(source) == True
        assert self.failedUpdateProcessor.targetId == 55
        assert self.failedUpdateProcessor.targetClassUuid == source.uuid
        assert self.failedUpdateProcessor.targetClassName == source.className
        assert self.failedUpdateProcessor.targetClassId == 12
        assert self.failedUpdateProcessor.targetClassCode == 0x120
        assert self.failedUpdateProcessor.targetComponentName == source.componentName
        assert self.failedUpdateProcessor.targetComponentType == source.componentType
        assert self.failedUpdateProcessor.targetSystemId == source.systemId
        assert self.failedUpdateProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessor.set_target_from_component(badSource) == False
        assert self.failedUpdateProcessor.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessor.set_target_from_component(source) == False

        self.failedUpdateProcessor.lock()
        assert self.failedUpdateProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateProcessor.update({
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
        assert self.failedUpdateProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUpdateProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedUpdateProcessor.targetComponentName == "new component"
        assert self.failedUpdateProcessor.targetComponentType == "soundCard"
        assert self.failedUpdateProcessor.targetSystemId == 8
        assert self.failedUpdateProcessor.targetId == 43
        assert self.failedUpdateProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateProcessor.targetClassName == "NewTarget"
        assert self.failedUpdateProcessor.targetClassId == 11
        assert self.failedUpdateProcessor.targetClassCode == 257
        assert self.failedUpdateProcessor.description == "updated"

        assert self.failedUpdateProcessor.update({"unknownKey": 1}) == False
        assert self.failedUpdateProcessor.update("not_a_dict") == False
        assert self.failedUpdateProcessor.update({"readOnly": True}) == True
        assert self.failedUpdateProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateProcessor.to_dict()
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
        assert data["checksum"] == self.failedUpdateProcessor.checksum
        assert "checksum" not in self.failedUpdateProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateProcessor(readOnly=False)
        assert target.from_dict(self.failedUpdateProcessor.to_dict()) == True
        assert target == self.failedUpdateProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateProcessor)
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
        assert self.failedUpdateProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateProcessor.uuid == "restored-uuid"
        assert self.failedUpdateProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateProcessor.checksum
        assert self.failedUpdateProcessor.restore_identity({}) == False
        assert self.failedUpdateProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateProcessor.clone()
            assert clone.uuid != self.failedUpdateProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateProcessor = self.build_failedUpdateProcessor(readOnly=True)
        assert lockedFailedUpdateProcessor.unlock() == True
        assert lockedFailedUpdateProcessor.instanceVersion == 2
        assert lockedFailedUpdateProcessor.unlock() == False
        assert lockedFailedUpdateProcessor.instanceVersion == 2
