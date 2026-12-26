"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.processorComparisonError import *

class Test_processorComparisonError_u(unittest.TestCase):
    """
        testing class of the ProcessorComparisonError

            attribute:
                processorComparisonError: class to test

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

    def build_processorComparisonError(self, readOnly: bool = False):
        return ProcessorComparisonError(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="processorComparisonError",
            event="processor comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorComparisonError",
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
            self.processorComparisonError = self.build_processorComparisonError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorComparisonError, ProcessorComparisonError)
        assert isinstance(self.processorComparisonError, ProcessorError)
        assert isinstance(self.processorComparisonError, ProcessorEvent)
        assert isinstance(self.processorComparisonError, SystemComponentComparisonError)
        assert isinstance(self.processorComparisonError, SystemComponentError)
        assert isinstance(self.processorComparisonError, SystemComponentEvent)
        assert isinstance(self.processorComparisonError, ClassComparisonError)
        assert isinstance(self.processorComparisonError, ClassComparisonEvent)
        assert isinstance(self.processorComparisonError, ClassError)
        assert isinstance(self.processorComparisonError, ClassEvent)
        assert isinstance(self.processorComparisonError, Error)
        assert isinstance(self.processorComparisonError, Event)
        assert isinstance(self.processorComparisonError, MainClass)
        assert isinstance(self.processorComparisonError, Exception)

        assert self.processorComparisonError.id == 1
        assert self.processorComparisonError.comparedId == 50
        assert self.processorComparisonError.comparedClassUuid == "test-compared-uuid"
        assert self.processorComparisonError.comparedClassName == "TestCompared"
        assert self.processorComparisonError.comparedClassId == 14
        assert self.processorComparisonError.comparedClassCode == 320
        assert self.processorComparisonError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorComparisonError.targetProcessorUsagePercentage == 12.5
        assert self.processorComparisonError.targetComponentName == "test component"
        assert self.processorComparisonError.targetComponentType == "graphicCard"
        assert self.processorComparisonError.targetSystemId == 7
        assert self.processorComparisonError.targetId == 42
        assert self.processorComparisonError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorComparisonError.targetClassName == "TestTarget"
        assert self.processorComparisonError.targetClassId == 10
        assert self.processorComparisonError.targetClassCode == 256
        assert self.processorComparisonError.eventType == "processorComparisonError"
        assert self.processorComparisonError.event == "processor comparison error"
        assert self.processorComparisonError.classType == "ProcessorComparisonError"
        assert self.processorComparisonError.className == "ProcessorComparisonError"
        assert self.processorComparisonError.isConform == True

    def test_creation(self):
        defaultProcessorComparisonError = ProcessorComparisonError()
        assert defaultProcessorComparisonError.id == 0
        assert defaultProcessorComparisonError.readOnly == True
        assert defaultProcessorComparisonError.comparedId == 0
        assert defaultProcessorComparisonError.comparedClassUuid == ""
        assert defaultProcessorComparisonError.comparedClassName == ""
        assert defaultProcessorComparisonError.comparedClassId == 0
        assert defaultProcessorComparisonError.comparedClassCode == 0
        assert defaultProcessorComparisonError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorComparisonError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorComparisonError.targetComponentName == ""
        assert defaultProcessorComparisonError.targetComponentType == ""
        assert defaultProcessorComparisonError.targetSystemId == 0
        assert defaultProcessorComparisonError.targetId == 0
        assert defaultProcessorComparisonError.targetClassUuid == ""
        assert defaultProcessorComparisonError.targetClassName == ""
        assert defaultProcessorComparisonError.targetClassId == 0
        assert defaultProcessorComparisonError.targetClassCode == 0
        assert defaultProcessorComparisonError.eventType == "processorComparisonError"
        assert defaultProcessorComparisonError.event == "processor comparison error"
        assert defaultProcessorComparisonError.eventCode == 500
        assert defaultProcessorComparisonError.eventLevel == 2
        assert defaultProcessorComparisonError.classType == "ProcessorComparisonError"
        assert defaultProcessorComparisonError.className == "ProcessorComparisonError"
        assert defaultProcessorComparisonError.isConform == True

        with self.assertRaises(ProcessorComparisonError):
            raise defaultProcessorComparisonError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorComparisonError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorComparisonError
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultProcessorComparisonError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorComparisonError
        with self.assertRaises(ClassComparisonError):
            raise defaultProcessorComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise defaultProcessorComparisonError
        with self.assertRaises(ClassError):
            raise defaultProcessorComparisonError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorComparisonError
        with self.assertRaises(Error):
            raise defaultProcessorComparisonError
        with self.assertRaises(Event):
            raise defaultProcessorComparisonError

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                ProcessorComparisonError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorComparisonError.to_dict()
        createdProcessorComparisonError = ProcessorComparisonError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorComparisonError, ProcessorComparisonError)
        assert createdProcessorComparisonError == self.processorComparisonError
        assert createdProcessorComparisonError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorComparisonError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorComparisonError = ProcessorComparisonError.__init_from_json__(self.processorComparisonError.to_json())
        assert isinstance(createdProcessorComparisonError, ProcessorComparisonError)
        assert createdProcessorComparisonError == self.processorComparisonError

        with self.assertRaises(TypeError):
            ProcessorComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorComparisonError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorComparisonError = ProcessorComparisonError.__init_from_bytes__(self.processorComparisonError.to_bytes())
        assert isinstance(createdProcessorComparisonError, ProcessorComparisonError)
        assert createdProcessorComparisonError == self.processorComparisonError

        with self.assertRaises(TypeError):
            ProcessorComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorComparisonError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.processorComparisonError, attributeName, newValue)
            assert getattr(self.processorComparisonError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorComparisonError, attributeName, badValue)
            assert getattr(self.processorComparisonError, attributeName) == newValue

            self.processorComparisonError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorComparisonError, attributeName, newValue)
            self.processorComparisonError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorComparisonError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.processorComparisonError, attributeName)
            setattr(self.processorComparisonError, f"_{attributeName}", badValue)
            assert getattr(self.processorComparisonError, f"check_{attributeName}_conformity")() == False
            assert self.processorComparisonError.check_attributes_conformity() == False
            assert self.processorComparisonError.isConform == False
            assert str(self.processorComparisonError) == NOT_CONFORM_TEXT

            setattr(self.processorComparisonError, f"_{attributeName}", value)
            assert getattr(self.processorComparisonError, f"check_{attributeName}_conformity")() == True
            assert self.processorComparisonError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorComparisonError.set_target_from_instance(source) == True
        assert self.processorComparisonError.targetId == 55
        assert self.processorComparisonError.targetClassUuid == source.uuid
        assert self.processorComparisonError.targetClassName == source.className
        assert self.processorComparisonError.targetClassId == 12
        assert self.processorComparisonError.targetClassCode == 0x120
        assert self.processorComparisonError.targetComponentName == source.componentName
        assert self.processorComparisonError.targetComponentType == source.componentType
        assert self.processorComparisonError.targetSystemId == source.systemId
        assert self.processorComparisonError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorComparisonError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorComparisonError.set_target_from_instance(badSource) == False
        assert self.processorComparisonError.targetId == 55

        source._componentName = 123
        assert self.processorComparisonError.set_target_from_instance(source) == False

        self.processorComparisonError.lock()
        assert self.processorComparisonError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorComparisonError.set_target_from_component(source) == True
        assert self.processorComparisonError.targetId == 55
        assert self.processorComparisonError.targetClassUuid == source.uuid
        assert self.processorComparisonError.targetClassName == source.className
        assert self.processorComparisonError.targetClassId == 12
        assert self.processorComparisonError.targetClassCode == 0x120
        assert self.processorComparisonError.targetComponentName == source.componentName
        assert self.processorComparisonError.targetComponentType == source.componentType
        assert self.processorComparisonError.targetSystemId == source.systemId
        assert self.processorComparisonError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorComparisonError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorComparisonError.set_target_from_component(badSource) == False
        assert self.processorComparisonError.targetId == 55

        source._componentName = 123
        assert self.processorComparisonError.set_target_from_component(source) == False

        self.processorComparisonError.lock()
        assert self.processorComparisonError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorComparisonError.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.processorComparisonError.comparedId == 51
        assert self.processorComparisonError.comparedClassUuid == "new-compared-uuid"
        assert self.processorComparisonError.comparedClassName == "NewCompared"
        assert self.processorComparisonError.comparedClassId == 15
        assert self.processorComparisonError.comparedClassCode == 321
        assert self.processorComparisonError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorComparisonError.targetProcessorUsagePercentage == 95.5
        assert self.processorComparisonError.targetComponentName == "new component"
        assert self.processorComparisonError.targetComponentType == "soundCard"
        assert self.processorComparisonError.targetSystemId == 8
        assert self.processorComparisonError.targetId == 43
        assert self.processorComparisonError.targetClassUuid == "new-target-uuid"
        assert self.processorComparisonError.targetClassName == "NewTarget"
        assert self.processorComparisonError.targetClassId == 11
        assert self.processorComparisonError.targetClassCode == 257
        assert self.processorComparisonError.description == "updated"

        assert self.processorComparisonError.update({"unknownKey": 1}) == False
        assert self.processorComparisonError.update("not_a_dict") == False
        assert self.processorComparisonError.update({"readOnly": True}) == True
        assert self.processorComparisonError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorComparisonError.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.processorComparisonError.checksum
        assert "checksum" not in self.processorComparisonError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorComparisonError(readOnly=False)
        assert target.from_dict(self.processorComparisonError.to_dict()) == True
        assert target == self.processorComparisonError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorComparisonError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorComparisonError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorComparisonError)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.processorComparisonError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorComparisonError.uuid == "restored-uuid"
        assert self.processorComparisonError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorComparisonError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorComparisonError.checksum
        assert self.processorComparisonError.restore_identity({}) == False
        assert self.processorComparisonError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorComparisonError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorComparisonError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorComparisonError.clone()
            assert clone.uuid != self.processorComparisonError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorComparisonError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorComparisonError = self.build_processorComparisonError(readOnly=True)
        assert lockedProcessorComparisonError.unlock() == True
        assert lockedProcessorComparisonError.instanceVersion == 2
        assert lockedProcessorComparisonError.unlock() == False
        assert lockedProcessorComparisonError.instanceVersion == 2
