"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemLifeCycleEvent import *

class Test_systemLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the SystemLifeCycleEvent

            attribute:
                systemLifeCycleEvent: class to test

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

    def build_systemLifeCycleEvent(self, readOnly: bool = False):
        return SystemLifeCycleEvent(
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
            eventType="systemLifeCycleEvent",
            event="system life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemLifeCycleEvent",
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
            self.systemLifeCycleEvent = self.build_systemLifeCycleEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemLifeCycleEvent, SystemLifeCycleEvent)
        assert isinstance(self.systemLifeCycleEvent, SystemEvent)
        assert isinstance(self.systemLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.systemLifeCycleEvent, ClassEvent)
        assert isinstance(self.systemLifeCycleEvent, Event)
        assert isinstance(self.systemLifeCycleEvent, MainClass)
        assert isinstance(self.systemLifeCycleEvent, Exception)

        assert self.systemLifeCycleEvent.id == 1
        assert self.systemLifeCycleEvent.targetSystemName == "office-computer"
        assert self.systemLifeCycleEvent.targetSystemMachine == "AMD64"
        assert self.systemLifeCycleEvent.targetSystemComponentCount == 4
        assert self.systemLifeCycleEvent.targetId == 42
        assert self.systemLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemLifeCycleEvent.targetClassName == "TestTarget"
        assert self.systemLifeCycleEvent.targetClassId == 10
        assert self.systemLifeCycleEvent.targetClassCode == 256
        assert self.systemLifeCycleEvent.eventType == "systemLifeCycleEvent"
        assert self.systemLifeCycleEvent.event == "system life cycle event"
        assert self.systemLifeCycleEvent.classType == "SystemLifeCycleEvent"
        assert self.systemLifeCycleEvent.className == "SystemLifeCycleEvent"
        assert self.systemLifeCycleEvent.isConform == True

    def test_creation(self):
        defaultSystemLifeCycleEvent = SystemLifeCycleEvent()
        assert defaultSystemLifeCycleEvent.id == 0
        assert defaultSystemLifeCycleEvent.readOnly == True
        assert defaultSystemLifeCycleEvent.targetSystemName == ""
        assert defaultSystemLifeCycleEvent.targetSystemMachine == ""
        assert defaultSystemLifeCycleEvent.targetSystemComponentCount == 0
        assert defaultSystemLifeCycleEvent.targetId == 0
        assert defaultSystemLifeCycleEvent.targetClassUuid == ""
        assert defaultSystemLifeCycleEvent.targetClassName == ""
        assert defaultSystemLifeCycleEvent.targetClassId == 0
        assert defaultSystemLifeCycleEvent.targetClassCode == 0
        assert defaultSystemLifeCycleEvent.eventType == "systemLifeCycleEvent"
        assert defaultSystemLifeCycleEvent.event == "system life cycle event"
        assert defaultSystemLifeCycleEvent.eventCode == 0
        assert defaultSystemLifeCycleEvent.eventLevel == 0
        assert defaultSystemLifeCycleEvent.classType == "SystemLifeCycleEvent"
        assert defaultSystemLifeCycleEvent.className == "SystemLifeCycleEvent"
        assert defaultSystemLifeCycleEvent.isConform == True

        with self.assertRaises(SystemLifeCycleEvent):
            raise defaultSystemLifeCycleEvent
        with self.assertRaises(SystemEvent):
            raise defaultSystemLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemLifeCycleEvent
        with self.assertRaises(Event):
            raise defaultSystemLifeCycleEvent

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
                SystemLifeCycleEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemLifeCycleEvent.to_dict()
        createdSystemLifeCycleEvent = SystemLifeCycleEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemLifeCycleEvent, SystemLifeCycleEvent)
        assert createdSystemLifeCycleEvent == self.systemLifeCycleEvent
        assert createdSystemLifeCycleEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemLifeCycleEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemLifeCycleEvent = SystemLifeCycleEvent.__init_from_json__(self.systemLifeCycleEvent.to_json())
        assert isinstance(createdSystemLifeCycleEvent, SystemLifeCycleEvent)
        assert createdSystemLifeCycleEvent == self.systemLifeCycleEvent

        with self.assertRaises(TypeError):
            SystemLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemLifeCycleEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemLifeCycleEvent = SystemLifeCycleEvent.__init_from_bytes__(self.systemLifeCycleEvent.to_bytes())
        assert isinstance(createdSystemLifeCycleEvent, SystemLifeCycleEvent)
        assert createdSystemLifeCycleEvent == self.systemLifeCycleEvent

        with self.assertRaises(TypeError):
            SystemLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemLifeCycleEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemLifeCycleEvent, attributeName, newValue)
            assert getattr(self.systemLifeCycleEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemLifeCycleEvent, attributeName, badValue)
            assert getattr(self.systemLifeCycleEvent, attributeName) == newValue

            self.systemLifeCycleEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemLifeCycleEvent, attributeName, newValue)
            self.systemLifeCycleEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemLifeCycleEvent.check_attributes_conformity() == True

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
            value = getattr(self.systemLifeCycleEvent, attributeName)
            setattr(self.systemLifeCycleEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemLifeCycleEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemLifeCycleEvent.check_attributes_conformity() == False
            assert self.systemLifeCycleEvent.isConform == False
            assert str(self.systemLifeCycleEvent) == NOT_CONFORM_TEXT

            setattr(self.systemLifeCycleEvent, f"_{attributeName}", value)
            assert getattr(self.systemLifeCycleEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemLifeCycleEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemLifeCycleEvent.set_target_from_instance(source) == True
        assert self.systemLifeCycleEvent.targetId == 55
        assert self.systemLifeCycleEvent.targetClassUuid == source.uuid
        assert self.systemLifeCycleEvent.targetClassName == source.className
        assert self.systemLifeCycleEvent.targetClassId == 12
        assert self.systemLifeCycleEvent.targetClassCode == 0x120
        assert self.systemLifeCycleEvent.targetSystemName == source.systemName
        assert self.systemLifeCycleEvent.targetSystemMachine == source.systemMachine
        assert self.systemLifeCycleEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLifeCycleEvent.set_target_from_instance(badSource) == False
        assert self.systemLifeCycleEvent.targetId == 55

        source._systemName = 123
        assert self.systemLifeCycleEvent.set_target_from_instance(source) == False

        self.systemLifeCycleEvent.lock()
        assert self.systemLifeCycleEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemLifeCycleEvent.set_target_from_system(source) == True
        assert self.systemLifeCycleEvent.targetId == 55
        assert self.systemLifeCycleEvent.targetClassUuid == source.uuid
        assert self.systemLifeCycleEvent.targetClassName == source.className
        assert self.systemLifeCycleEvent.targetClassId == 12
        assert self.systemLifeCycleEvent.targetClassCode == 0x120
        assert self.systemLifeCycleEvent.targetSystemName == source.systemName
        assert self.systemLifeCycleEvent.targetSystemMachine == source.systemMachine
        assert self.systemLifeCycleEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemLifeCycleEvent.set_target_from_system(badSource) == False
        assert self.systemLifeCycleEvent.targetId == 55

        source._systemName = 123
        assert self.systemLifeCycleEvent.set_target_from_system(source) == False

        self.systemLifeCycleEvent.lock()
        assert self.systemLifeCycleEvent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemLifeCycleEvent.update({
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
        assert self.systemLifeCycleEvent.targetSystemName == "new-computer"
        assert self.systemLifeCycleEvent.targetSystemMachine == "arm64"
        assert self.systemLifeCycleEvent.targetSystemComponentCount == 5
        assert self.systemLifeCycleEvent.targetId == 43
        assert self.systemLifeCycleEvent.targetClassUuid == "new-target-uuid"
        assert self.systemLifeCycleEvent.targetClassName == "NewTarget"
        assert self.systemLifeCycleEvent.targetClassId == 11
        assert self.systemLifeCycleEvent.targetClassCode == 257
        assert self.systemLifeCycleEvent.description == "updated"

        assert self.systemLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.systemLifeCycleEvent.update("not_a_dict") == False
        assert self.systemLifeCycleEvent.update({"readOnly": True}) == True
        assert self.systemLifeCycleEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemLifeCycleEvent.to_dict()
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemLifeCycleEvent.checksum
        assert "checksum" not in self.systemLifeCycleEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemLifeCycleEvent(readOnly=False)
        assert target.from_dict(self.systemLifeCycleEvent.to_dict()) == True
        assert target == self.systemLifeCycleEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemLifeCycleEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemLifeCycleEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemLifeCycleEvent)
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
        assert self.systemLifeCycleEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemLifeCycleEvent.uuid == "restored-uuid"
        assert self.systemLifeCycleEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemLifeCycleEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemLifeCycleEvent.checksum
        assert self.systemLifeCycleEvent.restore_identity({}) == False
        assert self.systemLifeCycleEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemLifeCycleEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemLifeCycleEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemLifeCycleEvent.clone()
            assert clone.uuid != self.systemLifeCycleEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemLifeCycleEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemLifeCycleEvent = self.build_systemLifeCycleEvent(readOnly=True)
        assert lockedSystemLifeCycleEvent.unlock() == True
        assert lockedSystemLifeCycleEvent.instanceVersion == 2
        assert lockedSystemLifeCycleEvent.unlock() == False
        assert lockedSystemLifeCycleEvent.instanceVersion == 2
