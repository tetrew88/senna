"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorError import *

class Test_processorError_u(unittest.TestCase):
    """
        testing class of the ProcessorError

            attribute:
                processorError: class to test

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

    def build_processorError(self, readOnly: bool = False):
        return ProcessorError(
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
            eventType="processorError",
            event="processor error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorError",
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
            self.processorError = self.build_processorError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorError, ProcessorError)
        assert isinstance(self.processorError, SystemComponentError)
        assert isinstance(self.processorError, ClassError)
        assert isinstance(self.processorError, Error)
        assert isinstance(self.processorError, ProcessorEvent)
        assert isinstance(self.processorError, SystemComponentEvent)
        assert isinstance(self.processorError, ClassEvent)
        assert isinstance(self.processorError, Event)
        assert isinstance(self.processorError, MainClass)
        assert isinstance(self.processorError, Exception)

        assert self.processorError.id == 1
        assert self.processorError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorError.targetProcessorUsagePercentage == 12.5
        assert self.processorError.targetComponentName == "test component"
        assert self.processorError.targetComponentType == "graphicCard"
        assert self.processorError.targetSystemId == 7
        assert self.processorError.targetId == 42
        assert self.processorError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorError.targetClassName == "TestTarget"
        assert self.processorError.targetClassId == 10
        assert self.processorError.targetClassCode == 256
        assert self.processorError.eventType == "processorError"
        assert self.processorError.event == "processor error"
        assert self.processorError.classType == "ProcessorError"
        assert self.processorError.className == "ProcessorError"
        assert self.processorError.isConform == True

    def test_creation(self):
        defaultProcessorError = ProcessorError()
        assert defaultProcessorError.id == 0
        assert defaultProcessorError.readOnly == True
        assert defaultProcessorError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorError.targetComponentName == ""
        assert defaultProcessorError.targetComponentType == ""
        assert defaultProcessorError.targetSystemId == 0
        assert defaultProcessorError.targetId == 0
        assert defaultProcessorError.targetClassUuid == ""
        assert defaultProcessorError.targetClassName == ""
        assert defaultProcessorError.targetClassId == 0
        assert defaultProcessorError.targetClassCode == 0
        assert defaultProcessorError.eventType == "processorError"
        assert defaultProcessorError.event == "processor error"
        assert defaultProcessorError.eventCode == 0
        assert defaultProcessorError.eventLevel == 0
        assert defaultProcessorError.classType == "ProcessorError"
        assert defaultProcessorError.className == "ProcessorError"
        assert defaultProcessorError.isConform == True

        with self.assertRaises(ProcessorError):
            raise defaultProcessorError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorError
        with self.assertRaises(ClassError):
            raise defaultProcessorError
        with self.assertRaises(Error):
            raise defaultProcessorError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorError
        with self.assertRaises(Event):
            raise defaultProcessorError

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
                ProcessorError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorError.to_dict()
        createdProcessorError = ProcessorError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorError, ProcessorError)
        assert createdProcessorError == self.processorError
        assert createdProcessorError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorError = ProcessorError.__init_from_json__(self.processorError.to_json())
        assert isinstance(createdProcessorError, ProcessorError)
        assert createdProcessorError == self.processorError

        with self.assertRaises(TypeError):
            ProcessorError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorError = ProcessorError.__init_from_bytes__(self.processorError.to_bytes())
        assert isinstance(createdProcessorError, ProcessorError)
        assert createdProcessorError == self.processorError

        with self.assertRaises(TypeError):
            ProcessorError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorError, attributeName, newValue)
            assert getattr(self.processorError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorError, attributeName, badValue)
            assert getattr(self.processorError, attributeName) == newValue

            self.processorError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorError, attributeName, newValue)
            self.processorError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorError.check_attributes_conformity() == True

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
            value = getattr(self.processorError, attributeName)
            setattr(self.processorError, f"_{attributeName}", badValue)
            assert getattr(self.processorError, f"check_{attributeName}_conformity")() == False
            assert self.processorError.check_attributes_conformity() == False
            assert self.processorError.isConform == False
            assert str(self.processorError) == NOT_CONFORM_TEXT

            setattr(self.processorError, f"_{attributeName}", value)
            assert getattr(self.processorError, f"check_{attributeName}_conformity")() == True
            assert self.processorError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorError.set_target_from_instance(source) == True
        assert self.processorError.targetId == 55
        assert self.processorError.targetClassUuid == source.uuid
        assert self.processorError.targetClassName == source.className
        assert self.processorError.targetClassId == 12
        assert self.processorError.targetClassCode == 0x120
        assert self.processorError.targetComponentName == source.componentName
        assert self.processorError.targetComponentType == source.componentType
        assert self.processorError.targetSystemId == source.systemId
        assert self.processorError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorError.set_target_from_instance(badSource) == False
        assert self.processorError.targetId == 55

        source._componentName = 123
        assert self.processorError.set_target_from_instance(source) == False

        self.processorError.lock()
        assert self.processorError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorError.set_target_from_component(source) == True
        assert self.processorError.targetId == 55
        assert self.processorError.targetClassUuid == source.uuid
        assert self.processorError.targetClassName == source.className
        assert self.processorError.targetClassId == 12
        assert self.processorError.targetClassCode == 0x120
        assert self.processorError.targetComponentName == source.componentName
        assert self.processorError.targetComponentType == source.componentType
        assert self.processorError.targetSystemId == source.systemId
        assert self.processorError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorError.set_target_from_component(badSource) == False
        assert self.processorError.targetId == 55

        source._componentName = 123
        assert self.processorError.set_target_from_component(source) == False

        self.processorError.lock()
        assert self.processorError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorError.update({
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
        assert self.processorError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorError.targetProcessorUsagePercentage == 95.5
        assert self.processorError.targetComponentName == "new component"
        assert self.processorError.targetComponentType == "soundCard"
        assert self.processorError.targetSystemId == 8
        assert self.processorError.targetId == 43
        assert self.processorError.targetClassUuid == "new-target-uuid"
        assert self.processorError.targetClassName == "NewTarget"
        assert self.processorError.targetClassId == 11
        assert self.processorError.targetClassCode == 257
        assert self.processorError.description == "updated"

        assert self.processorError.update({"unknownKey": 1}) == False
        assert self.processorError.update("not_a_dict") == False
        assert self.processorError.update({"readOnly": True}) == True
        assert self.processorError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorError.to_dict()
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
        assert data["checksum"] == self.processorError.checksum
        assert "checksum" not in self.processorError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorError(readOnly=False)
        assert target.from_dict(self.processorError.to_dict()) == True
        assert target == self.processorError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorError)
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
        assert self.processorError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorError.uuid == "restored-uuid"
        assert self.processorError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorError.checksum
        assert self.processorError.restore_identity({}) == False
        assert self.processorError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorError.clone()
            assert clone.uuid != self.processorError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorError = self.build_processorError(readOnly=True)
        assert lockedProcessorError.unlock() == True
        assert lockedProcessorError.instanceVersion == 2
        assert lockedProcessorError.unlock() == False
        assert lockedProcessorError.instanceVersion == 2
