"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedGetSystemInformations import *

class Test_failedGetSystemInformations_u(unittest.TestCase):
    """
        testing class of the FailedGetSystemInformations

            attribute:
                failedGetSystemInformations: class to test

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

    def build_failedGetSystemInformations(self, readOnly: bool = False):
        return FailedGetSystemInformations(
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
            eventType="failedGetSystemInformations",
            event="failed get system informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetSystemInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetSystemInformations",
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
            self.failedGetSystemInformations = self.build_failedGetSystemInformations()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedGetSystemInformations, FailedGetSystemInformations)
        assert isinstance(self.failedGetSystemInformations, SystemAccessError)
        assert isinstance(self.failedGetSystemInformations, SystemError)
        assert isinstance(self.failedGetSystemInformations, SystemEvent)
        assert isinstance(self.failedGetSystemInformations, ClassAccessError)
        assert isinstance(self.failedGetSystemInformations, ClassAccessEvent)
        assert isinstance(self.failedGetSystemInformations, ClassError)
        assert isinstance(self.failedGetSystemInformations, ClassEvent)
        assert isinstance(self.failedGetSystemInformations, Error)
        assert isinstance(self.failedGetSystemInformations, Event)
        assert isinstance(self.failedGetSystemInformations, MainClass)
        assert isinstance(self.failedGetSystemInformations, Exception)

        assert self.failedGetSystemInformations.id == 1
        assert self.failedGetSystemInformations.accessorName == "test user"
        assert self.failedGetSystemInformations.accessType == "read"
        assert self.failedGetSystemInformations.targetSystemName == "office-computer"
        assert self.failedGetSystemInformations.targetSystemMachine == "AMD64"
        assert self.failedGetSystemInformations.targetSystemComponentCount == 4
        assert self.failedGetSystemInformations.targetId == 42
        assert self.failedGetSystemInformations.targetClassUuid == "test-target-uuid-1234"
        assert self.failedGetSystemInformations.targetClassName == "TestTarget"
        assert self.failedGetSystemInformations.targetClassId == 10
        assert self.failedGetSystemInformations.targetClassCode == 256
        assert self.failedGetSystemInformations.eventType == "failedGetSystemInformations"
        assert self.failedGetSystemInformations.event == "failed get system informations"
        assert self.failedGetSystemInformations.classType == "FailedGetSystemInformations"
        assert self.failedGetSystemInformations.className == "FailedGetSystemInformations"
        assert self.failedGetSystemInformations.isConform == True

    def test_creation(self):
        defaultFailedGetSystemInformations = FailedGetSystemInformations()
        assert defaultFailedGetSystemInformations.id == 0
        assert defaultFailedGetSystemInformations.readOnly == True
        assert defaultFailedGetSystemInformations.accessorName == ""
        assert defaultFailedGetSystemInformations.accessType == "inspect"
        assert defaultFailedGetSystemInformations.targetSystemName == ""
        assert defaultFailedGetSystemInformations.targetSystemMachine == ""
        assert defaultFailedGetSystemInformations.targetSystemComponentCount == 0
        assert defaultFailedGetSystemInformations.targetId == 0
        assert defaultFailedGetSystemInformations.targetClassUuid == ""
        assert defaultFailedGetSystemInformations.targetClassName == ""
        assert defaultFailedGetSystemInformations.targetClassId == 0
        assert defaultFailedGetSystemInformations.targetClassCode == 0
        assert defaultFailedGetSystemInformations.eventType == "systemAccessError"
        assert defaultFailedGetSystemInformations.event == "failed get system informations"
        assert defaultFailedGetSystemInformations.eventCode == 500
        assert defaultFailedGetSystemInformations.eventLevel == 2
        assert defaultFailedGetSystemInformations.classType == "FailedGetSystemInformations"
        assert defaultFailedGetSystemInformations.className == "FailedGetSystemInformations"
        assert defaultFailedGetSystemInformations.isConform == True

        with self.assertRaises(FailedGetSystemInformations):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(SystemAccessError):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(SystemError):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(SystemEvent):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(ClassAccessError):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(ClassError):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(ClassEvent):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(Error):
            raise defaultFailedGetSystemInformations
        with self.assertRaises(Event):
            raise defaultFailedGetSystemInformations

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
                FailedGetSystemInformations(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedGetSystemInformations.to_dict()
        createdFailedGetSystemInformations = FailedGetSystemInformations.__init_from_dict__(validDict)
        assert isinstance(createdFailedGetSystemInformations, FailedGetSystemInformations)
        assert createdFailedGetSystemInformations == self.failedGetSystemInformations
        assert createdFailedGetSystemInformations.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedGetSystemInformations.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemInformations.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedGetSystemInformations = FailedGetSystemInformations.__init_from_json__(self.failedGetSystemInformations.to_json())
        assert isinstance(createdFailedGetSystemInformations, FailedGetSystemInformations)
        assert createdFailedGetSystemInformations == self.failedGetSystemInformations

        with self.assertRaises(TypeError):
            FailedGetSystemInformations.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemInformations.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedGetSystemInformations = FailedGetSystemInformations.__init_from_bytes__(self.failedGetSystemInformations.to_bytes())
        assert isinstance(createdFailedGetSystemInformations, FailedGetSystemInformations)
        assert createdFailedGetSystemInformations == self.failedGetSystemInformations

        with self.assertRaises(TypeError):
            FailedGetSystemInformations.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemInformations.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedGetSystemInformations, attributeName, newValue)
            assert getattr(self.failedGetSystemInformations, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetSystemInformations, attributeName, badValue)
            assert getattr(self.failedGetSystemInformations, attributeName) == newValue

            self.failedGetSystemInformations.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedGetSystemInformations, attributeName, newValue)
            self.failedGetSystemInformations.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedGetSystemInformations.check_attributes_conformity() == True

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
            value = getattr(self.failedGetSystemInformations, attributeName)
            setattr(self.failedGetSystemInformations, f"_{attributeName}", badValue)
            assert getattr(self.failedGetSystemInformations, f"check_{attributeName}_conformity")() == False
            assert self.failedGetSystemInformations.check_attributes_conformity() == False
            assert self.failedGetSystemInformations.isConform == False
            assert str(self.failedGetSystemInformations) == NOT_CONFORM_TEXT

            setattr(self.failedGetSystemInformations, f"_{attributeName}", value)
            assert getattr(self.failedGetSystemInformations, f"check_{attributeName}_conformity")() == True
            assert self.failedGetSystemInformations.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedGetSystemInformations.set_target_from_instance(source) == True
        assert self.failedGetSystemInformations.targetId == 55
        assert self.failedGetSystemInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemInformations.targetClassName == source.className
        assert self.failedGetSystemInformations.targetClassId == 12
        assert self.failedGetSystemInformations.targetClassCode == 0x120
        assert self.failedGetSystemInformations.targetSystemName == source.systemName
        assert self.failedGetSystemInformations.targetSystemMachine == source.systemMachine
        assert self.failedGetSystemInformations.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedGetSystemInformations.set_target_from_instance(badSource) == False
        assert self.failedGetSystemInformations.targetId == 55

        source._systemName = 123
        assert self.failedGetSystemInformations.set_target_from_instance(source) == False

        self.failedGetSystemInformations.lock()
        assert self.failedGetSystemInformations.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedGetSystemInformations.set_target_from_system(source) == True
        assert self.failedGetSystemInformations.targetId == 55
        assert self.failedGetSystemInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemInformations.targetClassName == source.className
        assert self.failedGetSystemInformations.targetClassId == 12
        assert self.failedGetSystemInformations.targetClassCode == 0x120
        assert self.failedGetSystemInformations.targetSystemName == source.systemName
        assert self.failedGetSystemInformations.targetSystemMachine == source.systemMachine
        assert self.failedGetSystemInformations.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedGetSystemInformations.set_target_from_system(badSource) == False
        assert self.failedGetSystemInformations.targetId == 55

        source._systemName = 123
        assert self.failedGetSystemInformations.set_target_from_system(source) == False

        self.failedGetSystemInformations.lock()
        assert self.failedGetSystemInformations.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedGetSystemInformations.update({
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
        assert self.failedGetSystemInformations.accessorName == "new user"
        assert self.failedGetSystemInformations.accessType == "write"
        assert self.failedGetSystemInformations.targetSystemName == "new-computer"
        assert self.failedGetSystemInformations.targetSystemMachine == "arm64"
        assert self.failedGetSystemInformations.targetSystemComponentCount == 5
        assert self.failedGetSystemInformations.targetId == 43
        assert self.failedGetSystemInformations.targetClassUuid == "new-target-uuid"
        assert self.failedGetSystemInformations.targetClassName == "NewTarget"
        assert self.failedGetSystemInformations.targetClassId == 11
        assert self.failedGetSystemInformations.targetClassCode == 257
        assert self.failedGetSystemInformations.description == "updated"

        assert self.failedGetSystemInformations.update({"unknownKey": 1}) == False
        assert self.failedGetSystemInformations.update("not_a_dict") == False
        assert self.failedGetSystemInformations.update({"readOnly": True}) == True
        assert self.failedGetSystemInformations.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedGetSystemInformations.to_dict()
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
        assert data["checksum"] == self.failedGetSystemInformations.checksum
        assert "checksum" not in self.failedGetSystemInformations.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedGetSystemInformations(readOnly=False)
        assert target.from_dict(self.failedGetSystemInformations.to_dict()) == True
        assert target == self.failedGetSystemInformations

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedGetSystemInformations.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedGetSystemInformations.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedGetSystemInformations)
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
        assert self.failedGetSystemInformations.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedGetSystemInformations.uuid == "restored-uuid"
        assert self.failedGetSystemInformations.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedGetSystemInformations.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedGetSystemInformations.checksum
        assert self.failedGetSystemInformations.restore_identity({}) == False
        assert self.failedGetSystemInformations.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedGetSystemInformations.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedGetSystemInformations.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedGetSystemInformations.clone()
            assert clone.uuid != self.failedGetSystemInformations.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedGetSystemInformations.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedGetSystemInformations = self.build_failedGetSystemInformations(readOnly=True)
        assert lockedFailedGetSystemInformations.unlock() == True
        assert lockedFailedGetSystemInformations.instanceVersion == 2
        assert lockedFailedGetSystemInformations.unlock() == False
        assert lockedFailedGetSystemInformations.instanceVersion == 2
