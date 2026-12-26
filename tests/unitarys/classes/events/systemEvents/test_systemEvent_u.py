"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemEvent import *

class Test_systemEvent_u(unittest.TestCase):
    """
        testing class of the SystemEvent

            attribute:
                systemEvent: class to test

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

    def build_systemEvent(self, readOnly: bool = False):
        return SystemEvent(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemEvent",
            event="system event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemEvent",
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
            self.systemEvent = self.build_systemEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemEvent, SystemEvent)
        assert isinstance(self.systemEvent, ClassEvent)
        assert isinstance(self.systemEvent, Event)
        assert isinstance(self.systemEvent, MainClass)
        assert isinstance(self.systemEvent, Exception)

        assert self.systemEvent.id == 1
        assert self.systemEvent.targetSystemName == "office-computer"
        assert self.systemEvent.targetSystemMachine == "AMD64"
        assert self.systemEvent.targetSystemComponentCount == 4
        assert self.systemEvent.targetId == 42
        assert self.systemEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemEvent.targetClassName == "TestTarget"
        assert self.systemEvent.targetClassId == 10
        assert self.systemEvent.targetClassCode == 256
        assert self.systemEvent.eventType == "systemEvent"
        assert self.systemEvent.event == "system event"
        assert self.systemEvent.classType == "SystemEvent"
        assert self.systemEvent.className == "SystemEvent"
        assert self.systemEvent.isConform == True

    def test_creation(self):
        defaultSystemEvent = SystemEvent()
        assert defaultSystemEvent.id == 0
        assert defaultSystemEvent.readOnly == True
        assert defaultSystemEvent.targetSystemName == ""
        assert defaultSystemEvent.targetSystemMachine == ""
        assert defaultSystemEvent.targetSystemComponentCount == 0
        assert defaultSystemEvent.targetId == 0
        assert defaultSystemEvent.targetClassUuid == ""
        assert defaultSystemEvent.targetClassName == ""
        assert defaultSystemEvent.targetClassId == 0
        assert defaultSystemEvent.targetClassCode == 0
        assert defaultSystemEvent.eventType == "systemEvent"
        assert defaultSystemEvent.event == "system event"
        assert defaultSystemEvent.eventCode == 0
        assert defaultSystemEvent.eventLevel == 0
        assert defaultSystemEvent.classType == "SystemEvent"
        assert defaultSystemEvent.className == "SystemEvent"
        assert defaultSystemEvent.isConform == True

        with self.assertRaises(SystemEvent):
            raise defaultSystemEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemEvent
        with self.assertRaises(Event):
            raise defaultSystemEvent

        for attributeName, badValue in [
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
                SystemEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemEvent.to_dict()
        createdSystemEvent = SystemEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemEvent, SystemEvent)
        assert createdSystemEvent == self.systemEvent
        assert createdSystemEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemEvent = SystemEvent.__init_from_json__(self.systemEvent.to_json())
        assert isinstance(createdSystemEvent, SystemEvent)
        assert createdSystemEvent == self.systemEvent

        with self.assertRaises(TypeError):
            SystemEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemEvent = SystemEvent.__init_from_bytes__(self.systemEvent.to_bytes())
        assert isinstance(createdSystemEvent, SystemEvent)
        assert createdSystemEvent == self.systemEvent

        with self.assertRaises(TypeError):
            SystemEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemEvent, attributeName, newValue)
            assert getattr(self.systemEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemEvent, attributeName, badValue)
            assert getattr(self.systemEvent, attributeName) == newValue

            self.systemEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemEvent, attributeName, newValue)
            self.systemEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemEvent, attributeName)
            setattr(self.systemEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemEvent.check_attributes_conformity() == False
            assert self.systemEvent.isConform == False
            assert str(self.systemEvent) == NOT_CONFORM_TEXT

            setattr(self.systemEvent, f"_{attributeName}", value)
            assert getattr(self.systemEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemEvent.set_target_from_instance(source) == True
        assert self.systemEvent.targetId == 55
        assert self.systemEvent.targetClassUuid == source.uuid
        assert self.systemEvent.targetClassName == source.className
        assert self.systemEvent.targetClassId == 12
        assert self.systemEvent.targetClassCode == 0x120
        assert self.systemEvent.targetSystemName == source.systemName
        assert self.systemEvent.targetSystemMachine == source.systemMachine
        assert self.systemEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemEvent.set_target_from_instance(badSource) == False
        assert self.systemEvent.targetId == 55

        source._systemName = 123
        assert self.systemEvent.set_target_from_instance(source) == False

        self.systemEvent.lock()
        assert self.systemEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemEvent.set_target_from_system(source) == True
        assert self.systemEvent.targetId == 55
        assert self.systemEvent.targetClassUuid == source.uuid
        assert self.systemEvent.targetClassName == source.className
        assert self.systemEvent.targetClassId == 12
        assert self.systemEvent.targetClassCode == 0x120
        assert self.systemEvent.targetSystemName == source.systemName
        assert self.systemEvent.targetSystemMachine == source.systemMachine
        assert self.systemEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemEvent.set_target_from_system(badSource) == False
        assert self.systemEvent.targetId == 55

        source._systemName = 123
        assert self.systemEvent.set_target_from_system(source) == False

        self.systemEvent.lock()
        assert self.systemEvent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemEvent.update({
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
        assert self.systemEvent.targetSystemName == "new-computer"
        assert self.systemEvent.targetSystemMachine == "arm64"
        assert self.systemEvent.targetSystemComponentCount == 5
        assert self.systemEvent.targetId == 43
        assert self.systemEvent.targetClassUuid == "new-target-uuid"
        assert self.systemEvent.targetClassName == "NewTarget"
        assert self.systemEvent.targetClassId == 11
        assert self.systemEvent.targetClassCode == 257
        assert self.systemEvent.description == "updated"

        assert self.systemEvent.update({"unknownKey": 1}) == False
        assert self.systemEvent.update("not_a_dict") == False
        assert self.systemEvent.update({"readOnly": True}) == True
        assert self.systemEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemEvent.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemEvent.checksum
        assert "checksum" not in self.systemEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemEvent(readOnly=False)
        assert target.from_dict(self.systemEvent.to_dict()) == True
        assert target == self.systemEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemEvent)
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
        assert self.systemEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemEvent.uuid == "restored-uuid"
        assert self.systemEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemEvent.checksum
        assert self.systemEvent.restore_identity({}) == False
        assert self.systemEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemEvent.clone()
            assert clone.uuid != self.systemEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemEvent = self.build_systemEvent(readOnly=True)
        assert lockedSystemEvent.unlock() == True
        assert lockedSystemEvent.instanceVersion == 2
        assert lockedSystemEvent.unlock() == False
        assert lockedSystemEvent.instanceVersion == 2
