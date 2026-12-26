"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemEquality import *

class Test_failedCheckSystemEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemEquality

            attribute:
                failedCheckSystemEquality: class to test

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

    def build_failedCheckSystemEquality(self, readOnly: bool = False):
        return FailedCheckSystemEquality(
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
            eventType="failedCheckSystemEquality",
            event="failed check system equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemEquality",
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
            self.failedCheckSystemEquality = self.build_failedCheckSystemEquality()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemEquality, FailedCheckSystemEquality)
        assert isinstance(self.failedCheckSystemEquality, SystemComparisonError)
        assert isinstance(self.failedCheckSystemEquality, SystemError)
        assert isinstance(self.failedCheckSystemEquality, SystemEvent)
        assert isinstance(self.failedCheckSystemEquality, ClassComparisonError)
        assert isinstance(self.failedCheckSystemEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckSystemEquality, ClassError)
        assert isinstance(self.failedCheckSystemEquality, ClassEvent)
        assert isinstance(self.failedCheckSystemEquality, Error)
        assert isinstance(self.failedCheckSystemEquality, Event)
        assert isinstance(self.failedCheckSystemEquality, MainClass)
        assert isinstance(self.failedCheckSystemEquality, Exception)

        assert self.failedCheckSystemEquality.id == 1
        assert self.failedCheckSystemEquality.comparedId == 50
        assert self.failedCheckSystemEquality.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckSystemEquality.comparedClassName == "TestCompared"
        assert self.failedCheckSystemEquality.comparedClassId == 14
        assert self.failedCheckSystemEquality.comparedClassCode == 320
        assert self.failedCheckSystemEquality.targetSystemName == "office-computer"
        assert self.failedCheckSystemEquality.targetSystemMachine == "AMD64"
        assert self.failedCheckSystemEquality.targetSystemComponentCount == 4
        assert self.failedCheckSystemEquality.targetId == 42
        assert self.failedCheckSystemEquality.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemEquality.targetClassName == "TestTarget"
        assert self.failedCheckSystemEquality.targetClassId == 10
        assert self.failedCheckSystemEquality.targetClassCode == 256
        assert self.failedCheckSystemEquality.eventType == "failedCheckSystemEquality"
        assert self.failedCheckSystemEquality.event == "failed check system equality"
        assert self.failedCheckSystemEquality.classType == "FailedCheckSystemEquality"
        assert self.failedCheckSystemEquality.className == "FailedCheckSystemEquality"
        assert self.failedCheckSystemEquality.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemEquality = FailedCheckSystemEquality()
        assert defaultFailedCheckSystemEquality.id == 0
        assert defaultFailedCheckSystemEquality.readOnly == True
        assert defaultFailedCheckSystemEquality.comparedId == 0
        assert defaultFailedCheckSystemEquality.comparedClassUuid == ""
        assert defaultFailedCheckSystemEquality.comparedClassName == ""
        assert defaultFailedCheckSystemEquality.comparedClassId == 0
        assert defaultFailedCheckSystemEquality.comparedClassCode == 0
        assert defaultFailedCheckSystemEquality.targetSystemName == ""
        assert defaultFailedCheckSystemEquality.targetSystemMachine == ""
        assert defaultFailedCheckSystemEquality.targetSystemComponentCount == 0
        assert defaultFailedCheckSystemEquality.targetId == 0
        assert defaultFailedCheckSystemEquality.targetClassUuid == ""
        assert defaultFailedCheckSystemEquality.targetClassName == ""
        assert defaultFailedCheckSystemEquality.targetClassId == 0
        assert defaultFailedCheckSystemEquality.targetClassCode == 0
        assert defaultFailedCheckSystemEquality.eventType == "systemComparisonError"
        assert defaultFailedCheckSystemEquality.event == "failed check system equality"
        assert defaultFailedCheckSystemEquality.eventCode == 500
        assert defaultFailedCheckSystemEquality.eventLevel == 2
        assert defaultFailedCheckSystemEquality.classType == "FailedCheckSystemEquality"
        assert defaultFailedCheckSystemEquality.className == "FailedCheckSystemEquality"
        assert defaultFailedCheckSystemEquality.isConform == True

        with self.assertRaises(FailedCheckSystemEquality):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(SystemComparisonError):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(SystemError):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(SystemEvent):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemEquality
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemEquality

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
                FailedCheckSystemEquality(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemEquality.to_dict()
        createdFailedCheckSystemEquality = FailedCheckSystemEquality.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemEquality, FailedCheckSystemEquality)
        assert createdFailedCheckSystemEquality == self.failedCheckSystemEquality
        assert createdFailedCheckSystemEquality.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemEquality.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemEquality = FailedCheckSystemEquality.__init_from_json__(self.failedCheckSystemEquality.to_json())
        assert isinstance(createdFailedCheckSystemEquality, FailedCheckSystemEquality)
        assert createdFailedCheckSystemEquality == self.failedCheckSystemEquality

        with self.assertRaises(TypeError):
            FailedCheckSystemEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemEquality.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemEquality = FailedCheckSystemEquality.__init_from_bytes__(self.failedCheckSystemEquality.to_bytes())
        assert isinstance(createdFailedCheckSystemEquality, FailedCheckSystemEquality)
        assert createdFailedCheckSystemEquality == self.failedCheckSystemEquality

        with self.assertRaises(TypeError):
            FailedCheckSystemEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemEquality.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckSystemEquality, attributeName, newValue)
            assert getattr(self.failedCheckSystemEquality, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemEquality, attributeName, badValue)
            assert getattr(self.failedCheckSystemEquality, attributeName) == newValue

            self.failedCheckSystemEquality.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemEquality, attributeName, newValue)
            self.failedCheckSystemEquality.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemEquality.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckSystemEquality, attributeName)
            setattr(self.failedCheckSystemEquality, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemEquality, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemEquality.check_attributes_conformity() == False
            assert self.failedCheckSystemEquality.isConform == False
            assert str(self.failedCheckSystemEquality) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemEquality, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemEquality, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemEquality.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemEquality.set_target_from_instance(source) == True
        assert self.failedCheckSystemEquality.targetId == 55
        assert self.failedCheckSystemEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemEquality.targetClassName == source.className
        assert self.failedCheckSystemEquality.targetClassId == 12
        assert self.failedCheckSystemEquality.targetClassCode == 0x120
        assert self.failedCheckSystemEquality.targetSystemName == source.systemName
        assert self.failedCheckSystemEquality.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemEquality.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCheckSystemEquality.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemEquality.targetId == 55

        source._systemName = 123
        assert self.failedCheckSystemEquality.set_target_from_instance(source) == False

        self.failedCheckSystemEquality.lock()
        assert self.failedCheckSystemEquality.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedCheckSystemEquality.set_target_from_system(source) == True
        assert self.failedCheckSystemEquality.targetId == 55
        assert self.failedCheckSystemEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemEquality.targetClassName == source.className
        assert self.failedCheckSystemEquality.targetClassId == 12
        assert self.failedCheckSystemEquality.targetClassCode == 0x120
        assert self.failedCheckSystemEquality.targetSystemName == source.systemName
        assert self.failedCheckSystemEquality.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemEquality.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCheckSystemEquality.set_target_from_system(badSource) == False
        assert self.failedCheckSystemEquality.targetId == 55

        source._systemName = 123
        assert self.failedCheckSystemEquality.set_target_from_system(source) == False

        self.failedCheckSystemEquality.lock()
        assert self.failedCheckSystemEquality.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemEquality.update({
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
        assert self.failedCheckSystemEquality.comparedId == 51
        assert self.failedCheckSystemEquality.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckSystemEquality.comparedClassName == "NewCompared"
        assert self.failedCheckSystemEquality.comparedClassId == 15
        assert self.failedCheckSystemEquality.comparedClassCode == 321
        assert self.failedCheckSystemEquality.targetSystemName == "new-computer"
        assert self.failedCheckSystemEquality.targetSystemMachine == "arm64"
        assert self.failedCheckSystemEquality.targetSystemComponentCount == 5
        assert self.failedCheckSystemEquality.targetId == 43
        assert self.failedCheckSystemEquality.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemEquality.targetClassName == "NewTarget"
        assert self.failedCheckSystemEquality.targetClassId == 11
        assert self.failedCheckSystemEquality.targetClassCode == 257
        assert self.failedCheckSystemEquality.description == "updated"

        assert self.failedCheckSystemEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemEquality.update("not_a_dict") == False
        assert self.failedCheckSystemEquality.update({"readOnly": True}) == True
        assert self.failedCheckSystemEquality.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemEquality.to_dict()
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
        assert data["checksum"] == self.failedCheckSystemEquality.checksum
        assert "checksum" not in self.failedCheckSystemEquality.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemEquality(readOnly=False)
        assert target.from_dict(self.failedCheckSystemEquality.to_dict()) == True
        assert target == self.failedCheckSystemEquality

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemEquality.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemEquality.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemEquality)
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
        assert self.failedCheckSystemEquality.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemEquality.uuid == "restored-uuid"
        assert self.failedCheckSystemEquality.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemEquality.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemEquality.checksum
        assert self.failedCheckSystemEquality.restore_identity({}) == False
        assert self.failedCheckSystemEquality.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemEquality.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemEquality.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemEquality.clone()
            assert clone.uuid != self.failedCheckSystemEquality.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemEquality.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemEquality = self.build_failedCheckSystemEquality(readOnly=True)
        assert lockedFailedCheckSystemEquality.unlock() == True
        assert lockedFailedCheckSystemEquality.instanceVersion == 2
        assert lockedFailedCheckSystemEquality.unlock() == False
        assert lockedFailedCheckSystemEquality.instanceVersion == 2
