"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemRefreshed import *

class Test_systemRefreshed_u(unittest.TestCase):
    """
        testing class of the SystemRefreshed

            attribute:
                systemRefreshed: class to test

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

    def build_systemRefreshed(self, readOnly: bool = False):
        return SystemRefreshed(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemRefreshed",
            event="system refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemRefreshed",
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
            self.systemRefreshed = self.build_systemRefreshed()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemRefreshed, SystemRefreshed)
        assert isinstance(self.systemRefreshed, SystemLifeCycleEvent)
        assert isinstance(self.systemRefreshed, SystemEvent)
        assert isinstance(self.systemRefreshed, ClassLifeCycleEvent)
        assert isinstance(self.systemRefreshed, ClassEvent)
        assert isinstance(self.systemRefreshed, Event)
        assert isinstance(self.systemRefreshed, MainClass)
        assert isinstance(self.systemRefreshed, Exception)

        assert self.systemRefreshed.id == 1
        assert self.systemRefreshed.targetSystemName == "office-computer"
        assert self.systemRefreshed.targetSystemMachine == "AMD64"
        assert self.systemRefreshed.targetSystemComponentCount == 4
        assert self.systemRefreshed.targetId == 42
        assert self.systemRefreshed.targetClassUuid == "test-target-uuid-1234"
        assert self.systemRefreshed.targetClassName == "TestTarget"
        assert self.systemRefreshed.targetClassId == 10
        assert self.systemRefreshed.targetClassCode == 256
        assert self.systemRefreshed.eventType == "systemRefreshed"
        assert self.systemRefreshed.event == "system refreshed"
        assert self.systemRefreshed.classType == "SystemRefreshed"
        assert self.systemRefreshed.className == "SystemRefreshed"
        assert self.systemRefreshed.isConform == True

    def test_creation(self):
        defaultSystemRefreshed = SystemRefreshed()
        assert defaultSystemRefreshed.id == 0
        assert defaultSystemRefreshed.readOnly == True
        assert defaultSystemRefreshed.targetSystemName == ""
        assert defaultSystemRefreshed.targetSystemMachine == ""
        assert defaultSystemRefreshed.targetSystemComponentCount == 0
        assert defaultSystemRefreshed.targetId == 0
        assert defaultSystemRefreshed.targetClassUuid == ""
        assert defaultSystemRefreshed.targetClassName == ""
        assert defaultSystemRefreshed.targetClassId == 0
        assert defaultSystemRefreshed.targetClassCode == 0
        assert defaultSystemRefreshed.eventType == "systemLifeCycleEvent"
        assert defaultSystemRefreshed.event == "system refreshed"
        assert defaultSystemRefreshed.eventCode == 0
        assert defaultSystemRefreshed.eventLevel == 0
        assert defaultSystemRefreshed.classType == "SystemRefreshed"
        assert defaultSystemRefreshed.className == "SystemRefreshed"
        assert defaultSystemRefreshed.isConform == True

        with self.assertRaises(SystemRefreshed):
            raise defaultSystemRefreshed
        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemRefreshed
        with self.assertRaises(SystemEvent):
            raise defaultSystemRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemRefreshed
        with self.assertRaises(ClassEvent):
            raise defaultSystemRefreshed
        with self.assertRaises(Event):
            raise defaultSystemRefreshed

        for attributeName, badValue in [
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
                SystemRefreshed(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemRefreshed.to_dict()
        createdSystemRefreshed = SystemRefreshed.__init_from_dict__(validDict)
        assert isinstance(createdSystemRefreshed, SystemRefreshed)
        assert createdSystemRefreshed == self.systemRefreshed
        assert createdSystemRefreshed.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemRefreshed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemRefreshed.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemRefreshed = SystemRefreshed.__init_from_json__(self.systemRefreshed.to_json())
        assert isinstance(createdSystemRefreshed, SystemRefreshed)
        assert createdSystemRefreshed == self.systemRefreshed

        with self.assertRaises(TypeError):
            SystemRefreshed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemRefreshed.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemRefreshed = SystemRefreshed.__init_from_bytes__(self.systemRefreshed.to_bytes())
        assert isinstance(createdSystemRefreshed, SystemRefreshed)
        assert createdSystemRefreshed == self.systemRefreshed

        with self.assertRaises(TypeError):
            SystemRefreshed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemRefreshed.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemRefreshed, attributeName, newValue)
            assert getattr(self.systemRefreshed, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemRefreshed, attributeName, badValue)
            assert getattr(self.systemRefreshed, attributeName) == newValue

            self.systemRefreshed.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemRefreshed, attributeName, newValue)
            self.systemRefreshed.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemRefreshed.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemRefreshed, attributeName)
            setattr(self.systemRefreshed, f"_{attributeName}", badValue)
            assert getattr(self.systemRefreshed, f"check_{attributeName}_conformity")() == False
            assert self.systemRefreshed.check_attributes_conformity() == False
            assert self.systemRefreshed.isConform == False
            assert str(self.systemRefreshed) == NOT_CONFORM_TEXT

            setattr(self.systemRefreshed, f"_{attributeName}", value)
            assert getattr(self.systemRefreshed, f"check_{attributeName}_conformity")() == True
            assert self.systemRefreshed.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemRefreshed.set_target_from_instance(source) == True
        assert self.systemRefreshed.targetId == 55
        assert self.systemRefreshed.targetClassUuid == source.uuid
        assert self.systemRefreshed.targetClassName == source.className
        assert self.systemRefreshed.targetClassId == 12
        assert self.systemRefreshed.targetClassCode == 0x120
        assert self.systemRefreshed.targetSystemName == source.systemName
        assert self.systemRefreshed.targetSystemMachine == source.systemMachine
        assert self.systemRefreshed.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemRefreshed.set_target_from_instance(badSource) == False
        assert self.systemRefreshed.targetId == 55

        source._systemName = 123
        assert self.systemRefreshed.set_target_from_instance(source) == False

        self.systemRefreshed.lock()
        assert self.systemRefreshed.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemRefreshed.set_target_from_system(source) == True
        assert self.systemRefreshed.targetId == 55
        assert self.systemRefreshed.targetClassUuid == source.uuid
        assert self.systemRefreshed.targetClassName == source.className
        assert self.systemRefreshed.targetClassId == 12
        assert self.systemRefreshed.targetClassCode == 0x120
        assert self.systemRefreshed.targetSystemName == source.systemName
        assert self.systemRefreshed.targetSystemMachine == source.systemMachine
        assert self.systemRefreshed.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemRefreshed.set_target_from_system(badSource) == False
        assert self.systemRefreshed.targetId == 55

        source._systemName = 123
        assert self.systemRefreshed.set_target_from_system(source) == False

        self.systemRefreshed.lock()
        assert self.systemRefreshed.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemRefreshed.update({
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
        assert self.systemRefreshed.targetSystemName == "new-computer"
        assert self.systemRefreshed.targetSystemMachine == "arm64"
        assert self.systemRefreshed.targetSystemComponentCount == 5
        assert self.systemRefreshed.targetId == 43
        assert self.systemRefreshed.targetClassUuid == "new-target-uuid"
        assert self.systemRefreshed.targetClassName == "NewTarget"
        assert self.systemRefreshed.targetClassId == 11
        assert self.systemRefreshed.targetClassCode == 257
        assert self.systemRefreshed.description == "updated"

        assert self.systemRefreshed.update({"unknownKey": 1}) == False
        assert self.systemRefreshed.update("not_a_dict") == False
        assert self.systemRefreshed.update({"readOnly": True}) == True
        assert self.systemRefreshed.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemRefreshed.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemRefreshed.checksum
        assert "checksum" not in self.systemRefreshed.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemRefreshed(readOnly=False)
        assert target.from_dict(self.systemRefreshed.to_dict()) == True
        assert target == self.systemRefreshed

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemRefreshed.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemRefreshed.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemRefreshed)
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
        assert self.systemRefreshed.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemRefreshed.uuid == "restored-uuid"
        assert self.systemRefreshed.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemRefreshed.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemRefreshed.checksum
        assert self.systemRefreshed.restore_identity({}) == False
        assert self.systemRefreshed.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemRefreshed.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemRefreshed.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemRefreshed.clone()
            assert clone.uuid != self.systemRefreshed.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemRefreshed.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemRefreshed = self.build_systemRefreshed(readOnly=True)
        assert lockedSystemRefreshed.unlock() == True
        assert lockedSystemRefreshed.instanceVersion == 2
        assert lockedSystemRefreshed.unlock() == False
        assert lockedSystemRefreshed.instanceVersion == 2
