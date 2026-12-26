"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemDiff import *

class Test_failedCheckOperatingSystemDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckOperatingSystemDiff

            attribute:
                failedCheckOperatingSystemDiff: class to test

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

    def build_failedCheckOperatingSystemDiff(self, readOnly: bool = False):
        return FailedCheckOperatingSystemDiff(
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
            eventType="failedCheckOperatingSystemDiff",
            event="failed check operating system diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckOperatingSystemDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckOperatingSystemDiff",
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
            self.failedCheckOperatingSystemDiff = self.build_failedCheckOperatingSystemDiff()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckOperatingSystemDiff, FailedCheckOperatingSystemDiff)
        assert isinstance(self.failedCheckOperatingSystemDiff, OperatingSystemComparisonError)
        assert isinstance(self.failedCheckOperatingSystemDiff, OperatingSystemError)
        assert isinstance(self.failedCheckOperatingSystemDiff, OperatingSystemEvent)
        assert isinstance(self.failedCheckOperatingSystemDiff, FailedCheckSystemComponentDiff)
        assert isinstance(self.failedCheckOperatingSystemDiff, SystemComponentComparisonError)
        assert isinstance(self.failedCheckOperatingSystemDiff, SystemComponentError)
        assert isinstance(self.failedCheckOperatingSystemDiff, SystemComponentEvent)
        assert isinstance(self.failedCheckOperatingSystemDiff, ClassComparisonError)
        assert isinstance(self.failedCheckOperatingSystemDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckOperatingSystemDiff, ClassError)
        assert isinstance(self.failedCheckOperatingSystemDiff, ClassEvent)
        assert isinstance(self.failedCheckOperatingSystemDiff, Error)
        assert isinstance(self.failedCheckOperatingSystemDiff, Event)
        assert isinstance(self.failedCheckOperatingSystemDiff, MainClass)
        assert isinstance(self.failedCheckOperatingSystemDiff, Exception)

        assert self.failedCheckOperatingSystemDiff.id == 1
        assert self.failedCheckOperatingSystemDiff.comparedId == 50
        assert self.failedCheckOperatingSystemDiff.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckOperatingSystemDiff.comparedClassName == "TestCompared"
        assert self.failedCheckOperatingSystemDiff.comparedClassId == 14
        assert self.failedCheckOperatingSystemDiff.comparedClassCode == 320
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemRelease == "11"
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedCheckOperatingSystemDiff.targetComponentName == "test component"
        assert self.failedCheckOperatingSystemDiff.targetComponentType == "graphicCard"
        assert self.failedCheckOperatingSystemDiff.targetSystemId == 7
        assert self.failedCheckOperatingSystemDiff.targetId == 42
        assert self.failedCheckOperatingSystemDiff.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckOperatingSystemDiff.targetClassName == "TestTarget"
        assert self.failedCheckOperatingSystemDiff.targetClassId == 10
        assert self.failedCheckOperatingSystemDiff.targetClassCode == 256
        assert self.failedCheckOperatingSystemDiff.eventType == "failedCheckOperatingSystemDiff"
        assert self.failedCheckOperatingSystemDiff.event == "failed check operating system diff"
        assert self.failedCheckOperatingSystemDiff.classType == "FailedCheckOperatingSystemDiff"
        assert self.failedCheckOperatingSystemDiff.className == "FailedCheckOperatingSystemDiff"
        assert self.failedCheckOperatingSystemDiff.isConform == True

    def test_creation(self):
        defaultFailedCheckOperatingSystemDiff = FailedCheckOperatingSystemDiff()
        assert defaultFailedCheckOperatingSystemDiff.id == 0
        assert defaultFailedCheckOperatingSystemDiff.readOnly == True
        assert defaultFailedCheckOperatingSystemDiff.comparedId == 0
        assert defaultFailedCheckOperatingSystemDiff.comparedClassUuid == ""
        assert defaultFailedCheckOperatingSystemDiff.comparedClassName == ""
        assert defaultFailedCheckOperatingSystemDiff.comparedClassId == 0
        assert defaultFailedCheckOperatingSystemDiff.comparedClassCode == 0
        assert defaultFailedCheckOperatingSystemDiff.targetOperatingSystemRelease == ""
        assert defaultFailedCheckOperatingSystemDiff.targetOperatingSystemVersion == ""
        assert defaultFailedCheckOperatingSystemDiff.targetComponentName == ""
        assert defaultFailedCheckOperatingSystemDiff.targetComponentType == ""
        assert defaultFailedCheckOperatingSystemDiff.targetSystemId == 0
        assert defaultFailedCheckOperatingSystemDiff.targetId == 0
        assert defaultFailedCheckOperatingSystemDiff.targetClassUuid == ""
        assert defaultFailedCheckOperatingSystemDiff.targetClassName == ""
        assert defaultFailedCheckOperatingSystemDiff.targetClassId == 0
        assert defaultFailedCheckOperatingSystemDiff.targetClassCode == 0
        assert defaultFailedCheckOperatingSystemDiff.eventType == "operatingSystemComparisonError"
        assert defaultFailedCheckOperatingSystemDiff.event == "failed check operating system diff"
        assert defaultFailedCheckOperatingSystemDiff.eventCode == 500
        assert defaultFailedCheckOperatingSystemDiff.eventLevel == 2
        assert defaultFailedCheckOperatingSystemDiff.classType == "FailedCheckOperatingSystemDiff"
        assert defaultFailedCheckOperatingSystemDiff.className == "FailedCheckOperatingSystemDiff"
        assert defaultFailedCheckOperatingSystemDiff.isConform == True

        with self.assertRaises(FailedCheckOperatingSystemDiff):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(OperatingSystemComparisonError):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(FailedCheckSystemComponentDiff):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(ClassError):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(Error):
            raise defaultFailedCheckOperatingSystemDiff
        with self.assertRaises(Event):
            raise defaultFailedCheckOperatingSystemDiff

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
                FailedCheckOperatingSystemDiff(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckOperatingSystemDiff.to_dict()
        createdFailedCheckOperatingSystemDiff = FailedCheckOperatingSystemDiff.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckOperatingSystemDiff, FailedCheckOperatingSystemDiff)
        assert createdFailedCheckOperatingSystemDiff == self.failedCheckOperatingSystemDiff
        assert createdFailedCheckOperatingSystemDiff.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemDiff.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckOperatingSystemDiff = FailedCheckOperatingSystemDiff.__init_from_json__(self.failedCheckOperatingSystemDiff.to_json())
        assert isinstance(createdFailedCheckOperatingSystemDiff, FailedCheckOperatingSystemDiff)
        assert createdFailedCheckOperatingSystemDiff == self.failedCheckOperatingSystemDiff

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemDiff.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckOperatingSystemDiff = FailedCheckOperatingSystemDiff.__init_from_bytes__(self.failedCheckOperatingSystemDiff.to_bytes())
        assert isinstance(createdFailedCheckOperatingSystemDiff, FailedCheckOperatingSystemDiff)
        assert createdFailedCheckOperatingSystemDiff == self.failedCheckOperatingSystemDiff

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemDiff.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckOperatingSystemDiff, attributeName, newValue)
            assert getattr(self.failedCheckOperatingSystemDiff, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckOperatingSystemDiff, attributeName, badValue)
            assert getattr(self.failedCheckOperatingSystemDiff, attributeName) == newValue

            self.failedCheckOperatingSystemDiff.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckOperatingSystemDiff, attributeName, newValue)
            self.failedCheckOperatingSystemDiff.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckOperatingSystemDiff.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckOperatingSystemDiff, attributeName)
            setattr(self.failedCheckOperatingSystemDiff, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckOperatingSystemDiff, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckOperatingSystemDiff.check_attributes_conformity() == False
            assert self.failedCheckOperatingSystemDiff.isConform == False
            assert str(self.failedCheckOperatingSystemDiff) == NOT_CONFORM_TEXT

            setattr(self.failedCheckOperatingSystemDiff, f"_{attributeName}", value)
            assert getattr(self.failedCheckOperatingSystemDiff, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckOperatingSystemDiff.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemDiff.set_target_from_instance(source) == True
        assert self.failedCheckOperatingSystemDiff.targetId == 55
        assert self.failedCheckOperatingSystemDiff.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemDiff.targetClassName == source.className
        assert self.failedCheckOperatingSystemDiff.targetClassId == 12
        assert self.failedCheckOperatingSystemDiff.targetClassCode == 0x120
        assert self.failedCheckOperatingSystemDiff.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemDiff.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemDiff.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCheckOperatingSystemDiff.set_target_from_instance(badSource) == False
        assert self.failedCheckOperatingSystemDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckOperatingSystemDiff.set_target_from_instance(source) == False

        self.failedCheckOperatingSystemDiff.lock()
        assert self.failedCheckOperatingSystemDiff.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemDiff.set_target_from_component(source) == True
        assert self.failedCheckOperatingSystemDiff.targetId == 55
        assert self.failedCheckOperatingSystemDiff.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemDiff.targetClassName == source.className
        assert self.failedCheckOperatingSystemDiff.targetClassId == 12
        assert self.failedCheckOperatingSystemDiff.targetClassCode == 0x120
        assert self.failedCheckOperatingSystemDiff.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemDiff.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemDiff.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCheckOperatingSystemDiff.set_target_from_component(badSource) == False
        assert self.failedCheckOperatingSystemDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckOperatingSystemDiff.set_target_from_component(source) == False

        self.failedCheckOperatingSystemDiff.lock()
        assert self.failedCheckOperatingSystemDiff.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckOperatingSystemDiff.update({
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
        assert self.failedCheckOperatingSystemDiff.comparedId == 51
        assert self.failedCheckOperatingSystemDiff.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckOperatingSystemDiff.comparedClassName == "NewCompared"
        assert self.failedCheckOperatingSystemDiff.comparedClassId == 15
        assert self.failedCheckOperatingSystemDiff.comparedClassCode == 321
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemRelease == "12"
        assert self.failedCheckOperatingSystemDiff.targetOperatingSystemVersion == "12.0.1"
        assert self.failedCheckOperatingSystemDiff.targetComponentName == "new component"
        assert self.failedCheckOperatingSystemDiff.targetComponentType == "soundCard"
        assert self.failedCheckOperatingSystemDiff.targetSystemId == 8
        assert self.failedCheckOperatingSystemDiff.targetId == 43
        assert self.failedCheckOperatingSystemDiff.targetClassUuid == "new-target-uuid"
        assert self.failedCheckOperatingSystemDiff.targetClassName == "NewTarget"
        assert self.failedCheckOperatingSystemDiff.targetClassId == 11
        assert self.failedCheckOperatingSystemDiff.targetClassCode == 257
        assert self.failedCheckOperatingSystemDiff.description == "updated"

        assert self.failedCheckOperatingSystemDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckOperatingSystemDiff.update("not_a_dict") == False
        assert self.failedCheckOperatingSystemDiff.update({"readOnly": True}) == True
        assert self.failedCheckOperatingSystemDiff.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckOperatingSystemDiff.to_dict()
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
        assert data["checksum"] == self.failedCheckOperatingSystemDiff.checksum
        assert "checksum" not in self.failedCheckOperatingSystemDiff.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckOperatingSystemDiff(readOnly=False)
        assert target.from_dict(self.failedCheckOperatingSystemDiff.to_dict()) == True
        assert target == self.failedCheckOperatingSystemDiff

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckOperatingSystemDiff.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckOperatingSystemDiff.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckOperatingSystemDiff)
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
        assert self.failedCheckOperatingSystemDiff.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckOperatingSystemDiff.uuid == "restored-uuid"
        assert self.failedCheckOperatingSystemDiff.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckOperatingSystemDiff.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckOperatingSystemDiff.checksum
        assert self.failedCheckOperatingSystemDiff.restore_identity({}) == False
        assert self.failedCheckOperatingSystemDiff.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckOperatingSystemDiff.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckOperatingSystemDiff.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckOperatingSystemDiff.clone()
            assert clone.uuid != self.failedCheckOperatingSystemDiff.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckOperatingSystemDiff.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckOperatingSystemDiff = self.build_failedCheckOperatingSystemDiff(readOnly=True)
        assert lockedFailedCheckOperatingSystemDiff.unlock() == True
        assert lockedFailedCheckOperatingSystemDiff.instanceVersion == 2
        assert lockedFailedCheckOperatingSystemDiff.unlock() == False
        assert lockedFailedCheckOperatingSystemDiff.instanceVersion == 2
