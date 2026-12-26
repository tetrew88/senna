"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCloneProcessor import *

class Test_failedCloneProcessor_u(unittest.TestCase):
    """
        testing class of the FailedCloneProcessor

            attribute:
                failedCloneProcessor: class to test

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

    def build_failedCloneProcessor(self, readOnly: bool = False):
        return FailedCloneProcessor(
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
            eventType="failedCloneProcessor",
            event="failed clone processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneProcessor",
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
            self.failedCloneProcessor = self.build_failedCloneProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCloneProcessor, FailedCloneProcessor)
        assert isinstance(self.failedCloneProcessor, ProcessorLifeCycleError)
        assert isinstance(self.failedCloneProcessor, ProcessorError)
        assert isinstance(self.failedCloneProcessor, ProcessorEvent)
        assert isinstance(self.failedCloneProcessor, FailedCloneSystemComponent)
        assert isinstance(self.failedCloneProcessor, SystemComponentLifeCycleError)
        assert isinstance(self.failedCloneProcessor, SystemComponentError)
        assert isinstance(self.failedCloneProcessor, SystemComponentEvent)
        assert isinstance(self.failedCloneProcessor, ClassLifeCycleError)
        assert isinstance(self.failedCloneProcessor, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneProcessor, ClassError)
        assert isinstance(self.failedCloneProcessor, ClassEvent)
        assert isinstance(self.failedCloneProcessor, Error)
        assert isinstance(self.failedCloneProcessor, Event)
        assert isinstance(self.failedCloneProcessor, MainClass)
        assert isinstance(self.failedCloneProcessor, Exception)

        assert self.failedCloneProcessor.id == 1
        assert self.failedCloneProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedCloneProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedCloneProcessor.targetComponentName == "test component"
        assert self.failedCloneProcessor.targetComponentType == "graphicCard"
        assert self.failedCloneProcessor.targetSystemId == 7
        assert self.failedCloneProcessor.targetId == 42
        assert self.failedCloneProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCloneProcessor.targetClassName == "TestTarget"
        assert self.failedCloneProcessor.targetClassId == 10
        assert self.failedCloneProcessor.targetClassCode == 256
        assert self.failedCloneProcessor.eventType == "failedCloneProcessor"
        assert self.failedCloneProcessor.event == "failed clone processor"
        assert self.failedCloneProcessor.classType == "FailedCloneProcessor"
        assert self.failedCloneProcessor.className == "FailedCloneProcessor"
        assert self.failedCloneProcessor.isConform == True

    def test_creation(self):
        defaultFailedCloneProcessor = FailedCloneProcessor()
        assert defaultFailedCloneProcessor.id == 0
        assert defaultFailedCloneProcessor.readOnly == True
        assert defaultFailedCloneProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedCloneProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedCloneProcessor.targetComponentName == ""
        assert defaultFailedCloneProcessor.targetComponentType == ""
        assert defaultFailedCloneProcessor.targetSystemId == 0
        assert defaultFailedCloneProcessor.targetId == 0
        assert defaultFailedCloneProcessor.targetClassUuid == ""
        assert defaultFailedCloneProcessor.targetClassName == ""
        assert defaultFailedCloneProcessor.targetClassId == 0
        assert defaultFailedCloneProcessor.targetClassCode == 0
        assert defaultFailedCloneProcessor.eventType == "processorLifeCycleError"
        assert defaultFailedCloneProcessor.event == "failed clone processor"
        assert defaultFailedCloneProcessor.eventCode == 500
        assert defaultFailedCloneProcessor.eventLevel == 2
        assert defaultFailedCloneProcessor.classType == "FailedCloneProcessor"
        assert defaultFailedCloneProcessor.className == "FailedCloneProcessor"
        assert defaultFailedCloneProcessor.isConform == True

        with self.assertRaises(FailedCloneProcessor):
            raise defaultFailedCloneProcessor
        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultFailedCloneProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedCloneProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedCloneProcessor
        with self.assertRaises(FailedCloneSystemComponent):
            raise defaultFailedCloneProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCloneProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCloneProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCloneProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCloneProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCloneProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedCloneProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedCloneProcessor
        with self.assertRaises(Error):
            raise defaultFailedCloneProcessor
        with self.assertRaises(Event):
            raise defaultFailedCloneProcessor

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
                FailedCloneProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCloneProcessor.to_dict()
        createdFailedCloneProcessor = FailedCloneProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedCloneProcessor, FailedCloneProcessor)
        assert createdFailedCloneProcessor == self.failedCloneProcessor
        assert createdFailedCloneProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCloneProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCloneProcessor = FailedCloneProcessor.__init_from_json__(self.failedCloneProcessor.to_json())
        assert isinstance(createdFailedCloneProcessor, FailedCloneProcessor)
        assert createdFailedCloneProcessor == self.failedCloneProcessor

        with self.assertRaises(TypeError):
            FailedCloneProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCloneProcessor = FailedCloneProcessor.__init_from_bytes__(self.failedCloneProcessor.to_bytes())
        assert isinstance(createdFailedCloneProcessor, FailedCloneProcessor)
        assert createdFailedCloneProcessor == self.failedCloneProcessor

        with self.assertRaises(TypeError):
            FailedCloneProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCloneProcessor, attributeName, newValue)
            assert getattr(self.failedCloneProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneProcessor, attributeName, badValue)
            assert getattr(self.failedCloneProcessor, attributeName) == newValue

            self.failedCloneProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCloneProcessor, attributeName, newValue)
            self.failedCloneProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCloneProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedCloneProcessor, attributeName)
            setattr(self.failedCloneProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedCloneProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedCloneProcessor.check_attributes_conformity() == False
            assert self.failedCloneProcessor.isConform == False
            assert str(self.failedCloneProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedCloneProcessor, f"_{attributeName}", value)
            assert getattr(self.failedCloneProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedCloneProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCloneProcessor.set_target_from_instance(source) == True
        assert self.failedCloneProcessor.targetId == 55
        assert self.failedCloneProcessor.targetClassUuid == source.uuid
        assert self.failedCloneProcessor.targetClassName == source.className
        assert self.failedCloneProcessor.targetClassId == 12
        assert self.failedCloneProcessor.targetClassCode == 0x120
        assert self.failedCloneProcessor.targetComponentName == source.componentName
        assert self.failedCloneProcessor.targetComponentType == source.componentType
        assert self.failedCloneProcessor.targetSystemId == source.systemId
        assert self.failedCloneProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCloneProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCloneProcessor.set_target_from_instance(badSource) == False
        assert self.failedCloneProcessor.targetId == 55

        source._componentName = 123
        assert self.failedCloneProcessor.set_target_from_instance(source) == False

        self.failedCloneProcessor.lock()
        assert self.failedCloneProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCloneProcessor.set_target_from_component(source) == True
        assert self.failedCloneProcessor.targetId == 55
        assert self.failedCloneProcessor.targetClassUuid == source.uuid
        assert self.failedCloneProcessor.targetClassName == source.className
        assert self.failedCloneProcessor.targetClassId == 12
        assert self.failedCloneProcessor.targetClassCode == 0x120
        assert self.failedCloneProcessor.targetComponentName == source.componentName
        assert self.failedCloneProcessor.targetComponentType == source.componentType
        assert self.failedCloneProcessor.targetSystemId == source.systemId
        assert self.failedCloneProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCloneProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCloneProcessor.set_target_from_component(badSource) == False
        assert self.failedCloneProcessor.targetId == 55

        source._componentName = 123
        assert self.failedCloneProcessor.set_target_from_component(source) == False

        self.failedCloneProcessor.lock()
        assert self.failedCloneProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCloneProcessor.update({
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
        assert self.failedCloneProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedCloneProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedCloneProcessor.targetComponentName == "new component"
        assert self.failedCloneProcessor.targetComponentType == "soundCard"
        assert self.failedCloneProcessor.targetSystemId == 8
        assert self.failedCloneProcessor.targetId == 43
        assert self.failedCloneProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedCloneProcessor.targetClassName == "NewTarget"
        assert self.failedCloneProcessor.targetClassId == 11
        assert self.failedCloneProcessor.targetClassCode == 257
        assert self.failedCloneProcessor.description == "updated"

        assert self.failedCloneProcessor.update({"unknownKey": 1}) == False
        assert self.failedCloneProcessor.update("not_a_dict") == False
        assert self.failedCloneProcessor.update({"readOnly": True}) == True
        assert self.failedCloneProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCloneProcessor.to_dict()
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
        assert data["checksum"] == self.failedCloneProcessor.checksum
        assert "checksum" not in self.failedCloneProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCloneProcessor(readOnly=False)
        assert target.from_dict(self.failedCloneProcessor.to_dict()) == True
        assert target == self.failedCloneProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCloneProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCloneProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCloneProcessor)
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
        assert self.failedCloneProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCloneProcessor.uuid == "restored-uuid"
        assert self.failedCloneProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCloneProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCloneProcessor.checksum
        assert self.failedCloneProcessor.restore_identity({}) == False
        assert self.failedCloneProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCloneProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCloneProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCloneProcessor.clone()
            assert clone.uuid != self.failedCloneProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCloneProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCloneProcessor = self.build_failedCloneProcessor(readOnly=True)
        assert lockedFailedCloneProcessor.unlock() == True
        assert lockedFailedCloneProcessor.instanceVersion == 2
        assert lockedFailedCloneProcessor.unlock() == False
        assert lockedFailedCloneProcessor.instanceVersion == 2
