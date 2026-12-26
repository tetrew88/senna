"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveUpdated import *

class Test_systemTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the SystemTimeToLiveUpdated

            attribute:
                systemTimeToLiveUpdated: class to test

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

    def build_systemTimeToLiveUpdated(self, readOnly: bool = False):
        return SystemTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemTimeToLiveUpdated",
            event="system time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTimeToLiveUpdated",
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
            self.systemTimeToLiveUpdated = self.build_systemTimeToLiveUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemTimeToLiveUpdated, SystemTimeToLiveUpdated)
        assert isinstance(self.systemTimeToLiveUpdated, SystemLifeCycleEvent)
        assert isinstance(self.systemTimeToLiveUpdated, SystemEvent)
        assert isinstance(self.systemTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.systemTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.systemTimeToLiveUpdated, Event)
        assert isinstance(self.systemTimeToLiveUpdated, MainClass)
        assert isinstance(self.systemTimeToLiveUpdated, Exception)

        assert self.systemTimeToLiveUpdated.id == 1
        assert self.systemTimeToLiveUpdated.oldTimeToLive == 10
        assert self.systemTimeToLiveUpdated.newTimeToLive == 30
        assert self.systemTimeToLiveUpdated.targetSystemName == "office-computer"
        assert self.systemTimeToLiveUpdated.targetSystemMachine == "AMD64"
        assert self.systemTimeToLiveUpdated.targetSystemComponentCount == 4
        assert self.systemTimeToLiveUpdated.targetId == 42
        assert self.systemTimeToLiveUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemTimeToLiveUpdated.targetClassName == "TestTarget"
        assert self.systemTimeToLiveUpdated.targetClassId == 10
        assert self.systemTimeToLiveUpdated.targetClassCode == 256
        assert self.systemTimeToLiveUpdated.eventType == "systemTimeToLiveUpdated"
        assert self.systemTimeToLiveUpdated.event == "system time to live updated"
        assert self.systemTimeToLiveUpdated.classType == "SystemTimeToLiveUpdated"
        assert self.systemTimeToLiveUpdated.className == "SystemTimeToLiveUpdated"
        assert self.systemTimeToLiveUpdated.isConform == True

    def test_creation(self):
        defaultSystemTimeToLiveUpdated = SystemTimeToLiveUpdated()
        assert defaultSystemTimeToLiveUpdated.id == 0
        assert defaultSystemTimeToLiveUpdated.readOnly == True
        assert defaultSystemTimeToLiveUpdated.oldTimeToLive == 0
        assert defaultSystemTimeToLiveUpdated.newTimeToLive == 0
        assert defaultSystemTimeToLiveUpdated.targetSystemName == ""
        assert defaultSystemTimeToLiveUpdated.targetSystemMachine == ""
        assert defaultSystemTimeToLiveUpdated.targetSystemComponentCount == 0
        assert defaultSystemTimeToLiveUpdated.targetId == 0
        assert defaultSystemTimeToLiveUpdated.targetClassUuid == ""
        assert defaultSystemTimeToLiveUpdated.targetClassName == ""
        assert defaultSystemTimeToLiveUpdated.targetClassId == 0
        assert defaultSystemTimeToLiveUpdated.targetClassCode == 0
        assert defaultSystemTimeToLiveUpdated.eventType == "systemLifeCycleEvent"
        assert defaultSystemTimeToLiveUpdated.event == "system time to live updated"
        assert defaultSystemTimeToLiveUpdated.eventCode == 0
        assert defaultSystemTimeToLiveUpdated.eventLevel == 0
        assert defaultSystemTimeToLiveUpdated.classType == "SystemTimeToLiveUpdated"
        assert defaultSystemTimeToLiveUpdated.className == "SystemTimeToLiveUpdated"
        assert defaultSystemTimeToLiveUpdated.isConform == True

        with self.assertRaises(SystemTimeToLiveUpdated):
            raise defaultSystemTimeToLiveUpdated
        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemTimeToLiveUpdated
        with self.assertRaises(SystemEvent):
            raise defaultSystemTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemTimeToLiveUpdated
        with self.assertRaises(Event):
            raise defaultSystemTimeToLiveUpdated

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
                SystemTimeToLiveUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemTimeToLiveUpdated.to_dict()
        createdSystemTimeToLiveUpdated = SystemTimeToLiveUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemTimeToLiveUpdated, SystemTimeToLiveUpdated)
        assert createdSystemTimeToLiveUpdated == self.systemTimeToLiveUpdated
        assert createdSystemTimeToLiveUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemTimeToLiveUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemTimeToLiveUpdated = SystemTimeToLiveUpdated.__init_from_json__(self.systemTimeToLiveUpdated.to_json())
        assert isinstance(createdSystemTimeToLiveUpdated, SystemTimeToLiveUpdated)
        assert createdSystemTimeToLiveUpdated == self.systemTimeToLiveUpdated

        with self.assertRaises(TypeError):
            SystemTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemTimeToLiveUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemTimeToLiveUpdated = SystemTimeToLiveUpdated.__init_from_bytes__(self.systemTimeToLiveUpdated.to_bytes())
        assert isinstance(createdSystemTimeToLiveUpdated, SystemTimeToLiveUpdated)
        assert createdSystemTimeToLiveUpdated == self.systemTimeToLiveUpdated

        with self.assertRaises(TypeError):
            SystemTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemTimeToLiveUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("oldTimeToLive", 20, "bad_int"),
            ("newTimeToLive", 40, "bad_int"),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemTimeToLiveUpdated, attributeName, newValue)
            assert getattr(self.systemTimeToLiveUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemTimeToLiveUpdated, attributeName, badValue)
            assert getattr(self.systemTimeToLiveUpdated, attributeName) == newValue

            self.systemTimeToLiveUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemTimeToLiveUpdated, attributeName, newValue)
            self.systemTimeToLiveUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemTimeToLiveUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemTimeToLiveUpdated, attributeName)
            setattr(self.systemTimeToLiveUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemTimeToLiveUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.systemTimeToLiveUpdated.isConform == False
            assert str(self.systemTimeToLiveUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemTimeToLiveUpdated, f"_{attributeName}", value)
            assert getattr(self.systemTimeToLiveUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemTimeToLiveUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.systemTimeToLiveUpdated.targetId == 55
        assert self.systemTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemTimeToLiveUpdated.targetClassName == source.className
        assert self.systemTimeToLiveUpdated.targetClassId == 12
        assert self.systemTimeToLiveUpdated.targetClassCode == 0x120
        assert self.systemTimeToLiveUpdated.targetSystemName == source.systemName
        assert self.systemTimeToLiveUpdated.targetSystemMachine == source.systemMachine
        assert self.systemTimeToLiveUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTimeToLiveUpdated.set_target_from_instance(badSource) == False
        assert self.systemTimeToLiveUpdated.targetId == 55

        source._systemName = 123
        assert self.systemTimeToLiveUpdated.set_target_from_instance(source) == False

        self.systemTimeToLiveUpdated.lock()
        assert self.systemTimeToLiveUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemTimeToLiveUpdated.set_target_from_system(source) == True
        assert self.systemTimeToLiveUpdated.targetId == 55
        assert self.systemTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemTimeToLiveUpdated.targetClassName == source.className
        assert self.systemTimeToLiveUpdated.targetClassId == 12
        assert self.systemTimeToLiveUpdated.targetClassCode == 0x120
        assert self.systemTimeToLiveUpdated.targetSystemName == source.systemName
        assert self.systemTimeToLiveUpdated.targetSystemMachine == source.systemMachine
        assert self.systemTimeToLiveUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTimeToLiveUpdated.set_target_from_system(badSource) == False
        assert self.systemTimeToLiveUpdated.targetId == 55

        source._systemName = 123
        assert self.systemTimeToLiveUpdated.set_target_from_system(source) == False

        self.systemTimeToLiveUpdated.lock()
        assert self.systemTimeToLiveUpdated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemTimeToLiveUpdated.update({
            "oldTimeToLive": 20,
            "newTimeToLive": 40,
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
        assert self.systemTimeToLiveUpdated.oldTimeToLive == 20
        assert self.systemTimeToLiveUpdated.newTimeToLive == 40
        assert self.systemTimeToLiveUpdated.targetSystemName == "new-computer"
        assert self.systemTimeToLiveUpdated.targetSystemMachine == "arm64"
        assert self.systemTimeToLiveUpdated.targetSystemComponentCount == 5
        assert self.systemTimeToLiveUpdated.targetId == 43
        assert self.systemTimeToLiveUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemTimeToLiveUpdated.targetClassName == "NewTarget"
        assert self.systemTimeToLiveUpdated.targetClassId == 11
        assert self.systemTimeToLiveUpdated.targetClassCode == 257
        assert self.systemTimeToLiveUpdated.description == "updated"

        assert self.systemTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.systemTimeToLiveUpdated.update("not_a_dict") == False
        assert self.systemTimeToLiveUpdated.update({"readOnly": True}) == True
        assert self.systemTimeToLiveUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemTimeToLiveUpdated.to_dict()
        assert data["oldTimeToLive"] == 10
        assert data["newTimeToLive"] == 30
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemTimeToLiveUpdated.checksum
        assert "checksum" not in self.systemTimeToLiveUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemTimeToLiveUpdated(readOnly=False)
        assert target.from_dict(self.systemTimeToLiveUpdated.to_dict()) == True
        assert target == self.systemTimeToLiveUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemTimeToLiveUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemTimeToLiveUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemTimeToLiveUpdated)
        assert "oldTimeToLive: 10" in text
        assert "newTimeToLive: 30" in text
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
        assert self.systemTimeToLiveUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemTimeToLiveUpdated.uuid == "restored-uuid"
        assert self.systemTimeToLiveUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemTimeToLiveUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemTimeToLiveUpdated.checksum
        assert self.systemTimeToLiveUpdated.restore_identity({}) == False
        assert self.systemTimeToLiveUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemTimeToLiveUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemTimeToLiveUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemTimeToLiveUpdated.clone()
            assert clone.uuid != self.systemTimeToLiveUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemTimeToLiveUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemTimeToLiveUpdated = self.build_systemTimeToLiveUpdated(readOnly=True)
        assert lockedSystemTimeToLiveUpdated.unlock() == True
        assert lockedSystemTimeToLiveUpdated.instanceVersion == 2
        assert lockedSystemTimeToLiveUpdated.unlock() == False
        assert lockedSystemTimeToLiveUpdated.instanceVersion == 2
