"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorDiff import *

class Test_failedCheckProcessorDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckProcessorDiff

            attribute:
                failedCheckProcessorDiff: class to test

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

    def build_failedCheckProcessorDiff(self, readOnly: bool = False):
        return FailedCheckProcessorDiff(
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
            eventType="failedCheckProcessorDiff",
            event="failed check processor diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckProcessorDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckProcessorDiff",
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
            self.failedCheckProcessorDiff = self.build_failedCheckProcessorDiff()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckProcessorDiff, FailedCheckProcessorDiff)
        assert isinstance(self.failedCheckProcessorDiff, ProcessorComparisonError)
        assert isinstance(self.failedCheckProcessorDiff, ProcessorError)
        assert isinstance(self.failedCheckProcessorDiff, ProcessorEvent)
        assert isinstance(self.failedCheckProcessorDiff, FailedCheckSystemComponentDiff)
        assert isinstance(self.failedCheckProcessorDiff, SystemComponentComparisonError)
        assert isinstance(self.failedCheckProcessorDiff, SystemComponentError)
        assert isinstance(self.failedCheckProcessorDiff, SystemComponentEvent)
        assert isinstance(self.failedCheckProcessorDiff, ClassComparisonError)
        assert isinstance(self.failedCheckProcessorDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckProcessorDiff, ClassError)
        assert isinstance(self.failedCheckProcessorDiff, ClassEvent)
        assert isinstance(self.failedCheckProcessorDiff, Error)
        assert isinstance(self.failedCheckProcessorDiff, Event)
        assert isinstance(self.failedCheckProcessorDiff, MainClass)
        assert isinstance(self.failedCheckProcessorDiff, Exception)

        assert self.failedCheckProcessorDiff.id == 1
        assert self.failedCheckProcessorDiff.comparedId == 50
        assert self.failedCheckProcessorDiff.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckProcessorDiff.comparedClassName == "TestCompared"
        assert self.failedCheckProcessorDiff.comparedClassId == 14
        assert self.failedCheckProcessorDiff.comparedClassCode == 320
        assert self.failedCheckProcessorDiff.targetProcessorCurrentFrequency == 3600.0
        assert self.failedCheckProcessorDiff.targetProcessorUsagePercentage == 12.5
        assert self.failedCheckProcessorDiff.targetComponentName == "test component"
        assert self.failedCheckProcessorDiff.targetComponentType == "graphicCard"
        assert self.failedCheckProcessorDiff.targetSystemId == 7
        assert self.failedCheckProcessorDiff.targetId == 42
        assert self.failedCheckProcessorDiff.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckProcessorDiff.targetClassName == "TestTarget"
        assert self.failedCheckProcessorDiff.targetClassId == 10
        assert self.failedCheckProcessorDiff.targetClassCode == 256
        assert self.failedCheckProcessorDiff.eventType == "failedCheckProcessorDiff"
        assert self.failedCheckProcessorDiff.event == "failed check processor diff"
        assert self.failedCheckProcessorDiff.classType == "FailedCheckProcessorDiff"
        assert self.failedCheckProcessorDiff.className == "FailedCheckProcessorDiff"
        assert self.failedCheckProcessorDiff.isConform == True

    def test_creation(self):
        defaultFailedCheckProcessorDiff = FailedCheckProcessorDiff()
        assert defaultFailedCheckProcessorDiff.id == 0
        assert defaultFailedCheckProcessorDiff.readOnly == True
        assert defaultFailedCheckProcessorDiff.comparedId == 0
        assert defaultFailedCheckProcessorDiff.comparedClassUuid == ""
        assert defaultFailedCheckProcessorDiff.comparedClassName == ""
        assert defaultFailedCheckProcessorDiff.comparedClassId == 0
        assert defaultFailedCheckProcessorDiff.comparedClassCode == 0
        assert defaultFailedCheckProcessorDiff.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedCheckProcessorDiff.targetProcessorUsagePercentage == -1.0
        assert defaultFailedCheckProcessorDiff.targetComponentName == ""
        assert defaultFailedCheckProcessorDiff.targetComponentType == ""
        assert defaultFailedCheckProcessorDiff.targetSystemId == 0
        assert defaultFailedCheckProcessorDiff.targetId == 0
        assert defaultFailedCheckProcessorDiff.targetClassUuid == ""
        assert defaultFailedCheckProcessorDiff.targetClassName == ""
        assert defaultFailedCheckProcessorDiff.targetClassId == 0
        assert defaultFailedCheckProcessorDiff.targetClassCode == 0
        assert defaultFailedCheckProcessorDiff.eventType == "processorComparisonError"
        assert defaultFailedCheckProcessorDiff.event == "failed check processor diff"
        assert defaultFailedCheckProcessorDiff.eventCode == 500
        assert defaultFailedCheckProcessorDiff.eventLevel == 2
        assert defaultFailedCheckProcessorDiff.classType == "FailedCheckProcessorDiff"
        assert defaultFailedCheckProcessorDiff.className == "FailedCheckProcessorDiff"
        assert defaultFailedCheckProcessorDiff.isConform == True

        with self.assertRaises(FailedCheckProcessorDiff):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(ProcessorComparisonError):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(ProcessorError):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(FailedCheckSystemComponentDiff):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(ClassError):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(Error):
            raise defaultFailedCheckProcessorDiff
        with self.assertRaises(Event):
            raise defaultFailedCheckProcessorDiff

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
                FailedCheckProcessorDiff(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckProcessorDiff.to_dict()
        createdFailedCheckProcessorDiff = FailedCheckProcessorDiff.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckProcessorDiff, FailedCheckProcessorDiff)
        assert createdFailedCheckProcessorDiff == self.failedCheckProcessorDiff
        assert createdFailedCheckProcessorDiff.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckProcessorDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorDiff.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckProcessorDiff = FailedCheckProcessorDiff.__init_from_json__(self.failedCheckProcessorDiff.to_json())
        assert isinstance(createdFailedCheckProcessorDiff, FailedCheckProcessorDiff)
        assert createdFailedCheckProcessorDiff == self.failedCheckProcessorDiff

        with self.assertRaises(TypeError):
            FailedCheckProcessorDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorDiff.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckProcessorDiff = FailedCheckProcessorDiff.__init_from_bytes__(self.failedCheckProcessorDiff.to_bytes())
        assert isinstance(createdFailedCheckProcessorDiff, FailedCheckProcessorDiff)
        assert createdFailedCheckProcessorDiff == self.failedCheckProcessorDiff

        with self.assertRaises(TypeError):
            FailedCheckProcessorDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorDiff.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckProcessorDiff, attributeName, newValue)
            assert getattr(self.failedCheckProcessorDiff, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckProcessorDiff, attributeName, badValue)
            assert getattr(self.failedCheckProcessorDiff, attributeName) == newValue

            self.failedCheckProcessorDiff.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckProcessorDiff, attributeName, newValue)
            self.failedCheckProcessorDiff.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckProcessorDiff.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckProcessorDiff, attributeName)
            setattr(self.failedCheckProcessorDiff, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckProcessorDiff, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckProcessorDiff.check_attributes_conformity() == False
            assert self.failedCheckProcessorDiff.isConform == False
            assert str(self.failedCheckProcessorDiff) == NOT_CONFORM_TEXT

            setattr(self.failedCheckProcessorDiff, f"_{attributeName}", value)
            assert getattr(self.failedCheckProcessorDiff, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckProcessorDiff.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckProcessorDiff.set_target_from_instance(source) == True
        assert self.failedCheckProcessorDiff.targetId == 55
        assert self.failedCheckProcessorDiff.targetClassUuid == source.uuid
        assert self.failedCheckProcessorDiff.targetClassName == source.className
        assert self.failedCheckProcessorDiff.targetClassId == 12
        assert self.failedCheckProcessorDiff.targetClassCode == 0x120
        assert self.failedCheckProcessorDiff.targetComponentName == source.componentName
        assert self.failedCheckProcessorDiff.targetComponentType == source.componentType
        assert self.failedCheckProcessorDiff.targetSystemId == source.systemId
        assert self.failedCheckProcessorDiff.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorDiff.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCheckProcessorDiff.set_target_from_instance(badSource) == False
        assert self.failedCheckProcessorDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckProcessorDiff.set_target_from_instance(source) == False

        self.failedCheckProcessorDiff.lock()
        assert self.failedCheckProcessorDiff.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckProcessorDiff.set_target_from_component(source) == True
        assert self.failedCheckProcessorDiff.targetId == 55
        assert self.failedCheckProcessorDiff.targetClassUuid == source.uuid
        assert self.failedCheckProcessorDiff.targetClassName == source.className
        assert self.failedCheckProcessorDiff.targetClassId == 12
        assert self.failedCheckProcessorDiff.targetClassCode == 0x120
        assert self.failedCheckProcessorDiff.targetComponentName == source.componentName
        assert self.failedCheckProcessorDiff.targetComponentType == source.componentType
        assert self.failedCheckProcessorDiff.targetSystemId == source.systemId
        assert self.failedCheckProcessorDiff.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorDiff.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCheckProcessorDiff.set_target_from_component(badSource) == False
        assert self.failedCheckProcessorDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckProcessorDiff.set_target_from_component(source) == False

        self.failedCheckProcessorDiff.lock()
        assert self.failedCheckProcessorDiff.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckProcessorDiff.update({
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
        assert self.failedCheckProcessorDiff.comparedId == 51
        assert self.failedCheckProcessorDiff.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckProcessorDiff.comparedClassName == "NewCompared"
        assert self.failedCheckProcessorDiff.comparedClassId == 15
        assert self.failedCheckProcessorDiff.comparedClassCode == 321
        assert self.failedCheckProcessorDiff.targetProcessorCurrentFrequency == 4200.5
        assert self.failedCheckProcessorDiff.targetProcessorUsagePercentage == 95.5
        assert self.failedCheckProcessorDiff.targetComponentName == "new component"
        assert self.failedCheckProcessorDiff.targetComponentType == "soundCard"
        assert self.failedCheckProcessorDiff.targetSystemId == 8
        assert self.failedCheckProcessorDiff.targetId == 43
        assert self.failedCheckProcessorDiff.targetClassUuid == "new-target-uuid"
        assert self.failedCheckProcessorDiff.targetClassName == "NewTarget"
        assert self.failedCheckProcessorDiff.targetClassId == 11
        assert self.failedCheckProcessorDiff.targetClassCode == 257
        assert self.failedCheckProcessorDiff.description == "updated"

        assert self.failedCheckProcessorDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckProcessorDiff.update("not_a_dict") == False
        assert self.failedCheckProcessorDiff.update({"readOnly": True}) == True
        assert self.failedCheckProcessorDiff.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckProcessorDiff.to_dict()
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
        assert data["checksum"] == self.failedCheckProcessorDiff.checksum
        assert "checksum" not in self.failedCheckProcessorDiff.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckProcessorDiff(readOnly=False)
        assert target.from_dict(self.failedCheckProcessorDiff.to_dict()) == True
        assert target == self.failedCheckProcessorDiff

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckProcessorDiff.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckProcessorDiff.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckProcessorDiff)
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
        assert self.failedCheckProcessorDiff.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckProcessorDiff.uuid == "restored-uuid"
        assert self.failedCheckProcessorDiff.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckProcessorDiff.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckProcessorDiff.checksum
        assert self.failedCheckProcessorDiff.restore_identity({}) == False
        assert self.failedCheckProcessorDiff.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckProcessorDiff.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckProcessorDiff.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckProcessorDiff.clone()
            assert clone.uuid != self.failedCheckProcessorDiff.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckProcessorDiff.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckProcessorDiff = self.build_failedCheckProcessorDiff(readOnly=True)
        assert lockedFailedCheckProcessorDiff.unlock() == True
        assert lockedFailedCheckProcessorDiff.instanceVersion == 2
        assert lockedFailedCheckProcessorDiff.unlock() == False
        assert lockedFailedCheckProcessorDiff.instanceVersion == 2
