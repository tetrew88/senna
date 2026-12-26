"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.incompatibleSystemComparison import *

class Test_incompatibleSystemComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleSystemComparison

            attribute:
                incompatibleSystemComparison: class to test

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

    def build_incompatibleSystemComparison(self, readOnly: bool = False):
        return IncompatibleSystemComparison(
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
            eventType="incompatibleSystemComparison",
            event="incompatible system comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleSystemComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleSystemComparison",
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
            self.incompatibleSystemComparison = self.build_incompatibleSystemComparison()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.incompatibleSystemComparison, IncompatibleSystemComparison)
        assert isinstance(self.incompatibleSystemComparison, SystemComparisonError)
        assert isinstance(self.incompatibleSystemComparison, SystemError)
        assert isinstance(self.incompatibleSystemComparison, SystemEvent)
        assert isinstance(self.incompatibleSystemComparison, ClassComparisonError)
        assert isinstance(self.incompatibleSystemComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleSystemComparison, ClassError)
        assert isinstance(self.incompatibleSystemComparison, ClassEvent)
        assert isinstance(self.incompatibleSystemComparison, Error)
        assert isinstance(self.incompatibleSystemComparison, Event)
        assert isinstance(self.incompatibleSystemComparison, MainClass)
        assert isinstance(self.incompatibleSystemComparison, Exception)

        assert self.incompatibleSystemComparison.id == 1
        assert self.incompatibleSystemComparison.comparedId == 50
        assert self.incompatibleSystemComparison.comparedClassUuid == "test-compared-uuid"
        assert self.incompatibleSystemComparison.comparedClassName == "TestCompared"
        assert self.incompatibleSystemComparison.comparedClassId == 14
        assert self.incompatibleSystemComparison.comparedClassCode == 320
        assert self.incompatibleSystemComparison.targetSystemName == "office-computer"
        assert self.incompatibleSystemComparison.targetSystemMachine == "AMD64"
        assert self.incompatibleSystemComparison.targetSystemComponentCount == 4
        assert self.incompatibleSystemComparison.targetId == 42
        assert self.incompatibleSystemComparison.targetClassUuid == "test-target-uuid-1234"
        assert self.incompatibleSystemComparison.targetClassName == "TestTarget"
        assert self.incompatibleSystemComparison.targetClassId == 10
        assert self.incompatibleSystemComparison.targetClassCode == 256
        assert self.incompatibleSystemComparison.eventType == "incompatibleSystemComparison"
        assert self.incompatibleSystemComparison.event == "incompatible system comparison"
        assert self.incompatibleSystemComparison.classType == "IncompatibleSystemComparison"
        assert self.incompatibleSystemComparison.className == "IncompatibleSystemComparison"
        assert self.incompatibleSystemComparison.isConform == True

    def test_creation(self):
        defaultIncompatibleSystemComparison = IncompatibleSystemComparison()
        assert defaultIncompatibleSystemComparison.id == 0
        assert defaultIncompatibleSystemComparison.readOnly == True
        assert defaultIncompatibleSystemComparison.comparedId == 0
        assert defaultIncompatibleSystemComparison.comparedClassUuid == ""
        assert defaultIncompatibleSystemComparison.comparedClassName == ""
        assert defaultIncompatibleSystemComparison.comparedClassId == 0
        assert defaultIncompatibleSystemComparison.comparedClassCode == 0
        assert defaultIncompatibleSystemComparison.targetSystemName == ""
        assert defaultIncompatibleSystemComparison.targetSystemMachine == ""
        assert defaultIncompatibleSystemComparison.targetSystemComponentCount == 0
        assert defaultIncompatibleSystemComparison.targetId == 0
        assert defaultIncompatibleSystemComparison.targetClassUuid == ""
        assert defaultIncompatibleSystemComparison.targetClassName == ""
        assert defaultIncompatibleSystemComparison.targetClassId == 0
        assert defaultIncompatibleSystemComparison.targetClassCode == 0
        assert defaultIncompatibleSystemComparison.eventType == "systemComparisonError"
        assert defaultIncompatibleSystemComparison.event == "incompatible system comparison"
        assert defaultIncompatibleSystemComparison.eventCode == 422
        assert defaultIncompatibleSystemComparison.eventLevel == 2
        assert defaultIncompatibleSystemComparison.classType == "IncompatibleSystemComparison"
        assert defaultIncompatibleSystemComparison.className == "IncompatibleSystemComparison"
        assert defaultIncompatibleSystemComparison.isConform == True

        with self.assertRaises(IncompatibleSystemComparison):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(SystemComparisonError):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(SystemError):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(SystemEvent):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(ClassComparisonError):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(ClassComparisonEvent):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(ClassError):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(ClassEvent):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(Error):
            raise defaultIncompatibleSystemComparison
        with self.assertRaises(Event):
            raise defaultIncompatibleSystemComparison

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
                IncompatibleSystemComparison(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.incompatibleSystemComparison.to_dict()
        createdIncompatibleSystemComparison = IncompatibleSystemComparison.__init_from_dict__(validDict)
        assert isinstance(createdIncompatibleSystemComparison, IncompatibleSystemComparison)
        assert createdIncompatibleSystemComparison == self.incompatibleSystemComparison
        assert createdIncompatibleSystemComparison.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            IncompatibleSystemComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemComparison.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdIncompatibleSystemComparison = IncompatibleSystemComparison.__init_from_json__(self.incompatibleSystemComparison.to_json())
        assert isinstance(createdIncompatibleSystemComparison, IncompatibleSystemComparison)
        assert createdIncompatibleSystemComparison == self.incompatibleSystemComparison

        with self.assertRaises(TypeError):
            IncompatibleSystemComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemComparison.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdIncompatibleSystemComparison = IncompatibleSystemComparison.__init_from_bytes__(self.incompatibleSystemComparison.to_bytes())
        assert isinstance(createdIncompatibleSystemComparison, IncompatibleSystemComparison)
        assert createdIncompatibleSystemComparison == self.incompatibleSystemComparison

        with self.assertRaises(TypeError):
            IncompatibleSystemComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemComparison.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.incompatibleSystemComparison, attributeName, newValue)
            assert getattr(self.incompatibleSystemComparison, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleSystemComparison, attributeName, badValue)
            assert getattr(self.incompatibleSystemComparison, attributeName) == newValue

            self.incompatibleSystemComparison.lock()
            with self.assertRaises(PermissionError):
                setattr(self.incompatibleSystemComparison, attributeName, newValue)
            self.incompatibleSystemComparison.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.incompatibleSystemComparison.check_attributes_conformity() == True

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
            value = getattr(self.incompatibleSystemComparison, attributeName)
            setattr(self.incompatibleSystemComparison, f"_{attributeName}", badValue)
            assert getattr(self.incompatibleSystemComparison, f"check_{attributeName}_conformity")() == False
            assert self.incompatibleSystemComparison.check_attributes_conformity() == False
            assert self.incompatibleSystemComparison.isConform == False
            assert str(self.incompatibleSystemComparison) == NOT_CONFORM_TEXT

            setattr(self.incompatibleSystemComparison, f"_{attributeName}", value)
            assert getattr(self.incompatibleSystemComparison, f"check_{attributeName}_conformity")() == True
            assert self.incompatibleSystemComparison.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.incompatibleSystemComparison.set_target_from_instance(source) == True
        assert self.incompatibleSystemComparison.targetId == 55
        assert self.incompatibleSystemComparison.targetClassUuid == source.uuid
        assert self.incompatibleSystemComparison.targetClassName == source.className
        assert self.incompatibleSystemComparison.targetClassId == 12
        assert self.incompatibleSystemComparison.targetClassCode == 0x120
        assert self.incompatibleSystemComparison.targetSystemName == source.systemName
        assert self.incompatibleSystemComparison.targetSystemMachine == source.systemMachine
        assert self.incompatibleSystemComparison.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.incompatibleSystemComparison.set_target_from_instance(badSource) == False
        assert self.incompatibleSystemComparison.targetId == 55

        source._systemName = 123
        assert self.incompatibleSystemComparison.set_target_from_instance(source) == False

        self.incompatibleSystemComparison.lock()
        assert self.incompatibleSystemComparison.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.incompatibleSystemComparison.set_target_from_system(source) == True
        assert self.incompatibleSystemComparison.targetId == 55
        assert self.incompatibleSystemComparison.targetClassUuid == source.uuid
        assert self.incompatibleSystemComparison.targetClassName == source.className
        assert self.incompatibleSystemComparison.targetClassId == 12
        assert self.incompatibleSystemComparison.targetClassCode == 0x120
        assert self.incompatibleSystemComparison.targetSystemName == source.systemName
        assert self.incompatibleSystemComparison.targetSystemMachine == source.systemMachine
        assert self.incompatibleSystemComparison.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.incompatibleSystemComparison.set_target_from_system(badSource) == False
        assert self.incompatibleSystemComparison.targetId == 55

        source._systemName = 123
        assert self.incompatibleSystemComparison.set_target_from_system(source) == False

        self.incompatibleSystemComparison.lock()
        assert self.incompatibleSystemComparison.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.incompatibleSystemComparison.update({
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
        assert self.incompatibleSystemComparison.comparedId == 51
        assert self.incompatibleSystemComparison.comparedClassUuid == "new-compared-uuid"
        assert self.incompatibleSystemComparison.comparedClassName == "NewCompared"
        assert self.incompatibleSystemComparison.comparedClassId == 15
        assert self.incompatibleSystemComparison.comparedClassCode == 321
        assert self.incompatibleSystemComparison.targetSystemName == "new-computer"
        assert self.incompatibleSystemComparison.targetSystemMachine == "arm64"
        assert self.incompatibleSystemComparison.targetSystemComponentCount == 5
        assert self.incompatibleSystemComparison.targetId == 43
        assert self.incompatibleSystemComparison.targetClassUuid == "new-target-uuid"
        assert self.incompatibleSystemComparison.targetClassName == "NewTarget"
        assert self.incompatibleSystemComparison.targetClassId == 11
        assert self.incompatibleSystemComparison.targetClassCode == 257
        assert self.incompatibleSystemComparison.description == "updated"

        assert self.incompatibleSystemComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleSystemComparison.update("not_a_dict") == False
        assert self.incompatibleSystemComparison.update({"readOnly": True}) == True
        assert self.incompatibleSystemComparison.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.incompatibleSystemComparison.to_dict()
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
        assert data["checksum"] == self.incompatibleSystemComparison.checksum
        assert "checksum" not in self.incompatibleSystemComparison.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = IncompatibleSystemComparison(readOnly=False)
        assert target.from_dict(self.incompatibleSystemComparison.to_dict()) == True
        assert target == self.incompatibleSystemComparison

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.incompatibleSystemComparison.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.incompatibleSystemComparison.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.incompatibleSystemComparison)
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
        assert self.incompatibleSystemComparison.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.incompatibleSystemComparison.uuid == "restored-uuid"
        assert self.incompatibleSystemComparison.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.incompatibleSystemComparison.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.incompatibleSystemComparison.checksum
        assert self.incompatibleSystemComparison.restore_identity({}) == False
        assert self.incompatibleSystemComparison.checksum == checksum

        with self.assertRaises(TypeError):
            self.incompatibleSystemComparison.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.incompatibleSystemComparison.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.incompatibleSystemComparison.clone()
            assert clone.uuid != self.incompatibleSystemComparison.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.incompatibleSystemComparison.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedIncompatibleSystemComparison = self.build_incompatibleSystemComparison(readOnly=True)
        assert lockedIncompatibleSystemComparison.unlock() == True
        assert lockedIncompatibleSystemComparison.instanceVersion == 2
        assert lockedIncompatibleSystemComparison.unlock() == False
        assert lockedIncompatibleSystemComparison.instanceVersion == 2
