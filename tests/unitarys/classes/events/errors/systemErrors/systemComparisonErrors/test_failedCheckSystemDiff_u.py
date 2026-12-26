"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemDiff import *

class Test_failedCheckSystemDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemDiff

            attribute:
                failedCheckSystemDiff: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_system
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedCheckSystemDiff(self, readOnly: bool = False):
        return FailedCheckSystemDiff(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckSystemDiff",
            event="failed check system diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemDiff",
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
            self.failedCheckSystemDiff = self.build_failedCheckSystemDiff()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemDiff, FailedCheckSystemDiff)
        assert isinstance(self.failedCheckSystemDiff, SystemComparisonError)
        assert isinstance(self.failedCheckSystemDiff, SystemError)
        assert isinstance(self.failedCheckSystemDiff, SystemEvent)
        assert isinstance(self.failedCheckSystemDiff, ClassComparisonError)
        assert isinstance(self.failedCheckSystemDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckSystemDiff, ClassError)
        assert isinstance(self.failedCheckSystemDiff, ClassEvent)
        assert isinstance(self.failedCheckSystemDiff, Error)
        assert isinstance(self.failedCheckSystemDiff, Event)
        assert isinstance(self.failedCheckSystemDiff, MainClass)
        assert isinstance(self.failedCheckSystemDiff, Exception)

        assert self.failedCheckSystemDiff.id == 1
        assert self.failedCheckSystemDiff.comparedId == 50
        assert self.failedCheckSystemDiff.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckSystemDiff.comparedClassName == "TestCompared"
        assert self.failedCheckSystemDiff.comparedClassId == 14
        assert self.failedCheckSystemDiff.comparedClassCode == 320
        assert self.failedCheckSystemDiff.targetSystemName == "office-computer"
        assert self.failedCheckSystemDiff.targetSystemMachine == "AMD64"
        assert self.failedCheckSystemDiff.targetSystemComponentCount == 4
        assert self.failedCheckSystemDiff.targetId == 42
        assert self.failedCheckSystemDiff.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemDiff.targetClassName == "TestTarget"
        assert self.failedCheckSystemDiff.targetClassId == 10
        assert self.failedCheckSystemDiff.targetClassCode == 256
        assert self.failedCheckSystemDiff.eventType == "failedCheckSystemDiff"
        assert self.failedCheckSystemDiff.event == "failed check system diff"
        assert self.failedCheckSystemDiff.classType == "FailedCheckSystemDiff"
        assert self.failedCheckSystemDiff.className == "FailedCheckSystemDiff"
        assert self.failedCheckSystemDiff.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemDiff = FailedCheckSystemDiff()
        assert defaultFailedCheckSystemDiff.id == 0
        assert defaultFailedCheckSystemDiff.readOnly == True
        assert defaultFailedCheckSystemDiff.comparedId == 0
        assert defaultFailedCheckSystemDiff.comparedClassUuid == ""
        assert defaultFailedCheckSystemDiff.comparedClassName == ""
        assert defaultFailedCheckSystemDiff.comparedClassId == 0
        assert defaultFailedCheckSystemDiff.comparedClassCode == 0
        assert defaultFailedCheckSystemDiff.targetSystemName == ""
        assert defaultFailedCheckSystemDiff.targetSystemMachine == ""
        assert defaultFailedCheckSystemDiff.targetSystemComponentCount == 0
        assert defaultFailedCheckSystemDiff.targetId == 0
        assert defaultFailedCheckSystemDiff.targetClassUuid == ""
        assert defaultFailedCheckSystemDiff.targetClassName == ""
        assert defaultFailedCheckSystemDiff.targetClassId == 0
        assert defaultFailedCheckSystemDiff.targetClassCode == 0
        assert defaultFailedCheckSystemDiff.eventType == "systemComparisonError"
        assert defaultFailedCheckSystemDiff.event == "failed check system diff"
        assert defaultFailedCheckSystemDiff.eventCode == 500
        assert defaultFailedCheckSystemDiff.eventLevel == 2
        assert defaultFailedCheckSystemDiff.classType == "FailedCheckSystemDiff"
        assert defaultFailedCheckSystemDiff.className == "FailedCheckSystemDiff"
        assert defaultFailedCheckSystemDiff.isConform == True

        with self.assertRaises(FailedCheckSystemDiff):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(SystemComparisonError):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(SystemError):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(SystemEvent):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemDiff
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemDiff

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                FailedCheckSystemDiff(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemDiff.to_dict()
        createdFailedCheckSystemDiff = FailedCheckSystemDiff.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemDiff, FailedCheckSystemDiff)
        assert createdFailedCheckSystemDiff == self.failedCheckSystemDiff
        assert createdFailedCheckSystemDiff.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemDiff.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemDiff = FailedCheckSystemDiff.__init_from_json__(self.failedCheckSystemDiff.to_json())
        assert isinstance(createdFailedCheckSystemDiff, FailedCheckSystemDiff)
        assert createdFailedCheckSystemDiff == self.failedCheckSystemDiff

        with self.assertRaises(TypeError):
            FailedCheckSystemDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemDiff.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemDiff = FailedCheckSystemDiff.__init_from_bytes__(self.failedCheckSystemDiff.to_bytes())
        assert isinstance(createdFailedCheckSystemDiff, FailedCheckSystemDiff)
        assert createdFailedCheckSystemDiff == self.failedCheckSystemDiff

        with self.assertRaises(TypeError):
            FailedCheckSystemDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemDiff.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedCheckSystemDiff, attributeName, newValue)
            assert getattr(self.failedCheckSystemDiff, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemDiff, attributeName, badValue)
            assert getattr(self.failedCheckSystemDiff, attributeName) == newValue

            self.failedCheckSystemDiff.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemDiff, attributeName, newValue)
            self.failedCheckSystemDiff.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemDiff.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedCheckSystemDiff, attributeName)
            setattr(self.failedCheckSystemDiff, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemDiff, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemDiff.check_attributes_conformity() == False
            assert self.failedCheckSystemDiff.isConform == False
            assert str(self.failedCheckSystemDiff) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemDiff, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemDiff, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemDiff.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemDiff.set_target_from_instance(source) == True
        assert self.failedCheckSystemDiff.targetId == 55
        assert self.failedCheckSystemDiff.targetClassUuid == source.uuid
        assert self.failedCheckSystemDiff.targetClassName == source.className
        assert self.failedCheckSystemDiff.targetClassId == 12
        assert self.failedCheckSystemDiff.targetClassCode == 0x120
        assert self.failedCheckSystemDiff.targetSystemName == source.systemName
        assert self.failedCheckSystemDiff.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemDiff.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCheckSystemDiff.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemDiff.targetId == 55

        source._systemName = 123
        assert self.failedCheckSystemDiff.set_target_from_instance(source) == False

        self.failedCheckSystemDiff.lock()
        assert self.failedCheckSystemDiff.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedCheckSystemDiff.set_target_from_system(source) == True
        assert self.failedCheckSystemDiff.targetId == 55
        assert self.failedCheckSystemDiff.targetClassUuid == source.uuid
        assert self.failedCheckSystemDiff.targetClassName == source.className
        assert self.failedCheckSystemDiff.targetClassId == 12
        assert self.failedCheckSystemDiff.targetClassCode == 0x120
        assert self.failedCheckSystemDiff.targetSystemName == source.systemName
        assert self.failedCheckSystemDiff.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemDiff.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCheckSystemDiff.set_target_from_system(badSource) == False
        assert self.failedCheckSystemDiff.targetId == 55

        source._systemName = 123
        assert self.failedCheckSystemDiff.set_target_from_system(source) == False

        self.failedCheckSystemDiff.lock()
        assert self.failedCheckSystemDiff.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemDiff.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
            "targetSystemName": "new-computer",
            "targetSystemMachine": "arm64",
            "targetSystemComponentCount": 5,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.failedCheckSystemDiff.comparedId == 51
        assert self.failedCheckSystemDiff.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckSystemDiff.comparedClassName == "NewCompared"
        assert self.failedCheckSystemDiff.comparedClassId == 15
        assert self.failedCheckSystemDiff.comparedClassCode == 321
        assert self.failedCheckSystemDiff.targetSystemName == "new-computer"
        assert self.failedCheckSystemDiff.targetSystemMachine == "arm64"
        assert self.failedCheckSystemDiff.targetSystemComponentCount == 5
        assert self.failedCheckSystemDiff.targetId == 43
        assert self.failedCheckSystemDiff.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemDiff.targetClassName == "NewTarget"
        assert self.failedCheckSystemDiff.targetClassId == 11
        assert self.failedCheckSystemDiff.targetClassCode == 257
        assert self.failedCheckSystemDiff.description == "updated"

        assert self.failedCheckSystemDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemDiff.update("not_a_dict") == False
        assert self.failedCheckSystemDiff.update({"readOnly": True}) == True
        assert self.failedCheckSystemDiff.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemDiff.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedCheckSystemDiff.checksum
        assert "checksum" not in self.failedCheckSystemDiff.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemDiff(readOnly=False)
        assert target.from_dict(self.failedCheckSystemDiff.to_dict()) == True
        assert target == self.failedCheckSystemDiff

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemDiff.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemDiff.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemDiff)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
        assert "targetSystemName: office-computer" in text
        assert "targetSystemMachine: AMD64" in text
        assert "targetSystemComponentCount: 4" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.failedCheckSystemDiff.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemDiff.uuid == "restored-uuid"
        assert self.failedCheckSystemDiff.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemDiff.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemDiff.checksum
        assert self.failedCheckSystemDiff.restore_identity({}) == False
        assert self.failedCheckSystemDiff.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemDiff.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemDiff.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemDiff.clone()
            assert clone.uuid != self.failedCheckSystemDiff.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemDiff.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemDiff = self.build_failedCheckSystemDiff(readOnly=True)
        assert lockedFailedCheckSystemDiff.unlock() == True
        assert lockedFailedCheckSystemDiff.instanceVersion == 2
        assert lockedFailedCheckSystemDiff.unlock() == False
        assert lockedFailedCheckSystemDiff.instanceVersion == 2
