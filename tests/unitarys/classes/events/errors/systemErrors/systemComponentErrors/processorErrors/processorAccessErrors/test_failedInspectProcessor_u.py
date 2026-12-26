"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedInspectProcessor import *

class Test_failedInspectProcessor_u(unittest.TestCase):
    """
        testing class of the FailedInspectProcessor

            attribute:
                failedInspectProcessor: class to test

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

    def build_failedInspectProcessor(self, readOnly: bool = False):
        return FailedInspectProcessor(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="failedInspectProcessor",
            event="failed inspect processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectProcessor",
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
            self.failedInspectProcessor = self.build_failedInspectProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInspectProcessor, FailedInspectProcessor)
        assert isinstance(self.failedInspectProcessor, ProcessorAccessError)
        assert isinstance(self.failedInspectProcessor, ProcessorError)
        assert isinstance(self.failedInspectProcessor, ProcessorEvent)
        assert isinstance(self.failedInspectProcessor, FailedInspectSystemComponent)
        assert isinstance(self.failedInspectProcessor, SystemComponentAccessError)
        assert isinstance(self.failedInspectProcessor, SystemComponentError)
        assert isinstance(self.failedInspectProcessor, SystemComponentEvent)
        assert isinstance(self.failedInspectProcessor, ClassAccessError)
        assert isinstance(self.failedInspectProcessor, ClassAccessEvent)
        assert isinstance(self.failedInspectProcessor, ClassError)
        assert isinstance(self.failedInspectProcessor, ClassEvent)
        assert isinstance(self.failedInspectProcessor, Error)
        assert isinstance(self.failedInspectProcessor, Event)
        assert isinstance(self.failedInspectProcessor, MainClass)
        assert isinstance(self.failedInspectProcessor, Exception)

        assert self.failedInspectProcessor.id == 1
        assert self.failedInspectProcessor.accessorName == "test user"
        assert self.failedInspectProcessor.accessType == "read"
        assert self.failedInspectProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedInspectProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedInspectProcessor.targetComponentName == "test component"
        assert self.failedInspectProcessor.targetComponentType == "graphicCard"
        assert self.failedInspectProcessor.targetSystemId == 7
        assert self.failedInspectProcessor.targetId == 42
        assert self.failedInspectProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInspectProcessor.targetClassName == "TestTarget"
        assert self.failedInspectProcessor.targetClassId == 10
        assert self.failedInspectProcessor.targetClassCode == 256
        assert self.failedInspectProcessor.eventType == "failedInspectProcessor"
        assert self.failedInspectProcessor.event == "failed inspect processor"
        assert self.failedInspectProcessor.classType == "FailedInspectProcessor"
        assert self.failedInspectProcessor.className == "FailedInspectProcessor"
        assert self.failedInspectProcessor.isConform == True

    def test_creation(self):
        defaultFailedInspectProcessor = FailedInspectProcessor()
        assert defaultFailedInspectProcessor.id == 0
        assert defaultFailedInspectProcessor.readOnly == True
        assert defaultFailedInspectProcessor.accessorName == ""
        assert defaultFailedInspectProcessor.accessType == "inspect"
        assert defaultFailedInspectProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedInspectProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedInspectProcessor.targetComponentName == ""
        assert defaultFailedInspectProcessor.targetComponentType == ""
        assert defaultFailedInspectProcessor.targetSystemId == 0
        assert defaultFailedInspectProcessor.targetId == 0
        assert defaultFailedInspectProcessor.targetClassUuid == ""
        assert defaultFailedInspectProcessor.targetClassName == ""
        assert defaultFailedInspectProcessor.targetClassId == 0
        assert defaultFailedInspectProcessor.targetClassCode == 0
        assert defaultFailedInspectProcessor.eventType == "processorAccessError"
        assert defaultFailedInspectProcessor.event == "failed inspect processor"
        assert defaultFailedInspectProcessor.eventCode == 500
        assert defaultFailedInspectProcessor.eventLevel == 2
        assert defaultFailedInspectProcessor.classType == "FailedInspectProcessor"
        assert defaultFailedInspectProcessor.className == "FailedInspectProcessor"
        assert defaultFailedInspectProcessor.isConform == True

        with self.assertRaises(FailedInspectProcessor):
            raise defaultFailedInspectProcessor
        with self.assertRaises(ProcessorAccessError):
            raise defaultFailedInspectProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedInspectProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedInspectProcessor
        with self.assertRaises(FailedInspectSystemComponent):
            raise defaultFailedInspectProcessor
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedInspectProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInspectProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInspectProcessor
        with self.assertRaises(ClassAccessError):
            raise defaultFailedInspectProcessor
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedInspectProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedInspectProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedInspectProcessor
        with self.assertRaises(Error):
            raise defaultFailedInspectProcessor
        with self.assertRaises(Event):
            raise defaultFailedInspectProcessor

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                FailedInspectProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInspectProcessor.to_dict()
        createdFailedInspectProcessor = FailedInspectProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedInspectProcessor, FailedInspectProcessor)
        assert createdFailedInspectProcessor == self.failedInspectProcessor
        assert createdFailedInspectProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInspectProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInspectProcessor = FailedInspectProcessor.__init_from_json__(self.failedInspectProcessor.to_json())
        assert isinstance(createdFailedInspectProcessor, FailedInspectProcessor)
        assert createdFailedInspectProcessor == self.failedInspectProcessor

        with self.assertRaises(TypeError):
            FailedInspectProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInspectProcessor = FailedInspectProcessor.__init_from_bytes__(self.failedInspectProcessor.to_bytes())
        assert isinstance(createdFailedInspectProcessor, FailedInspectProcessor)
        assert createdFailedInspectProcessor == self.failedInspectProcessor

        with self.assertRaises(TypeError):
            FailedInspectProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.failedInspectProcessor, attributeName, newValue)
            assert getattr(self.failedInspectProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInspectProcessor, attributeName, badValue)
            assert getattr(self.failedInspectProcessor, attributeName) == newValue

            self.failedInspectProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInspectProcessor, attributeName, newValue)
            self.failedInspectProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInspectProcessor.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.failedInspectProcessor, attributeName)
            setattr(self.failedInspectProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedInspectProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedInspectProcessor.check_attributes_conformity() == False
            assert self.failedInspectProcessor.isConform == False
            assert str(self.failedInspectProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedInspectProcessor, f"_{attributeName}", value)
            assert getattr(self.failedInspectProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedInspectProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInspectProcessor.set_target_from_instance(source) == True
        assert self.failedInspectProcessor.targetId == 55
        assert self.failedInspectProcessor.targetClassUuid == source.uuid
        assert self.failedInspectProcessor.targetClassName == source.className
        assert self.failedInspectProcessor.targetClassId == 12
        assert self.failedInspectProcessor.targetClassCode == 0x120
        assert self.failedInspectProcessor.targetComponentName == source.componentName
        assert self.failedInspectProcessor.targetComponentType == source.componentType
        assert self.failedInspectProcessor.targetSystemId == source.systemId
        assert self.failedInspectProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedInspectProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedInspectProcessor.set_target_from_instance(badSource) == False
        assert self.failedInspectProcessor.targetId == 55

        source._componentName = 123
        assert self.failedInspectProcessor.set_target_from_instance(source) == False

        self.failedInspectProcessor.lock()
        assert self.failedInspectProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInspectProcessor.set_target_from_component(source) == True
        assert self.failedInspectProcessor.targetId == 55
        assert self.failedInspectProcessor.targetClassUuid == source.uuid
        assert self.failedInspectProcessor.targetClassName == source.className
        assert self.failedInspectProcessor.targetClassId == 12
        assert self.failedInspectProcessor.targetClassCode == 0x120
        assert self.failedInspectProcessor.targetComponentName == source.componentName
        assert self.failedInspectProcessor.targetComponentType == source.componentType
        assert self.failedInspectProcessor.targetSystemId == source.systemId
        assert self.failedInspectProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedInspectProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedInspectProcessor.set_target_from_component(badSource) == False
        assert self.failedInspectProcessor.targetId == 55

        source._componentName = 123
        assert self.failedInspectProcessor.set_target_from_component(source) == False

        self.failedInspectProcessor.lock()
        assert self.failedInspectProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInspectProcessor.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.failedInspectProcessor.accessorName == "new user"
        assert self.failedInspectProcessor.accessType == "write"
        assert self.failedInspectProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedInspectProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedInspectProcessor.targetComponentName == "new component"
        assert self.failedInspectProcessor.targetComponentType == "soundCard"
        assert self.failedInspectProcessor.targetSystemId == 8
        assert self.failedInspectProcessor.targetId == 43
        assert self.failedInspectProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedInspectProcessor.targetClassName == "NewTarget"
        assert self.failedInspectProcessor.targetClassId == 11
        assert self.failedInspectProcessor.targetClassCode == 257
        assert self.failedInspectProcessor.description == "updated"

        assert self.failedInspectProcessor.update({"unknownKey": 1}) == False
        assert self.failedInspectProcessor.update("not_a_dict") == False
        assert self.failedInspectProcessor.update({"readOnly": True}) == True
        assert self.failedInspectProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInspectProcessor.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.failedInspectProcessor.checksum
        assert "checksum" not in self.failedInspectProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInspectProcessor(readOnly=False)
        assert target.from_dict(self.failedInspectProcessor.to_dict()) == True
        assert target == self.failedInspectProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInspectProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInspectProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInspectProcessor)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.failedInspectProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInspectProcessor.uuid == "restored-uuid"
        assert self.failedInspectProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInspectProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInspectProcessor.checksum
        assert self.failedInspectProcessor.restore_identity({}) == False
        assert self.failedInspectProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInspectProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInspectProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInspectProcessor.clone()
            assert clone.uuid != self.failedInspectProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInspectProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInspectProcessor = self.build_failedInspectProcessor(readOnly=True)
        assert lockedFailedInspectProcessor.unlock() == True
        assert lockedFailedInspectProcessor.instanceVersion == 2
        assert lockedFailedInspectProcessor.unlock() == False
        assert lockedFailedInspectProcessor.instanceVersion == 2
