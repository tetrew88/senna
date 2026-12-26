"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorLifeCycleError import *

class Test_processorLifeCycleError_u(unittest.TestCase):
    """
        testing class of the ProcessorLifeCycleError

            attribute:
                processorLifeCycleError: class to test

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

    def build_processorLifeCycleError(self, readOnly: bool = False):
        return ProcessorLifeCycleError(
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
            eventType="processorLifeCycleError",
            event="processor life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLifeCycleError",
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
            self.processorLifeCycleError = self.build_processorLifeCycleError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorLifeCycleError, ProcessorLifeCycleError)
        assert isinstance(self.processorLifeCycleError, ProcessorError)
        assert isinstance(self.processorLifeCycleError, ProcessorEvent)
        assert isinstance(self.processorLifeCycleError, SystemComponentLifeCycleError)
        assert isinstance(self.processorLifeCycleError, SystemComponentError)
        assert isinstance(self.processorLifeCycleError, SystemComponentEvent)
        assert isinstance(self.processorLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.processorLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.processorLifeCycleError, ClassError)
        assert isinstance(self.processorLifeCycleError, ClassEvent)
        assert isinstance(self.processorLifeCycleError, Error)
        assert isinstance(self.processorLifeCycleError, Event)
        assert isinstance(self.processorLifeCycleError, MainClass)
        assert isinstance(self.processorLifeCycleError, Exception)

        assert self.processorLifeCycleError.id == 1
        assert self.processorLifeCycleError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorLifeCycleError.targetProcessorUsagePercentage == 12.5
        assert self.processorLifeCycleError.targetComponentName == "test component"
        assert self.processorLifeCycleError.targetComponentType == "graphicCard"
        assert self.processorLifeCycleError.targetSystemId == 7
        assert self.processorLifeCycleError.targetId == 42
        assert self.processorLifeCycleError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorLifeCycleError.targetClassName == "TestTarget"
        assert self.processorLifeCycleError.targetClassId == 10
        assert self.processorLifeCycleError.targetClassCode == 256
        assert self.processorLifeCycleError.eventType == "processorLifeCycleError"
        assert self.processorLifeCycleError.event == "processor life cycle error"
        assert self.processorLifeCycleError.classType == "ProcessorLifeCycleError"
        assert self.processorLifeCycleError.className == "ProcessorLifeCycleError"
        assert self.processorLifeCycleError.isConform == True

    def test_creation(self):
        defaultProcessorLifeCycleError = ProcessorLifeCycleError()
        assert defaultProcessorLifeCycleError.id == 0
        assert defaultProcessorLifeCycleError.readOnly == True
        assert defaultProcessorLifeCycleError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorLifeCycleError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorLifeCycleError.targetComponentName == ""
        assert defaultProcessorLifeCycleError.targetComponentType == ""
        assert defaultProcessorLifeCycleError.targetSystemId == 0
        assert defaultProcessorLifeCycleError.targetId == 0
        assert defaultProcessorLifeCycleError.targetClassUuid == ""
        assert defaultProcessorLifeCycleError.targetClassName == ""
        assert defaultProcessorLifeCycleError.targetClassId == 0
        assert defaultProcessorLifeCycleError.targetClassCode == 0
        assert defaultProcessorLifeCycleError.eventType == "processorLifeCycleError"
        assert defaultProcessorLifeCycleError.event == "processor life cycle error"
        assert defaultProcessorLifeCycleError.eventCode == 500
        assert defaultProcessorLifeCycleError.eventLevel == 2
        assert defaultProcessorLifeCycleError.classType == "ProcessorLifeCycleError"
        assert defaultProcessorLifeCycleError.className == "ProcessorLifeCycleError"
        assert defaultProcessorLifeCycleError.isConform == True

        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(ClassError):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(Error):
            raise defaultProcessorLifeCycleError
        with self.assertRaises(Event):
            raise defaultProcessorLifeCycleError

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
                ProcessorLifeCycleError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorLifeCycleError.to_dict()
        createdProcessorLifeCycleError = ProcessorLifeCycleError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorLifeCycleError, ProcessorLifeCycleError)
        assert createdProcessorLifeCycleError == self.processorLifeCycleError
        assert createdProcessorLifeCycleError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorLifeCycleError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorLifeCycleError = ProcessorLifeCycleError.__init_from_json__(self.processorLifeCycleError.to_json())
        assert isinstance(createdProcessorLifeCycleError, ProcessorLifeCycleError)
        assert createdProcessorLifeCycleError == self.processorLifeCycleError

        with self.assertRaises(TypeError):
            ProcessorLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorLifeCycleError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorLifeCycleError = ProcessorLifeCycleError.__init_from_bytes__(self.processorLifeCycleError.to_bytes())
        assert isinstance(createdProcessorLifeCycleError, ProcessorLifeCycleError)
        assert createdProcessorLifeCycleError == self.processorLifeCycleError

        with self.assertRaises(TypeError):
            ProcessorLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorLifeCycleError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorLifeCycleError, attributeName, newValue)
            assert getattr(self.processorLifeCycleError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorLifeCycleError, attributeName, badValue)
            assert getattr(self.processorLifeCycleError, attributeName) == newValue

            self.processorLifeCycleError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorLifeCycleError, attributeName, newValue)
            self.processorLifeCycleError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorLifeCycleError.check_attributes_conformity() == True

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
            value = getattr(self.processorLifeCycleError, attributeName)
            setattr(self.processorLifeCycleError, f"_{attributeName}", badValue)
            assert getattr(self.processorLifeCycleError, f"check_{attributeName}_conformity")() == False
            assert self.processorLifeCycleError.check_attributes_conformity() == False
            assert self.processorLifeCycleError.isConform == False
            assert str(self.processorLifeCycleError) == NOT_CONFORM_TEXT

            setattr(self.processorLifeCycleError, f"_{attributeName}", value)
            assert getattr(self.processorLifeCycleError, f"check_{attributeName}_conformity")() == True
            assert self.processorLifeCycleError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorLifeCycleError.set_target_from_instance(source) == True
        assert self.processorLifeCycleError.targetId == 55
        assert self.processorLifeCycleError.targetClassUuid == source.uuid
        assert self.processorLifeCycleError.targetClassName == source.className
        assert self.processorLifeCycleError.targetClassId == 12
        assert self.processorLifeCycleError.targetClassCode == 0x120
        assert self.processorLifeCycleError.targetComponentName == source.componentName
        assert self.processorLifeCycleError.targetComponentType == source.componentType
        assert self.processorLifeCycleError.targetSystemId == source.systemId
        assert self.processorLifeCycleError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLifeCycleError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLifeCycleError.set_target_from_instance(badSource) == False
        assert self.processorLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.processorLifeCycleError.set_target_from_instance(source) == False

        self.processorLifeCycleError.lock()
        assert self.processorLifeCycleError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorLifeCycleError.set_target_from_component(source) == True
        assert self.processorLifeCycleError.targetId == 55
        assert self.processorLifeCycleError.targetClassUuid == source.uuid
        assert self.processorLifeCycleError.targetClassName == source.className
        assert self.processorLifeCycleError.targetClassId == 12
        assert self.processorLifeCycleError.targetClassCode == 0x120
        assert self.processorLifeCycleError.targetComponentName == source.componentName
        assert self.processorLifeCycleError.targetComponentType == source.componentType
        assert self.processorLifeCycleError.targetSystemId == source.systemId
        assert self.processorLifeCycleError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLifeCycleError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLifeCycleError.set_target_from_component(badSource) == False
        assert self.processorLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.processorLifeCycleError.set_target_from_component(source) == False

        self.processorLifeCycleError.lock()
        assert self.processorLifeCycleError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorLifeCycleError.update({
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
        assert self.processorLifeCycleError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorLifeCycleError.targetProcessorUsagePercentage == 95.5
        assert self.processorLifeCycleError.targetComponentName == "new component"
        assert self.processorLifeCycleError.targetComponentType == "soundCard"
        assert self.processorLifeCycleError.targetSystemId == 8
        assert self.processorLifeCycleError.targetId == 43
        assert self.processorLifeCycleError.targetClassUuid == "new-target-uuid"
        assert self.processorLifeCycleError.targetClassName == "NewTarget"
        assert self.processorLifeCycleError.targetClassId == 11
        assert self.processorLifeCycleError.targetClassCode == 257
        assert self.processorLifeCycleError.description == "updated"

        assert self.processorLifeCycleError.update({"unknownKey": 1}) == False
        assert self.processorLifeCycleError.update("not_a_dict") == False
        assert self.processorLifeCycleError.update({"readOnly": True}) == True
        assert self.processorLifeCycleError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorLifeCycleError.to_dict()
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
        assert data["checksum"] == self.processorLifeCycleError.checksum
        assert "checksum" not in self.processorLifeCycleError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorLifeCycleError(readOnly=False)
        assert target.from_dict(self.processorLifeCycleError.to_dict()) == True
        assert target == self.processorLifeCycleError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorLifeCycleError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorLifeCycleError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorLifeCycleError)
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
        assert self.processorLifeCycleError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorLifeCycleError.uuid == "restored-uuid"
        assert self.processorLifeCycleError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorLifeCycleError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorLifeCycleError.checksum
        assert self.processorLifeCycleError.restore_identity({}) == False
        assert self.processorLifeCycleError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorLifeCycleError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorLifeCycleError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorLifeCycleError.clone()
            assert clone.uuid != self.processorLifeCycleError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorLifeCycleError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorLifeCycleError = self.build_processorLifeCycleError(readOnly=True)
        assert lockedProcessorLifeCycleError.unlock() == True
        assert lockedProcessorLifeCycleError.instanceVersion == 2
        assert lockedProcessorLifeCycleError.unlock() == False
        assert lockedProcessorLifeCycleError.instanceVersion == 2
