"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemEquality import *

class Test_failedCheckOperatingSystemEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckOperatingSystemEquality

            attribute:
                failedCheckOperatingSystemEquality: class to test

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

    def build_failedCheckOperatingSystemEquality(self, readOnly: bool = False):
        return FailedCheckOperatingSystemEquality(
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
            eventType="failedCheckOperatingSystemEquality",
            event="failed check operating system equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckOperatingSystemEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckOperatingSystemEquality",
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
            self.failedCheckOperatingSystemEquality = self.build_failedCheckOperatingSystemEquality()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckOperatingSystemEquality, FailedCheckOperatingSystemEquality)
        assert isinstance(self.failedCheckOperatingSystemEquality, OperatingSystemComparisonError)
        assert isinstance(self.failedCheckOperatingSystemEquality, OperatingSystemError)
        assert isinstance(self.failedCheckOperatingSystemEquality, OperatingSystemEvent)
        assert isinstance(self.failedCheckOperatingSystemEquality, FailedCheckSystemComponentEquality)
        assert isinstance(self.failedCheckOperatingSystemEquality, SystemComponentComparisonError)
        assert isinstance(self.failedCheckOperatingSystemEquality, SystemComponentError)
        assert isinstance(self.failedCheckOperatingSystemEquality, SystemComponentEvent)
        assert isinstance(self.failedCheckOperatingSystemEquality, ClassComparisonError)
        assert isinstance(self.failedCheckOperatingSystemEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckOperatingSystemEquality, ClassError)
        assert isinstance(self.failedCheckOperatingSystemEquality, ClassEvent)
        assert isinstance(self.failedCheckOperatingSystemEquality, Error)
        assert isinstance(self.failedCheckOperatingSystemEquality, Event)
        assert isinstance(self.failedCheckOperatingSystemEquality, MainClass)
        assert isinstance(self.failedCheckOperatingSystemEquality, Exception)

        assert self.failedCheckOperatingSystemEquality.id == 1
        assert self.failedCheckOperatingSystemEquality.comparedId == 50
        assert self.failedCheckOperatingSystemEquality.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckOperatingSystemEquality.comparedClassName == "TestCompared"
        assert self.failedCheckOperatingSystemEquality.comparedClassId == 14
        assert self.failedCheckOperatingSystemEquality.comparedClassCode == 320
        assert self.failedCheckOperatingSystemEquality.targetOperatingSystemRelease == "11"
        assert self.failedCheckOperatingSystemEquality.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedCheckOperatingSystemEquality.targetComponentName == "test component"
        assert self.failedCheckOperatingSystemEquality.targetComponentType == "graphicCard"
        assert self.failedCheckOperatingSystemEquality.targetSystemId == 7
        assert self.failedCheckOperatingSystemEquality.targetId == 42
        assert self.failedCheckOperatingSystemEquality.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckOperatingSystemEquality.targetClassName == "TestTarget"
        assert self.failedCheckOperatingSystemEquality.targetClassId == 10
        assert self.failedCheckOperatingSystemEquality.targetClassCode == 256
        assert self.failedCheckOperatingSystemEquality.eventType == "failedCheckOperatingSystemEquality"
        assert self.failedCheckOperatingSystemEquality.event == "failed check operating system equality"
        assert self.failedCheckOperatingSystemEquality.classType == "FailedCheckOperatingSystemEquality"
        assert self.failedCheckOperatingSystemEquality.className == "FailedCheckOperatingSystemEquality"
        assert self.failedCheckOperatingSystemEquality.isConform == True

    def test_creation(self):
        defaultFailedCheckOperatingSystemEquality = FailedCheckOperatingSystemEquality()
        assert defaultFailedCheckOperatingSystemEquality.id == 0
        assert defaultFailedCheckOperatingSystemEquality.readOnly == True
        assert defaultFailedCheckOperatingSystemEquality.comparedId == 0
        assert defaultFailedCheckOperatingSystemEquality.comparedClassUuid == ""
        assert defaultFailedCheckOperatingSystemEquality.comparedClassName == ""
        assert defaultFailedCheckOperatingSystemEquality.comparedClassId == 0
        assert defaultFailedCheckOperatingSystemEquality.comparedClassCode == 0
        assert defaultFailedCheckOperatingSystemEquality.targetOperatingSystemRelease == ""
        assert defaultFailedCheckOperatingSystemEquality.targetOperatingSystemVersion == ""
        assert defaultFailedCheckOperatingSystemEquality.targetComponentName == ""
        assert defaultFailedCheckOperatingSystemEquality.targetComponentType == ""
        assert defaultFailedCheckOperatingSystemEquality.targetSystemId == 0
        assert defaultFailedCheckOperatingSystemEquality.targetId == 0
        assert defaultFailedCheckOperatingSystemEquality.targetClassUuid == ""
        assert defaultFailedCheckOperatingSystemEquality.targetClassName == ""
        assert defaultFailedCheckOperatingSystemEquality.targetClassId == 0
        assert defaultFailedCheckOperatingSystemEquality.targetClassCode == 0
        assert defaultFailedCheckOperatingSystemEquality.eventType == "operatingSystemComparisonError"
        assert defaultFailedCheckOperatingSystemEquality.event == "failed check operating system equality"
        assert defaultFailedCheckOperatingSystemEquality.eventCode == 500
        assert defaultFailedCheckOperatingSystemEquality.eventLevel == 2
        assert defaultFailedCheckOperatingSystemEquality.classType == "FailedCheckOperatingSystemEquality"
        assert defaultFailedCheckOperatingSystemEquality.className == "FailedCheckOperatingSystemEquality"
        assert defaultFailedCheckOperatingSystemEquality.isConform == True

        with self.assertRaises(FailedCheckOperatingSystemEquality):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(OperatingSystemComparisonError):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(FailedCheckSystemComponentEquality):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(ClassError):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(Error):
            raise defaultFailedCheckOperatingSystemEquality
        with self.assertRaises(Event):
            raise defaultFailedCheckOperatingSystemEquality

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
                FailedCheckOperatingSystemEquality(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckOperatingSystemEquality.to_dict()
        createdFailedCheckOperatingSystemEquality = FailedCheckOperatingSystemEquality.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckOperatingSystemEquality, FailedCheckOperatingSystemEquality)
        assert createdFailedCheckOperatingSystemEquality == self.failedCheckOperatingSystemEquality
        assert createdFailedCheckOperatingSystemEquality.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemEquality.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckOperatingSystemEquality = FailedCheckOperatingSystemEquality.__init_from_json__(self.failedCheckOperatingSystemEquality.to_json())
        assert isinstance(createdFailedCheckOperatingSystemEquality, FailedCheckOperatingSystemEquality)
        assert createdFailedCheckOperatingSystemEquality == self.failedCheckOperatingSystemEquality

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemEquality.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckOperatingSystemEquality = FailedCheckOperatingSystemEquality.__init_from_bytes__(self.failedCheckOperatingSystemEquality.to_bytes())
        assert isinstance(createdFailedCheckOperatingSystemEquality, FailedCheckOperatingSystemEquality)
        assert createdFailedCheckOperatingSystemEquality == self.failedCheckOperatingSystemEquality

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemEquality.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckOperatingSystemEquality, attributeName, newValue)
            assert getattr(self.failedCheckOperatingSystemEquality, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckOperatingSystemEquality, attributeName, badValue)
            assert getattr(self.failedCheckOperatingSystemEquality, attributeName) == newValue

            self.failedCheckOperatingSystemEquality.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckOperatingSystemEquality, attributeName, newValue)
            self.failedCheckOperatingSystemEquality.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckOperatingSystemEquality.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckOperatingSystemEquality, attributeName)
            setattr(self.failedCheckOperatingSystemEquality, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckOperatingSystemEquality, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckOperatingSystemEquality.check_attributes_conformity() == False
            assert self.failedCheckOperatingSystemEquality.isConform == False
            assert str(self.failedCheckOperatingSystemEquality) == NOT_CONFORM_TEXT

            setattr(self.failedCheckOperatingSystemEquality, f"_{attributeName}", value)
            assert getattr(self.failedCheckOperatingSystemEquality, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckOperatingSystemEquality.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemEquality.set_target_from_instance(source) == True
        assert self.failedCheckOperatingSystemEquality.targetId == 55
        assert self.failedCheckOperatingSystemEquality.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemEquality.targetClassName == source.className
        assert self.failedCheckOperatingSystemEquality.targetClassId == 12
        assert self.failedCheckOperatingSystemEquality.targetClassCode == 0x120
        assert self.failedCheckOperatingSystemEquality.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemEquality.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemEquality.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemEquality.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemEquality.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCheckOperatingSystemEquality.set_target_from_instance(badSource) == False
        assert self.failedCheckOperatingSystemEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckOperatingSystemEquality.set_target_from_instance(source) == False

        self.failedCheckOperatingSystemEquality.lock()
        assert self.failedCheckOperatingSystemEquality.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemEquality.set_target_from_component(source) == True
        assert self.failedCheckOperatingSystemEquality.targetId == 55
        assert self.failedCheckOperatingSystemEquality.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemEquality.targetClassName == source.className
        assert self.failedCheckOperatingSystemEquality.targetClassId == 12
        assert self.failedCheckOperatingSystemEquality.targetClassCode == 0x120
        assert self.failedCheckOperatingSystemEquality.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemEquality.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemEquality.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemEquality.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemEquality.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCheckOperatingSystemEquality.set_target_from_component(badSource) == False
        assert self.failedCheckOperatingSystemEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckOperatingSystemEquality.set_target_from_component(source) == False

        self.failedCheckOperatingSystemEquality.lock()
        assert self.failedCheckOperatingSystemEquality.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckOperatingSystemEquality.update({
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
        assert self.failedCheckOperatingSystemEquality.comparedId == 51
        assert self.failedCheckOperatingSystemEquality.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckOperatingSystemEquality.comparedClassName == "NewCompared"
        assert self.failedCheckOperatingSystemEquality.comparedClassId == 15
        assert self.failedCheckOperatingSystemEquality.comparedClassCode == 321
        assert self.failedCheckOperatingSystemEquality.targetOperatingSystemRelease == "12"
        assert self.failedCheckOperatingSystemEquality.targetOperatingSystemVersion == "12.0.1"
        assert self.failedCheckOperatingSystemEquality.targetComponentName == "new component"
        assert self.failedCheckOperatingSystemEquality.targetComponentType == "soundCard"
        assert self.failedCheckOperatingSystemEquality.targetSystemId == 8
        assert self.failedCheckOperatingSystemEquality.targetId == 43
        assert self.failedCheckOperatingSystemEquality.targetClassUuid == "new-target-uuid"
        assert self.failedCheckOperatingSystemEquality.targetClassName == "NewTarget"
        assert self.failedCheckOperatingSystemEquality.targetClassId == 11
        assert self.failedCheckOperatingSystemEquality.targetClassCode == 257
        assert self.failedCheckOperatingSystemEquality.description == "updated"

        assert self.failedCheckOperatingSystemEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckOperatingSystemEquality.update("not_a_dict") == False
        assert self.failedCheckOperatingSystemEquality.update({"readOnly": True}) == True
        assert self.failedCheckOperatingSystemEquality.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckOperatingSystemEquality.to_dict()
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
        assert data["checksum"] == self.failedCheckOperatingSystemEquality.checksum
        assert "checksum" not in self.failedCheckOperatingSystemEquality.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckOperatingSystemEquality(readOnly=False)
        assert target.from_dict(self.failedCheckOperatingSystemEquality.to_dict()) == True
        assert target == self.failedCheckOperatingSystemEquality

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckOperatingSystemEquality.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckOperatingSystemEquality.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckOperatingSystemEquality)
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
        assert self.failedCheckOperatingSystemEquality.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckOperatingSystemEquality.uuid == "restored-uuid"
        assert self.failedCheckOperatingSystemEquality.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckOperatingSystemEquality.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckOperatingSystemEquality.checksum
        assert self.failedCheckOperatingSystemEquality.restore_identity({}) == False
        assert self.failedCheckOperatingSystemEquality.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckOperatingSystemEquality.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckOperatingSystemEquality.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckOperatingSystemEquality.clone()
            assert clone.uuid != self.failedCheckOperatingSystemEquality.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckOperatingSystemEquality.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckOperatingSystemEquality = self.build_failedCheckOperatingSystemEquality(readOnly=True)
        assert lockedFailedCheckOperatingSystemEquality.unlock() == True
        assert lockedFailedCheckOperatingSystemEquality.instanceVersion == 2
        assert lockedFailedCheckOperatingSystemEquality.unlock() == False
        assert lockedFailedCheckOperatingSystemEquality.instanceVersion == 2
