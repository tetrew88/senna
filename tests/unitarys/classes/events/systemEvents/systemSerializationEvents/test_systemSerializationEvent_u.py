"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerializationEvent import *

class Test_systemSerializationEvent_u(unittest.TestCase):
    """
        testing class of the SystemSerializationEvent

            attribute:
                systemSerializationEvent: class to test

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

    def build_systemSerializationEvent(self, readOnly: bool = False):
        return SystemSerializationEvent(
            id=1,
            serializationFormat="json",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemSerializationEvent",
            event="system serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSerializationEvent",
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
            self.systemSerializationEvent = self.build_systemSerializationEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemSerializationEvent, SystemSerializationEvent)
        assert isinstance(self.systemSerializationEvent, SystemEvent)
        assert isinstance(self.systemSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.systemSerializationEvent, ClassEvent)
        assert isinstance(self.systemSerializationEvent, Event)
        assert isinstance(self.systemSerializationEvent, MainClass)
        assert isinstance(self.systemSerializationEvent, Exception)

        assert self.systemSerializationEvent.id == 1
        assert self.systemSerializationEvent.serializationFormat == "json"
        assert self.systemSerializationEvent.targetSystemName == "office-computer"
        assert self.systemSerializationEvent.targetSystemMachine == "AMD64"
        assert self.systemSerializationEvent.targetSystemComponentCount == 4
        assert self.systemSerializationEvent.targetId == 42
        assert self.systemSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemSerializationEvent.targetClassName == "TestTarget"
        assert self.systemSerializationEvent.targetClassId == 10
        assert self.systemSerializationEvent.targetClassCode == 256
        assert self.systemSerializationEvent.eventType == "systemSerializationEvent"
        assert self.systemSerializationEvent.event == "system serialization event"
        assert self.systemSerializationEvent.classType == "SystemSerializationEvent"
        assert self.systemSerializationEvent.className == "SystemSerializationEvent"
        assert self.systemSerializationEvent.isConform == True

    def test_creation(self):
        defaultSystemSerializationEvent = SystemSerializationEvent()
        assert defaultSystemSerializationEvent.id == 0
        assert defaultSystemSerializationEvent.readOnly == True
        assert defaultSystemSerializationEvent.serializationFormat == "json"
        assert defaultSystemSerializationEvent.targetSystemName == ""
        assert defaultSystemSerializationEvent.targetSystemMachine == ""
        assert defaultSystemSerializationEvent.targetSystemComponentCount == 0
        assert defaultSystemSerializationEvent.targetId == 0
        assert defaultSystemSerializationEvent.targetClassUuid == ""
        assert defaultSystemSerializationEvent.targetClassName == ""
        assert defaultSystemSerializationEvent.targetClassId == 0
        assert defaultSystemSerializationEvent.targetClassCode == 0
        assert defaultSystemSerializationEvent.eventType == "systemSerializationEvent"
        assert defaultSystemSerializationEvent.event == "system serialization event"
        assert defaultSystemSerializationEvent.eventCode == 0
        assert defaultSystemSerializationEvent.eventLevel == 0
        assert defaultSystemSerializationEvent.classType == "SystemSerializationEvent"
        assert defaultSystemSerializationEvent.className == "SystemSerializationEvent"
        assert defaultSystemSerializationEvent.isConform == True

        with self.assertRaises(SystemSerializationEvent):
            raise defaultSystemSerializationEvent
        with self.assertRaises(SystemEvent):
            raise defaultSystemSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultSystemSerializationEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemSerializationEvent
        with self.assertRaises(Event):
            raise defaultSystemSerializationEvent

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                SystemSerializationEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemSerializationEvent.to_dict()
        createdSystemSerializationEvent = SystemSerializationEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemSerializationEvent, SystemSerializationEvent)
        assert createdSystemSerializationEvent == self.systemSerializationEvent
        assert createdSystemSerializationEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemSerializationEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemSerializationEvent = SystemSerializationEvent.__init_from_json__(self.systemSerializationEvent.to_json())
        assert isinstance(createdSystemSerializationEvent, SystemSerializationEvent)
        assert createdSystemSerializationEvent == self.systemSerializationEvent

        with self.assertRaises(TypeError):
            SystemSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemSerializationEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemSerializationEvent = SystemSerializationEvent.__init_from_bytes__(self.systemSerializationEvent.to_bytes())
        assert isinstance(createdSystemSerializationEvent, SystemSerializationEvent)
        assert createdSystemSerializationEvent == self.systemSerializationEvent

        with self.assertRaises(TypeError):
            SystemSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemSerializationEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemSerializationEvent, attributeName, newValue)
            assert getattr(self.systemSerializationEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemSerializationEvent, attributeName, badValue)
            assert getattr(self.systemSerializationEvent, attributeName) == newValue

            self.systemSerializationEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemSerializationEvent, attributeName, newValue)
            self.systemSerializationEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemSerializationEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemSerializationEvent, attributeName)
            setattr(self.systemSerializationEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemSerializationEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemSerializationEvent.check_attributes_conformity() == False
            assert self.systemSerializationEvent.isConform == False
            assert str(self.systemSerializationEvent) == NOT_CONFORM_TEXT

            setattr(self.systemSerializationEvent, f"_{attributeName}", value)
            assert getattr(self.systemSerializationEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemSerializationEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemSerializationEvent.set_target_from_instance(source) == True
        assert self.systemSerializationEvent.targetId == 55
        assert self.systemSerializationEvent.targetClassUuid == source.uuid
        assert self.systemSerializationEvent.targetClassName == source.className
        assert self.systemSerializationEvent.targetClassId == 12
        assert self.systemSerializationEvent.targetClassCode == 0x120
        assert self.systemSerializationEvent.targetSystemName == source.systemName
        assert self.systemSerializationEvent.targetSystemMachine == source.systemMachine
        assert self.systemSerializationEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSerializationEvent.set_target_from_instance(badSource) == False
        assert self.systemSerializationEvent.targetId == 55

        source._systemName = 123
        assert self.systemSerializationEvent.set_target_from_instance(source) == False

        self.systemSerializationEvent.lock()
        assert self.systemSerializationEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemSerializationEvent.set_target_from_system(source) == True
        assert self.systemSerializationEvent.targetId == 55
        assert self.systemSerializationEvent.targetClassUuid == source.uuid
        assert self.systemSerializationEvent.targetClassName == source.className
        assert self.systemSerializationEvent.targetClassId == 12
        assert self.systemSerializationEvent.targetClassCode == 0x120
        assert self.systemSerializationEvent.targetSystemName == source.systemName
        assert self.systemSerializationEvent.targetSystemMachine == source.systemMachine
        assert self.systemSerializationEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSerializationEvent.set_target_from_system(badSource) == False
        assert self.systemSerializationEvent.targetId == 55

        source._systemName = 123
        assert self.systemSerializationEvent.set_target_from_system(source) == False

        self.systemSerializationEvent.lock()
        assert self.systemSerializationEvent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemSerializationEvent.update({
            "serializationFormat": "bytes",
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
        assert self.systemSerializationEvent.serializationFormat == "bytes"
        assert self.systemSerializationEvent.targetSystemName == "new-computer"
        assert self.systemSerializationEvent.targetSystemMachine == "arm64"
        assert self.systemSerializationEvent.targetSystemComponentCount == 5
        assert self.systemSerializationEvent.targetId == 43
        assert self.systemSerializationEvent.targetClassUuid == "new-target-uuid"
        assert self.systemSerializationEvent.targetClassName == "NewTarget"
        assert self.systemSerializationEvent.targetClassId == 11
        assert self.systemSerializationEvent.targetClassCode == 257
        assert self.systemSerializationEvent.description == "updated"

        assert self.systemSerializationEvent.update({"unknownKey": 1}) == False
        assert self.systemSerializationEvent.update("not_a_dict") == False
        assert self.systemSerializationEvent.update({"readOnly": True}) == True
        assert self.systemSerializationEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemSerializationEvent.to_dict()
        assert data["serializationFormat"] == "json"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemSerializationEvent.checksum
        assert "checksum" not in self.systemSerializationEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemSerializationEvent(readOnly=False)
        assert target.from_dict(self.systemSerializationEvent.to_dict()) == True
        assert target == self.systemSerializationEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemSerializationEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemSerializationEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemSerializationEvent)
        assert "serializationFormat: json" in text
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
        assert self.systemSerializationEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemSerializationEvent.uuid == "restored-uuid"
        assert self.systemSerializationEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemSerializationEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemSerializationEvent.checksum
        assert self.systemSerializationEvent.restore_identity({}) == False
        assert self.systemSerializationEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemSerializationEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemSerializationEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemSerializationEvent.clone()
            assert clone.uuid != self.systemSerializationEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemSerializationEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemSerializationEvent = self.build_systemSerializationEvent(readOnly=True)
        assert lockedSystemSerializationEvent.unlock() == True
        assert lockedSystemSerializationEvent.instanceVersion == 2
        assert lockedSystemSerializationEvent.unlock() == False
        assert lockedSystemSerializationEvent.instanceVersion == 2
