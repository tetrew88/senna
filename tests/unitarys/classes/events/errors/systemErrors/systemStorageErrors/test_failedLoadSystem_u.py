"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedLoadSystem import *

class Test_failedLoadSystem_u(unittest.TestCase):
    """
        testing class of the FailedLoadSystem

            attribute:
                failedLoadSystem: class to test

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

    def build_failedLoadSystem(self, readOnly: bool = False):
        return FailedLoadSystem(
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
            eventType="failedLoadSystem",
            event="failed load system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadSystem",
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
            self.failedLoadSystem = self.build_failedLoadSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLoadSystem, FailedLoadSystem)
        assert isinstance(self.failedLoadSystem, SystemStorageError)
        assert isinstance(self.failedLoadSystem, SystemError)
        assert isinstance(self.failedLoadSystem, SystemEvent)
        assert isinstance(self.failedLoadSystem, ClassStorageError)
        assert isinstance(self.failedLoadSystem, ClassStorageEvent)
        assert isinstance(self.failedLoadSystem, ClassError)
        assert isinstance(self.failedLoadSystem, ClassEvent)
        assert isinstance(self.failedLoadSystem, Error)
        assert isinstance(self.failedLoadSystem, Event)
        assert isinstance(self.failedLoadSystem, MainClass)
        assert isinstance(self.failedLoadSystem, Exception)

        assert self.failedLoadSystem.id == 1
        assert self.failedLoadSystem.storageName == "test storage"
        assert self.failedLoadSystem.storageAction == "saved"
        assert self.failedLoadSystem.targetSystemName == "office-computer"
        assert self.failedLoadSystem.targetSystemMachine == "AMD64"
        assert self.failedLoadSystem.targetSystemComponentCount == 4
        assert self.failedLoadSystem.targetId == 42
        assert self.failedLoadSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLoadSystem.targetClassName == "TestTarget"
        assert self.failedLoadSystem.targetClassId == 10
        assert self.failedLoadSystem.targetClassCode == 256
        assert self.failedLoadSystem.eventType == "failedLoadSystem"
        assert self.failedLoadSystem.event == "failed load system"
        assert self.failedLoadSystem.classType == "FailedLoadSystem"
        assert self.failedLoadSystem.className == "FailedLoadSystem"
        assert self.failedLoadSystem.isConform == True

    def test_creation(self):
        defaultFailedLoadSystem = FailedLoadSystem()
        assert defaultFailedLoadSystem.id == 0
        assert defaultFailedLoadSystem.readOnly == True
        assert defaultFailedLoadSystem.storageName == ""
        assert defaultFailedLoadSystem.storageAction == "load"
        assert defaultFailedLoadSystem.targetSystemName == ""
        assert defaultFailedLoadSystem.targetSystemMachine == ""
        assert defaultFailedLoadSystem.targetSystemComponentCount == 0
        assert defaultFailedLoadSystem.targetId == 0
        assert defaultFailedLoadSystem.targetClassUuid == ""
        assert defaultFailedLoadSystem.targetClassName == ""
        assert defaultFailedLoadSystem.targetClassId == 0
        assert defaultFailedLoadSystem.targetClassCode == 0
        assert defaultFailedLoadSystem.eventType == "systemStorageError"
        assert defaultFailedLoadSystem.event == "failed load system"
        assert defaultFailedLoadSystem.eventCode == 500
        assert defaultFailedLoadSystem.eventLevel == 2
        assert defaultFailedLoadSystem.classType == "FailedLoadSystem"
        assert defaultFailedLoadSystem.className == "FailedLoadSystem"
        assert defaultFailedLoadSystem.isConform == True

        with self.assertRaises(FailedLoadSystem):
            raise defaultFailedLoadSystem
        with self.assertRaises(SystemStorageError):
            raise defaultFailedLoadSystem
        with self.assertRaises(SystemError):
            raise defaultFailedLoadSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedLoadSystem
        with self.assertRaises(ClassStorageError):
            raise defaultFailedLoadSystem
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedLoadSystem
        with self.assertRaises(ClassError):
            raise defaultFailedLoadSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedLoadSystem
        with self.assertRaises(Error):
            raise defaultFailedLoadSystem
        with self.assertRaises(Event):
            raise defaultFailedLoadSystem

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
                FailedLoadSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLoadSystem.to_dict()
        createdFailedLoadSystem = FailedLoadSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedLoadSystem, FailedLoadSystem)
        assert createdFailedLoadSystem == self.failedLoadSystem
        assert createdFailedLoadSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLoadSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLoadSystem = FailedLoadSystem.__init_from_json__(self.failedLoadSystem.to_json())
        assert isinstance(createdFailedLoadSystem, FailedLoadSystem)
        assert createdFailedLoadSystem == self.failedLoadSystem

        with self.assertRaises(TypeError):
            FailedLoadSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLoadSystem = FailedLoadSystem.__init_from_bytes__(self.failedLoadSystem.to_bytes())
        assert isinstance(createdFailedLoadSystem, FailedLoadSystem)
        assert createdFailedLoadSystem == self.failedLoadSystem

        with self.assertRaises(TypeError):
            FailedLoadSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLoadSystem, attributeName, newValue)
            assert getattr(self.failedLoadSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadSystem, attributeName, badValue)
            assert getattr(self.failedLoadSystem, attributeName) == newValue

            self.failedLoadSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLoadSystem, attributeName, newValue)
            self.failedLoadSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLoadSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedLoadSystem, attributeName)
            setattr(self.failedLoadSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedLoadSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedLoadSystem.check_attributes_conformity() == False
            assert self.failedLoadSystem.isConform == False
            assert str(self.failedLoadSystem) == NOT_CONFORM_TEXT

            setattr(self.failedLoadSystem, f"_{attributeName}", value)
            assert getattr(self.failedLoadSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedLoadSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLoadSystem.set_target_from_instance(source) == True
        assert self.failedLoadSystem.targetId == 55
        assert self.failedLoadSystem.targetClassUuid == source.uuid
        assert self.failedLoadSystem.targetClassName == source.className
        assert self.failedLoadSystem.targetClassId == 12
        assert self.failedLoadSystem.targetClassCode == 0x120
        assert self.failedLoadSystem.targetSystemName == source.systemName
        assert self.failedLoadSystem.targetSystemMachine == source.systemMachine
        assert self.failedLoadSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedLoadSystem.set_target_from_instance(badSource) == False
        assert self.failedLoadSystem.targetId == 55

        source._systemName = 123
        assert self.failedLoadSystem.set_target_from_instance(source) == False

        self.failedLoadSystem.lock()
        assert self.failedLoadSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedLoadSystem.set_target_from_system(source) == True
        assert self.failedLoadSystem.targetId == 55
        assert self.failedLoadSystem.targetClassUuid == source.uuid
        assert self.failedLoadSystem.targetClassName == source.className
        assert self.failedLoadSystem.targetClassId == 12
        assert self.failedLoadSystem.targetClassCode == 0x120
        assert self.failedLoadSystem.targetSystemName == source.systemName
        assert self.failedLoadSystem.targetSystemMachine == source.systemMachine
        assert self.failedLoadSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedLoadSystem.set_target_from_system(badSource) == False
        assert self.failedLoadSystem.targetId == 55

        source._systemName = 123
        assert self.failedLoadSystem.set_target_from_system(source) == False

        self.failedLoadSystem.lock()
        assert self.failedLoadSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLoadSystem.update({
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
        assert self.failedLoadSystem.storageName == "new storage"
        assert self.failedLoadSystem.storageAction == "loaded"
        assert self.failedLoadSystem.targetSystemName == "new-computer"
        assert self.failedLoadSystem.targetSystemMachine == "arm64"
        assert self.failedLoadSystem.targetSystemComponentCount == 5
        assert self.failedLoadSystem.targetId == 43
        assert self.failedLoadSystem.targetClassUuid == "new-target-uuid"
        assert self.failedLoadSystem.targetClassName == "NewTarget"
        assert self.failedLoadSystem.targetClassId == 11
        assert self.failedLoadSystem.targetClassCode == 257
        assert self.failedLoadSystem.description == "updated"

        assert self.failedLoadSystem.update({"unknownKey": 1}) == False
        assert self.failedLoadSystem.update("not_a_dict") == False
        assert self.failedLoadSystem.update({"readOnly": True}) == True
        assert self.failedLoadSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLoadSystem.to_dict()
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
        assert data["checksum"] == self.failedLoadSystem.checksum
        assert "checksum" not in self.failedLoadSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLoadSystem(readOnly=False)
        assert target.from_dict(self.failedLoadSystem.to_dict()) == True
        assert target == self.failedLoadSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLoadSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLoadSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLoadSystem)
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
        assert self.failedLoadSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLoadSystem.uuid == "restored-uuid"
        assert self.failedLoadSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLoadSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLoadSystem.checksum
        assert self.failedLoadSystem.restore_identity({}) == False
        assert self.failedLoadSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLoadSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLoadSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLoadSystem.clone()
            assert clone.uuid != self.failedLoadSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLoadSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLoadSystem = self.build_failedLoadSystem(readOnly=True)
        assert lockedFailedLoadSystem.unlock() == True
        assert lockedFailedLoadSystem.instanceVersion == 2
        assert lockedFailedLoadSystem.unlock() == False
        assert lockedFailedLoadSystem.instanceVersion == 2
