"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedSerializeProcessor import *

class Test_failedSerializeProcessor_u(unittest.TestCase):
    """
        testing class of the FailedSerializeProcessor

            attribute:
                failedSerializeProcessor: class to test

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

    def build_failedSerializeProcessor(self, readOnly: bool = False):
        return FailedSerializeProcessor(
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
            eventType="failedSerializeProcessor",
            event="failed serialize processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeProcessor",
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
            self.failedSerializeProcessor = self.build_failedSerializeProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSerializeProcessor, FailedSerializeProcessor)
        assert isinstance(self.failedSerializeProcessor, ProcessorSerializationError)
        assert isinstance(self.failedSerializeProcessor, ProcessorError)
        assert isinstance(self.failedSerializeProcessor, ProcessorEvent)
        assert isinstance(self.failedSerializeProcessor, FailedSerializeSystemComponent)
        assert isinstance(self.failedSerializeProcessor, SystemComponentSerializationError)
        assert isinstance(self.failedSerializeProcessor, SystemComponentError)
        assert isinstance(self.failedSerializeProcessor, SystemComponentEvent)
        assert isinstance(self.failedSerializeProcessor, ClassSerializationError)
        assert isinstance(self.failedSerializeProcessor, ClassSerializationEvent)
        assert isinstance(self.failedSerializeProcessor, ClassError)
        assert isinstance(self.failedSerializeProcessor, ClassEvent)
        assert isinstance(self.failedSerializeProcessor, Error)
        assert isinstance(self.failedSerializeProcessor, Event)
        assert isinstance(self.failedSerializeProcessor, MainClass)
        assert isinstance(self.failedSerializeProcessor, Exception)

        assert self.failedSerializeProcessor.id == 1
        assert self.failedSerializeProcessor.serializationFormat == "json"
        assert self.failedSerializeProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedSerializeProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedSerializeProcessor.targetComponentName == "test component"
        assert self.failedSerializeProcessor.targetComponentType == "graphicCard"
        assert self.failedSerializeProcessor.targetSystemId == 7
        assert self.failedSerializeProcessor.targetId == 42
        assert self.failedSerializeProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSerializeProcessor.targetClassName == "TestTarget"
        assert self.failedSerializeProcessor.targetClassId == 10
        assert self.failedSerializeProcessor.targetClassCode == 256
        assert self.failedSerializeProcessor.eventType == "failedSerializeProcessor"
        assert self.failedSerializeProcessor.event == "failed serialize processor"
        assert self.failedSerializeProcessor.classType == "FailedSerializeProcessor"
        assert self.failedSerializeProcessor.className == "FailedSerializeProcessor"
        assert self.failedSerializeProcessor.isConform == True

    def test_creation(self):
        defaultFailedSerializeProcessor = FailedSerializeProcessor()
        assert defaultFailedSerializeProcessor.id == 0
        assert defaultFailedSerializeProcessor.readOnly == True
        assert defaultFailedSerializeProcessor.serializationFormat == "json"
        assert defaultFailedSerializeProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedSerializeProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedSerializeProcessor.targetComponentName == ""
        assert defaultFailedSerializeProcessor.targetComponentType == ""
        assert defaultFailedSerializeProcessor.targetSystemId == 0
        assert defaultFailedSerializeProcessor.targetId == 0
        assert defaultFailedSerializeProcessor.targetClassUuid == ""
        assert defaultFailedSerializeProcessor.targetClassName == ""
        assert defaultFailedSerializeProcessor.targetClassId == 0
        assert defaultFailedSerializeProcessor.targetClassCode == 0
        assert defaultFailedSerializeProcessor.eventType == "processorSerializationError"
        assert defaultFailedSerializeProcessor.event == "failed serialize processor"
        assert defaultFailedSerializeProcessor.eventCode == 500
        assert defaultFailedSerializeProcessor.eventLevel == 2
        assert defaultFailedSerializeProcessor.classType == "FailedSerializeProcessor"
        assert defaultFailedSerializeProcessor.className == "FailedSerializeProcessor"
        assert defaultFailedSerializeProcessor.isConform == True

        with self.assertRaises(FailedSerializeProcessor):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(ProcessorSerializationError):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(FailedSerializeSystemComponent):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(Error):
            raise defaultFailedSerializeProcessor
        with self.assertRaises(Event):
            raise defaultFailedSerializeProcessor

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
                FailedSerializeProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSerializeProcessor.to_dict()
        createdFailedSerializeProcessor = FailedSerializeProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedSerializeProcessor, FailedSerializeProcessor)
        assert createdFailedSerializeProcessor == self.failedSerializeProcessor
        assert createdFailedSerializeProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSerializeProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSerializeProcessor = FailedSerializeProcessor.__init_from_json__(self.failedSerializeProcessor.to_json())
        assert isinstance(createdFailedSerializeProcessor, FailedSerializeProcessor)
        assert createdFailedSerializeProcessor == self.failedSerializeProcessor

        with self.assertRaises(TypeError):
            FailedSerializeProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSerializeProcessor = FailedSerializeProcessor.__init_from_bytes__(self.failedSerializeProcessor.to_bytes())
        assert isinstance(createdFailedSerializeProcessor, FailedSerializeProcessor)
        assert createdFailedSerializeProcessor == self.failedSerializeProcessor

        with self.assertRaises(TypeError):
            FailedSerializeProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSerializeProcessor, attributeName, newValue)
            assert getattr(self.failedSerializeProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeProcessor, attributeName, badValue)
            assert getattr(self.failedSerializeProcessor, attributeName) == newValue

            self.failedSerializeProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSerializeProcessor, attributeName, newValue)
            self.failedSerializeProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSerializeProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedSerializeProcessor, attributeName)
            setattr(self.failedSerializeProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedSerializeProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedSerializeProcessor.check_attributes_conformity() == False
            assert self.failedSerializeProcessor.isConform == False
            assert str(self.failedSerializeProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedSerializeProcessor, f"_{attributeName}", value)
            assert getattr(self.failedSerializeProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedSerializeProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSerializeProcessor.set_target_from_instance(source) == True
        assert self.failedSerializeProcessor.targetId == 55
        assert self.failedSerializeProcessor.targetClassUuid == source.uuid
        assert self.failedSerializeProcessor.targetClassName == source.className
        assert self.failedSerializeProcessor.targetClassId == 12
        assert self.failedSerializeProcessor.targetClassCode == 0x120
        assert self.failedSerializeProcessor.targetComponentName == source.componentName
        assert self.failedSerializeProcessor.targetComponentType == source.componentType
        assert self.failedSerializeProcessor.targetSystemId == source.systemId
        assert self.failedSerializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedSerializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedSerializeProcessor.set_target_from_instance(badSource) == False
        assert self.failedSerializeProcessor.targetId == 55

        source._componentName = 123
        assert self.failedSerializeProcessor.set_target_from_instance(source) == False

        self.failedSerializeProcessor.lock()
        assert self.failedSerializeProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSerializeProcessor.set_target_from_component(source) == True
        assert self.failedSerializeProcessor.targetId == 55
        assert self.failedSerializeProcessor.targetClassUuid == source.uuid
        assert self.failedSerializeProcessor.targetClassName == source.className
        assert self.failedSerializeProcessor.targetClassId == 12
        assert self.failedSerializeProcessor.targetClassCode == 0x120
        assert self.failedSerializeProcessor.targetComponentName == source.componentName
        assert self.failedSerializeProcessor.targetComponentType == source.componentType
        assert self.failedSerializeProcessor.targetSystemId == source.systemId
        assert self.failedSerializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedSerializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedSerializeProcessor.set_target_from_component(badSource) == False
        assert self.failedSerializeProcessor.targetId == 55

        source._componentName = 123
        assert self.failedSerializeProcessor.set_target_from_component(source) == False

        self.failedSerializeProcessor.lock()
        assert self.failedSerializeProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSerializeProcessor.update({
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
        assert self.failedSerializeProcessor.serializationFormat == "bytes"
        assert self.failedSerializeProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedSerializeProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedSerializeProcessor.targetComponentName == "new component"
        assert self.failedSerializeProcessor.targetComponentType == "soundCard"
        assert self.failedSerializeProcessor.targetSystemId == 8
        assert self.failedSerializeProcessor.targetId == 43
        assert self.failedSerializeProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedSerializeProcessor.targetClassName == "NewTarget"
        assert self.failedSerializeProcessor.targetClassId == 11
        assert self.failedSerializeProcessor.targetClassCode == 257
        assert self.failedSerializeProcessor.description == "updated"

        assert self.failedSerializeProcessor.update({"unknownKey": 1}) == False
        assert self.failedSerializeProcessor.update("not_a_dict") == False
        assert self.failedSerializeProcessor.update({"readOnly": True}) == True
        assert self.failedSerializeProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSerializeProcessor.to_dict()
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
        assert data["checksum"] == self.failedSerializeProcessor.checksum
        assert "checksum" not in self.failedSerializeProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSerializeProcessor(readOnly=False)
        assert target.from_dict(self.failedSerializeProcessor.to_dict()) == True
        assert target == self.failedSerializeProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSerializeProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSerializeProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSerializeProcessor)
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
        assert self.failedSerializeProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSerializeProcessor.uuid == "restored-uuid"
        assert self.failedSerializeProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSerializeProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSerializeProcessor.checksum
        assert self.failedSerializeProcessor.restore_identity({}) == False
        assert self.failedSerializeProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSerializeProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSerializeProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSerializeProcessor.clone()
            assert clone.uuid != self.failedSerializeProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSerializeProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSerializeProcessor = self.build_failedSerializeProcessor(readOnly=True)
        assert lockedFailedSerializeProcessor.unlock() == True
        assert lockedFailedSerializeProcessor.instanceVersion == 2
        assert lockedFailedSerializeProcessor.unlock() == False
        assert lockedFailedSerializeProcessor.instanceVersion == 2
