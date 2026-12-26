"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedRefreshProcessor import *

class Test_failedRefreshProcessor_u(unittest.TestCase):
    """
        testing class of the FailedRefreshProcessor

            attribute:
                failedRefreshProcessor: class to test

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

    def build_failedRefreshProcessor(self, readOnly: bool = False):
        return FailedRefreshProcessor(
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
            eventType="failedRefreshProcessor",
            event="failed refresh processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshProcessor",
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
            self.failedRefreshProcessor = self.build_failedRefreshProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRefreshProcessor, FailedRefreshProcessor)
        assert isinstance(self.failedRefreshProcessor, ProcessorLifeCycleError)
        assert isinstance(self.failedRefreshProcessor, ProcessorError)
        assert isinstance(self.failedRefreshProcessor, ProcessorEvent)
        assert isinstance(self.failedRefreshProcessor, FailedRefreshSystemComponent)
        assert isinstance(self.failedRefreshProcessor, SystemComponentLifeCycleError)
        assert isinstance(self.failedRefreshProcessor, SystemComponentError)
        assert isinstance(self.failedRefreshProcessor, SystemComponentEvent)
        assert isinstance(self.failedRefreshProcessor, ClassLifeCycleError)
        assert isinstance(self.failedRefreshProcessor, ClassLifeCycleEvent)
        assert isinstance(self.failedRefreshProcessor, ClassError)
        assert isinstance(self.failedRefreshProcessor, ClassEvent)
        assert isinstance(self.failedRefreshProcessor, Error)
        assert isinstance(self.failedRefreshProcessor, Event)
        assert isinstance(self.failedRefreshProcessor, MainClass)
        assert isinstance(self.failedRefreshProcessor, Exception)

        assert self.failedRefreshProcessor.id == 1
        assert self.failedRefreshProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedRefreshProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedRefreshProcessor.targetComponentName == "test component"
        assert self.failedRefreshProcessor.targetComponentType == "graphicCard"
        assert self.failedRefreshProcessor.targetSystemId == 7
        assert self.failedRefreshProcessor.targetId == 42
        assert self.failedRefreshProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRefreshProcessor.targetClassName == "TestTarget"
        assert self.failedRefreshProcessor.targetClassId == 10
        assert self.failedRefreshProcessor.targetClassCode == 256
        assert self.failedRefreshProcessor.eventType == "failedRefreshProcessor"
        assert self.failedRefreshProcessor.event == "failed refresh processor"
        assert self.failedRefreshProcessor.classType == "FailedRefreshProcessor"
        assert self.failedRefreshProcessor.className == "FailedRefreshProcessor"
        assert self.failedRefreshProcessor.isConform == True

    def test_creation(self):
        defaultFailedRefreshProcessor = FailedRefreshProcessor()
        assert defaultFailedRefreshProcessor.id == 0
        assert defaultFailedRefreshProcessor.readOnly == True
        assert defaultFailedRefreshProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedRefreshProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedRefreshProcessor.targetComponentName == ""
        assert defaultFailedRefreshProcessor.targetComponentType == ""
        assert defaultFailedRefreshProcessor.targetSystemId == 0
        assert defaultFailedRefreshProcessor.targetId == 0
        assert defaultFailedRefreshProcessor.targetClassUuid == ""
        assert defaultFailedRefreshProcessor.targetClassName == ""
        assert defaultFailedRefreshProcessor.targetClassId == 0
        assert defaultFailedRefreshProcessor.targetClassCode == 0
        assert defaultFailedRefreshProcessor.eventType == "processorLifeCycleError"
        assert defaultFailedRefreshProcessor.event == "failed refresh processor"
        assert defaultFailedRefreshProcessor.eventCode == 500
        assert defaultFailedRefreshProcessor.eventLevel == 2
        assert defaultFailedRefreshProcessor.classType == "FailedRefreshProcessor"
        assert defaultFailedRefreshProcessor.className == "FailedRefreshProcessor"
        assert defaultFailedRefreshProcessor.isConform == True

        with self.assertRaises(FailedRefreshProcessor):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(FailedRefreshSystemComponent):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(Error):
            raise defaultFailedRefreshProcessor
        with self.assertRaises(Event):
            raise defaultFailedRefreshProcessor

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
                FailedRefreshProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRefreshProcessor.to_dict()
        createdFailedRefreshProcessor = FailedRefreshProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedRefreshProcessor, FailedRefreshProcessor)
        assert createdFailedRefreshProcessor == self.failedRefreshProcessor
        assert createdFailedRefreshProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRefreshProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRefreshProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRefreshProcessor = FailedRefreshProcessor.__init_from_json__(self.failedRefreshProcessor.to_json())
        assert isinstance(createdFailedRefreshProcessor, FailedRefreshProcessor)
        assert createdFailedRefreshProcessor == self.failedRefreshProcessor

        with self.assertRaises(TypeError):
            FailedRefreshProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRefreshProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRefreshProcessor = FailedRefreshProcessor.__init_from_bytes__(self.failedRefreshProcessor.to_bytes())
        assert isinstance(createdFailedRefreshProcessor, FailedRefreshProcessor)
        assert createdFailedRefreshProcessor == self.failedRefreshProcessor

        with self.assertRaises(TypeError):
            FailedRefreshProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRefreshProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRefreshProcessor, attributeName, newValue)
            assert getattr(self.failedRefreshProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRefreshProcessor, attributeName, badValue)
            assert getattr(self.failedRefreshProcessor, attributeName) == newValue

            self.failedRefreshProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRefreshProcessor, attributeName, newValue)
            self.failedRefreshProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRefreshProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedRefreshProcessor, attributeName)
            setattr(self.failedRefreshProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedRefreshProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedRefreshProcessor.check_attributes_conformity() == False
            assert self.failedRefreshProcessor.isConform == False
            assert str(self.failedRefreshProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedRefreshProcessor, f"_{attributeName}", value)
            assert getattr(self.failedRefreshProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedRefreshProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRefreshProcessor.set_target_from_instance(source) == True
        assert self.failedRefreshProcessor.targetId == 55
        assert self.failedRefreshProcessor.targetClassUuid == source.uuid
        assert self.failedRefreshProcessor.targetClassName == source.className
        assert self.failedRefreshProcessor.targetClassId == 12
        assert self.failedRefreshProcessor.targetClassCode == 0x120
        assert self.failedRefreshProcessor.targetComponentName == source.componentName
        assert self.failedRefreshProcessor.targetComponentType == source.componentType
        assert self.failedRefreshProcessor.targetSystemId == source.systemId
        assert self.failedRefreshProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedRefreshProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedRefreshProcessor.set_target_from_instance(badSource) == False
        assert self.failedRefreshProcessor.targetId == 55

        source._componentName = 123
        assert self.failedRefreshProcessor.set_target_from_instance(source) == False

        self.failedRefreshProcessor.lock()
        assert self.failedRefreshProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRefreshProcessor.set_target_from_component(source) == True
        assert self.failedRefreshProcessor.targetId == 55
        assert self.failedRefreshProcessor.targetClassUuid == source.uuid
        assert self.failedRefreshProcessor.targetClassName == source.className
        assert self.failedRefreshProcessor.targetClassId == 12
        assert self.failedRefreshProcessor.targetClassCode == 0x120
        assert self.failedRefreshProcessor.targetComponentName == source.componentName
        assert self.failedRefreshProcessor.targetComponentType == source.componentType
        assert self.failedRefreshProcessor.targetSystemId == source.systemId
        assert self.failedRefreshProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedRefreshProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedRefreshProcessor.set_target_from_component(badSource) == False
        assert self.failedRefreshProcessor.targetId == 55

        source._componentName = 123
        assert self.failedRefreshProcessor.set_target_from_component(source) == False

        self.failedRefreshProcessor.lock()
        assert self.failedRefreshProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRefreshProcessor.update({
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
        assert self.failedRefreshProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedRefreshProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedRefreshProcessor.targetComponentName == "new component"
        assert self.failedRefreshProcessor.targetComponentType == "soundCard"
        assert self.failedRefreshProcessor.targetSystemId == 8
        assert self.failedRefreshProcessor.targetId == 43
        assert self.failedRefreshProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedRefreshProcessor.targetClassName == "NewTarget"
        assert self.failedRefreshProcessor.targetClassId == 11
        assert self.failedRefreshProcessor.targetClassCode == 257
        assert self.failedRefreshProcessor.description == "updated"

        assert self.failedRefreshProcessor.update({"unknownKey": 1}) == False
        assert self.failedRefreshProcessor.update("not_a_dict") == False
        assert self.failedRefreshProcessor.update({"readOnly": True}) == True
        assert self.failedRefreshProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRefreshProcessor.to_dict()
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
        assert data["checksum"] == self.failedRefreshProcessor.checksum
        assert "checksum" not in self.failedRefreshProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRefreshProcessor(readOnly=False)
        assert target.from_dict(self.failedRefreshProcessor.to_dict()) == True
        assert target == self.failedRefreshProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRefreshProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRefreshProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRefreshProcessor)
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
        assert self.failedRefreshProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRefreshProcessor.uuid == "restored-uuid"
        assert self.failedRefreshProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRefreshProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRefreshProcessor.checksum
        assert self.failedRefreshProcessor.restore_identity({}) == False
        assert self.failedRefreshProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRefreshProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRefreshProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRefreshProcessor.clone()
            assert clone.uuid != self.failedRefreshProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRefreshProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRefreshProcessor = self.build_failedRefreshProcessor(readOnly=True)
        assert lockedFailedRefreshProcessor.unlock() == True
        assert lockedFailedRefreshProcessor.instanceVersion == 2
        assert lockedFailedRefreshProcessor.unlock() == False
        assert lockedFailedRefreshProcessor.instanceVersion == 2
