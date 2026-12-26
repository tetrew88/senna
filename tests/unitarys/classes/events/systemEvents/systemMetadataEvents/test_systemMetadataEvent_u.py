"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemMetadataEvent import *

class Test_systemMetadataEvent_u(unittest.TestCase):
    """
        testing class of the SystemMetadataEvent

            attribute:
                systemMetadataEvent: class to test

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

    def build_systemMetadataEvent(self, readOnly: bool = False):
        return SystemMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemMetadataEvent",
            event="system metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemMetadataEvent",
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
            self.systemMetadataEvent = self.build_systemMetadataEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemMetadataEvent, SystemMetadataEvent)
        assert isinstance(self.systemMetadataEvent, SystemEvent)
        assert isinstance(self.systemMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.systemMetadataEvent, ClassEvent)
        assert isinstance(self.systemMetadataEvent, Event)
        assert isinstance(self.systemMetadataEvent, MainClass)
        assert isinstance(self.systemMetadataEvent, Exception)

        assert self.systemMetadataEvent.id == 1
        assert self.systemMetadataEvent.metadataField == "description"
        assert self.systemMetadataEvent.modifiedKeys == ["description"]
        assert self.systemMetadataEvent.targetSystemName == "office-computer"
        assert self.systemMetadataEvent.targetSystemMachine == "AMD64"
        assert self.systemMetadataEvent.targetSystemComponentCount == 4
        assert self.systemMetadataEvent.targetId == 42
        assert self.systemMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemMetadataEvent.targetClassName == "TestTarget"
        assert self.systemMetadataEvent.targetClassId == 10
        assert self.systemMetadataEvent.targetClassCode == 256
        assert self.systemMetadataEvent.eventType == "systemMetadataEvent"
        assert self.systemMetadataEvent.event == "system metadata event"
        assert self.systemMetadataEvent.classType == "SystemMetadataEvent"
        assert self.systemMetadataEvent.className == "SystemMetadataEvent"
        assert self.systemMetadataEvent.isConform == True

    def test_creation(self):
        defaultSystemMetadataEvent = SystemMetadataEvent()
        assert defaultSystemMetadataEvent.id == 0
        assert defaultSystemMetadataEvent.readOnly == True
        assert defaultSystemMetadataEvent.metadataField == ""
        assert defaultSystemMetadataEvent.modifiedKeys == []
        assert defaultSystemMetadataEvent.targetSystemName == ""
        assert defaultSystemMetadataEvent.targetSystemMachine == ""
        assert defaultSystemMetadataEvent.targetSystemComponentCount == 0
        assert defaultSystemMetadataEvent.targetId == 0
        assert defaultSystemMetadataEvent.targetClassUuid == ""
        assert defaultSystemMetadataEvent.targetClassName == ""
        assert defaultSystemMetadataEvent.targetClassId == 0
        assert defaultSystemMetadataEvent.targetClassCode == 0
        assert defaultSystemMetadataEvent.eventType == "systemMetadataEvent"
        assert defaultSystemMetadataEvent.event == "system metadata event"
        assert defaultSystemMetadataEvent.eventCode == 0
        assert defaultSystemMetadataEvent.eventLevel == 0
        assert defaultSystemMetadataEvent.classType == "SystemMetadataEvent"
        assert defaultSystemMetadataEvent.className == "SystemMetadataEvent"
        assert defaultSystemMetadataEvent.isConform == True

        with self.assertRaises(SystemMetadataEvent):
            raise defaultSystemMetadataEvent
        with self.assertRaises(SystemEvent):
            raise defaultSystemMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemMetadataEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemMetadataEvent
        with self.assertRaises(Event):
            raise defaultSystemMetadataEvent

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                SystemMetadataEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemMetadataEvent.to_dict()
        createdSystemMetadataEvent = SystemMetadataEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemMetadataEvent, SystemMetadataEvent)
        assert createdSystemMetadataEvent == self.systemMetadataEvent
        assert createdSystemMetadataEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemMetadataEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemMetadataEvent = SystemMetadataEvent.__init_from_json__(self.systemMetadataEvent.to_json())
        assert isinstance(createdSystemMetadataEvent, SystemMetadataEvent)
        assert createdSystemMetadataEvent == self.systemMetadataEvent

        with self.assertRaises(TypeError):
            SystemMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemMetadataEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemMetadataEvent = SystemMetadataEvent.__init_from_bytes__(self.systemMetadataEvent.to_bytes())
        assert isinstance(createdSystemMetadataEvent, SystemMetadataEvent)
        assert createdSystemMetadataEvent == self.systemMetadataEvent

        with self.assertRaises(TypeError):
            SystemMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemMetadataEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemMetadataEvent, attributeName, newValue)
            assert getattr(self.systemMetadataEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemMetadataEvent, attributeName, badValue)
            assert getattr(self.systemMetadataEvent, attributeName) == newValue

            self.systemMetadataEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemMetadataEvent, attributeName, newValue)
            self.systemMetadataEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemMetadataEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemMetadataEvent, attributeName)
            setattr(self.systemMetadataEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemMetadataEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemMetadataEvent.check_attributes_conformity() == False
            assert self.systemMetadataEvent.isConform == False
            assert str(self.systemMetadataEvent) == NOT_CONFORM_TEXT

            setattr(self.systemMetadataEvent, f"_{attributeName}", value)
            assert getattr(self.systemMetadataEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemMetadataEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemMetadataEvent.set_target_from_instance(source) == True
        assert self.systemMetadataEvent.targetId == 55
        assert self.systemMetadataEvent.targetClassUuid == source.uuid
        assert self.systemMetadataEvent.targetClassName == source.className
        assert self.systemMetadataEvent.targetClassId == 12
        assert self.systemMetadataEvent.targetClassCode == 0x120
        assert self.systemMetadataEvent.targetSystemName == source.systemName
        assert self.systemMetadataEvent.targetSystemMachine == source.systemMachine
        assert self.systemMetadataEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemMetadataEvent.set_target_from_instance(badSource) == False
        assert self.systemMetadataEvent.targetId == 55

        source._systemName = 123
        assert self.systemMetadataEvent.set_target_from_instance(source) == False

        self.systemMetadataEvent.lock()
        assert self.systemMetadataEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemMetadataEvent.set_target_from_system(source) == True
        assert self.systemMetadataEvent.targetId == 55
        assert self.systemMetadataEvent.targetClassUuid == source.uuid
        assert self.systemMetadataEvent.targetClassName == source.className
        assert self.systemMetadataEvent.targetClassId == 12
        assert self.systemMetadataEvent.targetClassCode == 0x120
        assert self.systemMetadataEvent.targetSystemName == source.systemName
        assert self.systemMetadataEvent.targetSystemMachine == source.systemMachine
        assert self.systemMetadataEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemMetadataEvent.set_target_from_system(badSource) == False
        assert self.systemMetadataEvent.targetId == 55

        source._systemName = 123
        assert self.systemMetadataEvent.set_target_from_system(source) == False

        self.systemMetadataEvent.lock()
        assert self.systemMetadataEvent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemMetadataEvent.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.systemMetadataEvent.metadataField == "tags"
        assert self.systemMetadataEvent.modifiedKeys == ["tags"]
        assert self.systemMetadataEvent.targetSystemName == "new-computer"
        assert self.systemMetadataEvent.targetSystemMachine == "arm64"
        assert self.systemMetadataEvent.targetSystemComponentCount == 5
        assert self.systemMetadataEvent.targetId == 43
        assert self.systemMetadataEvent.targetClassUuid == "new-target-uuid"
        assert self.systemMetadataEvent.targetClassName == "NewTarget"
        assert self.systemMetadataEvent.targetClassId == 11
        assert self.systemMetadataEvent.targetClassCode == 257
        assert self.systemMetadataEvent.description == "updated"

        assert self.systemMetadataEvent.update({"unknownKey": 1}) == False
        assert self.systemMetadataEvent.update("not_a_dict") == False
        assert self.systemMetadataEvent.update({"readOnly": True}) == True
        assert self.systemMetadataEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemMetadataEvent.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemMetadataEvent.checksum
        assert "checksum" not in self.systemMetadataEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemMetadataEvent(readOnly=False)
        assert target.from_dict(self.systemMetadataEvent.to_dict()) == True
        assert target == self.systemMetadataEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemMetadataEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemMetadataEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemMetadataEvent)
        assert "metadataField: description" in text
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
        assert self.systemMetadataEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemMetadataEvent.uuid == "restored-uuid"
        assert self.systemMetadataEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemMetadataEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemMetadataEvent.checksum
        assert self.systemMetadataEvent.restore_identity({}) == False
        assert self.systemMetadataEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemMetadataEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemMetadataEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemMetadataEvent.clone()
            assert clone.uuid != self.systemMetadataEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemMetadataEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemMetadataEvent = self.build_systemMetadataEvent(readOnly=True)
        assert lockedSystemMetadataEvent.unlock() == True
        assert lockedSystemMetadataEvent.instanceVersion == 2
        assert lockedSystemMetadataEvent.unlock() == False
        assert lockedSystemMetadataEvent.instanceVersion == 2
