"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.invalidSystemChecksum import *

class Test_invalidSystemChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidSystemChecksum

            attribute:
                invalidSystemChecksum: class to test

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
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_invalidSystemChecksum(self, readOnly: bool = False):
        return InvalidSystemChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidSystemChecksum",
            event="invalid system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidSystemChecksum",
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
            self.invalidSystemChecksum = self.build_invalidSystemChecksum()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.invalidSystemChecksum, InvalidSystemChecksum)
        assert isinstance(self.invalidSystemChecksum, SystemAccessError)
        assert isinstance(self.invalidSystemChecksum, SystemError)
        assert isinstance(self.invalidSystemChecksum, SystemEvent)
        assert isinstance(self.invalidSystemChecksum, ClassAccessError)
        assert isinstance(self.invalidSystemChecksum, ClassAccessEvent)
        assert isinstance(self.invalidSystemChecksum, ClassError)
        assert isinstance(self.invalidSystemChecksum, ClassEvent)
        assert isinstance(self.invalidSystemChecksum, Error)
        assert isinstance(self.invalidSystemChecksum, Event)
        assert isinstance(self.invalidSystemChecksum, MainClass)
        assert isinstance(self.invalidSystemChecksum, Exception)

        assert self.invalidSystemChecksum.id == 1
        assert self.invalidSystemChecksum.expectedChecksum == "aaaaaaaa"
        assert self.invalidSystemChecksum.actualChecksum == "bbbbbbbb"
        assert self.invalidSystemChecksum.accessorName == "test user"
        assert self.invalidSystemChecksum.accessType == "read"
        assert self.invalidSystemChecksum.targetSystemName == "office-computer"
        assert self.invalidSystemChecksum.targetSystemMachine == "AMD64"
        assert self.invalidSystemChecksum.targetSystemComponentCount == 4
        assert self.invalidSystemChecksum.targetId == 42
        assert self.invalidSystemChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.invalidSystemChecksum.targetClassName == "TestTarget"
        assert self.invalidSystemChecksum.targetClassId == 10
        assert self.invalidSystemChecksum.targetClassCode == 256
        assert self.invalidSystemChecksum.eventType == "invalidSystemChecksum"
        assert self.invalidSystemChecksum.event == "invalid system checksum"
        assert self.invalidSystemChecksum.classType == "InvalidSystemChecksum"
        assert self.invalidSystemChecksum.className == "InvalidSystemChecksum"
        assert self.invalidSystemChecksum.isConform == True

    def test_creation(self):
        defaultInvalidSystemChecksum = InvalidSystemChecksum()
        assert defaultInvalidSystemChecksum.id == 0
        assert defaultInvalidSystemChecksum.readOnly == True
        assert defaultInvalidSystemChecksum.expectedChecksum == ""
        assert defaultInvalidSystemChecksum.actualChecksum == ""
        assert defaultInvalidSystemChecksum.accessorName == ""
        assert defaultInvalidSystemChecksum.accessType == "verify"
        assert defaultInvalidSystemChecksum.targetSystemName == ""
        assert defaultInvalidSystemChecksum.targetSystemMachine == ""
        assert defaultInvalidSystemChecksum.targetSystemComponentCount == 0
        assert defaultInvalidSystemChecksum.targetId == 0
        assert defaultInvalidSystemChecksum.targetClassUuid == ""
        assert defaultInvalidSystemChecksum.targetClassName == ""
        assert defaultInvalidSystemChecksum.targetClassId == 0
        assert defaultInvalidSystemChecksum.targetClassCode == 0
        assert defaultInvalidSystemChecksum.eventType == "systemAccessError"
        assert defaultInvalidSystemChecksum.event == "invalid system checksum"
        assert defaultInvalidSystemChecksum.eventCode == 422
        assert defaultInvalidSystemChecksum.eventLevel == 3
        assert defaultInvalidSystemChecksum.classType == "InvalidSystemChecksum"
        assert defaultInvalidSystemChecksum.className == "InvalidSystemChecksum"
        assert defaultInvalidSystemChecksum.isConform == True

        with self.assertRaises(InvalidSystemChecksum):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(SystemAccessError):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(SystemError):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(SystemEvent):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(ClassError):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(ClassEvent):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(Error):
            raise defaultInvalidSystemChecksum
        with self.assertRaises(Event):
            raise defaultInvalidSystemChecksum

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
                InvalidSystemChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.invalidSystemChecksum.to_dict()
        createdInvalidSystemChecksum = InvalidSystemChecksum.__init_from_dict__(validDict)
        assert isinstance(createdInvalidSystemChecksum, InvalidSystemChecksum)
        assert createdInvalidSystemChecksum == self.invalidSystemChecksum
        assert createdInvalidSystemChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            InvalidSystemChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidSystemChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdInvalidSystemChecksum = InvalidSystemChecksum.__init_from_json__(self.invalidSystemChecksum.to_json())
        assert isinstance(createdInvalidSystemChecksum, InvalidSystemChecksum)
        assert createdInvalidSystemChecksum == self.invalidSystemChecksum

        with self.assertRaises(TypeError):
            InvalidSystemChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidSystemChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdInvalidSystemChecksum = InvalidSystemChecksum.__init_from_bytes__(self.invalidSystemChecksum.to_bytes())
        assert isinstance(createdInvalidSystemChecksum, InvalidSystemChecksum)
        assert createdInvalidSystemChecksum == self.invalidSystemChecksum

        with self.assertRaises(TypeError):
            InvalidSystemChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidSystemChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("expectedChecksum", "cccccccc", 123),
            ("actualChecksum", "dddddddd", 123),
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
            setattr(self.invalidSystemChecksum, attributeName, newValue)
            assert getattr(self.invalidSystemChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidSystemChecksum, attributeName, badValue)
            assert getattr(self.invalidSystemChecksum, attributeName) == newValue

            self.invalidSystemChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.invalidSystemChecksum, attributeName, newValue)
            self.invalidSystemChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.invalidSystemChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
            value = getattr(self.invalidSystemChecksum, attributeName)
            setattr(self.invalidSystemChecksum, f"_{attributeName}", badValue)
            assert getattr(self.invalidSystemChecksum, f"check_{attributeName}_conformity")() == False
            assert self.invalidSystemChecksum.check_attributes_conformity() == False
            assert self.invalidSystemChecksum.isConform == False
            assert str(self.invalidSystemChecksum) == NOT_CONFORM_TEXT

            setattr(self.invalidSystemChecksum, f"_{attributeName}", value)
            assert getattr(self.invalidSystemChecksum, f"check_{attributeName}_conformity")() == True
            assert self.invalidSystemChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.invalidSystemChecksum.set_target_from_instance(source) == True
        assert self.invalidSystemChecksum.targetId == 55
        assert self.invalidSystemChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemChecksum.targetClassName == source.className
        assert self.invalidSystemChecksum.targetClassId == 12
        assert self.invalidSystemChecksum.targetClassCode == 0x120
        assert self.invalidSystemChecksum.targetSystemName == source.systemName
        assert self.invalidSystemChecksum.targetSystemMachine == source.systemMachine
        assert self.invalidSystemChecksum.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.invalidSystemChecksum.set_target_from_instance(badSource) == False
        assert self.invalidSystemChecksum.targetId == 55

        source._systemName = 123
        assert self.invalidSystemChecksum.set_target_from_instance(source) == False

        self.invalidSystemChecksum.lock()
        assert self.invalidSystemChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.invalidSystemChecksum.set_target_from_system(source) == True
        assert self.invalidSystemChecksum.targetId == 55
        assert self.invalidSystemChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemChecksum.targetClassName == source.className
        assert self.invalidSystemChecksum.targetClassId == 12
        assert self.invalidSystemChecksum.targetClassCode == 0x120
        assert self.invalidSystemChecksum.targetSystemName == source.systemName
        assert self.invalidSystemChecksum.targetSystemMachine == source.systemMachine
        assert self.invalidSystemChecksum.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.invalidSystemChecksum.set_target_from_system(badSource) == False
        assert self.invalidSystemChecksum.targetId == 55

        source._systemName = 123
        assert self.invalidSystemChecksum.set_target_from_system(source) == False

        self.invalidSystemChecksum.lock()
        assert self.invalidSystemChecksum.set_target_from_system(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.invalidSystemChecksum.verify_instance_checksum(source, "bad checksum") == True
        assert self.invalidSystemChecksum.expectedChecksum == "bad checksum"
        assert self.invalidSystemChecksum.actualChecksum == source.checksum
        assert self.invalidSystemChecksum.targetId == 55

        # good checksum: there is no error to fill
        assert self.invalidSystemChecksum.verify_instance_checksum(source, source.checksum) == False
        assert self.invalidSystemChecksum.verify_instance_checksum(source, 123) == False
        assert self.invalidSystemChecksum.verify_instance_checksum(SystemComponent(), "bad checksum") == False

        source._systemName = 123
        assert self.invalidSystemChecksum.verify_instance_checksum(source, "bad checksum") == False

        self.invalidSystemChecksum.lock()
        assert self.invalidSystemChecksum.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.invalidSystemChecksum.update({
            "expectedChecksum": "cccccccc",
            "actualChecksum": "dddddddd",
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
        assert self.invalidSystemChecksum.expectedChecksum == "cccccccc"
        assert self.invalidSystemChecksum.actualChecksum == "dddddddd"
        assert self.invalidSystemChecksum.accessorName == "new user"
        assert self.invalidSystemChecksum.accessType == "write"
        assert self.invalidSystemChecksum.targetSystemName == "new-computer"
        assert self.invalidSystemChecksum.targetSystemMachine == "arm64"
        assert self.invalidSystemChecksum.targetSystemComponentCount == 5
        assert self.invalidSystemChecksum.targetId == 43
        assert self.invalidSystemChecksum.targetClassUuid == "new-target-uuid"
        assert self.invalidSystemChecksum.targetClassName == "NewTarget"
        assert self.invalidSystemChecksum.targetClassId == 11
        assert self.invalidSystemChecksum.targetClassCode == 257
        assert self.invalidSystemChecksum.description == "updated"

        assert self.invalidSystemChecksum.update({"unknownKey": 1}) == False
        assert self.invalidSystemChecksum.update("not_a_dict") == False
        assert self.invalidSystemChecksum.update({"readOnly": True}) == True
        assert self.invalidSystemChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.invalidSystemChecksum.to_dict()
        assert data["expectedChecksum"] == "aaaaaaaa"
        assert data["actualChecksum"] == "bbbbbbbb"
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
        assert data["checksum"] == self.invalidSystemChecksum.checksum
        assert "checksum" not in self.invalidSystemChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = InvalidSystemChecksum(readOnly=False)
        assert target.from_dict(self.invalidSystemChecksum.to_dict()) == True
        assert target == self.invalidSystemChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.invalidSystemChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.invalidSystemChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.invalidSystemChecksum)
        assert "expectedChecksum: aaaaaaaa" in text
        assert "actualChecksum: bbbbbbbb" in text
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
        assert self.invalidSystemChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.invalidSystemChecksum.uuid == "restored-uuid"
        assert self.invalidSystemChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.invalidSystemChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.invalidSystemChecksum.checksum
        assert self.invalidSystemChecksum.restore_identity({}) == False
        assert self.invalidSystemChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.invalidSystemChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.invalidSystemChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.invalidSystemChecksum.clone()
            assert clone.uuid != self.invalidSystemChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.invalidSystemChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedInvalidSystemChecksum = self.build_invalidSystemChecksum(readOnly=True)
        assert lockedInvalidSystemChecksum.unlock() == True
        assert lockedInvalidSystemChecksum.instanceVersion == 2
        assert lockedInvalidSystemChecksum.unlock() == False
        assert lockedInvalidSystemChecksum.instanceVersion == 2
