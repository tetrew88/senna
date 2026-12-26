"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsEvent import *

class Test_systemTagsEvent_u(unittest.TestCase):
    """
        testing class of the SystemTagsEvent

            attribute:
                systemTagsEvent: class to test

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

    def build_systemTagsEvent(self, readOnly: bool = False):
        return SystemTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemTagsEvent",
            event="system tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagsEvent",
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
            self.systemTagsEvent = self.build_systemTagsEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemTagsEvent, SystemTagsEvent)
        assert isinstance(self.systemTagsEvent, SystemEvent)
        assert isinstance(self.systemTagsEvent, ClassTagsEvent)
        assert isinstance(self.systemTagsEvent, ClassEvent)
        assert isinstance(self.systemTagsEvent, Event)
        assert isinstance(self.systemTagsEvent, MainClass)
        assert isinstance(self.systemTagsEvent, Exception)

        assert self.systemTagsEvent.id == 1
        assert self.systemTagsEvent.tagAction == "added"
        assert self.systemTagsEvent.targetTag == "office"
        assert self.systemTagsEvent.targetSystemName == "office-computer"
        assert self.systemTagsEvent.targetSystemMachine == "AMD64"
        assert self.systemTagsEvent.targetSystemComponentCount == 4
        assert self.systemTagsEvent.targetId == 42
        assert self.systemTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemTagsEvent.targetClassName == "TestTarget"
        assert self.systemTagsEvent.targetClassId == 10
        assert self.systemTagsEvent.targetClassCode == 256
        assert self.systemTagsEvent.eventType == "systemTagsEvent"
        assert self.systemTagsEvent.event == "system tags event"
        assert self.systemTagsEvent.classType == "SystemTagsEvent"
        assert self.systemTagsEvent.className == "SystemTagsEvent"
        assert self.systemTagsEvent.isConform == True

    def test_creation(self):
        defaultSystemTagsEvent = SystemTagsEvent()
        assert defaultSystemTagsEvent.id == 0
        assert defaultSystemTagsEvent.readOnly == True
        assert defaultSystemTagsEvent.tagAction == ""
        assert defaultSystemTagsEvent.targetTag == ""
        assert defaultSystemTagsEvent.targetSystemName == ""
        assert defaultSystemTagsEvent.targetSystemMachine == ""
        assert defaultSystemTagsEvent.targetSystemComponentCount == 0
        assert defaultSystemTagsEvent.targetId == 0
        assert defaultSystemTagsEvent.targetClassUuid == ""
        assert defaultSystemTagsEvent.targetClassName == ""
        assert defaultSystemTagsEvent.targetClassId == 0
        assert defaultSystemTagsEvent.targetClassCode == 0
        assert defaultSystemTagsEvent.eventType == "systemTagsEvent"
        assert defaultSystemTagsEvent.event == "system tags event"
        assert defaultSystemTagsEvent.eventCode == 0
        assert defaultSystemTagsEvent.eventLevel == 0
        assert defaultSystemTagsEvent.classType == "SystemTagsEvent"
        assert defaultSystemTagsEvent.className == "SystemTagsEvent"
        assert defaultSystemTagsEvent.isConform == True

        with self.assertRaises(SystemTagsEvent):
            raise defaultSystemTagsEvent
        with self.assertRaises(SystemEvent):
            raise defaultSystemTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemTagsEvent
        with self.assertRaises(Event):
            raise defaultSystemTagsEvent

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                SystemTagsEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemTagsEvent.to_dict()
        createdSystemTagsEvent = SystemTagsEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemTagsEvent, SystemTagsEvent)
        assert createdSystemTagsEvent == self.systemTagsEvent
        assert createdSystemTagsEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemTagsEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemTagsEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemTagsEvent = SystemTagsEvent.__init_from_json__(self.systemTagsEvent.to_json())
        assert isinstance(createdSystemTagsEvent, SystemTagsEvent)
        assert createdSystemTagsEvent == self.systemTagsEvent

        with self.assertRaises(TypeError):
            SystemTagsEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemTagsEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemTagsEvent = SystemTagsEvent.__init_from_bytes__(self.systemTagsEvent.to_bytes())
        assert isinstance(createdSystemTagsEvent, SystemTagsEvent)
        assert createdSystemTagsEvent == self.systemTagsEvent

        with self.assertRaises(TypeError):
            SystemTagsEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemTagsEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemTagsEvent, attributeName, newValue)
            assert getattr(self.systemTagsEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemTagsEvent, attributeName, badValue)
            assert getattr(self.systemTagsEvent, attributeName) == newValue

            self.systemTagsEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemTagsEvent, attributeName, newValue)
            self.systemTagsEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemTagsEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemTagsEvent, attributeName)
            setattr(self.systemTagsEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemTagsEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemTagsEvent.check_attributes_conformity() == False
            assert self.systemTagsEvent.isConform == False
            assert str(self.systemTagsEvent) == NOT_CONFORM_TEXT

            setattr(self.systemTagsEvent, f"_{attributeName}", value)
            assert getattr(self.systemTagsEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemTagsEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemTagsEvent.set_target_from_instance(source) == True
        assert self.systemTagsEvent.targetId == 55
        assert self.systemTagsEvent.targetClassUuid == source.uuid
        assert self.systemTagsEvent.targetClassName == source.className
        assert self.systemTagsEvent.targetClassId == 12
        assert self.systemTagsEvent.targetClassCode == 0x120
        assert self.systemTagsEvent.targetSystemName == source.systemName
        assert self.systemTagsEvent.targetSystemMachine == source.systemMachine
        assert self.systemTagsEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTagsEvent.set_target_from_instance(badSource) == False
        assert self.systemTagsEvent.targetId == 55

        source._systemName = 123
        assert self.systemTagsEvent.set_target_from_instance(source) == False

        self.systemTagsEvent.lock()
        assert self.systemTagsEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemTagsEvent.set_target_from_system(source) == True
        assert self.systemTagsEvent.targetId == 55
        assert self.systemTagsEvent.targetClassUuid == source.uuid
        assert self.systemTagsEvent.targetClassName == source.className
        assert self.systemTagsEvent.targetClassId == 12
        assert self.systemTagsEvent.targetClassCode == 0x120
        assert self.systemTagsEvent.targetSystemName == source.systemName
        assert self.systemTagsEvent.targetSystemMachine == source.systemMachine
        assert self.systemTagsEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTagsEvent.set_target_from_system(badSource) == False
        assert self.systemTagsEvent.targetId == 55

        source._systemName = 123
        assert self.systemTagsEvent.set_target_from_system(source) == False

        self.systemTagsEvent.lock()
        assert self.systemTagsEvent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.systemTagsEvent.tagAction == "removed"
        assert self.systemTagsEvent.targetTag == "home"
        assert self.systemTagsEvent.targetSystemName == "new-computer"
        assert self.systemTagsEvent.targetSystemMachine == "arm64"
        assert self.systemTagsEvent.targetSystemComponentCount == 5
        assert self.systemTagsEvent.targetId == 43
        assert self.systemTagsEvent.targetClassUuid == "new-target-uuid"
        assert self.systemTagsEvent.targetClassName == "NewTarget"
        assert self.systemTagsEvent.targetClassId == 11
        assert self.systemTagsEvent.targetClassCode == 257
        assert self.systemTagsEvent.description == "updated"

        assert self.systemTagsEvent.update({"unknownKey": 1}) == False
        assert self.systemTagsEvent.update("not_a_dict") == False
        assert self.systemTagsEvent.update({"readOnly": True}) == True
        assert self.systemTagsEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemTagsEvent.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemTagsEvent.checksum
        assert "checksum" not in self.systemTagsEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemTagsEvent(readOnly=False)
        assert target.from_dict(self.systemTagsEvent.to_dict()) == True
        assert target == self.systemTagsEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemTagsEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemTagsEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemTagsEvent)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.systemTagsEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemTagsEvent.uuid == "restored-uuid"
        assert self.systemTagsEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemTagsEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemTagsEvent.checksum
        assert self.systemTagsEvent.restore_identity({}) == False
        assert self.systemTagsEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemTagsEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemTagsEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemTagsEvent.clone()
            assert clone.uuid != self.systemTagsEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemTagsEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemTagsEvent = self.build_systemTagsEvent(readOnly=True)
        assert lockedSystemTagsEvent.unlock() == True
        assert lockedSystemTagsEvent.instanceVersion == 2
        assert lockedSystemTagsEvent.unlock() == False
        assert lockedSystemTagsEvent.instanceVersion == 2
