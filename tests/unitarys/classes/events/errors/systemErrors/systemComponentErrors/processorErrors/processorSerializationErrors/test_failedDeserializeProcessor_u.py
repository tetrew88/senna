"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedDeserializeProcessor import *

class Test_failedDeserializeProcessor_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeProcessor

            attribute:
                failedDeserializeProcessor: class to test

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

    def build_failedDeserializeProcessor(self, readOnly: bool = False):
        return FailedDeserializeProcessor(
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
            eventType="failedDeserializeProcessor",
            event="failed deserialize processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeProcessor",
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
            self.failedDeserializeProcessor = self.build_failedDeserializeProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeProcessor, FailedDeserializeProcessor)
        assert isinstance(self.failedDeserializeProcessor, ProcessorSerializationError)
        assert isinstance(self.failedDeserializeProcessor, ProcessorError)
        assert isinstance(self.failedDeserializeProcessor, ProcessorEvent)
        assert isinstance(self.failedDeserializeProcessor, FailedDeserializeSystemComponent)
        assert isinstance(self.failedDeserializeProcessor, SystemComponentSerializationError)
        assert isinstance(self.failedDeserializeProcessor, SystemComponentError)
        assert isinstance(self.failedDeserializeProcessor, SystemComponentEvent)
        assert isinstance(self.failedDeserializeProcessor, ClassSerializationError)
        assert isinstance(self.failedDeserializeProcessor, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeProcessor, ClassError)
        assert isinstance(self.failedDeserializeProcessor, ClassEvent)
        assert isinstance(self.failedDeserializeProcessor, Error)
        assert isinstance(self.failedDeserializeProcessor, Event)
        assert isinstance(self.failedDeserializeProcessor, MainClass)
        assert isinstance(self.failedDeserializeProcessor, Exception)

        assert self.failedDeserializeProcessor.id == 1
        assert self.failedDeserializeProcessor.serializationFormat == "json"
        assert self.failedDeserializeProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedDeserializeProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedDeserializeProcessor.targetComponentName == "test component"
        assert self.failedDeserializeProcessor.targetComponentType == "graphicCard"
        assert self.failedDeserializeProcessor.targetSystemId == 7
        assert self.failedDeserializeProcessor.targetId == 42
        assert self.failedDeserializeProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDeserializeProcessor.targetClassName == "TestTarget"
        assert self.failedDeserializeProcessor.targetClassId == 10
        assert self.failedDeserializeProcessor.targetClassCode == 256
        assert self.failedDeserializeProcessor.eventType == "failedDeserializeProcessor"
        assert self.failedDeserializeProcessor.event == "failed deserialize processor"
        assert self.failedDeserializeProcessor.classType == "FailedDeserializeProcessor"
        assert self.failedDeserializeProcessor.className == "FailedDeserializeProcessor"
        assert self.failedDeserializeProcessor.isConform == True

    def test_creation(self):
        defaultFailedDeserializeProcessor = FailedDeserializeProcessor()
        assert defaultFailedDeserializeProcessor.id == 0
        assert defaultFailedDeserializeProcessor.readOnly == True
        assert defaultFailedDeserializeProcessor.serializationFormat == "json"
        assert defaultFailedDeserializeProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedDeserializeProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedDeserializeProcessor.targetComponentName == ""
        assert defaultFailedDeserializeProcessor.targetComponentType == ""
        assert defaultFailedDeserializeProcessor.targetSystemId == 0
        assert defaultFailedDeserializeProcessor.targetId == 0
        assert defaultFailedDeserializeProcessor.targetClassUuid == ""
        assert defaultFailedDeserializeProcessor.targetClassName == ""
        assert defaultFailedDeserializeProcessor.targetClassId == 0
        assert defaultFailedDeserializeProcessor.targetClassCode == 0
        assert defaultFailedDeserializeProcessor.eventType == "processorSerializationError"
        assert defaultFailedDeserializeProcessor.event == "failed deserialize processor"
        assert defaultFailedDeserializeProcessor.eventCode == 422
        assert defaultFailedDeserializeProcessor.eventLevel == 2
        assert defaultFailedDeserializeProcessor.classType == "FailedDeserializeProcessor"
        assert defaultFailedDeserializeProcessor.className == "FailedDeserializeProcessor"
        assert defaultFailedDeserializeProcessor.isConform == True

        with self.assertRaises(FailedDeserializeProcessor):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(ProcessorSerializationError):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(FailedDeserializeSystemComponent):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(Error):
            raise defaultFailedDeserializeProcessor
        with self.assertRaises(Event):
            raise defaultFailedDeserializeProcessor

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
                FailedDeserializeProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeProcessor.to_dict()
        createdFailedDeserializeProcessor = FailedDeserializeProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedDeserializeProcessor, FailedDeserializeProcessor)
        assert createdFailedDeserializeProcessor == self.failedDeserializeProcessor
        assert createdFailedDeserializeProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDeserializeProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDeserializeProcessor = FailedDeserializeProcessor.__init_from_json__(self.failedDeserializeProcessor.to_json())
        assert isinstance(createdFailedDeserializeProcessor, FailedDeserializeProcessor)
        assert createdFailedDeserializeProcessor == self.failedDeserializeProcessor

        with self.assertRaises(TypeError):
            FailedDeserializeProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDeserializeProcessor = FailedDeserializeProcessor.__init_from_bytes__(self.failedDeserializeProcessor.to_bytes())
        assert isinstance(createdFailedDeserializeProcessor, FailedDeserializeProcessor)
        assert createdFailedDeserializeProcessor == self.failedDeserializeProcessor

        with self.assertRaises(TypeError):
            FailedDeserializeProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedDeserializeProcessor, attributeName, newValue)
            assert getattr(self.failedDeserializeProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeProcessor, attributeName, badValue)
            assert getattr(self.failedDeserializeProcessor, attributeName) == newValue

            self.failedDeserializeProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDeserializeProcessor, attributeName, newValue)
            self.failedDeserializeProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDeserializeProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedDeserializeProcessor, attributeName)
            setattr(self.failedDeserializeProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedDeserializeProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedDeserializeProcessor.check_attributes_conformity() == False
            assert self.failedDeserializeProcessor.isConform == False
            assert str(self.failedDeserializeProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedDeserializeProcessor, f"_{attributeName}", value)
            assert getattr(self.failedDeserializeProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedDeserializeProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDeserializeProcessor.set_target_from_instance(source) == True
        assert self.failedDeserializeProcessor.targetId == 55
        assert self.failedDeserializeProcessor.targetClassUuid == source.uuid
        assert self.failedDeserializeProcessor.targetClassName == source.className
        assert self.failedDeserializeProcessor.targetClassId == 12
        assert self.failedDeserializeProcessor.targetClassCode == 0x120
        assert self.failedDeserializeProcessor.targetComponentName == source.componentName
        assert self.failedDeserializeProcessor.targetComponentType == source.componentType
        assert self.failedDeserializeProcessor.targetSystemId == source.systemId
        assert self.failedDeserializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedDeserializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedDeserializeProcessor.set_target_from_instance(badSource) == False
        assert self.failedDeserializeProcessor.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeProcessor.set_target_from_instance(source) == False

        self.failedDeserializeProcessor.lock()
        assert self.failedDeserializeProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDeserializeProcessor.set_target_from_component(source) == True
        assert self.failedDeserializeProcessor.targetId == 55
        assert self.failedDeserializeProcessor.targetClassUuid == source.uuid
        assert self.failedDeserializeProcessor.targetClassName == source.className
        assert self.failedDeserializeProcessor.targetClassId == 12
        assert self.failedDeserializeProcessor.targetClassCode == 0x120
        assert self.failedDeserializeProcessor.targetComponentName == source.componentName
        assert self.failedDeserializeProcessor.targetComponentType == source.componentType
        assert self.failedDeserializeProcessor.targetSystemId == source.systemId
        assert self.failedDeserializeProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedDeserializeProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedDeserializeProcessor.set_target_from_component(badSource) == False
        assert self.failedDeserializeProcessor.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeProcessor.set_target_from_component(source) == False

        self.failedDeserializeProcessor.lock()
        assert self.failedDeserializeProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDeserializeProcessor.update({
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
        assert self.failedDeserializeProcessor.serializationFormat == "bytes"
        assert self.failedDeserializeProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedDeserializeProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedDeserializeProcessor.targetComponentName == "new component"
        assert self.failedDeserializeProcessor.targetComponentType == "soundCard"
        assert self.failedDeserializeProcessor.targetSystemId == 8
        assert self.failedDeserializeProcessor.targetId == 43
        assert self.failedDeserializeProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedDeserializeProcessor.targetClassName == "NewTarget"
        assert self.failedDeserializeProcessor.targetClassId == 11
        assert self.failedDeserializeProcessor.targetClassCode == 257
        assert self.failedDeserializeProcessor.description == "updated"

        assert self.failedDeserializeProcessor.update({"unknownKey": 1}) == False
        assert self.failedDeserializeProcessor.update("not_a_dict") == False
        assert self.failedDeserializeProcessor.update({"readOnly": True}) == True
        assert self.failedDeserializeProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDeserializeProcessor.to_dict()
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
        assert data["checksum"] == self.failedDeserializeProcessor.checksum
        assert "checksum" not in self.failedDeserializeProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDeserializeProcessor(readOnly=False)
        assert target.from_dict(self.failedDeserializeProcessor.to_dict()) == True
        assert target == self.failedDeserializeProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDeserializeProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDeserializeProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDeserializeProcessor)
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
        assert self.failedDeserializeProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDeserializeProcessor.uuid == "restored-uuid"
        assert self.failedDeserializeProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDeserializeProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDeserializeProcessor.checksum
        assert self.failedDeserializeProcessor.restore_identity({}) == False
        assert self.failedDeserializeProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDeserializeProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDeserializeProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDeserializeProcessor.clone()
            assert clone.uuid != self.failedDeserializeProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDeserializeProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDeserializeProcessor = self.build_failedDeserializeProcessor(readOnly=True)
        assert lockedFailedDeserializeProcessor.unlock() == True
        assert lockedFailedDeserializeProcessor.instanceVersion == 2
        assert lockedFailedDeserializeProcessor.unlock() == False
        assert lockedFailedDeserializeProcessor.instanceVersion == 2
