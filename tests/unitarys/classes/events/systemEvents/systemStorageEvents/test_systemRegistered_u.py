"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemRegistered import *

class Test_systemRegistered_u(unittest.TestCase):
    """
        testing class of the SystemRegistered

            attribute:
                systemRegistered: class to test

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

    def build_systemRegistered(self, readOnly: bool = False):
        return SystemRegistered(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemRegistered",
            event="system registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemRegistered",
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
            self.systemRegistered = self.build_systemRegistered()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemRegistered, SystemRegistered)
        assert isinstance(self.systemRegistered, SystemStorageEvent)
        assert isinstance(self.systemRegistered, SystemEvent)
        assert isinstance(self.systemRegistered, ClassStorageEvent)
        assert isinstance(self.systemRegistered, ClassEvent)
        assert isinstance(self.systemRegistered, Event)
        assert isinstance(self.systemRegistered, MainClass)
        assert isinstance(self.systemRegistered, Exception)

        assert self.systemRegistered.id == 1
        assert self.systemRegistered.storageName == "test storage"
        assert self.systemRegistered.storageAction == "saved"
        assert self.systemRegistered.targetSystemName == "office-computer"
        assert self.systemRegistered.targetSystemMachine == "AMD64"
        assert self.systemRegistered.targetSystemComponentCount == 4
        assert self.systemRegistered.targetId == 42
        assert self.systemRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.systemRegistered.targetClassName == "TestTarget"
        assert self.systemRegistered.targetClassId == 10
        assert self.systemRegistered.targetClassCode == 256
        assert self.systemRegistered.eventType == "systemRegistered"
        assert self.systemRegistered.event == "system registered"
        assert self.systemRegistered.classType == "SystemRegistered"
        assert self.systemRegistered.className == "SystemRegistered"
        assert self.systemRegistered.isConform == True

    def test_creation(self):
        defaultSystemRegistered = SystemRegistered()
        assert defaultSystemRegistered.id == 0
        assert defaultSystemRegistered.readOnly == True
        assert defaultSystemRegistered.storageName == ""
        assert defaultSystemRegistered.storageAction == "register"
        assert defaultSystemRegistered.targetSystemName == ""
        assert defaultSystemRegistered.targetSystemMachine == ""
        assert defaultSystemRegistered.targetSystemComponentCount == 0
        assert defaultSystemRegistered.targetId == 0
        assert defaultSystemRegistered.targetClassUuid == ""
        assert defaultSystemRegistered.targetClassName == ""
        assert defaultSystemRegistered.targetClassId == 0
        assert defaultSystemRegistered.targetClassCode == 0
        assert defaultSystemRegistered.eventType == "systemStorageEvent"
        assert defaultSystemRegistered.event == "system registered"
        assert defaultSystemRegistered.eventCode == 0
        assert defaultSystemRegistered.eventLevel == 0
        assert defaultSystemRegistered.classType == "SystemRegistered"
        assert defaultSystemRegistered.className == "SystemRegistered"
        assert defaultSystemRegistered.isConform == True

        with self.assertRaises(SystemRegistered):
            raise defaultSystemRegistered
        with self.assertRaises(SystemStorageEvent):
            raise defaultSystemRegistered
        with self.assertRaises(SystemEvent):
            raise defaultSystemRegistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemRegistered
        with self.assertRaises(ClassEvent):
            raise defaultSystemRegistered
        with self.assertRaises(Event):
            raise defaultSystemRegistered

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                SystemRegistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemRegistered.to_dict()
        createdSystemRegistered = SystemRegistered.__init_from_dict__(validDict)
        assert isinstance(createdSystemRegistered, SystemRegistered)
        assert createdSystemRegistered == self.systemRegistered
        assert createdSystemRegistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemRegistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemRegistered = SystemRegistered.__init_from_json__(self.systemRegistered.to_json())
        assert isinstance(createdSystemRegistered, SystemRegistered)
        assert createdSystemRegistered == self.systemRegistered

        with self.assertRaises(TypeError):
            SystemRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemRegistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemRegistered = SystemRegistered.__init_from_bytes__(self.systemRegistered.to_bytes())
        assert isinstance(createdSystemRegistered, SystemRegistered)
        assert createdSystemRegistered == self.systemRegistered

        with self.assertRaises(TypeError):
            SystemRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemRegistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemRegistered, attributeName, newValue)
            assert getattr(self.systemRegistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemRegistered, attributeName, badValue)
            assert getattr(self.systemRegistered, attributeName) == newValue

            self.systemRegistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemRegistered, attributeName, newValue)
            self.systemRegistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemRegistered.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemRegistered, attributeName)
            setattr(self.systemRegistered, f"_{attributeName}", badValue)
            assert getattr(self.systemRegistered, f"check_{attributeName}_conformity")() == False
            assert self.systemRegistered.check_attributes_conformity() == False
            assert self.systemRegistered.isConform == False
            assert str(self.systemRegistered) == NOT_CONFORM_TEXT

            setattr(self.systemRegistered, f"_{attributeName}", value)
            assert getattr(self.systemRegistered, f"check_{attributeName}_conformity")() == True
            assert self.systemRegistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemRegistered.set_target_from_instance(source) == True
        assert self.systemRegistered.targetId == 55
        assert self.systemRegistered.targetClassUuid == source.uuid
        assert self.systemRegistered.targetClassName == source.className
        assert self.systemRegistered.targetClassId == 12
        assert self.systemRegistered.targetClassCode == 0x120
        assert self.systemRegistered.targetSystemName == source.systemName
        assert self.systemRegistered.targetSystemMachine == source.systemMachine
        assert self.systemRegistered.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemRegistered.set_target_from_instance(badSource) == False
        assert self.systemRegistered.targetId == 55

        source._systemName = 123
        assert self.systemRegistered.set_target_from_instance(source) == False

        self.systemRegistered.lock()
        assert self.systemRegistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemRegistered.set_target_from_system(source) == True
        assert self.systemRegistered.targetId == 55
        assert self.systemRegistered.targetClassUuid == source.uuid
        assert self.systemRegistered.targetClassName == source.className
        assert self.systemRegistered.targetClassId == 12
        assert self.systemRegistered.targetClassCode == 0x120
        assert self.systemRegistered.targetSystemName == source.systemName
        assert self.systemRegistered.targetSystemMachine == source.systemMachine
        assert self.systemRegistered.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemRegistered.set_target_from_system(badSource) == False
        assert self.systemRegistered.targetId == 55

        source._systemName = 123
        assert self.systemRegistered.set_target_from_system(source) == False

        self.systemRegistered.lock()
        assert self.systemRegistered.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemRegistered.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.systemRegistered.storageName == "new storage"
        assert self.systemRegistered.storageAction == "loaded"
        assert self.systemRegistered.targetSystemName == "new-computer"
        assert self.systemRegistered.targetSystemMachine == "arm64"
        assert self.systemRegistered.targetSystemComponentCount == 5
        assert self.systemRegistered.targetId == 43
        assert self.systemRegistered.targetClassUuid == "new-target-uuid"
        assert self.systemRegistered.targetClassName == "NewTarget"
        assert self.systemRegistered.targetClassId == 11
        assert self.systemRegistered.targetClassCode == 257
        assert self.systemRegistered.description == "updated"

        assert self.systemRegistered.update({"unknownKey": 1}) == False
        assert self.systemRegistered.update("not_a_dict") == False
        assert self.systemRegistered.update({"readOnly": True}) == True
        assert self.systemRegistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemRegistered.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemRegistered.checksum
        assert "checksum" not in self.systemRegistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemRegistered(readOnly=False)
        assert target.from_dict(self.systemRegistered.to_dict()) == True
        assert target == self.systemRegistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemRegistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemRegistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemRegistered)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.systemRegistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemRegistered.uuid == "restored-uuid"
        assert self.systemRegistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemRegistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemRegistered.checksum
        assert self.systemRegistered.restore_identity({}) == False
        assert self.systemRegistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemRegistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemRegistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemRegistered.clone()
            assert clone.uuid != self.systemRegistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemRegistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemRegistered = self.build_systemRegistered(readOnly=True)
        assert lockedSystemRegistered.unlock() == True
        assert lockedSystemRegistered.instanceVersion == 2
        assert lockedSystemRegistered.unlock() == False
        assert lockedSystemRegistered.instanceVersion == 2
