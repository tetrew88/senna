"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedCheckSystemChecksum import *

class Test_failedCheckSystemChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemChecksum

            attribute:
                failedCheckSystemChecksum: class to test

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

    def build_failedCheckSystemChecksum(self, readOnly: bool = False):
        return FailedCheckSystemChecksum(
            id=1,
            accessorName="test user",
            accessType="read",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckSystemChecksum",
            event="failed check system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemChecksum",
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
            self.failedCheckSystemChecksum = self.build_failedCheckSystemChecksum()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemChecksum, FailedCheckSystemChecksum)
        assert isinstance(self.failedCheckSystemChecksum, SystemAccessError)
        assert isinstance(self.failedCheckSystemChecksum, SystemError)
        assert isinstance(self.failedCheckSystemChecksum, SystemEvent)
        assert isinstance(self.failedCheckSystemChecksum, ClassAccessError)
        assert isinstance(self.failedCheckSystemChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckSystemChecksum, ClassError)
        assert isinstance(self.failedCheckSystemChecksum, ClassEvent)
        assert isinstance(self.failedCheckSystemChecksum, Error)
        assert isinstance(self.failedCheckSystemChecksum, Event)
        assert isinstance(self.failedCheckSystemChecksum, MainClass)
        assert isinstance(self.failedCheckSystemChecksum, Exception)

        assert self.failedCheckSystemChecksum.id == 1
        assert self.failedCheckSystemChecksum.accessorName == "test user"
        assert self.failedCheckSystemChecksum.accessType == "read"
        assert self.failedCheckSystemChecksum.targetSystemName == "office-computer"
        assert self.failedCheckSystemChecksum.targetSystemMachine == "AMD64"
        assert self.failedCheckSystemChecksum.targetSystemComponentCount == 4
        assert self.failedCheckSystemChecksum.targetId == 42
        assert self.failedCheckSystemChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemChecksum.targetClassName == "TestTarget"
        assert self.failedCheckSystemChecksum.targetClassId == 10
        assert self.failedCheckSystemChecksum.targetClassCode == 256
        assert self.failedCheckSystemChecksum.eventType == "failedCheckSystemChecksum"
        assert self.failedCheckSystemChecksum.event == "failed check system checksum"
        assert self.failedCheckSystemChecksum.classType == "FailedCheckSystemChecksum"
        assert self.failedCheckSystemChecksum.className == "FailedCheckSystemChecksum"
        assert self.failedCheckSystemChecksum.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemChecksum = FailedCheckSystemChecksum()
        assert defaultFailedCheckSystemChecksum.id == 0
        assert defaultFailedCheckSystemChecksum.readOnly == True
        assert defaultFailedCheckSystemChecksum.accessorName == ""
        assert defaultFailedCheckSystemChecksum.accessType == "verify"
        assert defaultFailedCheckSystemChecksum.targetSystemName == ""
        assert defaultFailedCheckSystemChecksum.targetSystemMachine == ""
        assert defaultFailedCheckSystemChecksum.targetSystemComponentCount == 0
        assert defaultFailedCheckSystemChecksum.targetId == 0
        assert defaultFailedCheckSystemChecksum.targetClassUuid == ""
        assert defaultFailedCheckSystemChecksum.targetClassName == ""
        assert defaultFailedCheckSystemChecksum.targetClassId == 0
        assert defaultFailedCheckSystemChecksum.targetClassCode == 0
        assert defaultFailedCheckSystemChecksum.eventType == "systemAccessError"
        assert defaultFailedCheckSystemChecksum.event == "failed check system checksum"
        assert defaultFailedCheckSystemChecksum.eventCode == 500
        assert defaultFailedCheckSystemChecksum.eventLevel == 2
        assert defaultFailedCheckSystemChecksum.classType == "FailedCheckSystemChecksum"
        assert defaultFailedCheckSystemChecksum.className == "FailedCheckSystemChecksum"
        assert defaultFailedCheckSystemChecksum.isConform == True

        with self.assertRaises(FailedCheckSystemChecksum):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(SystemAccessError):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(SystemError):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(SystemEvent):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemChecksum
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemChecksum

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                FailedCheckSystemChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemChecksum.to_dict()
        createdFailedCheckSystemChecksum = FailedCheckSystemChecksum.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemChecksum, FailedCheckSystemChecksum)
        assert createdFailedCheckSystemChecksum == self.failedCheckSystemChecksum
        assert createdFailedCheckSystemChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemChecksum = FailedCheckSystemChecksum.__init_from_json__(self.failedCheckSystemChecksum.to_json())
        assert isinstance(createdFailedCheckSystemChecksum, FailedCheckSystemChecksum)
        assert createdFailedCheckSystemChecksum == self.failedCheckSystemChecksum

        with self.assertRaises(TypeError):
            FailedCheckSystemChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemChecksum = FailedCheckSystemChecksum.__init_from_bytes__(self.failedCheckSystemChecksum.to_bytes())
        assert isinstance(createdFailedCheckSystemChecksum, FailedCheckSystemChecksum)
        assert createdFailedCheckSystemChecksum == self.failedCheckSystemChecksum

        with self.assertRaises(TypeError):
            FailedCheckSystemChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedCheckSystemChecksum, attributeName, newValue)
            assert getattr(self.failedCheckSystemChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemChecksum, attributeName, badValue)
            assert getattr(self.failedCheckSystemChecksum, attributeName) == newValue

            self.failedCheckSystemChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemChecksum, attributeName, newValue)
            self.failedCheckSystemChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedCheckSystemChecksum, attributeName)
            setattr(self.failedCheckSystemChecksum, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemChecksum, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemChecksum.check_attributes_conformity() == False
            assert self.failedCheckSystemChecksum.isConform == False
            assert str(self.failedCheckSystemChecksum) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemChecksum, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemChecksum, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemChecksum.set_target_from_instance(source) == True
        assert self.failedCheckSystemChecksum.targetId == 55
        assert self.failedCheckSystemChecksum.targetClassUuid == source.uuid
        assert self.failedCheckSystemChecksum.targetClassName == source.className
        assert self.failedCheckSystemChecksum.targetClassId == 12
        assert self.failedCheckSystemChecksum.targetClassCode == 0x120
        assert self.failedCheckSystemChecksum.targetSystemName == source.systemName
        assert self.failedCheckSystemChecksum.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemChecksum.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCheckSystemChecksum.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemChecksum.targetId == 55

        source._systemName = 123
        assert self.failedCheckSystemChecksum.set_target_from_instance(source) == False

        self.failedCheckSystemChecksum.lock()
        assert self.failedCheckSystemChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedCheckSystemChecksum.set_target_from_system(source) == True
        assert self.failedCheckSystemChecksum.targetId == 55
        assert self.failedCheckSystemChecksum.targetClassUuid == source.uuid
        assert self.failedCheckSystemChecksum.targetClassName == source.className
        assert self.failedCheckSystemChecksum.targetClassId == 12
        assert self.failedCheckSystemChecksum.targetClassCode == 0x120
        assert self.failedCheckSystemChecksum.targetSystemName == source.systemName
        assert self.failedCheckSystemChecksum.targetSystemMachine == source.systemMachine
        assert self.failedCheckSystemChecksum.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedCheckSystemChecksum.set_target_from_system(badSource) == False
        assert self.failedCheckSystemChecksum.targetId == 55

        source._systemName = 123
        assert self.failedCheckSystemChecksum.set_target_from_system(source) == False

        self.failedCheckSystemChecksum.lock()
        assert self.failedCheckSystemChecksum.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemChecksum.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.failedCheckSystemChecksum.accessorName == "new user"
        assert self.failedCheckSystemChecksum.accessType == "write"
        assert self.failedCheckSystemChecksum.targetSystemName == "new-computer"
        assert self.failedCheckSystemChecksum.targetSystemMachine == "arm64"
        assert self.failedCheckSystemChecksum.targetSystemComponentCount == 5
        assert self.failedCheckSystemChecksum.targetId == 43
        assert self.failedCheckSystemChecksum.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemChecksum.targetClassName == "NewTarget"
        assert self.failedCheckSystemChecksum.targetClassId == 11
        assert self.failedCheckSystemChecksum.targetClassCode == 257
        assert self.failedCheckSystemChecksum.description == "updated"

        assert self.failedCheckSystemChecksum.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemChecksum.update("not_a_dict") == False
        assert self.failedCheckSystemChecksum.update({"readOnly": True}) == True
        assert self.failedCheckSystemChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemChecksum.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedCheckSystemChecksum.checksum
        assert "checksum" not in self.failedCheckSystemChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemChecksum(readOnly=False)
        assert target.from_dict(self.failedCheckSystemChecksum.to_dict()) == True
        assert target == self.failedCheckSystemChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemChecksum)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.failedCheckSystemChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemChecksum.uuid == "restored-uuid"
        assert self.failedCheckSystemChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemChecksum.checksum
        assert self.failedCheckSystemChecksum.restore_identity({}) == False
        assert self.failedCheckSystemChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemChecksum.clone()
            assert clone.uuid != self.failedCheckSystemChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemChecksum = self.build_failedCheckSystemChecksum(readOnly=True)
        assert lockedFailedCheckSystemChecksum.unlock() == True
        assert lockedFailedCheckSystemChecksum.instanceVersion == 2
        assert lockedFailedCheckSystemChecksum.unlock() == False
        assert lockedFailedCheckSystemChecksum.instanceVersion == 2
