"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagRemoved import *

class Test_systemTagRemoved_u(unittest.TestCase):
    """
        testing class of the SystemTagRemoved

            attribute:
                systemTagRemoved: class to test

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

    def build_systemTagRemoved(self, readOnly: bool = False):
        return SystemTagRemoved(
            id=1,
            targetTag="office",
            tagAction="added",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemTagRemoved",
            event="system tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagRemoved",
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
            self.systemTagRemoved = self.build_systemTagRemoved()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemTagRemoved, SystemTagRemoved)
        assert isinstance(self.systemTagRemoved, SystemTagsEvent)
        assert isinstance(self.systemTagRemoved, SystemEvent)
        assert isinstance(self.systemTagRemoved, ClassTagsEvent)
        assert isinstance(self.systemTagRemoved, ClassEvent)
        assert isinstance(self.systemTagRemoved, Event)
        assert isinstance(self.systemTagRemoved, MainClass)
        assert isinstance(self.systemTagRemoved, Exception)

        assert self.systemTagRemoved.id == 1
        assert self.systemTagRemoved.targetTag == "office"
        assert self.systemTagRemoved.tagAction == "added"
        assert self.systemTagRemoved.targetSystemName == "office-computer"
        assert self.systemTagRemoved.targetSystemMachine == "AMD64"
        assert self.systemTagRemoved.targetSystemComponentCount == 4
        assert self.systemTagRemoved.targetId == 42
        assert self.systemTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.systemTagRemoved.targetClassName == "TestTarget"
        assert self.systemTagRemoved.targetClassId == 10
        assert self.systemTagRemoved.targetClassCode == 256
        assert self.systemTagRemoved.eventType == "systemTagRemoved"
        assert self.systemTagRemoved.event == "system tag removed"
        assert self.systemTagRemoved.classType == "SystemTagRemoved"
        assert self.systemTagRemoved.className == "SystemTagRemoved"
        assert self.systemTagRemoved.isConform == True

    def test_creation(self):
        defaultSystemTagRemoved = SystemTagRemoved()
        assert defaultSystemTagRemoved.id == 0
        assert defaultSystemTagRemoved.readOnly == True
        assert defaultSystemTagRemoved.targetTag == ""
        assert defaultSystemTagRemoved.tagAction == "removed"
        assert defaultSystemTagRemoved.targetSystemName == ""
        assert defaultSystemTagRemoved.targetSystemMachine == ""
        assert defaultSystemTagRemoved.targetSystemComponentCount == 0
        assert defaultSystemTagRemoved.targetId == 0
        assert defaultSystemTagRemoved.targetClassUuid == ""
        assert defaultSystemTagRemoved.targetClassName == ""
        assert defaultSystemTagRemoved.targetClassId == 0
        assert defaultSystemTagRemoved.targetClassCode == 0
        assert defaultSystemTagRemoved.eventType == "systemTagsEvent"
        assert defaultSystemTagRemoved.event == "system tag removed"
        assert defaultSystemTagRemoved.eventCode == 0
        assert defaultSystemTagRemoved.eventLevel == 0
        assert defaultSystemTagRemoved.classType == "SystemTagRemoved"
        assert defaultSystemTagRemoved.className == "SystemTagRemoved"
        assert defaultSystemTagRemoved.isConform == True

        with self.assertRaises(SystemTagRemoved):
            raise defaultSystemTagRemoved
        with self.assertRaises(SystemTagsEvent):
            raise defaultSystemTagRemoved
        with self.assertRaises(SystemEvent):
            raise defaultSystemTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultSystemTagRemoved
        with self.assertRaises(Event):
            raise defaultSystemTagRemoved

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                SystemTagRemoved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemTagRemoved.to_dict()
        createdSystemTagRemoved = SystemTagRemoved.__init_from_dict__(validDict)
        assert isinstance(createdSystemTagRemoved, SystemTagRemoved)
        assert createdSystemTagRemoved == self.systemTagRemoved
        assert createdSystemTagRemoved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemTagRemoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemTagRemoved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemTagRemoved = SystemTagRemoved.__init_from_json__(self.systemTagRemoved.to_json())
        assert isinstance(createdSystemTagRemoved, SystemTagRemoved)
        assert createdSystemTagRemoved == self.systemTagRemoved

        with self.assertRaises(TypeError):
            SystemTagRemoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemTagRemoved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemTagRemoved = SystemTagRemoved.__init_from_bytes__(self.systemTagRemoved.to_bytes())
        assert isinstance(createdSystemTagRemoved, SystemTagRemoved)
        assert createdSystemTagRemoved == self.systemTagRemoved

        with self.assertRaises(TypeError):
            SystemTagRemoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemTagRemoved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemTagRemoved, attributeName, newValue)
            assert getattr(self.systemTagRemoved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemTagRemoved, attributeName, badValue)
            assert getattr(self.systemTagRemoved, attributeName) == newValue

            self.systemTagRemoved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemTagRemoved, attributeName, newValue)
            self.systemTagRemoved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemTagRemoved.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemTagRemoved, attributeName)
            setattr(self.systemTagRemoved, f"_{attributeName}", badValue)
            assert getattr(self.systemTagRemoved, f"check_{attributeName}_conformity")() == False
            assert self.systemTagRemoved.check_attributes_conformity() == False
            assert self.systemTagRemoved.isConform == False
            assert str(self.systemTagRemoved) == NOT_CONFORM_TEXT

            setattr(self.systemTagRemoved, f"_{attributeName}", value)
            assert getattr(self.systemTagRemoved, f"check_{attributeName}_conformity")() == True
            assert self.systemTagRemoved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemTagRemoved.set_target_from_instance(source) == True
        assert self.systemTagRemoved.targetId == 55
        assert self.systemTagRemoved.targetClassUuid == source.uuid
        assert self.systemTagRemoved.targetClassName == source.className
        assert self.systemTagRemoved.targetClassId == 12
        assert self.systemTagRemoved.targetClassCode == 0x120
        assert self.systemTagRemoved.targetSystemName == source.systemName
        assert self.systemTagRemoved.targetSystemMachine == source.systemMachine
        assert self.systemTagRemoved.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTagRemoved.set_target_from_instance(badSource) == False
        assert self.systemTagRemoved.targetId == 55

        source._systemName = 123
        assert self.systemTagRemoved.set_target_from_instance(source) == False

        self.systemTagRemoved.lock()
        assert self.systemTagRemoved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemTagRemoved.set_target_from_system(source) == True
        assert self.systemTagRemoved.targetId == 55
        assert self.systemTagRemoved.targetClassUuid == source.uuid
        assert self.systemTagRemoved.targetClassName == source.className
        assert self.systemTagRemoved.targetClassId == 12
        assert self.systemTagRemoved.targetClassCode == 0x120
        assert self.systemTagRemoved.targetSystemName == source.systemName
        assert self.systemTagRemoved.targetSystemMachine == source.systemMachine
        assert self.systemTagRemoved.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTagRemoved.set_target_from_system(badSource) == False
        assert self.systemTagRemoved.targetId == 55

        source._systemName = 123
        assert self.systemTagRemoved.set_target_from_system(source) == False

        self.systemTagRemoved.lock()
        assert self.systemTagRemoved.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemTagRemoved.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.systemTagRemoved.targetTag == "home"
        assert self.systemTagRemoved.tagAction == "removed"
        assert self.systemTagRemoved.targetSystemName == "new-computer"
        assert self.systemTagRemoved.targetSystemMachine == "arm64"
        assert self.systemTagRemoved.targetSystemComponentCount == 5
        assert self.systemTagRemoved.targetId == 43
        assert self.systemTagRemoved.targetClassUuid == "new-target-uuid"
        assert self.systemTagRemoved.targetClassName == "NewTarget"
        assert self.systemTagRemoved.targetClassId == 11
        assert self.systemTagRemoved.targetClassCode == 257
        assert self.systemTagRemoved.description == "updated"

        assert self.systemTagRemoved.update({"unknownKey": 1}) == False
        assert self.systemTagRemoved.update("not_a_dict") == False
        assert self.systemTagRemoved.update({"readOnly": True}) == True
        assert self.systemTagRemoved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemTagRemoved.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemTagRemoved.checksum
        assert "checksum" not in self.systemTagRemoved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemTagRemoved(readOnly=False)
        assert target.from_dict(self.systemTagRemoved.to_dict()) == True
        assert target == self.systemTagRemoved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemTagRemoved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemTagRemoved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemTagRemoved)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.systemTagRemoved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemTagRemoved.uuid == "restored-uuid"
        assert self.systemTagRemoved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemTagRemoved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemTagRemoved.checksum
        assert self.systemTagRemoved.restore_identity({}) == False
        assert self.systemTagRemoved.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemTagRemoved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemTagRemoved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemTagRemoved.clone()
            assert clone.uuid != self.systemTagRemoved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemTagRemoved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemTagRemoved = self.build_systemTagRemoved(readOnly=True)
        assert lockedSystemTagRemoved.unlock() == True
        assert lockedSystemTagRemoved.instanceVersion == 2
        assert lockedSystemTagRemoved.unlock() == False
        assert lockedSystemTagRemoved.instanceVersion == 2
