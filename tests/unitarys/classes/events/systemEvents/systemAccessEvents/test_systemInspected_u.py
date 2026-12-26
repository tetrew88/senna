"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemInspected import *

class Test_systemInspected_u(unittest.TestCase):
    """
        testing class of the SystemInspected

            attribute:
                systemInspected: class to test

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

    def build_systemInspected(self, readOnly: bool = False):
        return SystemInspected(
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
            eventType="systemInspected",
            event="system inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemInspected",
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
            self.systemInspected = self.build_systemInspected()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemInspected, SystemInspected)
        assert isinstance(self.systemInspected, SystemAccessEvent)
        assert isinstance(self.systemInspected, SystemEvent)
        assert isinstance(self.systemInspected, ClassAccessEvent)
        assert isinstance(self.systemInspected, ClassEvent)
        assert isinstance(self.systemInspected, Event)
        assert isinstance(self.systemInspected, MainClass)
        assert isinstance(self.systemInspected, Exception)

        assert self.systemInspected.id == 1
        assert self.systemInspected.accessorName == "test user"
        assert self.systemInspected.accessType == "read"
        assert self.systemInspected.targetSystemName == "office-computer"
        assert self.systemInspected.targetSystemMachine == "AMD64"
        assert self.systemInspected.targetSystemComponentCount == 4
        assert self.systemInspected.targetId == 42
        assert self.systemInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.systemInspected.targetClassName == "TestTarget"
        assert self.systemInspected.targetClassId == 10
        assert self.systemInspected.targetClassCode == 256
        assert self.systemInspected.eventType == "systemInspected"
        assert self.systemInspected.event == "system inspected"
        assert self.systemInspected.classType == "SystemInspected"
        assert self.systemInspected.className == "SystemInspected"
        assert self.systemInspected.isConform == True

    def test_creation(self):
        defaultSystemInspected = SystemInspected()
        assert defaultSystemInspected.id == 0
        assert defaultSystemInspected.readOnly == True
        assert defaultSystemInspected.accessorName == ""
        assert defaultSystemInspected.accessType == "inspect"
        assert defaultSystemInspected.targetSystemName == ""
        assert defaultSystemInspected.targetSystemMachine == ""
        assert defaultSystemInspected.targetSystemComponentCount == 0
        assert defaultSystemInspected.targetId == 0
        assert defaultSystemInspected.targetClassUuid == ""
        assert defaultSystemInspected.targetClassName == ""
        assert defaultSystemInspected.targetClassId == 0
        assert defaultSystemInspected.targetClassCode == 0
        assert defaultSystemInspected.eventType == "systemAccessEvent"
        assert defaultSystemInspected.event == "system inspected"
        assert defaultSystemInspected.eventCode == 0
        assert defaultSystemInspected.eventLevel == 0
        assert defaultSystemInspected.classType == "SystemInspected"
        assert defaultSystemInspected.className == "SystemInspected"
        assert defaultSystemInspected.isConform == True

        with self.assertRaises(SystemInspected):
            raise defaultSystemInspected
        with self.assertRaises(SystemAccessEvent):
            raise defaultSystemInspected
        with self.assertRaises(SystemEvent):
            raise defaultSystemInspected
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemInspected
        with self.assertRaises(ClassEvent):
            raise defaultSystemInspected
        with self.assertRaises(Event):
            raise defaultSystemInspected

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
                SystemInspected(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemInspected.to_dict()
        createdSystemInspected = SystemInspected.__init_from_dict__(validDict)
        assert isinstance(createdSystemInspected, SystemInspected)
        assert createdSystemInspected == self.systemInspected
        assert createdSystemInspected.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemInspected.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemInspected = SystemInspected.__init_from_json__(self.systemInspected.to_json())
        assert isinstance(createdSystemInspected, SystemInspected)
        assert createdSystemInspected == self.systemInspected

        with self.assertRaises(TypeError):
            SystemInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemInspected.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemInspected = SystemInspected.__init_from_bytes__(self.systemInspected.to_bytes())
        assert isinstance(createdSystemInspected, SystemInspected)
        assert createdSystemInspected == self.systemInspected

        with self.assertRaises(TypeError):
            SystemInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemInspected.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemInspected, attributeName, newValue)
            assert getattr(self.systemInspected, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemInspected, attributeName, badValue)
            assert getattr(self.systemInspected, attributeName) == newValue

            self.systemInspected.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemInspected, attributeName, newValue)
            self.systemInspected.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemInspected.check_attributes_conformity() == True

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
            value = getattr(self.systemInspected, attributeName)
            setattr(self.systemInspected, f"_{attributeName}", badValue)
            assert getattr(self.systemInspected, f"check_{attributeName}_conformity")() == False
            assert self.systemInspected.check_attributes_conformity() == False
            assert self.systemInspected.isConform == False
            assert str(self.systemInspected) == NOT_CONFORM_TEXT

            setattr(self.systemInspected, f"_{attributeName}", value)
            assert getattr(self.systemInspected, f"check_{attributeName}_conformity")() == True
            assert self.systemInspected.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemInspected.set_target_from_instance(source) == True
        assert self.systemInspected.targetId == 55
        assert self.systemInspected.targetClassUuid == source.uuid
        assert self.systemInspected.targetClassName == source.className
        assert self.systemInspected.targetClassId == 12
        assert self.systemInspected.targetClassCode == 0x120
        assert self.systemInspected.targetSystemName == source.systemName
        assert self.systemInspected.targetSystemMachine == source.systemMachine
        assert self.systemInspected.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemInspected.set_target_from_instance(badSource) == False
        assert self.systemInspected.targetId == 55

        source._systemName = 123
        assert self.systemInspected.set_target_from_instance(source) == False

        self.systemInspected.lock()
        assert self.systemInspected.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemInspected.set_target_from_system(source) == True
        assert self.systemInspected.targetId == 55
        assert self.systemInspected.targetClassUuid == source.uuid
        assert self.systemInspected.targetClassName == source.className
        assert self.systemInspected.targetClassId == 12
        assert self.systemInspected.targetClassCode == 0x120
        assert self.systemInspected.targetSystemName == source.systemName
        assert self.systemInspected.targetSystemMachine == source.systemMachine
        assert self.systemInspected.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemInspected.set_target_from_system(badSource) == False
        assert self.systemInspected.targetId == 55

        source._systemName = 123
        assert self.systemInspected.set_target_from_system(source) == False

        self.systemInspected.lock()
        assert self.systemInspected.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemInspected.update({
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
        assert self.systemInspected.accessorName == "new user"
        assert self.systemInspected.accessType == "write"
        assert self.systemInspected.targetSystemName == "new-computer"
        assert self.systemInspected.targetSystemMachine == "arm64"
        assert self.systemInspected.targetSystemComponentCount == 5
        assert self.systemInspected.targetId == 43
        assert self.systemInspected.targetClassUuid == "new-target-uuid"
        assert self.systemInspected.targetClassName == "NewTarget"
        assert self.systemInspected.targetClassId == 11
        assert self.systemInspected.targetClassCode == 257
        assert self.systemInspected.description == "updated"

        assert self.systemInspected.update({"unknownKey": 1}) == False
        assert self.systemInspected.update("not_a_dict") == False
        assert self.systemInspected.update({"readOnly": True}) == True
        assert self.systemInspected.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemInspected.to_dict()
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
        assert data["checksum"] == self.systemInspected.checksum
        assert "checksum" not in self.systemInspected.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemInspected(readOnly=False)
        assert target.from_dict(self.systemInspected.to_dict()) == True
        assert target == self.systemInspected

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemInspected.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemInspected.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemInspected)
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
        assert self.systemInspected.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemInspected.uuid == "restored-uuid"
        assert self.systemInspected.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemInspected.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemInspected.checksum
        assert self.systemInspected.restore_identity({}) == False
        assert self.systemInspected.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemInspected.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemInspected.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemInspected.clone()
            assert clone.uuid != self.systemInspected.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemInspected.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemInspected = self.build_systemInspected(readOnly=True)
        assert lockedSystemInspected.unlock() == True
        assert lockedSystemInspected.instanceVersion == 2
        assert lockedSystemInspected.unlock() == False
        assert lockedSystemInspected.instanceVersion == 2
