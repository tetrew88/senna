"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemStorageEvent import *

class Test_systemStorageEvent_u(unittest.TestCase):
    """
        testing class of the SystemStorageEvent

            attribute:
                systemStorageEvent: class to test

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

    def build_systemStorageEvent(self, readOnly: bool = False):
        return SystemStorageEvent(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemStorageEvent",
            event="system storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStorageEvent",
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
            self.systemStorageEvent = self.build_systemStorageEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStorageEvent, SystemStorageEvent)
        assert isinstance(self.systemStorageEvent, SystemEvent)
        assert isinstance(self.systemStorageEvent, ClassStorageEvent)
        assert isinstance(self.systemStorageEvent, ClassEvent)
        assert isinstance(self.systemStorageEvent, Event)
        assert isinstance(self.systemStorageEvent, MainClass)
        assert isinstance(self.systemStorageEvent, Exception)

        assert self.systemStorageEvent.id == 1
        assert self.systemStorageEvent.storageName == "test storage"
        assert self.systemStorageEvent.storageAction == "saved"
        assert self.systemStorageEvent.targetSystemName == "office-computer"
        assert self.systemStorageEvent.targetSystemMachine == "AMD64"
        assert self.systemStorageEvent.targetSystemComponentCount == 4
        assert self.systemStorageEvent.targetId == 42
        assert self.systemStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStorageEvent.targetClassName == "TestTarget"
        assert self.systemStorageEvent.targetClassId == 10
        assert self.systemStorageEvent.targetClassCode == 256
        assert self.systemStorageEvent.eventType == "systemStorageEvent"
        assert self.systemStorageEvent.event == "system storage event"
        assert self.systemStorageEvent.classType == "SystemStorageEvent"
        assert self.systemStorageEvent.className == "SystemStorageEvent"
        assert self.systemStorageEvent.isConform == True

    def test_creation(self):
        defaultSystemStorageEvent = SystemStorageEvent()
        assert defaultSystemStorageEvent.id == 0
        assert defaultSystemStorageEvent.readOnly == True
        assert defaultSystemStorageEvent.storageName == ""
        assert defaultSystemStorageEvent.storageAction == ""
        assert defaultSystemStorageEvent.targetSystemName == ""
        assert defaultSystemStorageEvent.targetSystemMachine == ""
        assert defaultSystemStorageEvent.targetSystemComponentCount == 0
        assert defaultSystemStorageEvent.targetId == 0
        assert defaultSystemStorageEvent.targetClassUuid == ""
        assert defaultSystemStorageEvent.targetClassName == ""
        assert defaultSystemStorageEvent.targetClassId == 0
        assert defaultSystemStorageEvent.targetClassCode == 0
        assert defaultSystemStorageEvent.eventType == "systemStorageEvent"
        assert defaultSystemStorageEvent.event == "system storage event"
        assert defaultSystemStorageEvent.eventCode == 0
        assert defaultSystemStorageEvent.eventLevel == 0
        assert defaultSystemStorageEvent.classType == "SystemStorageEvent"
        assert defaultSystemStorageEvent.className == "SystemStorageEvent"
        assert defaultSystemStorageEvent.isConform == True

        with self.assertRaises(SystemStorageEvent):
            raise defaultSystemStorageEvent
        with self.assertRaises(SystemEvent):
            raise defaultSystemStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemStorageEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemStorageEvent
        with self.assertRaises(Event):
            raise defaultSystemStorageEvent

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                SystemStorageEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStorageEvent.to_dict()
        createdSystemStorageEvent = SystemStorageEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemStorageEvent, SystemStorageEvent)
        assert createdSystemStorageEvent == self.systemStorageEvent
        assert createdSystemStorageEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStorageEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStorageEvent = SystemStorageEvent.__init_from_json__(self.systemStorageEvent.to_json())
        assert isinstance(createdSystemStorageEvent, SystemStorageEvent)
        assert createdSystemStorageEvent == self.systemStorageEvent

        with self.assertRaises(TypeError):
            SystemStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStorageEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStorageEvent = SystemStorageEvent.__init_from_bytes__(self.systemStorageEvent.to_bytes())
        assert isinstance(createdSystemStorageEvent, SystemStorageEvent)
        assert createdSystemStorageEvent == self.systemStorageEvent

        with self.assertRaises(TypeError):
            SystemStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStorageEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemStorageEvent, attributeName, newValue)
            assert getattr(self.systemStorageEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStorageEvent, attributeName, badValue)
            assert getattr(self.systemStorageEvent, attributeName) == newValue

            self.systemStorageEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStorageEvent, attributeName, newValue)
            self.systemStorageEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStorageEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemStorageEvent, attributeName)
            setattr(self.systemStorageEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemStorageEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemStorageEvent.check_attributes_conformity() == False
            assert self.systemStorageEvent.isConform == False
            assert str(self.systemStorageEvent) == NOT_CONFORM_TEXT

            setattr(self.systemStorageEvent, f"_{attributeName}", value)
            assert getattr(self.systemStorageEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemStorageEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStorageEvent.set_target_from_instance(source) == True
        assert self.systemStorageEvent.targetId == 55
        assert self.systemStorageEvent.targetClassUuid == source.uuid
        assert self.systemStorageEvent.targetClassName == source.className
        assert self.systemStorageEvent.targetClassId == 12
        assert self.systemStorageEvent.targetClassCode == 0x120
        assert self.systemStorageEvent.targetSystemName == source.systemName
        assert self.systemStorageEvent.targetSystemMachine == source.systemMachine
        assert self.systemStorageEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemStorageEvent.set_target_from_instance(badSource) == False
        assert self.systemStorageEvent.targetId == 55

        source._systemName = 123
        assert self.systemStorageEvent.set_target_from_instance(source) == False

        self.systemStorageEvent.lock()
        assert self.systemStorageEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemStorageEvent.set_target_from_system(source) == True
        assert self.systemStorageEvent.targetId == 55
        assert self.systemStorageEvent.targetClassUuid == source.uuid
        assert self.systemStorageEvent.targetClassName == source.className
        assert self.systemStorageEvent.targetClassId == 12
        assert self.systemStorageEvent.targetClassCode == 0x120
        assert self.systemStorageEvent.targetSystemName == source.systemName
        assert self.systemStorageEvent.targetSystemMachine == source.systemMachine
        assert self.systemStorageEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemStorageEvent.set_target_from_system(badSource) == False
        assert self.systemStorageEvent.targetId == 55

        source._systemName = 123
        assert self.systemStorageEvent.set_target_from_system(source) == False

        self.systemStorageEvent.lock()
        assert self.systemStorageEvent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStorageEvent.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.systemStorageEvent.storageName == "new storage"
        assert self.systemStorageEvent.storageAction == "loaded"
        assert self.systemStorageEvent.targetSystemName == "new-computer"
        assert self.systemStorageEvent.targetSystemMachine == "arm64"
        assert self.systemStorageEvent.targetSystemComponentCount == 5
        assert self.systemStorageEvent.targetId == 43
        assert self.systemStorageEvent.targetClassUuid == "new-target-uuid"
        assert self.systemStorageEvent.targetClassName == "NewTarget"
        assert self.systemStorageEvent.targetClassId == 11
        assert self.systemStorageEvent.targetClassCode == 257
        assert self.systemStorageEvent.description == "updated"

        assert self.systemStorageEvent.update({"unknownKey": 1}) == False
        assert self.systemStorageEvent.update("not_a_dict") == False
        assert self.systemStorageEvent.update({"readOnly": True}) == True
        assert self.systemStorageEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStorageEvent.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemStorageEvent.checksum
        assert "checksum" not in self.systemStorageEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStorageEvent(readOnly=False)
        assert target.from_dict(self.systemStorageEvent.to_dict()) == True
        assert target == self.systemStorageEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStorageEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStorageEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStorageEvent)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.systemStorageEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStorageEvent.uuid == "restored-uuid"
        assert self.systemStorageEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStorageEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStorageEvent.checksum
        assert self.systemStorageEvent.restore_identity({}) == False
        assert self.systemStorageEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStorageEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStorageEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStorageEvent.clone()
            assert clone.uuid != self.systemStorageEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStorageEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStorageEvent = self.build_systemStorageEvent(readOnly=True)
        assert lockedSystemStorageEvent.unlock() == True
        assert lockedSystemStorageEvent.instanceVersion == 2
        assert lockedSystemStorageEvent.unlock() == False
        assert lockedSystemStorageEvent.instanceVersion == 2
