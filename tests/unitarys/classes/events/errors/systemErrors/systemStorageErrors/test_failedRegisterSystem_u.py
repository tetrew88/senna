"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedRegisterSystem import *

class Test_failedRegisterSystem_u(unittest.TestCase):
    """
        testing class of the FailedRegisterSystem

            attribute:
                failedRegisterSystem: class to test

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

    def build_failedRegisterSystem(self, readOnly: bool = False):
        return FailedRegisterSystem(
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
            eventType="failedRegisterSystem",
            event="failed register system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterSystem",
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
            self.failedRegisterSystem = self.build_failedRegisterSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRegisterSystem, FailedRegisterSystem)
        assert isinstance(self.failedRegisterSystem, SystemStorageError)
        assert isinstance(self.failedRegisterSystem, SystemError)
        assert isinstance(self.failedRegisterSystem, SystemEvent)
        assert isinstance(self.failedRegisterSystem, ClassStorageError)
        assert isinstance(self.failedRegisterSystem, ClassStorageEvent)
        assert isinstance(self.failedRegisterSystem, ClassError)
        assert isinstance(self.failedRegisterSystem, ClassEvent)
        assert isinstance(self.failedRegisterSystem, Error)
        assert isinstance(self.failedRegisterSystem, Event)
        assert isinstance(self.failedRegisterSystem, MainClass)
        assert isinstance(self.failedRegisterSystem, Exception)

        assert self.failedRegisterSystem.id == 1
        assert self.failedRegisterSystem.storageName == "test storage"
        assert self.failedRegisterSystem.storageAction == "saved"
        assert self.failedRegisterSystem.targetSystemName == "office-computer"
        assert self.failedRegisterSystem.targetSystemMachine == "AMD64"
        assert self.failedRegisterSystem.targetSystemComponentCount == 4
        assert self.failedRegisterSystem.targetId == 42
        assert self.failedRegisterSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRegisterSystem.targetClassName == "TestTarget"
        assert self.failedRegisterSystem.targetClassId == 10
        assert self.failedRegisterSystem.targetClassCode == 256
        assert self.failedRegisterSystem.eventType == "failedRegisterSystem"
        assert self.failedRegisterSystem.event == "failed register system"
        assert self.failedRegisterSystem.classType == "FailedRegisterSystem"
        assert self.failedRegisterSystem.className == "FailedRegisterSystem"
        assert self.failedRegisterSystem.isConform == True

    def test_creation(self):
        defaultFailedRegisterSystem = FailedRegisterSystem()
        assert defaultFailedRegisterSystem.id == 0
        assert defaultFailedRegisterSystem.readOnly == True
        assert defaultFailedRegisterSystem.storageName == ""
        assert defaultFailedRegisterSystem.storageAction == "register"
        assert defaultFailedRegisterSystem.targetSystemName == ""
        assert defaultFailedRegisterSystem.targetSystemMachine == ""
        assert defaultFailedRegisterSystem.targetSystemComponentCount == 0
        assert defaultFailedRegisterSystem.targetId == 0
        assert defaultFailedRegisterSystem.targetClassUuid == ""
        assert defaultFailedRegisterSystem.targetClassName == ""
        assert defaultFailedRegisterSystem.targetClassId == 0
        assert defaultFailedRegisterSystem.targetClassCode == 0
        assert defaultFailedRegisterSystem.eventType == "systemStorageError"
        assert defaultFailedRegisterSystem.event == "failed register system"
        assert defaultFailedRegisterSystem.eventCode == 500
        assert defaultFailedRegisterSystem.eventLevel == 2
        assert defaultFailedRegisterSystem.classType == "FailedRegisterSystem"
        assert defaultFailedRegisterSystem.className == "FailedRegisterSystem"
        assert defaultFailedRegisterSystem.isConform == True

        with self.assertRaises(FailedRegisterSystem):
            raise defaultFailedRegisterSystem
        with self.assertRaises(SystemStorageError):
            raise defaultFailedRegisterSystem
        with self.assertRaises(SystemError):
            raise defaultFailedRegisterSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedRegisterSystem
        with self.assertRaises(ClassStorageError):
            raise defaultFailedRegisterSystem
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedRegisterSystem
        with self.assertRaises(ClassError):
            raise defaultFailedRegisterSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedRegisterSystem
        with self.assertRaises(Error):
            raise defaultFailedRegisterSystem
        with self.assertRaises(Event):
            raise defaultFailedRegisterSystem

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
                FailedRegisterSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRegisterSystem.to_dict()
        createdFailedRegisterSystem = FailedRegisterSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedRegisterSystem, FailedRegisterSystem)
        assert createdFailedRegisterSystem == self.failedRegisterSystem
        assert createdFailedRegisterSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRegisterSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRegisterSystem = FailedRegisterSystem.__init_from_json__(self.failedRegisterSystem.to_json())
        assert isinstance(createdFailedRegisterSystem, FailedRegisterSystem)
        assert createdFailedRegisterSystem == self.failedRegisterSystem

        with self.assertRaises(TypeError):
            FailedRegisterSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRegisterSystem = FailedRegisterSystem.__init_from_bytes__(self.failedRegisterSystem.to_bytes())
        assert isinstance(createdFailedRegisterSystem, FailedRegisterSystem)
        assert createdFailedRegisterSystem == self.failedRegisterSystem

        with self.assertRaises(TypeError):
            FailedRegisterSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRegisterSystem, attributeName, newValue)
            assert getattr(self.failedRegisterSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterSystem, attributeName, badValue)
            assert getattr(self.failedRegisterSystem, attributeName) == newValue

            self.failedRegisterSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRegisterSystem, attributeName, newValue)
            self.failedRegisterSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRegisterSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedRegisterSystem, attributeName)
            setattr(self.failedRegisterSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedRegisterSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedRegisterSystem.check_attributes_conformity() == False
            assert self.failedRegisterSystem.isConform == False
            assert str(self.failedRegisterSystem) == NOT_CONFORM_TEXT

            setattr(self.failedRegisterSystem, f"_{attributeName}", value)
            assert getattr(self.failedRegisterSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedRegisterSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRegisterSystem.set_target_from_instance(source) == True
        assert self.failedRegisterSystem.targetId == 55
        assert self.failedRegisterSystem.targetClassUuid == source.uuid
        assert self.failedRegisterSystem.targetClassName == source.className
        assert self.failedRegisterSystem.targetClassId == 12
        assert self.failedRegisterSystem.targetClassCode == 0x120
        assert self.failedRegisterSystem.targetSystemName == source.systemName
        assert self.failedRegisterSystem.targetSystemMachine == source.systemMachine
        assert self.failedRegisterSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedRegisterSystem.set_target_from_instance(badSource) == False
        assert self.failedRegisterSystem.targetId == 55

        source._systemName = 123
        assert self.failedRegisterSystem.set_target_from_instance(source) == False

        self.failedRegisterSystem.lock()
        assert self.failedRegisterSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedRegisterSystem.set_target_from_system(source) == True
        assert self.failedRegisterSystem.targetId == 55
        assert self.failedRegisterSystem.targetClassUuid == source.uuid
        assert self.failedRegisterSystem.targetClassName == source.className
        assert self.failedRegisterSystem.targetClassId == 12
        assert self.failedRegisterSystem.targetClassCode == 0x120
        assert self.failedRegisterSystem.targetSystemName == source.systemName
        assert self.failedRegisterSystem.targetSystemMachine == source.systemMachine
        assert self.failedRegisterSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedRegisterSystem.set_target_from_system(badSource) == False
        assert self.failedRegisterSystem.targetId == 55

        source._systemName = 123
        assert self.failedRegisterSystem.set_target_from_system(source) == False

        self.failedRegisterSystem.lock()
        assert self.failedRegisterSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRegisterSystem.update({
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
        assert self.failedRegisterSystem.storageName == "new storage"
        assert self.failedRegisterSystem.storageAction == "loaded"
        assert self.failedRegisterSystem.targetSystemName == "new-computer"
        assert self.failedRegisterSystem.targetSystemMachine == "arm64"
        assert self.failedRegisterSystem.targetSystemComponentCount == 5
        assert self.failedRegisterSystem.targetId == 43
        assert self.failedRegisterSystem.targetClassUuid == "new-target-uuid"
        assert self.failedRegisterSystem.targetClassName == "NewTarget"
        assert self.failedRegisterSystem.targetClassId == 11
        assert self.failedRegisterSystem.targetClassCode == 257
        assert self.failedRegisterSystem.description == "updated"

        assert self.failedRegisterSystem.update({"unknownKey": 1}) == False
        assert self.failedRegisterSystem.update("not_a_dict") == False
        assert self.failedRegisterSystem.update({"readOnly": True}) == True
        assert self.failedRegisterSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRegisterSystem.to_dict()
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
        assert data["checksum"] == self.failedRegisterSystem.checksum
        assert "checksum" not in self.failedRegisterSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRegisterSystem(readOnly=False)
        assert target.from_dict(self.failedRegisterSystem.to_dict()) == True
        assert target == self.failedRegisterSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRegisterSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRegisterSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRegisterSystem)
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
        assert self.failedRegisterSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRegisterSystem.uuid == "restored-uuid"
        assert self.failedRegisterSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRegisterSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRegisterSystem.checksum
        assert self.failedRegisterSystem.restore_identity({}) == False
        assert self.failedRegisterSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRegisterSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRegisterSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRegisterSystem.clone()
            assert clone.uuid != self.failedRegisterSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRegisterSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRegisterSystem = self.build_failedRegisterSystem(readOnly=True)
        assert lockedFailedRegisterSystem.unlock() == True
        assert lockedFailedRegisterSystem.instanceVersion == 2
        assert lockedFailedRegisterSystem.unlock() == False
        assert lockedFailedRegisterSystem.instanceVersion == 2
