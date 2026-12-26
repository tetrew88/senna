"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedUnregisterSystem import *

class Test_failedUnregisterSystem_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterSystem

            attribute:
                failedUnregisterSystem: class to test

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

    def build_failedUnregisterSystem(self, readOnly: bool = False):
        return FailedUnregisterSystem(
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
            eventType="failedUnregisterSystem",
            event="failed unregister system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterSystem",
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
            self.failedUnregisterSystem = self.build_failedUnregisterSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterSystem, FailedUnregisterSystem)
        assert isinstance(self.failedUnregisterSystem, SystemStorageError)
        assert isinstance(self.failedUnregisterSystem, SystemError)
        assert isinstance(self.failedUnregisterSystem, SystemEvent)
        assert isinstance(self.failedUnregisterSystem, ClassStorageError)
        assert isinstance(self.failedUnregisterSystem, ClassStorageEvent)
        assert isinstance(self.failedUnregisterSystem, ClassError)
        assert isinstance(self.failedUnregisterSystem, ClassEvent)
        assert isinstance(self.failedUnregisterSystem, Error)
        assert isinstance(self.failedUnregisterSystem, Event)
        assert isinstance(self.failedUnregisterSystem, MainClass)
        assert isinstance(self.failedUnregisterSystem, Exception)

        assert self.failedUnregisterSystem.id == 1
        assert self.failedUnregisterSystem.storageName == "test storage"
        assert self.failedUnregisterSystem.storageAction == "saved"
        assert self.failedUnregisterSystem.targetSystemName == "office-computer"
        assert self.failedUnregisterSystem.targetSystemMachine == "AMD64"
        assert self.failedUnregisterSystem.targetSystemComponentCount == 4
        assert self.failedUnregisterSystem.targetId == 42
        assert self.failedUnregisterSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnregisterSystem.targetClassName == "TestTarget"
        assert self.failedUnregisterSystem.targetClassId == 10
        assert self.failedUnregisterSystem.targetClassCode == 256
        assert self.failedUnregisterSystem.eventType == "failedUnregisterSystem"
        assert self.failedUnregisterSystem.event == "failed unregister system"
        assert self.failedUnregisterSystem.classType == "FailedUnregisterSystem"
        assert self.failedUnregisterSystem.className == "FailedUnregisterSystem"
        assert self.failedUnregisterSystem.isConform == True

    def test_creation(self):
        defaultFailedUnregisterSystem = FailedUnregisterSystem()
        assert defaultFailedUnregisterSystem.id == 0
        assert defaultFailedUnregisterSystem.readOnly == True
        assert defaultFailedUnregisterSystem.storageName == ""
        assert defaultFailedUnregisterSystem.storageAction == "unregister"
        assert defaultFailedUnregisterSystem.targetSystemName == ""
        assert defaultFailedUnregisterSystem.targetSystemMachine == ""
        assert defaultFailedUnregisterSystem.targetSystemComponentCount == 0
        assert defaultFailedUnregisterSystem.targetId == 0
        assert defaultFailedUnregisterSystem.targetClassUuid == ""
        assert defaultFailedUnregisterSystem.targetClassName == ""
        assert defaultFailedUnregisterSystem.targetClassId == 0
        assert defaultFailedUnregisterSystem.targetClassCode == 0
        assert defaultFailedUnregisterSystem.eventType == "systemStorageError"
        assert defaultFailedUnregisterSystem.event == "failed unregister system"
        assert defaultFailedUnregisterSystem.eventCode == 500
        assert defaultFailedUnregisterSystem.eventLevel == 2
        assert defaultFailedUnregisterSystem.classType == "FailedUnregisterSystem"
        assert defaultFailedUnregisterSystem.className == "FailedUnregisterSystem"
        assert defaultFailedUnregisterSystem.isConform == True

        with self.assertRaises(FailedUnregisterSystem):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(SystemStorageError):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(SystemError):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(ClassStorageError):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(ClassError):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(Error):
            raise defaultFailedUnregisterSystem
        with self.assertRaises(Event):
            raise defaultFailedUnregisterSystem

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
                FailedUnregisterSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterSystem.to_dict()
        createdFailedUnregisterSystem = FailedUnregisterSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnregisterSystem, FailedUnregisterSystem)
        assert createdFailedUnregisterSystem == self.failedUnregisterSystem
        assert createdFailedUnregisterSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnregisterSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnregisterSystem = FailedUnregisterSystem.__init_from_json__(self.failedUnregisterSystem.to_json())
        assert isinstance(createdFailedUnregisterSystem, FailedUnregisterSystem)
        assert createdFailedUnregisterSystem == self.failedUnregisterSystem

        with self.assertRaises(TypeError):
            FailedUnregisterSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnregisterSystem = FailedUnregisterSystem.__init_from_bytes__(self.failedUnregisterSystem.to_bytes())
        assert isinstance(createdFailedUnregisterSystem, FailedUnregisterSystem)
        assert createdFailedUnregisterSystem == self.failedUnregisterSystem

        with self.assertRaises(TypeError):
            FailedUnregisterSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnregisterSystem, attributeName, newValue)
            assert getattr(self.failedUnregisterSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterSystem, attributeName, badValue)
            assert getattr(self.failedUnregisterSystem, attributeName) == newValue

            self.failedUnregisterSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnregisterSystem, attributeName, newValue)
            self.failedUnregisterSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnregisterSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedUnregisterSystem, attributeName)
            setattr(self.failedUnregisterSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedUnregisterSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedUnregisterSystem.check_attributes_conformity() == False
            assert self.failedUnregisterSystem.isConform == False
            assert str(self.failedUnregisterSystem) == NOT_CONFORM_TEXT

            setattr(self.failedUnregisterSystem, f"_{attributeName}", value)
            assert getattr(self.failedUnregisterSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedUnregisterSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnregisterSystem.set_target_from_instance(source) == True
        assert self.failedUnregisterSystem.targetId == 55
        assert self.failedUnregisterSystem.targetClassUuid == source.uuid
        assert self.failedUnregisterSystem.targetClassName == source.className
        assert self.failedUnregisterSystem.targetClassId == 12
        assert self.failedUnregisterSystem.targetClassCode == 0x120
        assert self.failedUnregisterSystem.targetSystemName == source.systemName
        assert self.failedUnregisterSystem.targetSystemMachine == source.systemMachine
        assert self.failedUnregisterSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUnregisterSystem.set_target_from_instance(badSource) == False
        assert self.failedUnregisterSystem.targetId == 55

        source._systemName = 123
        assert self.failedUnregisterSystem.set_target_from_instance(source) == False

        self.failedUnregisterSystem.lock()
        assert self.failedUnregisterSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUnregisterSystem.set_target_from_system(source) == True
        assert self.failedUnregisterSystem.targetId == 55
        assert self.failedUnregisterSystem.targetClassUuid == source.uuid
        assert self.failedUnregisterSystem.targetClassName == source.className
        assert self.failedUnregisterSystem.targetClassId == 12
        assert self.failedUnregisterSystem.targetClassCode == 0x120
        assert self.failedUnregisterSystem.targetSystemName == source.systemName
        assert self.failedUnregisterSystem.targetSystemMachine == source.systemMachine
        assert self.failedUnregisterSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUnregisterSystem.set_target_from_system(badSource) == False
        assert self.failedUnregisterSystem.targetId == 55

        source._systemName = 123
        assert self.failedUnregisterSystem.set_target_from_system(source) == False

        self.failedUnregisterSystem.lock()
        assert self.failedUnregisterSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnregisterSystem.update({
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
        assert self.failedUnregisterSystem.storageName == "new storage"
        assert self.failedUnregisterSystem.storageAction == "loaded"
        assert self.failedUnregisterSystem.targetSystemName == "new-computer"
        assert self.failedUnregisterSystem.targetSystemMachine == "arm64"
        assert self.failedUnregisterSystem.targetSystemComponentCount == 5
        assert self.failedUnregisterSystem.targetId == 43
        assert self.failedUnregisterSystem.targetClassUuid == "new-target-uuid"
        assert self.failedUnregisterSystem.targetClassName == "NewTarget"
        assert self.failedUnregisterSystem.targetClassId == 11
        assert self.failedUnregisterSystem.targetClassCode == 257
        assert self.failedUnregisterSystem.description == "updated"

        assert self.failedUnregisterSystem.update({"unknownKey": 1}) == False
        assert self.failedUnregisterSystem.update("not_a_dict") == False
        assert self.failedUnregisterSystem.update({"readOnly": True}) == True
        assert self.failedUnregisterSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnregisterSystem.to_dict()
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
        assert data["checksum"] == self.failedUnregisterSystem.checksum
        assert "checksum" not in self.failedUnregisterSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnregisterSystem(readOnly=False)
        assert target.from_dict(self.failedUnregisterSystem.to_dict()) == True
        assert target == self.failedUnregisterSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnregisterSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnregisterSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnregisterSystem)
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
        assert self.failedUnregisterSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnregisterSystem.uuid == "restored-uuid"
        assert self.failedUnregisterSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnregisterSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnregisterSystem.checksum
        assert self.failedUnregisterSystem.restore_identity({}) == False
        assert self.failedUnregisterSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnregisterSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnregisterSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnregisterSystem.clone()
            assert clone.uuid != self.failedUnregisterSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnregisterSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnregisterSystem = self.build_failedUnregisterSystem(readOnly=True)
        assert lockedFailedUnregisterSystem.unlock() == True
        assert lockedFailedUnregisterSystem.instanceVersion == 2
        assert lockedFailedUnregisterSystem.unlock() == False
        assert lockedFailedUnregisterSystem.instanceVersion == 2
