"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorExpiredError import *

class Test_processorExpiredError_u(unittest.TestCase):
    """
        testing class of the ProcessorExpiredError

            attribute:
                processorExpiredError: class to test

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

    def build_processorExpiredError(self, readOnly: bool = False):
        return ProcessorExpiredError(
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
            eventType="processorExpiredError",
            event="processor expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorExpiredError",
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
            self.processorExpiredError = self.build_processorExpiredError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorExpiredError, ProcessorExpiredError)
        assert isinstance(self.processorExpiredError, ProcessorLifeCycleError)
        assert isinstance(self.processorExpiredError, ProcessorError)
        assert isinstance(self.processorExpiredError, ProcessorEvent)
        assert isinstance(self.processorExpiredError, SystemComponentExpiredError)
        assert isinstance(self.processorExpiredError, SystemComponentLifeCycleError)
        assert isinstance(self.processorExpiredError, SystemComponentError)
        assert isinstance(self.processorExpiredError, SystemComponentEvent)
        assert isinstance(self.processorExpiredError, ClassLifeCycleError)
        assert isinstance(self.processorExpiredError, ClassLifeCycleEvent)
        assert isinstance(self.processorExpiredError, ClassError)
        assert isinstance(self.processorExpiredError, ClassEvent)
        assert isinstance(self.processorExpiredError, Error)
        assert isinstance(self.processorExpiredError, Event)
        assert isinstance(self.processorExpiredError, MainClass)
        assert isinstance(self.processorExpiredError, Exception)

        assert self.processorExpiredError.id == 1
        assert self.processorExpiredError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorExpiredError.targetProcessorUsagePercentage == 12.5
        assert self.processorExpiredError.targetComponentName == "test component"
        assert self.processorExpiredError.targetComponentType == "graphicCard"
        assert self.processorExpiredError.targetSystemId == 7
        assert self.processorExpiredError.targetId == 42
        assert self.processorExpiredError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorExpiredError.targetClassName == "TestTarget"
        assert self.processorExpiredError.targetClassId == 10
        assert self.processorExpiredError.targetClassCode == 256
        assert self.processorExpiredError.eventType == "processorExpiredError"
        assert self.processorExpiredError.event == "processor expired error"
        assert self.processorExpiredError.classType == "ProcessorExpiredError"
        assert self.processorExpiredError.className == "ProcessorExpiredError"
        assert self.processorExpiredError.isConform == True

    def test_creation(self):
        defaultProcessorExpiredError = ProcessorExpiredError()
        assert defaultProcessorExpiredError.id == 0
        assert defaultProcessorExpiredError.readOnly == True
        assert defaultProcessorExpiredError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorExpiredError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorExpiredError.targetComponentName == ""
        assert defaultProcessorExpiredError.targetComponentType == ""
        assert defaultProcessorExpiredError.targetSystemId == 0
        assert defaultProcessorExpiredError.targetId == 0
        assert defaultProcessorExpiredError.targetClassUuid == ""
        assert defaultProcessorExpiredError.targetClassName == ""
        assert defaultProcessorExpiredError.targetClassId == 0
        assert defaultProcessorExpiredError.targetClassCode == 0
        assert defaultProcessorExpiredError.eventType == "processorLifeCycleError"
        assert defaultProcessorExpiredError.event == "processor expired error"
        assert defaultProcessorExpiredError.eventCode == 410
        assert defaultProcessorExpiredError.eventLevel == 2
        assert defaultProcessorExpiredError.classType == "ProcessorExpiredError"
        assert defaultProcessorExpiredError.className == "ProcessorExpiredError"
        assert defaultProcessorExpiredError.isConform == True

        with self.assertRaises(ProcessorExpiredError):
            raise defaultProcessorExpiredError
        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultProcessorExpiredError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorExpiredError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorExpiredError
        with self.assertRaises(SystemComponentExpiredError):
            raise defaultProcessorExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultProcessorExpiredError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultProcessorExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultProcessorExpiredError
        with self.assertRaises(ClassError):
            raise defaultProcessorExpiredError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorExpiredError
        with self.assertRaises(Error):
            raise defaultProcessorExpiredError
        with self.assertRaises(Event):
            raise defaultProcessorExpiredError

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
                ProcessorExpiredError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorExpiredError.to_dict()
        createdProcessorExpiredError = ProcessorExpiredError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorExpiredError, ProcessorExpiredError)
        assert createdProcessorExpiredError == self.processorExpiredError
        assert createdProcessorExpiredError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorExpiredError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorExpiredError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorExpiredError = ProcessorExpiredError.__init_from_json__(self.processorExpiredError.to_json())
        assert isinstance(createdProcessorExpiredError, ProcessorExpiredError)
        assert createdProcessorExpiredError == self.processorExpiredError

        with self.assertRaises(TypeError):
            ProcessorExpiredError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorExpiredError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorExpiredError = ProcessorExpiredError.__init_from_bytes__(self.processorExpiredError.to_bytes())
        assert isinstance(createdProcessorExpiredError, ProcessorExpiredError)
        assert createdProcessorExpiredError == self.processorExpiredError

        with self.assertRaises(TypeError):
            ProcessorExpiredError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorExpiredError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorExpiredError, attributeName, newValue)
            assert getattr(self.processorExpiredError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorExpiredError, attributeName, badValue)
            assert getattr(self.processorExpiredError, attributeName) == newValue

            self.processorExpiredError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorExpiredError, attributeName, newValue)
            self.processorExpiredError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorExpiredError.check_attributes_conformity() == True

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
            value = getattr(self.processorExpiredError, attributeName)
            setattr(self.processorExpiredError, f"_{attributeName}", badValue)
            assert getattr(self.processorExpiredError, f"check_{attributeName}_conformity")() == False
            assert self.processorExpiredError.check_attributes_conformity() == False
            assert self.processorExpiredError.isConform == False
            assert str(self.processorExpiredError) == NOT_CONFORM_TEXT

            setattr(self.processorExpiredError, f"_{attributeName}", value)
            assert getattr(self.processorExpiredError, f"check_{attributeName}_conformity")() == True
            assert self.processorExpiredError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorExpiredError.set_target_from_instance(source) == True
        assert self.processorExpiredError.targetId == 55
        assert self.processorExpiredError.targetClassUuid == source.uuid
        assert self.processorExpiredError.targetClassName == source.className
        assert self.processorExpiredError.targetClassId == 12
        assert self.processorExpiredError.targetClassCode == 0x120
        assert self.processorExpiredError.targetComponentName == source.componentName
        assert self.processorExpiredError.targetComponentType == source.componentType
        assert self.processorExpiredError.targetSystemId == source.systemId
        assert self.processorExpiredError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorExpiredError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorExpiredError.set_target_from_instance(badSource) == False
        assert self.processorExpiredError.targetId == 55

        source._componentName = 123
        assert self.processorExpiredError.set_target_from_instance(source) == False

        self.processorExpiredError.lock()
        assert self.processorExpiredError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorExpiredError.set_target_from_component(source) == True
        assert self.processorExpiredError.targetId == 55
        assert self.processorExpiredError.targetClassUuid == source.uuid
        assert self.processorExpiredError.targetClassName == source.className
        assert self.processorExpiredError.targetClassId == 12
        assert self.processorExpiredError.targetClassCode == 0x120
        assert self.processorExpiredError.targetComponentName == source.componentName
        assert self.processorExpiredError.targetComponentType == source.componentType
        assert self.processorExpiredError.targetSystemId == source.systemId
        assert self.processorExpiredError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorExpiredError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorExpiredError.set_target_from_component(badSource) == False
        assert self.processorExpiredError.targetId == 55

        source._componentName = 123
        assert self.processorExpiredError.set_target_from_component(source) == False

        self.processorExpiredError.lock()
        assert self.processorExpiredError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorExpiredError.update({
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
        assert self.processorExpiredError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorExpiredError.targetProcessorUsagePercentage == 95.5
        assert self.processorExpiredError.targetComponentName == "new component"
        assert self.processorExpiredError.targetComponentType == "soundCard"
        assert self.processorExpiredError.targetSystemId == 8
        assert self.processorExpiredError.targetId == 43
        assert self.processorExpiredError.targetClassUuid == "new-target-uuid"
        assert self.processorExpiredError.targetClassName == "NewTarget"
        assert self.processorExpiredError.targetClassId == 11
        assert self.processorExpiredError.targetClassCode == 257
        assert self.processorExpiredError.description == "updated"

        assert self.processorExpiredError.update({"unknownKey": 1}) == False
        assert self.processorExpiredError.update("not_a_dict") == False
        assert self.processorExpiredError.update({"readOnly": True}) == True
        assert self.processorExpiredError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorExpiredError.to_dict()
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
        assert data["checksum"] == self.processorExpiredError.checksum
        assert "checksum" not in self.processorExpiredError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorExpiredError(readOnly=False)
        assert target.from_dict(self.processorExpiredError.to_dict()) == True
        assert target == self.processorExpiredError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorExpiredError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorExpiredError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorExpiredError)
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
        assert self.processorExpiredError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorExpiredError.uuid == "restored-uuid"
        assert self.processorExpiredError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorExpiredError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorExpiredError.checksum
        assert self.processorExpiredError.restore_identity({}) == False
        assert self.processorExpiredError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorExpiredError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorExpiredError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorExpiredError.clone()
            assert clone.uuid != self.processorExpiredError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorExpiredError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorExpiredError = self.build_processorExpiredError(readOnly=True)
        assert lockedProcessorExpiredError.unlock() == True
        assert lockedProcessorExpiredError.instanceVersion == 2
        assert lockedProcessorExpiredError.unlock() == False
        assert lockedProcessorExpiredError.instanceVersion == 2
