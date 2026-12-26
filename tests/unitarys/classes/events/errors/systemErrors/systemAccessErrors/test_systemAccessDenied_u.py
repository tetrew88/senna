"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessDenied import *

class Test_systemAccessDenied_u(unittest.TestCase):
    """
        testing class of the SystemAccessDenied

            attribute:
                systemAccessDenied: class to test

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

    def build_systemAccessDenied(self, readOnly: bool = False):
        return SystemAccessDenied(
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
            eventType="systemAccessDenied",
            event="system access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemAccessDenied",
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
            self.systemAccessDenied = self.build_systemAccessDenied()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemAccessDenied, SystemAccessDenied)
        assert isinstance(self.systemAccessDenied, SystemAccessError)
        assert isinstance(self.systemAccessDenied, SystemError)
        assert isinstance(self.systemAccessDenied, SystemEvent)
        assert isinstance(self.systemAccessDenied, ClassAccessError)
        assert isinstance(self.systemAccessDenied, ClassAccessEvent)
        assert isinstance(self.systemAccessDenied, ClassError)
        assert isinstance(self.systemAccessDenied, ClassEvent)
        assert isinstance(self.systemAccessDenied, Error)
        assert isinstance(self.systemAccessDenied, Event)
        assert isinstance(self.systemAccessDenied, MainClass)
        assert isinstance(self.systemAccessDenied, Exception)

        assert self.systemAccessDenied.id == 1
        assert self.systemAccessDenied.accessorName == "test user"
        assert self.systemAccessDenied.accessType == "read"
        assert self.systemAccessDenied.targetSystemName == "office-computer"
        assert self.systemAccessDenied.targetSystemMachine == "AMD64"
        assert self.systemAccessDenied.targetSystemComponentCount == 4
        assert self.systemAccessDenied.targetId == 42
        assert self.systemAccessDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.systemAccessDenied.targetClassName == "TestTarget"
        assert self.systemAccessDenied.targetClassId == 10
        assert self.systemAccessDenied.targetClassCode == 256
        assert self.systemAccessDenied.eventType == "systemAccessDenied"
        assert self.systemAccessDenied.event == "system access denied"
        assert self.systemAccessDenied.classType == "SystemAccessDenied"
        assert self.systemAccessDenied.className == "SystemAccessDenied"
        assert self.systemAccessDenied.isConform == True

    def test_creation(self):
        defaultSystemAccessDenied = SystemAccessDenied()
        assert defaultSystemAccessDenied.id == 0
        assert defaultSystemAccessDenied.readOnly == True
        assert defaultSystemAccessDenied.accessorName == ""
        assert defaultSystemAccessDenied.accessType == "read"
        assert defaultSystemAccessDenied.targetSystemName == ""
        assert defaultSystemAccessDenied.targetSystemMachine == ""
        assert defaultSystemAccessDenied.targetSystemComponentCount == 0
        assert defaultSystemAccessDenied.targetId == 0
        assert defaultSystemAccessDenied.targetClassUuid == ""
        assert defaultSystemAccessDenied.targetClassName == ""
        assert defaultSystemAccessDenied.targetClassId == 0
        assert defaultSystemAccessDenied.targetClassCode == 0
        assert defaultSystemAccessDenied.eventType == "systemAccessError"
        assert defaultSystemAccessDenied.event == "system access denied"
        assert defaultSystemAccessDenied.eventCode == 403
        assert defaultSystemAccessDenied.eventLevel == 3
        assert defaultSystemAccessDenied.classType == "SystemAccessDenied"
        assert defaultSystemAccessDenied.className == "SystemAccessDenied"
        assert defaultSystemAccessDenied.isConform == True

        with self.assertRaises(SystemAccessDenied):
            raise defaultSystemAccessDenied
        with self.assertRaises(SystemAccessError):
            raise defaultSystemAccessDenied
        with self.assertRaises(SystemError):
            raise defaultSystemAccessDenied
        with self.assertRaises(SystemEvent):
            raise defaultSystemAccessDenied
        with self.assertRaises(ClassAccessError):
            raise defaultSystemAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemAccessDenied
        with self.assertRaises(ClassError):
            raise defaultSystemAccessDenied
        with self.assertRaises(ClassEvent):
            raise defaultSystemAccessDenied
        with self.assertRaises(Error):
            raise defaultSystemAccessDenied
        with self.assertRaises(Event):
            raise defaultSystemAccessDenied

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
                SystemAccessDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemAccessDenied.to_dict()
        createdSystemAccessDenied = SystemAccessDenied.__init_from_dict__(validDict)
        assert isinstance(createdSystemAccessDenied, SystemAccessDenied)
        assert createdSystemAccessDenied == self.systemAccessDenied
        assert createdSystemAccessDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemAccessDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemAccessDenied = SystemAccessDenied.__init_from_json__(self.systemAccessDenied.to_json())
        assert isinstance(createdSystemAccessDenied, SystemAccessDenied)
        assert createdSystemAccessDenied == self.systemAccessDenied

        with self.assertRaises(TypeError):
            SystemAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemAccessDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemAccessDenied = SystemAccessDenied.__init_from_bytes__(self.systemAccessDenied.to_bytes())
        assert isinstance(createdSystemAccessDenied, SystemAccessDenied)
        assert createdSystemAccessDenied == self.systemAccessDenied

        with self.assertRaises(TypeError):
            SystemAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemAccessDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemAccessDenied, attributeName, newValue)
            assert getattr(self.systemAccessDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemAccessDenied, attributeName, badValue)
            assert getattr(self.systemAccessDenied, attributeName) == newValue

            self.systemAccessDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemAccessDenied, attributeName, newValue)
            self.systemAccessDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemAccessDenied.check_attributes_conformity() == True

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
            value = getattr(self.systemAccessDenied, attributeName)
            setattr(self.systemAccessDenied, f"_{attributeName}", badValue)
            assert getattr(self.systemAccessDenied, f"check_{attributeName}_conformity")() == False
            assert self.systemAccessDenied.check_attributes_conformity() == False
            assert self.systemAccessDenied.isConform == False
            assert str(self.systemAccessDenied) == NOT_CONFORM_TEXT

            setattr(self.systemAccessDenied, f"_{attributeName}", value)
            assert getattr(self.systemAccessDenied, f"check_{attributeName}_conformity")() == True
            assert self.systemAccessDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemAccessDenied.set_target_from_instance(source) == True
        assert self.systemAccessDenied.targetId == 55
        assert self.systemAccessDenied.targetClassUuid == source.uuid
        assert self.systemAccessDenied.targetClassName == source.className
        assert self.systemAccessDenied.targetClassId == 12
        assert self.systemAccessDenied.targetClassCode == 0x120
        assert self.systemAccessDenied.targetSystemName == source.systemName
        assert self.systemAccessDenied.targetSystemMachine == source.systemMachine
        assert self.systemAccessDenied.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemAccessDenied.set_target_from_instance(badSource) == False
        assert self.systemAccessDenied.targetId == 55

        source._systemName = 123
        assert self.systemAccessDenied.set_target_from_instance(source) == False

        self.systemAccessDenied.lock()
        assert self.systemAccessDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemAccessDenied.set_target_from_system(source) == True
        assert self.systemAccessDenied.targetId == 55
        assert self.systemAccessDenied.targetClassUuid == source.uuid
        assert self.systemAccessDenied.targetClassName == source.className
        assert self.systemAccessDenied.targetClassId == 12
        assert self.systemAccessDenied.targetClassCode == 0x120
        assert self.systemAccessDenied.targetSystemName == source.systemName
        assert self.systemAccessDenied.targetSystemMachine == source.systemMachine
        assert self.systemAccessDenied.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemAccessDenied.set_target_from_system(badSource) == False
        assert self.systemAccessDenied.targetId == 55

        source._systemName = 123
        assert self.systemAccessDenied.set_target_from_system(source) == False

        self.systemAccessDenied.lock()
        assert self.systemAccessDenied.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemAccessDenied.update({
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
        assert self.systemAccessDenied.accessorName == "new user"
        assert self.systemAccessDenied.accessType == "write"
        assert self.systemAccessDenied.targetSystemName == "new-computer"
        assert self.systemAccessDenied.targetSystemMachine == "arm64"
        assert self.systemAccessDenied.targetSystemComponentCount == 5
        assert self.systemAccessDenied.targetId == 43
        assert self.systemAccessDenied.targetClassUuid == "new-target-uuid"
        assert self.systemAccessDenied.targetClassName == "NewTarget"
        assert self.systemAccessDenied.targetClassId == 11
        assert self.systemAccessDenied.targetClassCode == 257
        assert self.systemAccessDenied.description == "updated"

        assert self.systemAccessDenied.update({"unknownKey": 1}) == False
        assert self.systemAccessDenied.update("not_a_dict") == False
        assert self.systemAccessDenied.update({"readOnly": True}) == True
        assert self.systemAccessDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemAccessDenied.to_dict()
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
        assert data["checksum"] == self.systemAccessDenied.checksum
        assert "checksum" not in self.systemAccessDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemAccessDenied(readOnly=False)
        assert target.from_dict(self.systemAccessDenied.to_dict()) == True
        assert target == self.systemAccessDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemAccessDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemAccessDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemAccessDenied)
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
        assert self.systemAccessDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemAccessDenied.uuid == "restored-uuid"
        assert self.systemAccessDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemAccessDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemAccessDenied.checksum
        assert self.systemAccessDenied.restore_identity({}) == False
        assert self.systemAccessDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemAccessDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemAccessDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemAccessDenied.clone()
            assert clone.uuid != self.systemAccessDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemAccessDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemAccessDenied = self.build_systemAccessDenied(readOnly=True)
        assert lockedSystemAccessDenied.unlock() == True
        assert lockedSystemAccessDenied.instanceVersion == 2
        assert lockedSystemAccessDenied.unlock() == False
        assert lockedSystemAccessDenied.instanceVersion == 2
