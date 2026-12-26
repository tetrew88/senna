"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.systemStorageError import *

class Test_systemStorageError_u(unittest.TestCase):
    """
        testing class of the SystemStorageError

            attribute:
                systemStorageError: class to test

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

    def build_systemStorageError(self, readOnly: bool = False):
        return SystemStorageError(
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
            eventType="systemStorageError",
            event="system storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStorageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStorageError",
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
            self.systemStorageError = self.build_systemStorageError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStorageError, SystemStorageError)
        assert isinstance(self.systemStorageError, SystemError)
        assert isinstance(self.systemStorageError, SystemEvent)
        assert isinstance(self.systemStorageError, ClassStorageError)
        assert isinstance(self.systemStorageError, ClassStorageEvent)
        assert isinstance(self.systemStorageError, ClassError)
        assert isinstance(self.systemStorageError, ClassEvent)
        assert isinstance(self.systemStorageError, Error)
        assert isinstance(self.systemStorageError, Event)
        assert isinstance(self.systemStorageError, MainClass)
        assert isinstance(self.systemStorageError, Exception)

        assert self.systemStorageError.id == 1
        assert self.systemStorageError.storageName == "test storage"
        assert self.systemStorageError.storageAction == "saved"
        assert self.systemStorageError.targetSystemName == "office-computer"
        assert self.systemStorageError.targetSystemMachine == "AMD64"
        assert self.systemStorageError.targetSystemComponentCount == 4
        assert self.systemStorageError.targetId == 42
        assert self.systemStorageError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStorageError.targetClassName == "TestTarget"
        assert self.systemStorageError.targetClassId == 10
        assert self.systemStorageError.targetClassCode == 256
        assert self.systemStorageError.eventType == "systemStorageError"
        assert self.systemStorageError.event == "system storage error"
        assert self.systemStorageError.classType == "SystemStorageError"
        assert self.systemStorageError.className == "SystemStorageError"
        assert self.systemStorageError.isConform == True

    def test_creation(self):
        defaultSystemStorageError = SystemStorageError()
        assert defaultSystemStorageError.id == 0
        assert defaultSystemStorageError.readOnly == True
        assert defaultSystemStorageError.storageName == ""
        assert defaultSystemStorageError.storageAction == ""
        assert defaultSystemStorageError.targetSystemName == ""
        assert defaultSystemStorageError.targetSystemMachine == ""
        assert defaultSystemStorageError.targetSystemComponentCount == 0
        assert defaultSystemStorageError.targetId == 0
        assert defaultSystemStorageError.targetClassUuid == ""
        assert defaultSystemStorageError.targetClassName == ""
        assert defaultSystemStorageError.targetClassId == 0
        assert defaultSystemStorageError.targetClassCode == 0
        assert defaultSystemStorageError.eventType == "systemStorageError"
        assert defaultSystemStorageError.event == "system storage error"
        assert defaultSystemStorageError.eventCode == 500
        assert defaultSystemStorageError.eventLevel == 2
        assert defaultSystemStorageError.classType == "SystemStorageError"
        assert defaultSystemStorageError.className == "SystemStorageError"
        assert defaultSystemStorageError.isConform == True

        with self.assertRaises(SystemStorageError):
            raise defaultSystemStorageError
        with self.assertRaises(SystemError):
            raise defaultSystemStorageError
        with self.assertRaises(SystemEvent):
            raise defaultSystemStorageError
        with self.assertRaises(ClassStorageError):
            raise defaultSystemStorageError
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemStorageError
        with self.assertRaises(ClassError):
            raise defaultSystemStorageError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStorageError
        with self.assertRaises(Error):
            raise defaultSystemStorageError
        with self.assertRaises(Event):
            raise defaultSystemStorageError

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
                SystemStorageError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStorageError.to_dict()
        createdSystemStorageError = SystemStorageError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStorageError, SystemStorageError)
        assert createdSystemStorageError == self.systemStorageError
        assert createdSystemStorageError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStorageError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStorageError = SystemStorageError.__init_from_json__(self.systemStorageError.to_json())
        assert isinstance(createdSystemStorageError, SystemStorageError)
        assert createdSystemStorageError == self.systemStorageError

        with self.assertRaises(TypeError):
            SystemStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStorageError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStorageError = SystemStorageError.__init_from_bytes__(self.systemStorageError.to_bytes())
        assert isinstance(createdSystemStorageError, SystemStorageError)
        assert createdSystemStorageError == self.systemStorageError

        with self.assertRaises(TypeError):
            SystemStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStorageError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStorageError, attributeName, newValue)
            assert getattr(self.systemStorageError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStorageError, attributeName, badValue)
            assert getattr(self.systemStorageError, attributeName) == newValue

            self.systemStorageError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStorageError, attributeName, newValue)
            self.systemStorageError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStorageError.check_attributes_conformity() == True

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
            value = getattr(self.systemStorageError, attributeName)
            setattr(self.systemStorageError, f"_{attributeName}", badValue)
            assert getattr(self.systemStorageError, f"check_{attributeName}_conformity")() == False
            assert self.systemStorageError.check_attributes_conformity() == False
            assert self.systemStorageError.isConform == False
            assert str(self.systemStorageError) == NOT_CONFORM_TEXT

            setattr(self.systemStorageError, f"_{attributeName}", value)
            assert getattr(self.systemStorageError, f"check_{attributeName}_conformity")() == True
            assert self.systemStorageError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStorageError.set_target_from_instance(source) == True
        assert self.systemStorageError.targetId == 55
        assert self.systemStorageError.targetClassUuid == source.uuid
        assert self.systemStorageError.targetClassName == source.className
        assert self.systemStorageError.targetClassId == 12
        assert self.systemStorageError.targetClassCode == 0x120
        assert self.systemStorageError.targetSystemName == source.systemName
        assert self.systemStorageError.targetSystemMachine == source.systemMachine
        assert self.systemStorageError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemStorageError.set_target_from_instance(badSource) == False
        assert self.systemStorageError.targetId == 55

        source._systemName = 123
        assert self.systemStorageError.set_target_from_instance(source) == False

        self.systemStorageError.lock()
        assert self.systemStorageError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemStorageError.set_target_from_system(source) == True
        assert self.systemStorageError.targetId == 55
        assert self.systemStorageError.targetClassUuid == source.uuid
        assert self.systemStorageError.targetClassName == source.className
        assert self.systemStorageError.targetClassId == 12
        assert self.systemStorageError.targetClassCode == 0x120
        assert self.systemStorageError.targetSystemName == source.systemName
        assert self.systemStorageError.targetSystemMachine == source.systemMachine
        assert self.systemStorageError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemStorageError.set_target_from_system(badSource) == False
        assert self.systemStorageError.targetId == 55

        source._systemName = 123
        assert self.systemStorageError.set_target_from_system(source) == False

        self.systemStorageError.lock()
        assert self.systemStorageError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStorageError.update({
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
        assert self.systemStorageError.storageName == "new storage"
        assert self.systemStorageError.storageAction == "loaded"
        assert self.systemStorageError.targetSystemName == "new-computer"
        assert self.systemStorageError.targetSystemMachine == "arm64"
        assert self.systemStorageError.targetSystemComponentCount == 5
        assert self.systemStorageError.targetId == 43
        assert self.systemStorageError.targetClassUuid == "new-target-uuid"
        assert self.systemStorageError.targetClassName == "NewTarget"
        assert self.systemStorageError.targetClassId == 11
        assert self.systemStorageError.targetClassCode == 257
        assert self.systemStorageError.description == "updated"

        assert self.systemStorageError.update({"unknownKey": 1}) == False
        assert self.systemStorageError.update("not_a_dict") == False
        assert self.systemStorageError.update({"readOnly": True}) == True
        assert self.systemStorageError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStorageError.to_dict()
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
        assert data["checksum"] == self.systemStorageError.checksum
        assert "checksum" not in self.systemStorageError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStorageError(readOnly=False)
        assert target.from_dict(self.systemStorageError.to_dict()) == True
        assert target == self.systemStorageError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStorageError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStorageError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStorageError)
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
        assert self.systemStorageError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStorageError.uuid == "restored-uuid"
        assert self.systemStorageError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStorageError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStorageError.checksum
        assert self.systemStorageError.restore_identity({}) == False
        assert self.systemStorageError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStorageError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStorageError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStorageError.clone()
            assert clone.uuid != self.systemStorageError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStorageError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStorageError = self.build_systemStorageError(readOnly=True)
        assert lockedSystemStorageError.unlock() == True
        assert lockedSystemStorageError.instanceVersion == 2
        assert lockedSystemStorageError.unlock() == False
        assert lockedSystemStorageError.instanceVersion == 2
