"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveResetted import *

class Test_systemTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the SystemTimeToLiveResetted

            attribute:
                systemTimeToLiveResetted: class to test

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

    def build_systemTimeToLiveResetted(self, readOnly: bool = False):
        return SystemTimeToLiveResetted(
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
            eventType="systemTimeToLiveResetted",
            event="system time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTimeToLiveResetted",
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
            self.systemTimeToLiveResetted = self.build_systemTimeToLiveResetted()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemTimeToLiveResetted, SystemTimeToLiveResetted)
        assert isinstance(self.systemTimeToLiveResetted, SystemTimeToLiveUpdated)
        assert isinstance(self.systemTimeToLiveResetted, SystemLifeCycleEvent)
        assert isinstance(self.systemTimeToLiveResetted, SystemEvent)
        assert isinstance(self.systemTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.systemTimeToLiveResetted, ClassEvent)
        assert isinstance(self.systemTimeToLiveResetted, Event)
        assert isinstance(self.systemTimeToLiveResetted, MainClass)
        assert isinstance(self.systemTimeToLiveResetted, Exception)

        assert self.systemTimeToLiveResetted.id == 1
        assert self.systemTimeToLiveResetted.oldTimeToLive == 10
        assert self.systemTimeToLiveResetted.newTimeToLive == 30
        assert self.systemTimeToLiveResetted.targetSystemName == "office-computer"
        assert self.systemTimeToLiveResetted.targetSystemMachine == "AMD64"
        assert self.systemTimeToLiveResetted.targetSystemComponentCount == 4
        assert self.systemTimeToLiveResetted.targetId == 42
        assert self.systemTimeToLiveResetted.targetClassUuid == "test-target-uuid-1234"
        assert self.systemTimeToLiveResetted.targetClassName == "TestTarget"
        assert self.systemTimeToLiveResetted.targetClassId == 10
        assert self.systemTimeToLiveResetted.targetClassCode == 256
        assert self.systemTimeToLiveResetted.eventType == "systemTimeToLiveResetted"
        assert self.systemTimeToLiveResetted.event == "system time to live resetted"
        assert self.systemTimeToLiveResetted.classType == "SystemTimeToLiveResetted"
        assert self.systemTimeToLiveResetted.className == "SystemTimeToLiveResetted"
        assert self.systemTimeToLiveResetted.isConform == True

    def test_creation(self):
        defaultSystemTimeToLiveResetted = SystemTimeToLiveResetted()
        assert defaultSystemTimeToLiveResetted.id == 0
        assert defaultSystemTimeToLiveResetted.readOnly == True
        assert defaultSystemTimeToLiveResetted.oldTimeToLive == 0
        assert defaultSystemTimeToLiveResetted.newTimeToLive == 0
        assert defaultSystemTimeToLiveResetted.targetSystemName == ""
        assert defaultSystemTimeToLiveResetted.targetSystemMachine == ""
        assert defaultSystemTimeToLiveResetted.targetSystemComponentCount == 0
        assert defaultSystemTimeToLiveResetted.targetId == 0
        assert defaultSystemTimeToLiveResetted.targetClassUuid == ""
        assert defaultSystemTimeToLiveResetted.targetClassName == ""
        assert defaultSystemTimeToLiveResetted.targetClassId == 0
        assert defaultSystemTimeToLiveResetted.targetClassCode == 0
        assert defaultSystemTimeToLiveResetted.eventType == "systemLifeCycleEvent"
        assert defaultSystemTimeToLiveResetted.event == "system time to live resetted"
        assert defaultSystemTimeToLiveResetted.eventCode == 0
        assert defaultSystemTimeToLiveResetted.eventLevel == 0
        assert defaultSystemTimeToLiveResetted.classType == "SystemTimeToLiveResetted"
        assert defaultSystemTimeToLiveResetted.className == "SystemTimeToLiveResetted"
        assert defaultSystemTimeToLiveResetted.isConform == True

        with self.assertRaises(SystemTimeToLiveResetted):
            raise defaultSystemTimeToLiveResetted
        with self.assertRaises(SystemTimeToLiveUpdated):
            raise defaultSystemTimeToLiveResetted
        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemTimeToLiveResetted
        with self.assertRaises(SystemEvent):
            raise defaultSystemTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise defaultSystemTimeToLiveResetted
        with self.assertRaises(Event):
            raise defaultSystemTimeToLiveResetted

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
                SystemTimeToLiveResetted(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemTimeToLiveResetted.to_dict()
        createdSystemTimeToLiveResetted = SystemTimeToLiveResetted.__init_from_dict__(validDict)
        assert isinstance(createdSystemTimeToLiveResetted, SystemTimeToLiveResetted)
        assert createdSystemTimeToLiveResetted == self.systemTimeToLiveResetted
        assert createdSystemTimeToLiveResetted.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemTimeToLiveResetted.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemTimeToLiveResetted = SystemTimeToLiveResetted.__init_from_json__(self.systemTimeToLiveResetted.to_json())
        assert isinstance(createdSystemTimeToLiveResetted, SystemTimeToLiveResetted)
        assert createdSystemTimeToLiveResetted == self.systemTimeToLiveResetted

        with self.assertRaises(TypeError):
            SystemTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemTimeToLiveResetted.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemTimeToLiveResetted = SystemTimeToLiveResetted.__init_from_bytes__(self.systemTimeToLiveResetted.to_bytes())
        assert isinstance(createdSystemTimeToLiveResetted, SystemTimeToLiveResetted)
        assert createdSystemTimeToLiveResetted == self.systemTimeToLiveResetted

        with self.assertRaises(TypeError):
            SystemTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemTimeToLiveResetted.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemTimeToLiveResetted, attributeName, newValue)
            assert getattr(self.systemTimeToLiveResetted, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemTimeToLiveResetted, attributeName, badValue)
            assert getattr(self.systemTimeToLiveResetted, attributeName) == newValue

            self.systemTimeToLiveResetted.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemTimeToLiveResetted, attributeName, newValue)
            self.systemTimeToLiveResetted.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemTimeToLiveResetted.check_attributes_conformity() == True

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
            value = getattr(self.systemTimeToLiveResetted, attributeName)
            setattr(self.systemTimeToLiveResetted, f"_{attributeName}", badValue)
            assert getattr(self.systemTimeToLiveResetted, f"check_{attributeName}_conformity")() == False
            assert self.systemTimeToLiveResetted.check_attributes_conformity() == False
            assert self.systemTimeToLiveResetted.isConform == False
            assert str(self.systemTimeToLiveResetted) == NOT_CONFORM_TEXT

            setattr(self.systemTimeToLiveResetted, f"_{attributeName}", value)
            assert getattr(self.systemTimeToLiveResetted, f"check_{attributeName}_conformity")() == True
            assert self.systemTimeToLiveResetted.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.systemTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.systemTimeToLiveResetted.targetId == 55
        assert self.systemTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemTimeToLiveResetted.targetClassName == source.className
        assert self.systemTimeToLiveResetted.targetClassId == 12
        assert self.systemTimeToLiveResetted.targetClassCode == 0x120
        assert self.systemTimeToLiveResetted.targetSystemName == source.systemName
        assert self.systemTimeToLiveResetted.targetSystemMachine == source.systemMachine
        assert self.systemTimeToLiveResetted.targetSystemComponentCount == 1
        assert self.systemTimeToLiveResetted.oldTimeToLive == 90
        assert self.systemTimeToLiveResetted.newTimeToLive == 90

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTimeToLiveResetted.set_target_from_instance(badSource) == False
        assert self.systemTimeToLiveResetted.targetId == 55

        source._systemName = 123
        assert self.systemTimeToLiveResetted.set_target_from_instance(source) == False

        self.systemTimeToLiveResetted.lock()
        assert self.systemTimeToLiveResetted.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.systemTimeToLiveResetted.set_target_from_system(source) == True
        assert self.systemTimeToLiveResetted.targetId == 55
        assert self.systemTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemTimeToLiveResetted.targetClassName == source.className
        assert self.systemTimeToLiveResetted.targetClassId == 12
        assert self.systemTimeToLiveResetted.targetClassCode == 0x120
        assert self.systemTimeToLiveResetted.targetSystemName == source.systemName
        assert self.systemTimeToLiveResetted.targetSystemMachine == source.systemMachine
        assert self.systemTimeToLiveResetted.targetSystemComponentCount == 1
        assert self.systemTimeToLiveResetted.oldTimeToLive == 90
        assert self.systemTimeToLiveResetted.newTimeToLive == 90

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTimeToLiveResetted.set_target_from_system(badSource) == False
        assert self.systemTimeToLiveResetted.targetId == 55

        source._systemName = 123
        assert self.systemTimeToLiveResetted.set_target_from_system(source) == False

        self.systemTimeToLiveResetted.lock()
        assert self.systemTimeToLiveResetted.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemTimeToLiveResetted.update({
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
        assert self.systemTimeToLiveResetted.oldTimeToLive == 20
        assert self.systemTimeToLiveResetted.newTimeToLive == 40
        assert self.systemTimeToLiveResetted.targetSystemName == "new-computer"
        assert self.systemTimeToLiveResetted.targetSystemMachine == "arm64"
        assert self.systemTimeToLiveResetted.targetSystemComponentCount == 5
        assert self.systemTimeToLiveResetted.targetId == 43
        assert self.systemTimeToLiveResetted.targetClassUuid == "new-target-uuid"
        assert self.systemTimeToLiveResetted.targetClassName == "NewTarget"
        assert self.systemTimeToLiveResetted.targetClassId == 11
        assert self.systemTimeToLiveResetted.targetClassCode == 257
        assert self.systemTimeToLiveResetted.description == "updated"

        assert self.systemTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.systemTimeToLiveResetted.update("not_a_dict") == False
        assert self.systemTimeToLiveResetted.update({"readOnly": True}) == True
        assert self.systemTimeToLiveResetted.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemTimeToLiveResetted.to_dict()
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
        assert data["checksum"] == self.systemTimeToLiveResetted.checksum
        assert "checksum" not in self.systemTimeToLiveResetted.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemTimeToLiveResetted(readOnly=False)
        assert target.from_dict(self.systemTimeToLiveResetted.to_dict()) == True
        assert target == self.systemTimeToLiveResetted

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemTimeToLiveResetted.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemTimeToLiveResetted.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemTimeToLiveResetted)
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
        assert self.systemTimeToLiveResetted.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemTimeToLiveResetted.uuid == "restored-uuid"
        assert self.systemTimeToLiveResetted.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemTimeToLiveResetted.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemTimeToLiveResetted.checksum
        assert self.systemTimeToLiveResetted.restore_identity({}) == False
        assert self.systemTimeToLiveResetted.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemTimeToLiveResetted.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemTimeToLiveResetted.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemTimeToLiveResetted.clone()
            assert clone.uuid != self.systemTimeToLiveResetted.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemTimeToLiveResetted.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemTimeToLiveResetted = self.build_systemTimeToLiveResetted(readOnly=True)
        assert lockedSystemTimeToLiveResetted.unlock() == True
        assert lockedSystemTimeToLiveResetted.instanceVersion == 2
        assert lockedSystemTimeToLiveResetted.unlock() == False
        assert lockedSystemTimeToLiveResetted.instanceVersion == 2
