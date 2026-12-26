"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.incompatibleOperatingSystemComparison import *

class Test_incompatibleOperatingSystemComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleOperatingSystemComparison

            attribute:
                incompatibleOperatingSystemComparison: class to test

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

    def build_incompatibleOperatingSystemComparison(self, readOnly: bool = False):
        return IncompatibleOperatingSystemComparison(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="incompatibleOperatingSystemComparison",
            event="incompatible operating system comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleOperatingSystemComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleOperatingSystemComparison",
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
            self.incompatibleOperatingSystemComparison = self.build_incompatibleOperatingSystemComparison()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.incompatibleOperatingSystemComparison, IncompatibleOperatingSystemComparison)
        assert isinstance(self.incompatibleOperatingSystemComparison, OperatingSystemComparisonError)
        assert isinstance(self.incompatibleOperatingSystemComparison, OperatingSystemError)
        assert isinstance(self.incompatibleOperatingSystemComparison, OperatingSystemEvent)
        assert isinstance(self.incompatibleOperatingSystemComparison, IncompatibleSystemComponentComparison)
        assert isinstance(self.incompatibleOperatingSystemComparison, SystemComponentComparisonError)
        assert isinstance(self.incompatibleOperatingSystemComparison, SystemComponentError)
        assert isinstance(self.incompatibleOperatingSystemComparison, SystemComponentEvent)
        assert isinstance(self.incompatibleOperatingSystemComparison, ClassComparisonError)
        assert isinstance(self.incompatibleOperatingSystemComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleOperatingSystemComparison, ClassError)
        assert isinstance(self.incompatibleOperatingSystemComparison, ClassEvent)
        assert isinstance(self.incompatibleOperatingSystemComparison, Error)
        assert isinstance(self.incompatibleOperatingSystemComparison, Event)
        assert isinstance(self.incompatibleOperatingSystemComparison, MainClass)
        assert isinstance(self.incompatibleOperatingSystemComparison, Exception)

        assert self.incompatibleOperatingSystemComparison.id == 1
        assert self.incompatibleOperatingSystemComparison.comparedId == 50
        assert self.incompatibleOperatingSystemComparison.comparedClassUuid == "test-compared-uuid"
        assert self.incompatibleOperatingSystemComparison.comparedClassName == "TestCompared"
        assert self.incompatibleOperatingSystemComparison.comparedClassId == 14
        assert self.incompatibleOperatingSystemComparison.comparedClassCode == 320
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemRelease == "11"
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemVersion == "10.0.26100"
        assert self.incompatibleOperatingSystemComparison.targetComponentName == "test component"
        assert self.incompatibleOperatingSystemComparison.targetComponentType == "graphicCard"
        assert self.incompatibleOperatingSystemComparison.targetSystemId == 7
        assert self.incompatibleOperatingSystemComparison.targetId == 42
        assert self.incompatibleOperatingSystemComparison.targetClassUuid == "test-target-uuid-1234"
        assert self.incompatibleOperatingSystemComparison.targetClassName == "TestTarget"
        assert self.incompatibleOperatingSystemComparison.targetClassId == 10
        assert self.incompatibleOperatingSystemComparison.targetClassCode == 256
        assert self.incompatibleOperatingSystemComparison.eventType == "incompatibleOperatingSystemComparison"
        assert self.incompatibleOperatingSystemComparison.event == "incompatible operating system comparison"
        assert self.incompatibleOperatingSystemComparison.classType == "IncompatibleOperatingSystemComparison"
        assert self.incompatibleOperatingSystemComparison.className == "IncompatibleOperatingSystemComparison"
        assert self.incompatibleOperatingSystemComparison.isConform == True

    def test_creation(self):
        defaultIncompatibleOperatingSystemComparison = IncompatibleOperatingSystemComparison()
        assert defaultIncompatibleOperatingSystemComparison.id == 0
        assert defaultIncompatibleOperatingSystemComparison.readOnly == True
        assert defaultIncompatibleOperatingSystemComparison.comparedId == 0
        assert defaultIncompatibleOperatingSystemComparison.comparedClassUuid == ""
        assert defaultIncompatibleOperatingSystemComparison.comparedClassName == ""
        assert defaultIncompatibleOperatingSystemComparison.comparedClassId == 0
        assert defaultIncompatibleOperatingSystemComparison.comparedClassCode == 0
        assert defaultIncompatibleOperatingSystemComparison.targetOperatingSystemRelease == ""
        assert defaultIncompatibleOperatingSystemComparison.targetOperatingSystemVersion == ""
        assert defaultIncompatibleOperatingSystemComparison.targetComponentName == ""
        assert defaultIncompatibleOperatingSystemComparison.targetComponentType == ""
        assert defaultIncompatibleOperatingSystemComparison.targetSystemId == 0
        assert defaultIncompatibleOperatingSystemComparison.targetId == 0
        assert defaultIncompatibleOperatingSystemComparison.targetClassUuid == ""
        assert defaultIncompatibleOperatingSystemComparison.targetClassName == ""
        assert defaultIncompatibleOperatingSystemComparison.targetClassId == 0
        assert defaultIncompatibleOperatingSystemComparison.targetClassCode == 0
        assert defaultIncompatibleOperatingSystemComparison.eventType == "operatingSystemComparisonError"
        assert defaultIncompatibleOperatingSystemComparison.event == "incompatible operating system comparison"
        assert defaultIncompatibleOperatingSystemComparison.eventCode == 422
        assert defaultIncompatibleOperatingSystemComparison.eventLevel == 2
        assert defaultIncompatibleOperatingSystemComparison.classType == "IncompatibleOperatingSystemComparison"
        assert defaultIncompatibleOperatingSystemComparison.className == "IncompatibleOperatingSystemComparison"
        assert defaultIncompatibleOperatingSystemComparison.isConform == True

        with self.assertRaises(IncompatibleOperatingSystemComparison):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(OperatingSystemComparisonError):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(OperatingSystemError):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(OperatingSystemEvent):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(SystemComponentError):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(SystemComponentEvent):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(ClassComparisonError):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(ClassComparisonEvent):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(ClassError):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(ClassEvent):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(Error):
            raise defaultIncompatibleOperatingSystemComparison
        with self.assertRaises(Event):
            raise defaultIncompatibleOperatingSystemComparison

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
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
                IncompatibleOperatingSystemComparison(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.incompatibleOperatingSystemComparison.to_dict()
        createdIncompatibleOperatingSystemComparison = IncompatibleOperatingSystemComparison.__init_from_dict__(validDict)
        assert isinstance(createdIncompatibleOperatingSystemComparison, IncompatibleOperatingSystemComparison)
        assert createdIncompatibleOperatingSystemComparison == self.incompatibleOperatingSystemComparison
        assert createdIncompatibleOperatingSystemComparison.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            IncompatibleOperatingSystemComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleOperatingSystemComparison.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdIncompatibleOperatingSystemComparison = IncompatibleOperatingSystemComparison.__init_from_json__(self.incompatibleOperatingSystemComparison.to_json())
        assert isinstance(createdIncompatibleOperatingSystemComparison, IncompatibleOperatingSystemComparison)
        assert createdIncompatibleOperatingSystemComparison == self.incompatibleOperatingSystemComparison

        with self.assertRaises(TypeError):
            IncompatibleOperatingSystemComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleOperatingSystemComparison.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdIncompatibleOperatingSystemComparison = IncompatibleOperatingSystemComparison.__init_from_bytes__(self.incompatibleOperatingSystemComparison.to_bytes())
        assert isinstance(createdIncompatibleOperatingSystemComparison, IncompatibleOperatingSystemComparison)
        assert createdIncompatibleOperatingSystemComparison == self.incompatibleOperatingSystemComparison

        with self.assertRaises(TypeError):
            IncompatibleOperatingSystemComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleOperatingSystemComparison.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.incompatibleOperatingSystemComparison, attributeName, newValue)
            assert getattr(self.incompatibleOperatingSystemComparison, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleOperatingSystemComparison, attributeName, badValue)
            assert getattr(self.incompatibleOperatingSystemComparison, attributeName) == newValue

            self.incompatibleOperatingSystemComparison.lock()
            with self.assertRaises(PermissionError):
                setattr(self.incompatibleOperatingSystemComparison, attributeName, newValue)
            self.incompatibleOperatingSystemComparison.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.incompatibleOperatingSystemComparison.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.incompatibleOperatingSystemComparison, attributeName)
            setattr(self.incompatibleOperatingSystemComparison, f"_{attributeName}", badValue)
            assert getattr(self.incompatibleOperatingSystemComparison, f"check_{attributeName}_conformity")() == False
            assert self.incompatibleOperatingSystemComparison.check_attributes_conformity() == False
            assert self.incompatibleOperatingSystemComparison.isConform == False
            assert str(self.incompatibleOperatingSystemComparison) == NOT_CONFORM_TEXT

            setattr(self.incompatibleOperatingSystemComparison, f"_{attributeName}", value)
            assert getattr(self.incompatibleOperatingSystemComparison, f"check_{attributeName}_conformity")() == True
            assert self.incompatibleOperatingSystemComparison.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.incompatibleOperatingSystemComparison.set_target_from_instance(source) == True
        assert self.incompatibleOperatingSystemComparison.targetId == 55
        assert self.incompatibleOperatingSystemComparison.targetClassUuid == source.uuid
        assert self.incompatibleOperatingSystemComparison.targetClassName == source.className
        assert self.incompatibleOperatingSystemComparison.targetClassId == 12
        assert self.incompatibleOperatingSystemComparison.targetClassCode == 0x120
        assert self.incompatibleOperatingSystemComparison.targetComponentName == source.componentName
        assert self.incompatibleOperatingSystemComparison.targetComponentType == source.componentType
        assert self.incompatibleOperatingSystemComparison.targetSystemId == source.systemId
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.incompatibleOperatingSystemComparison.set_target_from_instance(badSource) == False
        assert self.incompatibleOperatingSystemComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleOperatingSystemComparison.set_target_from_instance(source) == False

        self.incompatibleOperatingSystemComparison.lock()
        assert self.incompatibleOperatingSystemComparison.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.incompatibleOperatingSystemComparison.set_target_from_component(source) == True
        assert self.incompatibleOperatingSystemComparison.targetId == 55
        assert self.incompatibleOperatingSystemComparison.targetClassUuid == source.uuid
        assert self.incompatibleOperatingSystemComparison.targetClassName == source.className
        assert self.incompatibleOperatingSystemComparison.targetClassId == 12
        assert self.incompatibleOperatingSystemComparison.targetClassCode == 0x120
        assert self.incompatibleOperatingSystemComparison.targetComponentName == source.componentName
        assert self.incompatibleOperatingSystemComparison.targetComponentType == source.componentType
        assert self.incompatibleOperatingSystemComparison.targetSystemId == source.systemId
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.incompatibleOperatingSystemComparison.set_target_from_component(badSource) == False
        assert self.incompatibleOperatingSystemComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleOperatingSystemComparison.set_target_from_component(source) == False

        self.incompatibleOperatingSystemComparison.lock()
        assert self.incompatibleOperatingSystemComparison.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.incompatibleOperatingSystemComparison.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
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
        assert self.incompatibleOperatingSystemComparison.comparedId == 51
        assert self.incompatibleOperatingSystemComparison.comparedClassUuid == "new-compared-uuid"
        assert self.incompatibleOperatingSystemComparison.comparedClassName == "NewCompared"
        assert self.incompatibleOperatingSystemComparison.comparedClassId == 15
        assert self.incompatibleOperatingSystemComparison.comparedClassCode == 321
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemRelease == "12"
        assert self.incompatibleOperatingSystemComparison.targetOperatingSystemVersion == "12.0.1"
        assert self.incompatibleOperatingSystemComparison.targetComponentName == "new component"
        assert self.incompatibleOperatingSystemComparison.targetComponentType == "soundCard"
        assert self.incompatibleOperatingSystemComparison.targetSystemId == 8
        assert self.incompatibleOperatingSystemComparison.targetId == 43
        assert self.incompatibleOperatingSystemComparison.targetClassUuid == "new-target-uuid"
        assert self.incompatibleOperatingSystemComparison.targetClassName == "NewTarget"
        assert self.incompatibleOperatingSystemComparison.targetClassId == 11
        assert self.incompatibleOperatingSystemComparison.targetClassCode == 257
        assert self.incompatibleOperatingSystemComparison.description == "updated"

        assert self.incompatibleOperatingSystemComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleOperatingSystemComparison.update("not_a_dict") == False
        assert self.incompatibleOperatingSystemComparison.update({"readOnly": True}) == True
        assert self.incompatibleOperatingSystemComparison.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.incompatibleOperatingSystemComparison.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.incompatibleOperatingSystemComparison.checksum
        assert "checksum" not in self.incompatibleOperatingSystemComparison.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = IncompatibleOperatingSystemComparison(readOnly=False)
        assert target.from_dict(self.incompatibleOperatingSystemComparison.to_dict()) == True
        assert target == self.incompatibleOperatingSystemComparison

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.incompatibleOperatingSystemComparison.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.incompatibleOperatingSystemComparison.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.incompatibleOperatingSystemComparison)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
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
        assert self.incompatibleOperatingSystemComparison.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.incompatibleOperatingSystemComparison.uuid == "restored-uuid"
        assert self.incompatibleOperatingSystemComparison.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.incompatibleOperatingSystemComparison.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.incompatibleOperatingSystemComparison.checksum
        assert self.incompatibleOperatingSystemComparison.restore_identity({}) == False
        assert self.incompatibleOperatingSystemComparison.checksum == checksum

        with self.assertRaises(TypeError):
            self.incompatibleOperatingSystemComparison.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.incompatibleOperatingSystemComparison.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.incompatibleOperatingSystemComparison.clone()
            assert clone.uuid != self.incompatibleOperatingSystemComparison.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.incompatibleOperatingSystemComparison.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedIncompatibleOperatingSystemComparison = self.build_incompatibleOperatingSystemComparison(readOnly=True)
        assert lockedIncompatibleOperatingSystemComparison.unlock() == True
        assert lockedIncompatibleOperatingSystemComparison.instanceVersion == 2
        assert lockedIncompatibleOperatingSystemComparison.unlock() == False
        assert lockedIncompatibleOperatingSystemComparison.instanceVersion == 2
