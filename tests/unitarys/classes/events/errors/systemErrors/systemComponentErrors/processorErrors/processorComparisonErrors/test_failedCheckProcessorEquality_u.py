"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorEquality import *

class Test_failedCheckProcessorEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckProcessorEquality

            attribute:
                failedCheckProcessorEquality: class to test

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

    def build_failedCheckProcessorEquality(self, readOnly: bool = False):
        return FailedCheckProcessorEquality(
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
            eventType="failedCheckProcessorEquality",
            event="failed check processor equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckProcessorEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckProcessorEquality",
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
            self.failedCheckProcessorEquality = self.build_failedCheckProcessorEquality()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckProcessorEquality, FailedCheckProcessorEquality)
        assert isinstance(self.failedCheckProcessorEquality, ProcessorComparisonError)
        assert isinstance(self.failedCheckProcessorEquality, ProcessorError)
        assert isinstance(self.failedCheckProcessorEquality, ProcessorEvent)
        assert isinstance(self.failedCheckProcessorEquality, FailedCheckSystemComponentEquality)
        assert isinstance(self.failedCheckProcessorEquality, SystemComponentComparisonError)
        assert isinstance(self.failedCheckProcessorEquality, SystemComponentError)
        assert isinstance(self.failedCheckProcessorEquality, SystemComponentEvent)
        assert isinstance(self.failedCheckProcessorEquality, ClassComparisonError)
        assert isinstance(self.failedCheckProcessorEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckProcessorEquality, ClassError)
        assert isinstance(self.failedCheckProcessorEquality, ClassEvent)
        assert isinstance(self.failedCheckProcessorEquality, Error)
        assert isinstance(self.failedCheckProcessorEquality, Event)
        assert isinstance(self.failedCheckProcessorEquality, MainClass)
        assert isinstance(self.failedCheckProcessorEquality, Exception)

        assert self.failedCheckProcessorEquality.id == 1
        assert self.failedCheckProcessorEquality.comparedId == 50
        assert self.failedCheckProcessorEquality.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckProcessorEquality.comparedClassName == "TestCompared"
        assert self.failedCheckProcessorEquality.comparedClassId == 14
        assert self.failedCheckProcessorEquality.comparedClassCode == 320
        assert self.failedCheckProcessorEquality.targetProcessorCurrentFrequency == 3600.0
        assert self.failedCheckProcessorEquality.targetProcessorUsagePercentage == 12.5
        assert self.failedCheckProcessorEquality.targetComponentName == "test component"
        assert self.failedCheckProcessorEquality.targetComponentType == "graphicCard"
        assert self.failedCheckProcessorEquality.targetSystemId == 7
        assert self.failedCheckProcessorEquality.targetId == 42
        assert self.failedCheckProcessorEquality.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckProcessorEquality.targetClassName == "TestTarget"
        assert self.failedCheckProcessorEquality.targetClassId == 10
        assert self.failedCheckProcessorEquality.targetClassCode == 256
        assert self.failedCheckProcessorEquality.eventType == "failedCheckProcessorEquality"
        assert self.failedCheckProcessorEquality.event == "failed check processor equality"
        assert self.failedCheckProcessorEquality.classType == "FailedCheckProcessorEquality"
        assert self.failedCheckProcessorEquality.className == "FailedCheckProcessorEquality"
        assert self.failedCheckProcessorEquality.isConform == True

    def test_creation(self):
        defaultFailedCheckProcessorEquality = FailedCheckProcessorEquality()
        assert defaultFailedCheckProcessorEquality.id == 0
        assert defaultFailedCheckProcessorEquality.readOnly == True
        assert defaultFailedCheckProcessorEquality.comparedId == 0
        assert defaultFailedCheckProcessorEquality.comparedClassUuid == ""
        assert defaultFailedCheckProcessorEquality.comparedClassName == ""
        assert defaultFailedCheckProcessorEquality.comparedClassId == 0
        assert defaultFailedCheckProcessorEquality.comparedClassCode == 0
        assert defaultFailedCheckProcessorEquality.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedCheckProcessorEquality.targetProcessorUsagePercentage == -1.0
        assert defaultFailedCheckProcessorEquality.targetComponentName == ""
        assert defaultFailedCheckProcessorEquality.targetComponentType == ""
        assert defaultFailedCheckProcessorEquality.targetSystemId == 0
        assert defaultFailedCheckProcessorEquality.targetId == 0
        assert defaultFailedCheckProcessorEquality.targetClassUuid == ""
        assert defaultFailedCheckProcessorEquality.targetClassName == ""
        assert defaultFailedCheckProcessorEquality.targetClassId == 0
        assert defaultFailedCheckProcessorEquality.targetClassCode == 0
        assert defaultFailedCheckProcessorEquality.eventType == "processorComparisonError"
        assert defaultFailedCheckProcessorEquality.event == "failed check processor equality"
        assert defaultFailedCheckProcessorEquality.eventCode == 500
        assert defaultFailedCheckProcessorEquality.eventLevel == 2
        assert defaultFailedCheckProcessorEquality.classType == "FailedCheckProcessorEquality"
        assert defaultFailedCheckProcessorEquality.className == "FailedCheckProcessorEquality"
        assert defaultFailedCheckProcessorEquality.isConform == True

        with self.assertRaises(FailedCheckProcessorEquality):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(ProcessorComparisonError):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(ProcessorError):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(FailedCheckSystemComponentEquality):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(ClassError):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(Error):
            raise defaultFailedCheckProcessorEquality
        with self.assertRaises(Event):
            raise defaultFailedCheckProcessorEquality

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
                FailedCheckProcessorEquality(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckProcessorEquality.to_dict()
        createdFailedCheckProcessorEquality = FailedCheckProcessorEquality.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckProcessorEquality, FailedCheckProcessorEquality)
        assert createdFailedCheckProcessorEquality == self.failedCheckProcessorEquality
        assert createdFailedCheckProcessorEquality.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckProcessorEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorEquality.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckProcessorEquality = FailedCheckProcessorEquality.__init_from_json__(self.failedCheckProcessorEquality.to_json())
        assert isinstance(createdFailedCheckProcessorEquality, FailedCheckProcessorEquality)
        assert createdFailedCheckProcessorEquality == self.failedCheckProcessorEquality

        with self.assertRaises(TypeError):
            FailedCheckProcessorEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorEquality.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckProcessorEquality = FailedCheckProcessorEquality.__init_from_bytes__(self.failedCheckProcessorEquality.to_bytes())
        assert isinstance(createdFailedCheckProcessorEquality, FailedCheckProcessorEquality)
        assert createdFailedCheckProcessorEquality == self.failedCheckProcessorEquality

        with self.assertRaises(TypeError):
            FailedCheckProcessorEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorEquality.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckProcessorEquality, attributeName, newValue)
            assert getattr(self.failedCheckProcessorEquality, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckProcessorEquality, attributeName, badValue)
            assert getattr(self.failedCheckProcessorEquality, attributeName) == newValue

            self.failedCheckProcessorEquality.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckProcessorEquality, attributeName, newValue)
            self.failedCheckProcessorEquality.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckProcessorEquality.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckProcessorEquality, attributeName)
            setattr(self.failedCheckProcessorEquality, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckProcessorEquality, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckProcessorEquality.check_attributes_conformity() == False
            assert self.failedCheckProcessorEquality.isConform == False
            assert str(self.failedCheckProcessorEquality) == NOT_CONFORM_TEXT

            setattr(self.failedCheckProcessorEquality, f"_{attributeName}", value)
            assert getattr(self.failedCheckProcessorEquality, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckProcessorEquality.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckProcessorEquality.set_target_from_instance(source) == True
        assert self.failedCheckProcessorEquality.targetId == 55
        assert self.failedCheckProcessorEquality.targetClassUuid == source.uuid
        assert self.failedCheckProcessorEquality.targetClassName == source.className
        assert self.failedCheckProcessorEquality.targetClassId == 12
        assert self.failedCheckProcessorEquality.targetClassCode == 0x120
        assert self.failedCheckProcessorEquality.targetComponentName == source.componentName
        assert self.failedCheckProcessorEquality.targetComponentType == source.componentType
        assert self.failedCheckProcessorEquality.targetSystemId == source.systemId
        assert self.failedCheckProcessorEquality.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorEquality.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCheckProcessorEquality.set_target_from_instance(badSource) == False
        assert self.failedCheckProcessorEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckProcessorEquality.set_target_from_instance(source) == False

        self.failedCheckProcessorEquality.lock()
        assert self.failedCheckProcessorEquality.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckProcessorEquality.set_target_from_component(source) == True
        assert self.failedCheckProcessorEquality.targetId == 55
        assert self.failedCheckProcessorEquality.targetClassUuid == source.uuid
        assert self.failedCheckProcessorEquality.targetClassName == source.className
        assert self.failedCheckProcessorEquality.targetClassId == 12
        assert self.failedCheckProcessorEquality.targetClassCode == 0x120
        assert self.failedCheckProcessorEquality.targetComponentName == source.componentName
        assert self.failedCheckProcessorEquality.targetComponentType == source.componentType
        assert self.failedCheckProcessorEquality.targetSystemId == source.systemId
        assert self.failedCheckProcessorEquality.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorEquality.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCheckProcessorEquality.set_target_from_component(badSource) == False
        assert self.failedCheckProcessorEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckProcessorEquality.set_target_from_component(source) == False

        self.failedCheckProcessorEquality.lock()
        assert self.failedCheckProcessorEquality.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckProcessorEquality.update({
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
        assert self.failedCheckProcessorEquality.comparedId == 51
        assert self.failedCheckProcessorEquality.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckProcessorEquality.comparedClassName == "NewCompared"
        assert self.failedCheckProcessorEquality.comparedClassId == 15
        assert self.failedCheckProcessorEquality.comparedClassCode == 321
        assert self.failedCheckProcessorEquality.targetProcessorCurrentFrequency == 4200.5
        assert self.failedCheckProcessorEquality.targetProcessorUsagePercentage == 95.5
        assert self.failedCheckProcessorEquality.targetComponentName == "new component"
        assert self.failedCheckProcessorEquality.targetComponentType == "soundCard"
        assert self.failedCheckProcessorEquality.targetSystemId == 8
        assert self.failedCheckProcessorEquality.targetId == 43
        assert self.failedCheckProcessorEquality.targetClassUuid == "new-target-uuid"
        assert self.failedCheckProcessorEquality.targetClassName == "NewTarget"
        assert self.failedCheckProcessorEquality.targetClassId == 11
        assert self.failedCheckProcessorEquality.targetClassCode == 257
        assert self.failedCheckProcessorEquality.description == "updated"

        assert self.failedCheckProcessorEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckProcessorEquality.update("not_a_dict") == False
        assert self.failedCheckProcessorEquality.update({"readOnly": True}) == True
        assert self.failedCheckProcessorEquality.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckProcessorEquality.to_dict()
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
        assert data["checksum"] == self.failedCheckProcessorEquality.checksum
        assert "checksum" not in self.failedCheckProcessorEquality.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckProcessorEquality(readOnly=False)
        assert target.from_dict(self.failedCheckProcessorEquality.to_dict()) == True
        assert target == self.failedCheckProcessorEquality

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckProcessorEquality.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckProcessorEquality.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckProcessorEquality)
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
        assert self.failedCheckProcessorEquality.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckProcessorEquality.uuid == "restored-uuid"
        assert self.failedCheckProcessorEquality.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckProcessorEquality.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckProcessorEquality.checksum
        assert self.failedCheckProcessorEquality.restore_identity({}) == False
        assert self.failedCheckProcessorEquality.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckProcessorEquality.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckProcessorEquality.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckProcessorEquality.clone()
            assert clone.uuid != self.failedCheckProcessorEquality.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckProcessorEquality.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckProcessorEquality = self.build_failedCheckProcessorEquality(readOnly=True)
        assert lockedFailedCheckProcessorEquality.unlock() == True
        assert lockedFailedCheckProcessorEquality.instanceVersion == 2
        assert lockedFailedCheckProcessorEquality.unlock() == False
        assert lockedFailedCheckProcessorEquality.instanceVersion == 2
