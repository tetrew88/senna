"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemLoaded import *

class Test_systemLoaded_u(unittest.TestCase):
    """
        testing class of the SystemLoaded

            attribute:
                systemLoaded: class to test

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

    def build_systemLoaded(self, readOnly: bool = False):
        return SystemLoaded(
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
            eventType="systemLoaded",
            event="system loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLoaded",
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
            self.systemLoaded = self.build_systemLoaded()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemLoaded, SystemLoaded)
        assert isinstance(self.systemLoaded, SystemStorageEvent)
        assert isinstance(self.systemLoaded, SystemEvent)
        assert isinstance(self.systemLoaded, ClassStorageEvent)
        assert isinstance(self.systemLoaded, ClassEvent)
        assert isinstance(self.systemLoaded, Event)
        assert isinstance(self.systemLoaded, MainClass)
        assert isinstance(self.systemLoaded, Exception)

        assert self.systemLoaded.id == 1
        assert self.systemLoaded.storageName == "test storage"
        assert self.systemLoaded.storageAction == "saved"
        assert self.systemLoaded.targetSystemName == "office-computer"
        assert self.systemLoaded.targetSystemMachine == "AMD64"
        assert self.systemLoaded.targetSystemComponentCount == 4
        assert self.systemLoaded.targetId == 42
        assert self.systemLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.systemLoaded.targetClassName == "TestTarget"
        assert self.systemLoaded.targetClassId == 10
        assert self.systemLoaded.targetClassCode == 256
        assert self.systemLoaded.eventType == "systemLoaded"
        assert self.systemLoaded.event == "system loaded"
        assert self.systemLoaded.classType == "SystemLoaded"
        assert self.systemLoaded.className == "SystemLoaded"
        assert self.systemLoaded.isConform == True

    def test_creation(self):
        defaultSystemLoaded = SystemLoaded()
        assert defaultSystemLoaded.id == 0
        assert defaultSystemLoaded.readOnly == True
        assert defaultSystemLoaded.storageName == ""
        assert defaultSystemLoaded.storageAction == "load"
        assert defaultSystemLoaded.targetSystemName == ""
        assert defaultSystemLoaded.targetSystemMachine == ""
        assert defaultSystemLoaded.targetSystemComponentCount == 0
        assert defaultSystemLoaded.targetId == 0
        assert defaultSystemLoaded.targetClassUuid == ""
        assert defaultSystemLoaded.targetClassName == ""
        assert defaultSystemLoaded.targetClassId == 0
        assert defaultSystemLoaded.targetClassCode == 0
        assert defaultSystemLoaded.eventType == "systemStorageEvent"
        assert defaultSystemLoaded.event == "system loaded"
        assert defaultSystemLoaded.eventCode == 0
        assert defaultSystemLoaded.eventLevel == 0
        assert defaultSystemLoaded.classType == "SystemLoaded"
        assert defaultSystemLoaded.className == "SystemLoaded"
        assert defaultSystemLoaded.isConform == True

        with self.assertRaises(SystemLoaded):
            raise defaultSystemLoaded
        with self.assertRaises(SystemStorageEvent):
            raise defaultSystemLoaded
        with self.assertRaises(SystemEvent):
            raise defaultSystemLoaded
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemLoaded
        with self.assertRaises(ClassEvent):
            raise defaultSystemLoaded
        with self.assertRaises(Event):
            raise defaultSystemLoaded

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
                SystemLoaded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemLoaded.to_dict()
        createdSystemLoaded = SystemLoaded.__init_from_dict__(validDict)
        assert isinstance(createdSystemLoaded, SystemLoaded)
        assert createdSystemLoaded == self.systemLoaded
        assert createdSystemLoaded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemLoaded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemLoaded = SystemLoaded.__init_from_json__(self.systemLoaded.to_json())
        assert isinstance(createdSystemLoaded, SystemLoaded)
        assert createdSystemLoaded == self.systemLoaded

        with self.assertRaises(TypeError):
            SystemLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemLoaded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemLoaded = SystemLoaded.__init_from_bytes__(self.systemLoaded.to_bytes())
        assert isinstance(createdSystemLoaded, SystemLoaded)
        assert createdSystemLoaded == self.systemLoaded

        with self.assertRaises(TypeError):
            SystemLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemLoaded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemLoaded, attributeName, newValue)
            assert getattr(self.systemLoaded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemLoaded, attributeName, badValue)
            assert getattr(self.systemLoaded, attributeName) == newValue

            self.systemLoaded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemLoaded, attributeName, newValue)
            self.systemLoaded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemLoaded.check_attributes_conformity() == True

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
            value = getattr(self.systemLoaded, attributeName)
            setattr(self.systemLoaded, f"_{attributeName}", badValue)
            assert getattr(self.systemLoaded, f"check_{attributeName}_conformity")() == False
            assert self.systemLoaded.check_attributes_conformity() == False
            assert self.systemLoaded.isConform == False
            assert str(self.systemLoaded) == NOT_CONFORM_TEXT

            setattr(self.systemLoaded, f"_{attributeName}", value)
            assert getattr(self.systemLoaded, f"check_{attributeName}_conformity")() == True
            assert self.systemLoaded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemLoaded.set_target_from_instance(source) == True
        assert self.systemLoaded.targetId == 55
        assert self.systemLoaded.targetClassUuid == source.uuid
        assert self.systemLoaded.targetClassName == source.className
        assert self.systemLoaded.targetClassId == 12
        assert self.systemLoaded.targetClassCode == 0x120
        assert self.systemLoaded.targetSystemName == source.systemName
        assert self.systemLoaded.targetSystemMachine == source.systemMachine
        assert self.systemLoaded.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLoaded.set_target_from_instance(badSource) == False
        assert self.systemLoaded.targetId == 55

        source._systemName = 123
        assert self.systemLoaded.set_target_from_instance(source) == False

        self.systemLoaded.lock()
        assert self.systemLoaded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemLoaded.set_target_from_system(source) == True
        assert self.systemLoaded.targetId == 55
        assert self.systemLoaded.targetClassUuid == source.uuid
        assert self.systemLoaded.targetClassName == source.className
        assert self.systemLoaded.targetClassId == 12
        assert self.systemLoaded.targetClassCode == 0x120
        assert self.systemLoaded.targetSystemName == source.systemName
        assert self.systemLoaded.targetSystemMachine == source.systemMachine
        assert self.systemLoaded.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLoaded.set_target_from_system(badSource) == False
        assert self.systemLoaded.targetId == 55

        source._systemName = 123
        assert self.systemLoaded.set_target_from_system(source) == False

        self.systemLoaded.lock()
        assert self.systemLoaded.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemLoaded.update({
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
        assert self.systemLoaded.storageName == "new storage"
        assert self.systemLoaded.storageAction == "loaded"
        assert self.systemLoaded.targetSystemName == "new-computer"
        assert self.systemLoaded.targetSystemMachine == "arm64"
        assert self.systemLoaded.targetSystemComponentCount == 5
        assert self.systemLoaded.targetId == 43
        assert self.systemLoaded.targetClassUuid == "new-target-uuid"
        assert self.systemLoaded.targetClassName == "NewTarget"
        assert self.systemLoaded.targetClassId == 11
        assert self.systemLoaded.targetClassCode == 257
        assert self.systemLoaded.description == "updated"

        assert self.systemLoaded.update({"unknownKey": 1}) == False
        assert self.systemLoaded.update("not_a_dict") == False
        assert self.systemLoaded.update({"readOnly": True}) == True
        assert self.systemLoaded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemLoaded.to_dict()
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
        assert data["checksum"] == self.systemLoaded.checksum
        assert "checksum" not in self.systemLoaded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemLoaded(readOnly=False)
        assert target.from_dict(self.systemLoaded.to_dict()) == True
        assert target == self.systemLoaded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemLoaded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemLoaded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemLoaded)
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
        assert self.systemLoaded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemLoaded.uuid == "restored-uuid"
        assert self.systemLoaded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemLoaded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemLoaded.checksum
        assert self.systemLoaded.restore_identity({}) == False
        assert self.systemLoaded.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemLoaded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemLoaded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemLoaded.clone()
            assert clone.uuid != self.systemLoaded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemLoaded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemLoaded = self.build_systemLoaded(readOnly=True)
        assert lockedSystemLoaded.unlock() == True
        assert lockedSystemLoaded.instanceVersion == 2
        assert lockedSystemLoaded.unlock() == False
        assert lockedSystemLoaded.instanceVersion == 2
