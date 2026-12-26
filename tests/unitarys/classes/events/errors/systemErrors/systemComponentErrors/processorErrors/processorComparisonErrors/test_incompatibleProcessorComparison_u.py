"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.incompatibleProcessorComparison import *

class Test_incompatibleProcessorComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleProcessorComparison

            attribute:
                incompatibleProcessorComparison: class to test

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

    def build_incompatibleProcessorComparison(self, readOnly: bool = False):
        return IncompatibleProcessorComparison(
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
            eventType="incompatibleProcessorComparison",
            event="incompatible processor comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleProcessorComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleProcessorComparison",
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
            self.incompatibleProcessorComparison = self.build_incompatibleProcessorComparison()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.incompatibleProcessorComparison, IncompatibleProcessorComparison)
        assert isinstance(self.incompatibleProcessorComparison, ProcessorComparisonError)
        assert isinstance(self.incompatibleProcessorComparison, ProcessorError)
        assert isinstance(self.incompatibleProcessorComparison, ProcessorEvent)
        assert isinstance(self.incompatibleProcessorComparison, IncompatibleSystemComponentComparison)
        assert isinstance(self.incompatibleProcessorComparison, SystemComponentComparisonError)
        assert isinstance(self.incompatibleProcessorComparison, SystemComponentError)
        assert isinstance(self.incompatibleProcessorComparison, SystemComponentEvent)
        assert isinstance(self.incompatibleProcessorComparison, ClassComparisonError)
        assert isinstance(self.incompatibleProcessorComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleProcessorComparison, ClassError)
        assert isinstance(self.incompatibleProcessorComparison, ClassEvent)
        assert isinstance(self.incompatibleProcessorComparison, Error)
        assert isinstance(self.incompatibleProcessorComparison, Event)
        assert isinstance(self.incompatibleProcessorComparison, MainClass)
        assert isinstance(self.incompatibleProcessorComparison, Exception)

        assert self.incompatibleProcessorComparison.id == 1
        assert self.incompatibleProcessorComparison.comparedId == 50
        assert self.incompatibleProcessorComparison.comparedClassUuid == "test-compared-uuid"
        assert self.incompatibleProcessorComparison.comparedClassName == "TestCompared"
        assert self.incompatibleProcessorComparison.comparedClassId == 14
        assert self.incompatibleProcessorComparison.comparedClassCode == 320
        assert self.incompatibleProcessorComparison.targetProcessorCurrentFrequency == 3600.0
        assert self.incompatibleProcessorComparison.targetProcessorUsagePercentage == 12.5
        assert self.incompatibleProcessorComparison.targetComponentName == "test component"
        assert self.incompatibleProcessorComparison.targetComponentType == "graphicCard"
        assert self.incompatibleProcessorComparison.targetSystemId == 7
        assert self.incompatibleProcessorComparison.targetId == 42
        assert self.incompatibleProcessorComparison.targetClassUuid == "test-target-uuid-1234"
        assert self.incompatibleProcessorComparison.targetClassName == "TestTarget"
        assert self.incompatibleProcessorComparison.targetClassId == 10
        assert self.incompatibleProcessorComparison.targetClassCode == 256
        assert self.incompatibleProcessorComparison.eventType == "incompatibleProcessorComparison"
        assert self.incompatibleProcessorComparison.event == "incompatible processor comparison"
        assert self.incompatibleProcessorComparison.classType == "IncompatibleProcessorComparison"
        assert self.incompatibleProcessorComparison.className == "IncompatibleProcessorComparison"
        assert self.incompatibleProcessorComparison.isConform == True

    def test_creation(self):
        defaultIncompatibleProcessorComparison = IncompatibleProcessorComparison()
        assert defaultIncompatibleProcessorComparison.id == 0
        assert defaultIncompatibleProcessorComparison.readOnly == True
        assert defaultIncompatibleProcessorComparison.comparedId == 0
        assert defaultIncompatibleProcessorComparison.comparedClassUuid == ""
        assert defaultIncompatibleProcessorComparison.comparedClassName == ""
        assert defaultIncompatibleProcessorComparison.comparedClassId == 0
        assert defaultIncompatibleProcessorComparison.comparedClassCode == 0
        assert defaultIncompatibleProcessorComparison.targetProcessorCurrentFrequency == -1.0
        assert defaultIncompatibleProcessorComparison.targetProcessorUsagePercentage == -1.0
        assert defaultIncompatibleProcessorComparison.targetComponentName == ""
        assert defaultIncompatibleProcessorComparison.targetComponentType == ""
        assert defaultIncompatibleProcessorComparison.targetSystemId == 0
        assert defaultIncompatibleProcessorComparison.targetId == 0
        assert defaultIncompatibleProcessorComparison.targetClassUuid == ""
        assert defaultIncompatibleProcessorComparison.targetClassName == ""
        assert defaultIncompatibleProcessorComparison.targetClassId == 0
        assert defaultIncompatibleProcessorComparison.targetClassCode == 0
        assert defaultIncompatibleProcessorComparison.eventType == "processorComparisonError"
        assert defaultIncompatibleProcessorComparison.event == "incompatible processor comparison"
        assert defaultIncompatibleProcessorComparison.eventCode == 422
        assert defaultIncompatibleProcessorComparison.eventLevel == 2
        assert defaultIncompatibleProcessorComparison.classType == "IncompatibleProcessorComparison"
        assert defaultIncompatibleProcessorComparison.className == "IncompatibleProcessorComparison"
        assert defaultIncompatibleProcessorComparison.isConform == True

        with self.assertRaises(IncompatibleProcessorComparison):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(ProcessorComparisonError):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(ProcessorError):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(ProcessorEvent):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(SystemComponentError):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(SystemComponentEvent):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(ClassComparisonError):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(ClassComparisonEvent):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(ClassError):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(ClassEvent):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(Error):
            raise defaultIncompatibleProcessorComparison
        with self.assertRaises(Event):
            raise defaultIncompatibleProcessorComparison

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
                IncompatibleProcessorComparison(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.incompatibleProcessorComparison.to_dict()
        createdIncompatibleProcessorComparison = IncompatibleProcessorComparison.__init_from_dict__(validDict)
        assert isinstance(createdIncompatibleProcessorComparison, IncompatibleProcessorComparison)
        assert createdIncompatibleProcessorComparison == self.incompatibleProcessorComparison
        assert createdIncompatibleProcessorComparison.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            IncompatibleProcessorComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleProcessorComparison.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdIncompatibleProcessorComparison = IncompatibleProcessorComparison.__init_from_json__(self.incompatibleProcessorComparison.to_json())
        assert isinstance(createdIncompatibleProcessorComparison, IncompatibleProcessorComparison)
        assert createdIncompatibleProcessorComparison == self.incompatibleProcessorComparison

        with self.assertRaises(TypeError):
            IncompatibleProcessorComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleProcessorComparison.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdIncompatibleProcessorComparison = IncompatibleProcessorComparison.__init_from_bytes__(self.incompatibleProcessorComparison.to_bytes())
        assert isinstance(createdIncompatibleProcessorComparison, IncompatibleProcessorComparison)
        assert createdIncompatibleProcessorComparison == self.incompatibleProcessorComparison

        with self.assertRaises(TypeError):
            IncompatibleProcessorComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleProcessorComparison.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.incompatibleProcessorComparison, attributeName, newValue)
            assert getattr(self.incompatibleProcessorComparison, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleProcessorComparison, attributeName, badValue)
            assert getattr(self.incompatibleProcessorComparison, attributeName) == newValue

            self.incompatibleProcessorComparison.lock()
            with self.assertRaises(PermissionError):
                setattr(self.incompatibleProcessorComparison, attributeName, newValue)
            self.incompatibleProcessorComparison.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.incompatibleProcessorComparison.check_attributes_conformity() == True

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
            value = getattr(self.incompatibleProcessorComparison, attributeName)
            setattr(self.incompatibleProcessorComparison, f"_{attributeName}", badValue)
            assert getattr(self.incompatibleProcessorComparison, f"check_{attributeName}_conformity")() == False
            assert self.incompatibleProcessorComparison.check_attributes_conformity() == False
            assert self.incompatibleProcessorComparison.isConform == False
            assert str(self.incompatibleProcessorComparison) == NOT_CONFORM_TEXT

            setattr(self.incompatibleProcessorComparison, f"_{attributeName}", value)
            assert getattr(self.incompatibleProcessorComparison, f"check_{attributeName}_conformity")() == True
            assert self.incompatibleProcessorComparison.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.incompatibleProcessorComparison.set_target_from_instance(source) == True
        assert self.incompatibleProcessorComparison.targetId == 55
        assert self.incompatibleProcessorComparison.targetClassUuid == source.uuid
        assert self.incompatibleProcessorComparison.targetClassName == source.className
        assert self.incompatibleProcessorComparison.targetClassId == 12
        assert self.incompatibleProcessorComparison.targetClassCode == 0x120
        assert self.incompatibleProcessorComparison.targetComponentName == source.componentName
        assert self.incompatibleProcessorComparison.targetComponentType == source.componentType
        assert self.incompatibleProcessorComparison.targetSystemId == source.systemId
        assert self.incompatibleProcessorComparison.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.incompatibleProcessorComparison.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.incompatibleProcessorComparison.set_target_from_instance(badSource) == False
        assert self.incompatibleProcessorComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleProcessorComparison.set_target_from_instance(source) == False

        self.incompatibleProcessorComparison.lock()
        assert self.incompatibleProcessorComparison.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.incompatibleProcessorComparison.set_target_from_component(source) == True
        assert self.incompatibleProcessorComparison.targetId == 55
        assert self.incompatibleProcessorComparison.targetClassUuid == source.uuid
        assert self.incompatibleProcessorComparison.targetClassName == source.className
        assert self.incompatibleProcessorComparison.targetClassId == 12
        assert self.incompatibleProcessorComparison.targetClassCode == 0x120
        assert self.incompatibleProcessorComparison.targetComponentName == source.componentName
        assert self.incompatibleProcessorComparison.targetComponentType == source.componentType
        assert self.incompatibleProcessorComparison.targetSystemId == source.systemId
        assert self.incompatibleProcessorComparison.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.incompatibleProcessorComparison.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.incompatibleProcessorComparison.set_target_from_component(badSource) == False
        assert self.incompatibleProcessorComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleProcessorComparison.set_target_from_component(source) == False

        self.incompatibleProcessorComparison.lock()
        assert self.incompatibleProcessorComparison.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.incompatibleProcessorComparison.update({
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
        assert self.incompatibleProcessorComparison.comparedId == 51
        assert self.incompatibleProcessorComparison.comparedClassUuid == "new-compared-uuid"
        assert self.incompatibleProcessorComparison.comparedClassName == "NewCompared"
        assert self.incompatibleProcessorComparison.comparedClassId == 15
        assert self.incompatibleProcessorComparison.comparedClassCode == 321
        assert self.incompatibleProcessorComparison.targetProcessorCurrentFrequency == 4200.5
        assert self.incompatibleProcessorComparison.targetProcessorUsagePercentage == 95.5
        assert self.incompatibleProcessorComparison.targetComponentName == "new component"
        assert self.incompatibleProcessorComparison.targetComponentType == "soundCard"
        assert self.incompatibleProcessorComparison.targetSystemId == 8
        assert self.incompatibleProcessorComparison.targetId == 43
        assert self.incompatibleProcessorComparison.targetClassUuid == "new-target-uuid"
        assert self.incompatibleProcessorComparison.targetClassName == "NewTarget"
        assert self.incompatibleProcessorComparison.targetClassId == 11
        assert self.incompatibleProcessorComparison.targetClassCode == 257
        assert self.incompatibleProcessorComparison.description == "updated"

        assert self.incompatibleProcessorComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleProcessorComparison.update("not_a_dict") == False
        assert self.incompatibleProcessorComparison.update({"readOnly": True}) == True
        assert self.incompatibleProcessorComparison.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.incompatibleProcessorComparison.to_dict()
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
        assert data["checksum"] == self.incompatibleProcessorComparison.checksum
        assert "checksum" not in self.incompatibleProcessorComparison.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = IncompatibleProcessorComparison(readOnly=False)
        assert target.from_dict(self.incompatibleProcessorComparison.to_dict()) == True
        assert target == self.incompatibleProcessorComparison

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.incompatibleProcessorComparison.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.incompatibleProcessorComparison.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.incompatibleProcessorComparison)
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
        assert self.incompatibleProcessorComparison.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.incompatibleProcessorComparison.uuid == "restored-uuid"
        assert self.incompatibleProcessorComparison.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.incompatibleProcessorComparison.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.incompatibleProcessorComparison.checksum
        assert self.incompatibleProcessorComparison.restore_identity({}) == False
        assert self.incompatibleProcessorComparison.checksum == checksum

        with self.assertRaises(TypeError):
            self.incompatibleProcessorComparison.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.incompatibleProcessorComparison.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.incompatibleProcessorComparison.clone()
            assert clone.uuid != self.incompatibleProcessorComparison.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.incompatibleProcessorComparison.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedIncompatibleProcessorComparison = self.build_incompatibleProcessorComparison(readOnly=True)
        assert lockedIncompatibleProcessorComparison.unlock() == True
        assert lockedIncompatibleProcessorComparison.instanceVersion == 2
        assert lockedIncompatibleProcessorComparison.unlock() == False
        assert lockedIncompatibleProcessorComparison.instanceVersion == 2
