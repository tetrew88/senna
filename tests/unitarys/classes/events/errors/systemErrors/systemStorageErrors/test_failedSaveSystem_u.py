"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedSaveSystem import *

class Test_failedSaveSystem_u(unittest.TestCase):
    """
        testing class of the FailedSaveSystem

            attribute:
                failedSaveSystem: class to test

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

    def build_failedSaveSystem(self, readOnly: bool = False):
        return FailedSaveSystem(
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
            eventType="failedSaveSystem",
            event="failed save system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveSystem",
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
            self.failedSaveSystem = self.build_failedSaveSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSaveSystem, FailedSaveSystem)
        assert isinstance(self.failedSaveSystem, SystemStorageError)
        assert isinstance(self.failedSaveSystem, SystemError)
        assert isinstance(self.failedSaveSystem, SystemEvent)
        assert isinstance(self.failedSaveSystem, ClassStorageError)
        assert isinstance(self.failedSaveSystem, ClassStorageEvent)
        assert isinstance(self.failedSaveSystem, ClassError)
        assert isinstance(self.failedSaveSystem, ClassEvent)
        assert isinstance(self.failedSaveSystem, Error)
        assert isinstance(self.failedSaveSystem, Event)
        assert isinstance(self.failedSaveSystem, MainClass)
        assert isinstance(self.failedSaveSystem, Exception)

        assert self.failedSaveSystem.id == 1
        assert self.failedSaveSystem.storageName == "test storage"
        assert self.failedSaveSystem.storageAction == "saved"
        assert self.failedSaveSystem.targetSystemName == "office-computer"
        assert self.failedSaveSystem.targetSystemMachine == "AMD64"
        assert self.failedSaveSystem.targetSystemComponentCount == 4
        assert self.failedSaveSystem.targetId == 42
        assert self.failedSaveSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSaveSystem.targetClassName == "TestTarget"
        assert self.failedSaveSystem.targetClassId == 10
        assert self.failedSaveSystem.targetClassCode == 256
        assert self.failedSaveSystem.eventType == "failedSaveSystem"
        assert self.failedSaveSystem.event == "failed save system"
        assert self.failedSaveSystem.classType == "FailedSaveSystem"
        assert self.failedSaveSystem.className == "FailedSaveSystem"
        assert self.failedSaveSystem.isConform == True

    def test_creation(self):
        defaultFailedSaveSystem = FailedSaveSystem()
        assert defaultFailedSaveSystem.id == 0
        assert defaultFailedSaveSystem.readOnly == True
        assert defaultFailedSaveSystem.storageName == ""
        assert defaultFailedSaveSystem.storageAction == "save"
        assert defaultFailedSaveSystem.targetSystemName == ""
        assert defaultFailedSaveSystem.targetSystemMachine == ""
        assert defaultFailedSaveSystem.targetSystemComponentCount == 0
        assert defaultFailedSaveSystem.targetId == 0
        assert defaultFailedSaveSystem.targetClassUuid == ""
        assert defaultFailedSaveSystem.targetClassName == ""
        assert defaultFailedSaveSystem.targetClassId == 0
        assert defaultFailedSaveSystem.targetClassCode == 0
        assert defaultFailedSaveSystem.eventType == "systemStorageError"
        assert defaultFailedSaveSystem.event == "failed save system"
        assert defaultFailedSaveSystem.eventCode == 500
        assert defaultFailedSaveSystem.eventLevel == 2
        assert defaultFailedSaveSystem.classType == "FailedSaveSystem"
        assert defaultFailedSaveSystem.className == "FailedSaveSystem"
        assert defaultFailedSaveSystem.isConform == True

        with self.assertRaises(FailedSaveSystem):
            raise defaultFailedSaveSystem
        with self.assertRaises(SystemStorageError):
            raise defaultFailedSaveSystem
        with self.assertRaises(SystemError):
            raise defaultFailedSaveSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedSaveSystem
        with self.assertRaises(ClassStorageError):
            raise defaultFailedSaveSystem
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedSaveSystem
        with self.assertRaises(ClassError):
            raise defaultFailedSaveSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedSaveSystem
        with self.assertRaises(Error):
            raise defaultFailedSaveSystem
        with self.assertRaises(Event):
            raise defaultFailedSaveSystem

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
                FailedSaveSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSaveSystem.to_dict()
        createdFailedSaveSystem = FailedSaveSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedSaveSystem, FailedSaveSystem)
        assert createdFailedSaveSystem == self.failedSaveSystem
        assert createdFailedSaveSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSaveSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSaveSystem = FailedSaveSystem.__init_from_json__(self.failedSaveSystem.to_json())
        assert isinstance(createdFailedSaveSystem, FailedSaveSystem)
        assert createdFailedSaveSystem == self.failedSaveSystem

        with self.assertRaises(TypeError):
            FailedSaveSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSaveSystem = FailedSaveSystem.__init_from_bytes__(self.failedSaveSystem.to_bytes())
        assert isinstance(createdFailedSaveSystem, FailedSaveSystem)
        assert createdFailedSaveSystem == self.failedSaveSystem

        with self.assertRaises(TypeError):
            FailedSaveSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSaveSystem, attributeName, newValue)
            assert getattr(self.failedSaveSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveSystem, attributeName, badValue)
            assert getattr(self.failedSaveSystem, attributeName) == newValue

            self.failedSaveSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSaveSystem, attributeName, newValue)
            self.failedSaveSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSaveSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedSaveSystem, attributeName)
            setattr(self.failedSaveSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedSaveSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedSaveSystem.check_attributes_conformity() == False
            assert self.failedSaveSystem.isConform == False
            assert str(self.failedSaveSystem) == NOT_CONFORM_TEXT

            setattr(self.failedSaveSystem, f"_{attributeName}", value)
            assert getattr(self.failedSaveSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedSaveSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSaveSystem.set_target_from_instance(source) == True
        assert self.failedSaveSystem.targetId == 55
        assert self.failedSaveSystem.targetClassUuid == source.uuid
        assert self.failedSaveSystem.targetClassName == source.className
        assert self.failedSaveSystem.targetClassId == 12
        assert self.failedSaveSystem.targetClassCode == 0x120
        assert self.failedSaveSystem.targetSystemName == source.systemName
        assert self.failedSaveSystem.targetSystemMachine == source.systemMachine
        assert self.failedSaveSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedSaveSystem.set_target_from_instance(badSource) == False
        assert self.failedSaveSystem.targetId == 55

        source._systemName = 123
        assert self.failedSaveSystem.set_target_from_instance(source) == False

        self.failedSaveSystem.lock()
        assert self.failedSaveSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedSaveSystem.set_target_from_system(source) == True
        assert self.failedSaveSystem.targetId == 55
        assert self.failedSaveSystem.targetClassUuid == source.uuid
        assert self.failedSaveSystem.targetClassName == source.className
        assert self.failedSaveSystem.targetClassId == 12
        assert self.failedSaveSystem.targetClassCode == 0x120
        assert self.failedSaveSystem.targetSystemName == source.systemName
        assert self.failedSaveSystem.targetSystemMachine == source.systemMachine
        assert self.failedSaveSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedSaveSystem.set_target_from_system(badSource) == False
        assert self.failedSaveSystem.targetId == 55

        source._systemName = 123
        assert self.failedSaveSystem.set_target_from_system(source) == False

        self.failedSaveSystem.lock()
        assert self.failedSaveSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSaveSystem.update({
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
        assert self.failedSaveSystem.storageName == "new storage"
        assert self.failedSaveSystem.storageAction == "loaded"
        assert self.failedSaveSystem.targetSystemName == "new-computer"
        assert self.failedSaveSystem.targetSystemMachine == "arm64"
        assert self.failedSaveSystem.targetSystemComponentCount == 5
        assert self.failedSaveSystem.targetId == 43
        assert self.failedSaveSystem.targetClassUuid == "new-target-uuid"
        assert self.failedSaveSystem.targetClassName == "NewTarget"
        assert self.failedSaveSystem.targetClassId == 11
        assert self.failedSaveSystem.targetClassCode == 257
        assert self.failedSaveSystem.description == "updated"

        assert self.failedSaveSystem.update({"unknownKey": 1}) == False
        assert self.failedSaveSystem.update("not_a_dict") == False
        assert self.failedSaveSystem.update({"readOnly": True}) == True
        assert self.failedSaveSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSaveSystem.to_dict()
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
        assert data["checksum"] == self.failedSaveSystem.checksum
        assert "checksum" not in self.failedSaveSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSaveSystem(readOnly=False)
        assert target.from_dict(self.failedSaveSystem.to_dict()) == True
        assert target == self.failedSaveSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSaveSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSaveSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSaveSystem)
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
        assert self.failedSaveSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSaveSystem.uuid == "restored-uuid"
        assert self.failedSaveSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSaveSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSaveSystem.checksum
        assert self.failedSaveSystem.restore_identity({}) == False
        assert self.failedSaveSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSaveSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSaveSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSaveSystem.clone()
            assert clone.uuid != self.failedSaveSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSaveSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSaveSystem = self.build_failedSaveSystem(readOnly=True)
        assert lockedFailedSaveSystem.unlock() == True
        assert lockedFailedSaveSystem.instanceVersion == 2
        assert lockedFailedSaveSystem.unlock() == False
        assert lockedFailedSaveSystem.instanceVersion == 2
