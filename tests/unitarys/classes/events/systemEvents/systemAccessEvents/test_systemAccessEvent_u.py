"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemAccessEvent import *

class Test_systemAccessEvent_u(unittest.TestCase):
    """
        testing class of the SystemAccessEvent

            attribute:
                systemAccessEvent: class to test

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

    def build_systemAccessEvent(self, readOnly: bool = False):
        return SystemAccessEvent(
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
            eventType="systemAccessEvent",
            event="system access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemAccessEvent",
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
            self.systemAccessEvent = self.build_systemAccessEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemAccessEvent, SystemAccessEvent)
        assert isinstance(self.systemAccessEvent, SystemEvent)
        assert isinstance(self.systemAccessEvent, ClassAccessEvent)
        assert isinstance(self.systemAccessEvent, ClassEvent)
        assert isinstance(self.systemAccessEvent, Event)
        assert isinstance(self.systemAccessEvent, MainClass)
        assert isinstance(self.systemAccessEvent, Exception)

        assert self.systemAccessEvent.id == 1
        assert self.systemAccessEvent.accessorName == "test user"
        assert self.systemAccessEvent.accessType == "read"
        assert self.systemAccessEvent.targetSystemName == "office-computer"
        assert self.systemAccessEvent.targetSystemMachine == "AMD64"
        assert self.systemAccessEvent.targetSystemComponentCount == 4
        assert self.systemAccessEvent.targetId == 42
        assert self.systemAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemAccessEvent.targetClassName == "TestTarget"
        assert self.systemAccessEvent.targetClassId == 10
        assert self.systemAccessEvent.targetClassCode == 256
        assert self.systemAccessEvent.eventType == "systemAccessEvent"
        assert self.systemAccessEvent.event == "system access event"
        assert self.systemAccessEvent.classType == "SystemAccessEvent"
        assert self.systemAccessEvent.className == "SystemAccessEvent"
        assert self.systemAccessEvent.isConform == True

    def test_creation(self):
        defaultSystemAccessEvent = SystemAccessEvent()
        assert defaultSystemAccessEvent.id == 0
        assert defaultSystemAccessEvent.readOnly == True
        assert defaultSystemAccessEvent.accessorName == ""
        assert defaultSystemAccessEvent.accessType == "read"
        assert defaultSystemAccessEvent.targetSystemName == ""
        assert defaultSystemAccessEvent.targetSystemMachine == ""
        assert defaultSystemAccessEvent.targetSystemComponentCount == 0
        assert defaultSystemAccessEvent.targetId == 0
        assert defaultSystemAccessEvent.targetClassUuid == ""
        assert defaultSystemAccessEvent.targetClassName == ""
        assert defaultSystemAccessEvent.targetClassId == 0
        assert defaultSystemAccessEvent.targetClassCode == 0
        assert defaultSystemAccessEvent.eventType == "systemAccessEvent"
        assert defaultSystemAccessEvent.event == "system access event"
        assert defaultSystemAccessEvent.eventCode == 0
        assert defaultSystemAccessEvent.eventLevel == 0
        assert defaultSystemAccessEvent.classType == "SystemAccessEvent"
        assert defaultSystemAccessEvent.className == "SystemAccessEvent"
        assert defaultSystemAccessEvent.isConform == True

        with self.assertRaises(SystemAccessEvent):
            raise defaultSystemAccessEvent
        with self.assertRaises(SystemEvent):
            raise defaultSystemAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultSystemAccessEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemAccessEvent
        with self.assertRaises(Event):
            raise defaultSystemAccessEvent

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
                SystemAccessEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemAccessEvent.to_dict()
        createdSystemAccessEvent = SystemAccessEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemAccessEvent, SystemAccessEvent)
        assert createdSystemAccessEvent == self.systemAccessEvent
        assert createdSystemAccessEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemAccessEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemAccessEvent = SystemAccessEvent.__init_from_json__(self.systemAccessEvent.to_json())
        assert isinstance(createdSystemAccessEvent, SystemAccessEvent)
        assert createdSystemAccessEvent == self.systemAccessEvent

        with self.assertRaises(TypeError):
            SystemAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemAccessEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemAccessEvent = SystemAccessEvent.__init_from_bytes__(self.systemAccessEvent.to_bytes())
        assert isinstance(createdSystemAccessEvent, SystemAccessEvent)
        assert createdSystemAccessEvent == self.systemAccessEvent

        with self.assertRaises(TypeError):
            SystemAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemAccessEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemAccessEvent, attributeName, newValue)
            assert getattr(self.systemAccessEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemAccessEvent, attributeName, badValue)
            assert getattr(self.systemAccessEvent, attributeName) == newValue

            self.systemAccessEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemAccessEvent, attributeName, newValue)
            self.systemAccessEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemAccessEvent.check_attributes_conformity() == True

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
            value = getattr(self.systemAccessEvent, attributeName)
            setattr(self.systemAccessEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemAccessEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemAccessEvent.check_attributes_conformity() == False
            assert self.systemAccessEvent.isConform == False
            assert str(self.systemAccessEvent) == NOT_CONFORM_TEXT

            setattr(self.systemAccessEvent, f"_{attributeName}", value)
            assert getattr(self.systemAccessEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemAccessEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemAccessEvent.set_target_from_instance(source) == True
        assert self.systemAccessEvent.targetId == 55
        assert self.systemAccessEvent.targetClassUuid == source.uuid
        assert self.systemAccessEvent.targetClassName == source.className
        assert self.systemAccessEvent.targetClassId == 12
        assert self.systemAccessEvent.targetClassCode == 0x120
        assert self.systemAccessEvent.targetSystemName == source.systemName
        assert self.systemAccessEvent.targetSystemMachine == source.systemMachine
        assert self.systemAccessEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemAccessEvent.set_target_from_instance(badSource) == False
        assert self.systemAccessEvent.targetId == 55

        source._systemName = 123
        assert self.systemAccessEvent.set_target_from_instance(source) == False

        self.systemAccessEvent.lock()
        assert self.systemAccessEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemAccessEvent.set_target_from_system(source) == True
        assert self.systemAccessEvent.targetId == 55
        assert self.systemAccessEvent.targetClassUuid == source.uuid
        assert self.systemAccessEvent.targetClassName == source.className
        assert self.systemAccessEvent.targetClassId == 12
        assert self.systemAccessEvent.targetClassCode == 0x120
        assert self.systemAccessEvent.targetSystemName == source.systemName
        assert self.systemAccessEvent.targetSystemMachine == source.systemMachine
        assert self.systemAccessEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemAccessEvent.set_target_from_system(badSource) == False
        assert self.systemAccessEvent.targetId == 55

        source._systemName = 123
        assert self.systemAccessEvent.set_target_from_system(source) == False

        self.systemAccessEvent.lock()
        assert self.systemAccessEvent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemAccessEvent.update({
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
        assert self.systemAccessEvent.accessorName == "new user"
        assert self.systemAccessEvent.accessType == "write"
        assert self.systemAccessEvent.targetSystemName == "new-computer"
        assert self.systemAccessEvent.targetSystemMachine == "arm64"
        assert self.systemAccessEvent.targetSystemComponentCount == 5
        assert self.systemAccessEvent.targetId == 43
        assert self.systemAccessEvent.targetClassUuid == "new-target-uuid"
        assert self.systemAccessEvent.targetClassName == "NewTarget"
        assert self.systemAccessEvent.targetClassId == 11
        assert self.systemAccessEvent.targetClassCode == 257
        assert self.systemAccessEvent.description == "updated"

        assert self.systemAccessEvent.update({"unknownKey": 1}) == False
        assert self.systemAccessEvent.update("not_a_dict") == False
        assert self.systemAccessEvent.update({"readOnly": True}) == True
        assert self.systemAccessEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemAccessEvent.to_dict()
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
        assert data["checksum"] == self.systemAccessEvent.checksum
        assert "checksum" not in self.systemAccessEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemAccessEvent(readOnly=False)
        assert target.from_dict(self.systemAccessEvent.to_dict()) == True
        assert target == self.systemAccessEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemAccessEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemAccessEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemAccessEvent)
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
        assert self.systemAccessEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemAccessEvent.uuid == "restored-uuid"
        assert self.systemAccessEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemAccessEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemAccessEvent.checksum
        assert self.systemAccessEvent.restore_identity({}) == False
        assert self.systemAccessEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemAccessEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemAccessEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemAccessEvent.clone()
            assert clone.uuid != self.systemAccessEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemAccessEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemAccessEvent = self.build_systemAccessEvent(readOnly=True)
        assert lockedSystemAccessEvent.unlock() == True
        assert lockedSystemAccessEvent.instanceVersion == 2
        assert lockedSystemAccessEvent.unlock() == False
        assert lockedSystemAccessEvent.instanceVersion == 2
