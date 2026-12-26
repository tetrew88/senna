"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemEqualityChecked import *

class Test_systemEqualityChecked_u(unittest.TestCase):
    """
        testing class of the SystemEqualityChecked

            attribute:
                systemEqualityChecked: class to test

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
                check_equality
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemEqualityChecked(self, readOnly: bool = False):
        return SystemEqualityChecked(
            id=1,
            isEqual=False,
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
            eventType="systemEqualityChecked",
            event="system equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemEqualityChecked",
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
            self.systemEqualityChecked = self.build_systemEqualityChecked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemEqualityChecked, SystemEqualityChecked)
        assert isinstance(self.systemEqualityChecked, SystemComparisonEvent)
        assert isinstance(self.systemEqualityChecked, SystemEvent)
        assert isinstance(self.systemEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.systemEqualityChecked, ClassEvent)
        assert isinstance(self.systemEqualityChecked, Event)
        assert isinstance(self.systemEqualityChecked, MainClass)
        assert isinstance(self.systemEqualityChecked, Exception)

        assert self.systemEqualityChecked.id == 1
        assert self.systemEqualityChecked.isEqual == False
        assert self.systemEqualityChecked.comparedId == 50
        assert self.systemEqualityChecked.comparedClassUuid == "test-compared-uuid"
        assert self.systemEqualityChecked.comparedClassName == "TestCompared"
        assert self.systemEqualityChecked.comparedClassId == 14
        assert self.systemEqualityChecked.comparedClassCode == 320
        assert self.systemEqualityChecked.targetSystemName == "office-computer"
        assert self.systemEqualityChecked.targetSystemMachine == "AMD64"
        assert self.systemEqualityChecked.targetSystemComponentCount == 4
        assert self.systemEqualityChecked.targetId == 42
        assert self.systemEqualityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemEqualityChecked.targetClassName == "TestTarget"
        assert self.systemEqualityChecked.targetClassId == 10
        assert self.systemEqualityChecked.targetClassCode == 256
        assert self.systemEqualityChecked.eventType == "systemEqualityChecked"
        assert self.systemEqualityChecked.event == "system equality checked"
        assert self.systemEqualityChecked.classType == "SystemEqualityChecked"
        assert self.systemEqualityChecked.className == "SystemEqualityChecked"
        assert self.systemEqualityChecked.isConform == True

    def test_creation(self):
        defaultSystemEqualityChecked = SystemEqualityChecked()
        assert defaultSystemEqualityChecked.id == 0
        assert defaultSystemEqualityChecked.readOnly == True
        assert defaultSystemEqualityChecked.isEqual == True
        assert defaultSystemEqualityChecked.comparedId == 0
        assert defaultSystemEqualityChecked.comparedClassUuid == ""
        assert defaultSystemEqualityChecked.comparedClassName == ""
        assert defaultSystemEqualityChecked.comparedClassId == 0
        assert defaultSystemEqualityChecked.comparedClassCode == 0
        assert defaultSystemEqualityChecked.targetSystemName == ""
        assert defaultSystemEqualityChecked.targetSystemMachine == ""
        assert defaultSystemEqualityChecked.targetSystemComponentCount == 0
        assert defaultSystemEqualityChecked.targetId == 0
        assert defaultSystemEqualityChecked.targetClassUuid == ""
        assert defaultSystemEqualityChecked.targetClassName == ""
        assert defaultSystemEqualityChecked.targetClassId == 0
        assert defaultSystemEqualityChecked.targetClassCode == 0
        assert defaultSystemEqualityChecked.eventType == "systemComparisonEvent"
        assert defaultSystemEqualityChecked.event == "system equality checked"
        assert defaultSystemEqualityChecked.eventCode == 0
        assert defaultSystemEqualityChecked.eventLevel == 0
        assert defaultSystemEqualityChecked.classType == "SystemEqualityChecked"
        assert defaultSystemEqualityChecked.className == "SystemEqualityChecked"
        assert defaultSystemEqualityChecked.isConform == True

        with self.assertRaises(SystemEqualityChecked):
            raise defaultSystemEqualityChecked
        with self.assertRaises(SystemComparisonEvent):
            raise defaultSystemEqualityChecked
        with self.assertRaises(SystemEvent):
            raise defaultSystemEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemEqualityChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemEqualityChecked
        with self.assertRaises(Event):
            raise defaultSystemEqualityChecked

        for attributeName, badValue in [
            ("isEqual", "bad_bool"),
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
                SystemEqualityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemEqualityChecked.to_dict()
        createdSystemEqualityChecked = SystemEqualityChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemEqualityChecked, SystemEqualityChecked)
        assert createdSystemEqualityChecked == self.systemEqualityChecked
        assert createdSystemEqualityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemEqualityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemEqualityChecked = SystemEqualityChecked.__init_from_json__(self.systemEqualityChecked.to_json())
        assert isinstance(createdSystemEqualityChecked, SystemEqualityChecked)
        assert createdSystemEqualityChecked == self.systemEqualityChecked

        with self.assertRaises(TypeError):
            SystemEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemEqualityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemEqualityChecked = SystemEqualityChecked.__init_from_bytes__(self.systemEqualityChecked.to_bytes())
        assert isinstance(createdSystemEqualityChecked, SystemEqualityChecked)
        assert createdSystemEqualityChecked == self.systemEqualityChecked

        with self.assertRaises(TypeError):
            SystemEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemEqualityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isEqual", True, "bad_bool"),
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
            setattr(self.systemEqualityChecked, attributeName, newValue)
            assert getattr(self.systemEqualityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemEqualityChecked, attributeName, badValue)
            assert getattr(self.systemEqualityChecked, attributeName) == newValue

            self.systemEqualityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemEqualityChecked, attributeName, newValue)
            self.systemEqualityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemEqualityChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isEqual", "bad_bool"),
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
            value = getattr(self.systemEqualityChecked, attributeName)
            setattr(self.systemEqualityChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemEqualityChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemEqualityChecked.check_attributes_conformity() == False
            assert self.systemEqualityChecked.isConform == False
            assert str(self.systemEqualityChecked) == NOT_CONFORM_TEXT

            setattr(self.systemEqualityChecked, f"_{attributeName}", value)
            assert getattr(self.systemEqualityChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemEqualityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemEqualityChecked.set_target_from_instance(source) == True
        assert self.systemEqualityChecked.targetId == 55
        assert self.systemEqualityChecked.targetClassUuid == source.uuid
        assert self.systemEqualityChecked.targetClassName == source.className
        assert self.systemEqualityChecked.targetClassId == 12
        assert self.systemEqualityChecked.targetClassCode == 0x120
        assert self.systemEqualityChecked.targetSystemName == source.systemName
        assert self.systemEqualityChecked.targetSystemMachine == source.systemMachine
        assert self.systemEqualityChecked.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemEqualityChecked.set_target_from_instance(badSource) == False
        assert self.systemEqualityChecked.targetId == 55

        source._systemName = 123
        assert self.systemEqualityChecked.set_target_from_instance(source) == False

        self.systemEqualityChecked.lock()
        assert self.systemEqualityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemEqualityChecked.set_target_from_system(source) == True
        assert self.systemEqualityChecked.targetId == 55
        assert self.systemEqualityChecked.targetClassUuid == source.uuid
        assert self.systemEqualityChecked.targetClassName == source.className
        assert self.systemEqualityChecked.targetClassId == 12
        assert self.systemEqualityChecked.targetClassCode == 0x120
        assert self.systemEqualityChecked.targetSystemName == source.systemName
        assert self.systemEqualityChecked.targetSystemMachine == source.systemMachine
        assert self.systemEqualityChecked.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemEqualityChecked.set_target_from_system(badSource) == False
        assert self.systemEqualityChecked.targetId == 55

        source._systemName = 123
        assert self.systemEqualityChecked.set_target_from_system(source) == False

        self.systemEqualityChecked.lock()
        assert self.systemEqualityChecked.set_target_from_system(self.build_source()) == False

    """compare methods tests"""
    def test_check_equality(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.systemEqualityChecked.check_equality(source, same) == True
        assert self.systemEqualityChecked.isEqual == True
        assert self.systemEqualityChecked.targetClassUuid == source.uuid
        assert self.systemEqualityChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.systemName = "other name"
        assert self.systemEqualityChecked.check_equality(source, other) == True
        assert self.systemEqualityChecked.isEqual == False
        assert self.systemEqualityChecked.comparedClassUuid == other.uuid

        assert self.systemEqualityChecked.check_equality(source, SystemComponent()) == False
        assert self.systemEqualityChecked.check_equality(SystemComponent(), source) == False

        other._systemName = 123
        assert self.systemEqualityChecked.check_equality(source, other) == False
        assert self.systemEqualityChecked.check_equality(other, source) == False

        self.systemEqualityChecked.lock()
        assert self.systemEqualityChecked.check_equality(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemEqualityChecked.update({
            "isEqual": True,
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
        assert self.systemEqualityChecked.isEqual == True
        assert self.systemEqualityChecked.comparedId == 51
        assert self.systemEqualityChecked.comparedClassUuid == "new-compared-uuid"
        assert self.systemEqualityChecked.comparedClassName == "NewCompared"
        assert self.systemEqualityChecked.comparedClassId == 15
        assert self.systemEqualityChecked.comparedClassCode == 321
        assert self.systemEqualityChecked.targetSystemName == "new-computer"
        assert self.systemEqualityChecked.targetSystemMachine == "arm64"
        assert self.systemEqualityChecked.targetSystemComponentCount == 5
        assert self.systemEqualityChecked.targetId == 43
        assert self.systemEqualityChecked.targetClassUuid == "new-target-uuid"
        assert self.systemEqualityChecked.targetClassName == "NewTarget"
        assert self.systemEqualityChecked.targetClassId == 11
        assert self.systemEqualityChecked.targetClassCode == 257
        assert self.systemEqualityChecked.description == "updated"

        assert self.systemEqualityChecked.update({"unknownKey": 1}) == False
        assert self.systemEqualityChecked.update("not_a_dict") == False
        assert self.systemEqualityChecked.update({"readOnly": True}) == True
        assert self.systemEqualityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemEqualityChecked.to_dict()
        assert data["isEqual"] == False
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
        assert data["checksum"] == self.systemEqualityChecked.checksum
        assert "checksum" not in self.systemEqualityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemEqualityChecked(readOnly=False)
        assert target.from_dict(self.systemEqualityChecked.to_dict()) == True
        assert target == self.systemEqualityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemEqualityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemEqualityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemEqualityChecked)
        assert "isEqual: False" in text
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
        assert self.systemEqualityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemEqualityChecked.uuid == "restored-uuid"
        assert self.systemEqualityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemEqualityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemEqualityChecked.checksum
        assert self.systemEqualityChecked.restore_identity({}) == False
        assert self.systemEqualityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemEqualityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemEqualityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemEqualityChecked.clone()
            assert clone.uuid != self.systemEqualityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemEqualityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemEqualityChecked = self.build_systemEqualityChecked(readOnly=True)
        assert lockedSystemEqualityChecked.unlock() == True
        assert lockedSystemEqualityChecked.instanceVersion == 2
        assert lockedSystemEqualityChecked.unlock() == False
        assert lockedSystemEqualityChecked.instanceVersion == 2
