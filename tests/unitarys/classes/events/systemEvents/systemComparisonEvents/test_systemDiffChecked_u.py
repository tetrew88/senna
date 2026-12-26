"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemDiffChecked import *

class Test_systemDiffChecked_u(unittest.TestCase):
    """
        testing class of the SystemDiffChecked

            attribute:
                systemDiffChecked: class to test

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
                compare_instances
                compare_instances_hides_the_addresses
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemDiffChecked(self, readOnly: bool = False):
        return SystemDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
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
            eventType="systemDiffChecked",
            event="system diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDiffChecked",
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
            self.systemDiffChecked = self.build_systemDiffChecked()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemDiffChecked, SystemDiffChecked)
        assert isinstance(self.systemDiffChecked, SystemComparisonEvent)
        assert isinstance(self.systemDiffChecked, SystemEvent)
        assert isinstance(self.systemDiffChecked, ClassComparisonEvent)
        assert isinstance(self.systemDiffChecked, ClassEvent)
        assert isinstance(self.systemDiffChecked, Event)
        assert isinstance(self.systemDiffChecked, MainClass)
        assert isinstance(self.systemDiffChecked, Exception)

        assert self.systemDiffChecked.id == 1
        assert self.systemDiffChecked.differences == {"description": {"old": "a", "new": "b"}}
        assert self.systemDiffChecked.isEqual == False
        assert self.systemDiffChecked.comparedId == 50
        assert self.systemDiffChecked.comparedClassUuid == "test-compared-uuid"
        assert self.systemDiffChecked.comparedClassName == "TestCompared"
        assert self.systemDiffChecked.comparedClassId == 14
        assert self.systemDiffChecked.comparedClassCode == 320
        assert self.systemDiffChecked.targetSystemName == "office-computer"
        assert self.systemDiffChecked.targetSystemMachine == "AMD64"
        assert self.systemDiffChecked.targetSystemComponentCount == 4
        assert self.systemDiffChecked.targetId == 42
        assert self.systemDiffChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemDiffChecked.targetClassName == "TestTarget"
        assert self.systemDiffChecked.targetClassId == 10
        assert self.systemDiffChecked.targetClassCode == 256
        assert self.systemDiffChecked.eventType == "systemDiffChecked"
        assert self.systemDiffChecked.event == "system diff checked"
        assert self.systemDiffChecked.classType == "SystemDiffChecked"
        assert self.systemDiffChecked.className == "SystemDiffChecked"
        assert self.systemDiffChecked.isConform == True

    def test_creation(self):
        defaultSystemDiffChecked = SystemDiffChecked()
        assert defaultSystemDiffChecked.id == 0
        assert defaultSystemDiffChecked.readOnly == True
        assert defaultSystemDiffChecked.differences == {}
        assert defaultSystemDiffChecked.isEqual == True
        assert defaultSystemDiffChecked.comparedId == 0
        assert defaultSystemDiffChecked.comparedClassUuid == ""
        assert defaultSystemDiffChecked.comparedClassName == ""
        assert defaultSystemDiffChecked.comparedClassId == 0
        assert defaultSystemDiffChecked.comparedClassCode == 0
        assert defaultSystemDiffChecked.targetSystemName == ""
        assert defaultSystemDiffChecked.targetSystemMachine == ""
        assert defaultSystemDiffChecked.targetSystemComponentCount == 0
        assert defaultSystemDiffChecked.targetId == 0
        assert defaultSystemDiffChecked.targetClassUuid == ""
        assert defaultSystemDiffChecked.targetClassName == ""
        assert defaultSystemDiffChecked.targetClassId == 0
        assert defaultSystemDiffChecked.targetClassCode == 0
        assert defaultSystemDiffChecked.eventType == "systemComparisonEvent"
        assert defaultSystemDiffChecked.event == "system diff checked"
        assert defaultSystemDiffChecked.eventCode == 0
        assert defaultSystemDiffChecked.eventLevel == 0
        assert defaultSystemDiffChecked.classType == "SystemDiffChecked"
        assert defaultSystemDiffChecked.className == "SystemDiffChecked"
        assert defaultSystemDiffChecked.isConform == True

        with self.assertRaises(SystemDiffChecked):
            raise defaultSystemDiffChecked
        with self.assertRaises(SystemComparisonEvent):
            raise defaultSystemDiffChecked
        with self.assertRaises(SystemEvent):
            raise defaultSystemDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemDiffChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemDiffChecked
        with self.assertRaises(Event):
            raise defaultSystemDiffChecked

        for attributeName, badValue in [
            ("differences", "bad_dict"),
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
                SystemDiffChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemDiffChecked.to_dict()
        createdSystemDiffChecked = SystemDiffChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemDiffChecked, SystemDiffChecked)
        assert createdSystemDiffChecked == self.systemDiffChecked
        assert createdSystemDiffChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemDiffChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemDiffChecked = SystemDiffChecked.__init_from_json__(self.systemDiffChecked.to_json())
        assert isinstance(createdSystemDiffChecked, SystemDiffChecked)
        assert createdSystemDiffChecked == self.systemDiffChecked

        with self.assertRaises(TypeError):
            SystemDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemDiffChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemDiffChecked = SystemDiffChecked.__init_from_bytes__(self.systemDiffChecked.to_bytes())
        assert isinstance(createdSystemDiffChecked, SystemDiffChecked)
        assert createdSystemDiffChecked == self.systemDiffChecked

        with self.assertRaises(TypeError):
            SystemDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemDiffChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("differences", {"tags": {"old": ["a"], "new": ["b"]}}, "bad_dict"),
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
            setattr(self.systemDiffChecked, attributeName, newValue)
            assert getattr(self.systemDiffChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemDiffChecked, attributeName, badValue)
            assert getattr(self.systemDiffChecked, attributeName) == newValue

            self.systemDiffChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemDiffChecked, attributeName, newValue)
            self.systemDiffChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemDiffChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("differences", "bad_dict"),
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
            value = getattr(self.systemDiffChecked, attributeName)
            setattr(self.systemDiffChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemDiffChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemDiffChecked.check_attributes_conformity() == False
            assert self.systemDiffChecked.isConform == False
            assert str(self.systemDiffChecked) == NOT_CONFORM_TEXT

            setattr(self.systemDiffChecked, f"_{attributeName}", value)
            assert getattr(self.systemDiffChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemDiffChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemDiffChecked.set_target_from_instance(source) == True
        assert self.systemDiffChecked.targetId == 55
        assert self.systemDiffChecked.targetClassUuid == source.uuid
        assert self.systemDiffChecked.targetClassName == source.className
        assert self.systemDiffChecked.targetClassId == 12
        assert self.systemDiffChecked.targetClassCode == 0x120
        assert self.systemDiffChecked.targetSystemName == source.systemName
        assert self.systemDiffChecked.targetSystemMachine == source.systemMachine
        assert self.systemDiffChecked.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemDiffChecked.set_target_from_instance(badSource) == False
        assert self.systemDiffChecked.targetId == 55

        source._systemName = 123
        assert self.systemDiffChecked.set_target_from_instance(source) == False

        self.systemDiffChecked.lock()
        assert self.systemDiffChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemDiffChecked.set_target_from_system(source) == True
        assert self.systemDiffChecked.targetId == 55
        assert self.systemDiffChecked.targetClassUuid == source.uuid
        assert self.systemDiffChecked.targetClassName == source.className
        assert self.systemDiffChecked.targetClassId == 12
        assert self.systemDiffChecked.targetClassCode == 0x120
        assert self.systemDiffChecked.targetSystemName == source.systemName
        assert self.systemDiffChecked.targetSystemMachine == source.systemMachine
        assert self.systemDiffChecked.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemDiffChecked.set_target_from_system(badSource) == False
        assert self.systemDiffChecked.targetId == 55

        source._systemName = 123
        assert self.systemDiffChecked.set_target_from_system(source) == False

        self.systemDiffChecked.lock()
        assert self.systemDiffChecked.set_target_from_system(self.build_source()) == False

    """compare methods tests"""
    def test_compare_instances(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.systemDiffChecked.compare_instances(source, same) == True
        assert self.systemDiffChecked.isEqual == True
        assert self.systemDiffChecked.differences == {}
        assert self.systemDiffChecked.targetClassUuid == source.uuid
        assert self.systemDiffChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.systemName = "other name"
        assert self.systemDiffChecked.compare_instances(source, other) == True
        assert self.systemDiffChecked.isEqual == False
        assert self.systemDiffChecked.comparedClassUuid == other.uuid
        assert self.systemDiffChecked.differences["systemName"] == {"old": source.systemName, "new": "other name"}

        assert self.systemDiffChecked.compare_instances(source, SystemComponent()) == False
        assert self.systemDiffChecked.compare_instances(SystemComponent(), source) == False

        other._systemName = 123
        assert self.systemDiffChecked.compare_instances(source, other) == False
        assert self.systemDiffChecked.compare_instances(other, source) == False

        self.systemDiffChecked.lock()
        assert self.systemDiffChecked.compare_instances(source, same) == False

    def test_compare_instances_hides_the_addresses(self):
        source = self.build_source()
        other = self.build_source()
        other.systemIp = "198.51.100.7"
        other.systemMacAddress = "02:00:00:aa:bb:01"
        assert self.systemDiffChecked.compare_instances(source, other) == True
        assert self.systemDiffChecked.differences["systemIp"] == {"old": BASIC_HIDDEN_VALUE, "new": BASIC_HIDDEN_VALUE}
        assert self.systemDiffChecked.differences["systemMacAddress"] == {"old": BASIC_HIDDEN_VALUE, "new": BASIC_HIDDEN_VALUE}
        assert "198.51.100.7" not in self.systemDiffChecked.to_json()

    """update methods tests"""
    def test_update(self):
        assert self.systemDiffChecked.update({
            "differences": {"tags": {"old": ["a"], "new": ["b"]}},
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
        assert self.systemDiffChecked.differences == {"tags": {"old": ["a"], "new": ["b"]}}
        assert self.systemDiffChecked.isEqual == True
        assert self.systemDiffChecked.comparedId == 51
        assert self.systemDiffChecked.comparedClassUuid == "new-compared-uuid"
        assert self.systemDiffChecked.comparedClassName == "NewCompared"
        assert self.systemDiffChecked.comparedClassId == 15
        assert self.systemDiffChecked.comparedClassCode == 321
        assert self.systemDiffChecked.targetSystemName == "new-computer"
        assert self.systemDiffChecked.targetSystemMachine == "arm64"
        assert self.systemDiffChecked.targetSystemComponentCount == 5
        assert self.systemDiffChecked.targetId == 43
        assert self.systemDiffChecked.targetClassUuid == "new-target-uuid"
        assert self.systemDiffChecked.targetClassName == "NewTarget"
        assert self.systemDiffChecked.targetClassId == 11
        assert self.systemDiffChecked.targetClassCode == 257
        assert self.systemDiffChecked.description == "updated"

        assert self.systemDiffChecked.update({"unknownKey": 1}) == False
        assert self.systemDiffChecked.update("not_a_dict") == False
        assert self.systemDiffChecked.update({"readOnly": True}) == True
        assert self.systemDiffChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemDiffChecked.to_dict()
        assert data["differences"] == {"description": {"old": "a", "new": "b"}}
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
        assert data["checksum"] == self.systemDiffChecked.checksum
        assert "checksum" not in self.systemDiffChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemDiffChecked(readOnly=False)
        assert target.from_dict(self.systemDiffChecked.to_dict()) == True
        assert target == self.systemDiffChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemDiffChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemDiffChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemDiffChecked)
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
        assert self.systemDiffChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemDiffChecked.uuid == "restored-uuid"
        assert self.systemDiffChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemDiffChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemDiffChecked.checksum
        assert self.systemDiffChecked.restore_identity({}) == False
        assert self.systemDiffChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemDiffChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemDiffChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemDiffChecked.clone()
            assert clone.uuid != self.systemDiffChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemDiffChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemDiffChecked = self.build_systemDiffChecked(readOnly=True)
        assert lockedSystemDiffChecked.unlock() == True
        assert lockedSystemDiffChecked.instanceVersion == 2
        assert lockedSystemDiffChecked.unlock() == False
        assert lockedSystemDiffChecked.instanceVersion == 2
