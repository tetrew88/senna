"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedInspectSystem import *

class Test_failedInspectSystem_u(unittest.TestCase):
    """
        testing class of the FailedInspectSystem

            attribute:
                failedInspectSystem: class to test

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

    def build_failedInspectSystem(self, readOnly: bool = False):
        return FailedInspectSystem(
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
            eventType="failedInspectSystem",
            event="failed inspect system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectSystem",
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
            self.failedInspectSystem = self.build_failedInspectSystem()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInspectSystem, FailedInspectSystem)
        assert isinstance(self.failedInspectSystem, SystemAccessError)
        assert isinstance(self.failedInspectSystem, SystemError)
        assert isinstance(self.failedInspectSystem, SystemEvent)
        assert isinstance(self.failedInspectSystem, ClassAccessError)
        assert isinstance(self.failedInspectSystem, ClassAccessEvent)
        assert isinstance(self.failedInspectSystem, ClassError)
        assert isinstance(self.failedInspectSystem, ClassEvent)
        assert isinstance(self.failedInspectSystem, Error)
        assert isinstance(self.failedInspectSystem, Event)
        assert isinstance(self.failedInspectSystem, MainClass)
        assert isinstance(self.failedInspectSystem, Exception)

        assert self.failedInspectSystem.id == 1
        assert self.failedInspectSystem.accessorName == "test user"
        assert self.failedInspectSystem.accessType == "read"
        assert self.failedInspectSystem.targetSystemName == "office-computer"
        assert self.failedInspectSystem.targetSystemMachine == "AMD64"
        assert self.failedInspectSystem.targetSystemComponentCount == 4
        assert self.failedInspectSystem.targetId == 42
        assert self.failedInspectSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInspectSystem.targetClassName == "TestTarget"
        assert self.failedInspectSystem.targetClassId == 10
        assert self.failedInspectSystem.targetClassCode == 256
        assert self.failedInspectSystem.eventType == "failedInspectSystem"
        assert self.failedInspectSystem.event == "failed inspect system"
        assert self.failedInspectSystem.classType == "FailedInspectSystem"
        assert self.failedInspectSystem.className == "FailedInspectSystem"
        assert self.failedInspectSystem.isConform == True

    def test_creation(self):
        defaultFailedInspectSystem = FailedInspectSystem()
        assert defaultFailedInspectSystem.id == 0
        assert defaultFailedInspectSystem.readOnly == True
        assert defaultFailedInspectSystem.accessorName == ""
        assert defaultFailedInspectSystem.accessType == "inspect"
        assert defaultFailedInspectSystem.targetSystemName == ""
        assert defaultFailedInspectSystem.targetSystemMachine == ""
        assert defaultFailedInspectSystem.targetSystemComponentCount == 0
        assert defaultFailedInspectSystem.targetId == 0
        assert defaultFailedInspectSystem.targetClassUuid == ""
        assert defaultFailedInspectSystem.targetClassName == ""
        assert defaultFailedInspectSystem.targetClassId == 0
        assert defaultFailedInspectSystem.targetClassCode == 0
        assert defaultFailedInspectSystem.eventType == "systemAccessError"
        assert defaultFailedInspectSystem.event == "failed inspect system"
        assert defaultFailedInspectSystem.eventCode == 500
        assert defaultFailedInspectSystem.eventLevel == 2
        assert defaultFailedInspectSystem.classType == "FailedInspectSystem"
        assert defaultFailedInspectSystem.className == "FailedInspectSystem"
        assert defaultFailedInspectSystem.isConform == True

        with self.assertRaises(FailedInspectSystem):
            raise defaultFailedInspectSystem
        with self.assertRaises(SystemAccessError):
            raise defaultFailedInspectSystem
        with self.assertRaises(SystemError):
            raise defaultFailedInspectSystem
        with self.assertRaises(SystemEvent):
            raise defaultFailedInspectSystem
        with self.assertRaises(ClassAccessError):
            raise defaultFailedInspectSystem
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedInspectSystem
        with self.assertRaises(ClassError):
            raise defaultFailedInspectSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedInspectSystem
        with self.assertRaises(Error):
            raise defaultFailedInspectSystem
        with self.assertRaises(Event):
            raise defaultFailedInspectSystem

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
                FailedInspectSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInspectSystem.to_dict()
        createdFailedInspectSystem = FailedInspectSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedInspectSystem, FailedInspectSystem)
        assert createdFailedInspectSystem == self.failedInspectSystem
        assert createdFailedInspectSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInspectSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInspectSystem = FailedInspectSystem.__init_from_json__(self.failedInspectSystem.to_json())
        assert isinstance(createdFailedInspectSystem, FailedInspectSystem)
        assert createdFailedInspectSystem == self.failedInspectSystem

        with self.assertRaises(TypeError):
            FailedInspectSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInspectSystem = FailedInspectSystem.__init_from_bytes__(self.failedInspectSystem.to_bytes())
        assert isinstance(createdFailedInspectSystem, FailedInspectSystem)
        assert createdFailedInspectSystem == self.failedInspectSystem

        with self.assertRaises(TypeError):
            FailedInspectSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInspectSystem, attributeName, newValue)
            assert getattr(self.failedInspectSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInspectSystem, attributeName, badValue)
            assert getattr(self.failedInspectSystem, attributeName) == newValue

            self.failedInspectSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInspectSystem, attributeName, newValue)
            self.failedInspectSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInspectSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedInspectSystem, attributeName)
            setattr(self.failedInspectSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedInspectSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedInspectSystem.check_attributes_conformity() == False
            assert self.failedInspectSystem.isConform == False
            assert str(self.failedInspectSystem) == NOT_CONFORM_TEXT

            setattr(self.failedInspectSystem, f"_{attributeName}", value)
            assert getattr(self.failedInspectSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedInspectSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInspectSystem.set_target_from_instance(source) == True
        assert self.failedInspectSystem.targetId == 55
        assert self.failedInspectSystem.targetClassUuid == source.uuid
        assert self.failedInspectSystem.targetClassName == source.className
        assert self.failedInspectSystem.targetClassId == 12
        assert self.failedInspectSystem.targetClassCode == 0x120
        assert self.failedInspectSystem.targetSystemName == source.systemName
        assert self.failedInspectSystem.targetSystemMachine == source.systemMachine
        assert self.failedInspectSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedInspectSystem.set_target_from_instance(badSource) == False
        assert self.failedInspectSystem.targetId == 55

        source._systemName = 123
        assert self.failedInspectSystem.set_target_from_instance(source) == False

        self.failedInspectSystem.lock()
        assert self.failedInspectSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedInspectSystem.set_target_from_system(source) == True
        assert self.failedInspectSystem.targetId == 55
        assert self.failedInspectSystem.targetClassUuid == source.uuid
        assert self.failedInspectSystem.targetClassName == source.className
        assert self.failedInspectSystem.targetClassId == 12
        assert self.failedInspectSystem.targetClassCode == 0x120
        assert self.failedInspectSystem.targetSystemName == source.systemName
        assert self.failedInspectSystem.targetSystemMachine == source.systemMachine
        assert self.failedInspectSystem.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedInspectSystem.set_target_from_system(badSource) == False
        assert self.failedInspectSystem.targetId == 55

        source._systemName = 123
        assert self.failedInspectSystem.set_target_from_system(source) == False

        self.failedInspectSystem.lock()
        assert self.failedInspectSystem.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInspectSystem.update({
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
        assert self.failedInspectSystem.accessorName == "new user"
        assert self.failedInspectSystem.accessType == "write"
        assert self.failedInspectSystem.targetSystemName == "new-computer"
        assert self.failedInspectSystem.targetSystemMachine == "arm64"
        assert self.failedInspectSystem.targetSystemComponentCount == 5
        assert self.failedInspectSystem.targetId == 43
        assert self.failedInspectSystem.targetClassUuid == "new-target-uuid"
        assert self.failedInspectSystem.targetClassName == "NewTarget"
        assert self.failedInspectSystem.targetClassId == 11
        assert self.failedInspectSystem.targetClassCode == 257
        assert self.failedInspectSystem.description == "updated"

        assert self.failedInspectSystem.update({"unknownKey": 1}) == False
        assert self.failedInspectSystem.update("not_a_dict") == False
        assert self.failedInspectSystem.update({"readOnly": True}) == True
        assert self.failedInspectSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInspectSystem.to_dict()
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
        assert data["checksum"] == self.failedInspectSystem.checksum
        assert "checksum" not in self.failedInspectSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInspectSystem(readOnly=False)
        assert target.from_dict(self.failedInspectSystem.to_dict()) == True
        assert target == self.failedInspectSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInspectSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInspectSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInspectSystem)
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
        assert self.failedInspectSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInspectSystem.uuid == "restored-uuid"
        assert self.failedInspectSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInspectSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInspectSystem.checksum
        assert self.failedInspectSystem.restore_identity({}) == False
        assert self.failedInspectSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInspectSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInspectSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInspectSystem.clone()
            assert clone.uuid != self.failedInspectSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInspectSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInspectSystem = self.build_failedInspectSystem(readOnly=True)
        assert lockedFailedInspectSystem.unlock() == True
        assert lockedFailedInspectSystem.instanceVersion == 2
        assert lockedFailedInspectSystem.unlock() == False
        assert lockedFailedInspectSystem.instanceVersion == 2
