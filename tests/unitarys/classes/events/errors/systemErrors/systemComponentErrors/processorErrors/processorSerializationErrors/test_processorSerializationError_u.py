"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.processorSerializationError import *

class Test_processorSerializationError_u(unittest.TestCase):
    """
        testing class of the ProcessorSerializationError

            attribute:
                processorSerializationError: class to test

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

    def build_processorSerializationError(self, readOnly: bool = False):
        return ProcessorSerializationError(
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
            eventType="processorSerializationError",
            event="processor serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSerializationError",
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
            self.processorSerializationError = self.build_processorSerializationError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorSerializationError, ProcessorSerializationError)
        assert isinstance(self.processorSerializationError, ProcessorError)
        assert isinstance(self.processorSerializationError, ProcessorEvent)
        assert isinstance(self.processorSerializationError, SystemComponentSerializationError)
        assert isinstance(self.processorSerializationError, SystemComponentError)
        assert isinstance(self.processorSerializationError, SystemComponentEvent)
        assert isinstance(self.processorSerializationError, ClassSerializationError)
        assert isinstance(self.processorSerializationError, ClassSerializationEvent)
        assert isinstance(self.processorSerializationError, ClassError)
        assert isinstance(self.processorSerializationError, ClassEvent)
        assert isinstance(self.processorSerializationError, Error)
        assert isinstance(self.processorSerializationError, Event)
        assert isinstance(self.processorSerializationError, MainClass)
        assert isinstance(self.processorSerializationError, Exception)

        assert self.processorSerializationError.id == 1
        assert self.processorSerializationError.serializationFormat == "json"
        assert self.processorSerializationError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorSerializationError.targetProcessorUsagePercentage == 12.5
        assert self.processorSerializationError.targetComponentName == "test component"
        assert self.processorSerializationError.targetComponentType == "graphicCard"
        assert self.processorSerializationError.targetSystemId == 7
        assert self.processorSerializationError.targetId == 42
        assert self.processorSerializationError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorSerializationError.targetClassName == "TestTarget"
        assert self.processorSerializationError.targetClassId == 10
        assert self.processorSerializationError.targetClassCode == 256
        assert self.processorSerializationError.eventType == "processorSerializationError"
        assert self.processorSerializationError.event == "processor serialization error"
        assert self.processorSerializationError.classType == "ProcessorSerializationError"
        assert self.processorSerializationError.className == "ProcessorSerializationError"
        assert self.processorSerializationError.isConform == True

    def test_creation(self):
        defaultProcessorSerializationError = ProcessorSerializationError()
        assert defaultProcessorSerializationError.id == 0
        assert defaultProcessorSerializationError.readOnly == True
        assert defaultProcessorSerializationError.serializationFormat == "json"
        assert defaultProcessorSerializationError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorSerializationError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorSerializationError.targetComponentName == ""
        assert defaultProcessorSerializationError.targetComponentType == ""
        assert defaultProcessorSerializationError.targetSystemId == 0
        assert defaultProcessorSerializationError.targetId == 0
        assert defaultProcessorSerializationError.targetClassUuid == ""
        assert defaultProcessorSerializationError.targetClassName == ""
        assert defaultProcessorSerializationError.targetClassId == 0
        assert defaultProcessorSerializationError.targetClassCode == 0
        assert defaultProcessorSerializationError.eventType == "processorSerializationError"
        assert defaultProcessorSerializationError.event == "processor serialization error"
        assert defaultProcessorSerializationError.eventCode == 500
        assert defaultProcessorSerializationError.eventLevel == 2
        assert defaultProcessorSerializationError.classType == "ProcessorSerializationError"
        assert defaultProcessorSerializationError.className == "ProcessorSerializationError"
        assert defaultProcessorSerializationError.isConform == True

        with self.assertRaises(ProcessorSerializationError):
            raise defaultProcessorSerializationError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorSerializationError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorSerializationError
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultProcessorSerializationError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorSerializationError
        with self.assertRaises(ClassSerializationError):
            raise defaultProcessorSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise defaultProcessorSerializationError
        with self.assertRaises(ClassError):
            raise defaultProcessorSerializationError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorSerializationError
        with self.assertRaises(Error):
            raise defaultProcessorSerializationError
        with self.assertRaises(Event):
            raise defaultProcessorSerializationError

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
                ProcessorSerializationError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorSerializationError.to_dict()
        createdProcessorSerializationError = ProcessorSerializationError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorSerializationError, ProcessorSerializationError)
        assert createdProcessorSerializationError == self.processorSerializationError
        assert createdProcessorSerializationError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorSerializationError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorSerializationError = ProcessorSerializationError.__init_from_json__(self.processorSerializationError.to_json())
        assert isinstance(createdProcessorSerializationError, ProcessorSerializationError)
        assert createdProcessorSerializationError == self.processorSerializationError

        with self.assertRaises(TypeError):
            ProcessorSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorSerializationError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorSerializationError = ProcessorSerializationError.__init_from_bytes__(self.processorSerializationError.to_bytes())
        assert isinstance(createdProcessorSerializationError, ProcessorSerializationError)
        assert createdProcessorSerializationError == self.processorSerializationError

        with self.assertRaises(TypeError):
            ProcessorSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorSerializationError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorSerializationError, attributeName, newValue)
            assert getattr(self.processorSerializationError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorSerializationError, attributeName, badValue)
            assert getattr(self.processorSerializationError, attributeName) == newValue

            self.processorSerializationError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorSerializationError, attributeName, newValue)
            self.processorSerializationError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorSerializationError.check_attributes_conformity() == True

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
            value = getattr(self.processorSerializationError, attributeName)
            setattr(self.processorSerializationError, f"_{attributeName}", badValue)
            assert getattr(self.processorSerializationError, f"check_{attributeName}_conformity")() == False
            assert self.processorSerializationError.check_attributes_conformity() == False
            assert self.processorSerializationError.isConform == False
            assert str(self.processorSerializationError) == NOT_CONFORM_TEXT

            setattr(self.processorSerializationError, f"_{attributeName}", value)
            assert getattr(self.processorSerializationError, f"check_{attributeName}_conformity")() == True
            assert self.processorSerializationError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorSerializationError.set_target_from_instance(source) == True
        assert self.processorSerializationError.targetId == 55
        assert self.processorSerializationError.targetClassUuid == source.uuid
        assert self.processorSerializationError.targetClassName == source.className
        assert self.processorSerializationError.targetClassId == 12
        assert self.processorSerializationError.targetClassCode == 0x120
        assert self.processorSerializationError.targetComponentName == source.componentName
        assert self.processorSerializationError.targetComponentType == source.componentType
        assert self.processorSerializationError.targetSystemId == source.systemId
        assert self.processorSerializationError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerializationError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSerializationError.set_target_from_instance(badSource) == False
        assert self.processorSerializationError.targetId == 55

        source._componentName = 123
        assert self.processorSerializationError.set_target_from_instance(source) == False

        self.processorSerializationError.lock()
        assert self.processorSerializationError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorSerializationError.set_target_from_component(source) == True
        assert self.processorSerializationError.targetId == 55
        assert self.processorSerializationError.targetClassUuid == source.uuid
        assert self.processorSerializationError.targetClassName == source.className
        assert self.processorSerializationError.targetClassId == 12
        assert self.processorSerializationError.targetClassCode == 0x120
        assert self.processorSerializationError.targetComponentName == source.componentName
        assert self.processorSerializationError.targetComponentType == source.componentType
        assert self.processorSerializationError.targetSystemId == source.systemId
        assert self.processorSerializationError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSerializationError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSerializationError.set_target_from_component(badSource) == False
        assert self.processorSerializationError.targetId == 55

        source._componentName = 123
        assert self.processorSerializationError.set_target_from_component(source) == False

        self.processorSerializationError.lock()
        assert self.processorSerializationError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorSerializationError.update({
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
        assert self.processorSerializationError.serializationFormat == "bytes"
        assert self.processorSerializationError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorSerializationError.targetProcessorUsagePercentage == 95.5
        assert self.processorSerializationError.targetComponentName == "new component"
        assert self.processorSerializationError.targetComponentType == "soundCard"
        assert self.processorSerializationError.targetSystemId == 8
        assert self.processorSerializationError.targetId == 43
        assert self.processorSerializationError.targetClassUuid == "new-target-uuid"
        assert self.processorSerializationError.targetClassName == "NewTarget"
        assert self.processorSerializationError.targetClassId == 11
        assert self.processorSerializationError.targetClassCode == 257
        assert self.processorSerializationError.description == "updated"

        assert self.processorSerializationError.update({"unknownKey": 1}) == False
        assert self.processorSerializationError.update("not_a_dict") == False
        assert self.processorSerializationError.update({"readOnly": True}) == True
        assert self.processorSerializationError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorSerializationError.to_dict()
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
        assert data["checksum"] == self.processorSerializationError.checksum
        assert "checksum" not in self.processorSerializationError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorSerializationError(readOnly=False)
        assert target.from_dict(self.processorSerializationError.to_dict()) == True
        assert target == self.processorSerializationError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorSerializationError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorSerializationError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorSerializationError)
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
        assert self.processorSerializationError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorSerializationError.uuid == "restored-uuid"
        assert self.processorSerializationError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorSerializationError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorSerializationError.checksum
        assert self.processorSerializationError.restore_identity({}) == False
        assert self.processorSerializationError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorSerializationError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorSerializationError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorSerializationError.clone()
            assert clone.uuid != self.processorSerializationError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorSerializationError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorSerializationError = self.build_processorSerializationError(readOnly=True)
        assert lockedProcessorSerializationError.unlock() == True
        assert lockedProcessorSerializationError.instanceVersion == 2
        assert lockedProcessorSerializationError.unlock() == False
        assert lockedProcessorSerializationError.instanceVersion == 2
