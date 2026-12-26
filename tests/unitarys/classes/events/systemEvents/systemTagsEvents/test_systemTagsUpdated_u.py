"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsUpdated import *

class Test_systemTagsUpdated_u(unittest.TestCase):
    """
        testing class of the SystemTagsUpdated

            attribute:
                systemTagsUpdated: class to test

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

    def build_systemTagsUpdated(self, readOnly: bool = False):
        return SystemTagsUpdated(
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
            eventType="systemTagsUpdated",
            event="system tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagsUpdated",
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
            self.systemTagsUpdated = self.build_systemTagsUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemTagsUpdated, SystemTagsUpdated)
        assert isinstance(self.systemTagsUpdated, SystemTagsEvent)
        assert isinstance(self.systemTagsUpdated, SystemEvent)
        assert isinstance(self.systemTagsUpdated, ClassTagsEvent)
        assert isinstance(self.systemTagsUpdated, ClassEvent)
        assert isinstance(self.systemTagsUpdated, Event)
        assert isinstance(self.systemTagsUpdated, MainClass)
        assert isinstance(self.systemTagsUpdated, Exception)

        assert self.systemTagsUpdated.id == 1
        assert self.systemTagsUpdated.targetTag == "office"
        assert self.systemTagsUpdated.tagAction == "added"
        assert self.systemTagsUpdated.targetSystemName == "office-computer"
        assert self.systemTagsUpdated.targetSystemMachine == "AMD64"
        assert self.systemTagsUpdated.targetSystemComponentCount == 4
        assert self.systemTagsUpdated.targetId == 42
        assert self.systemTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemTagsUpdated.targetClassName == "TestTarget"
        assert self.systemTagsUpdated.targetClassId == 10
        assert self.systemTagsUpdated.targetClassCode == 256
        assert self.systemTagsUpdated.eventType == "systemTagsUpdated"
        assert self.systemTagsUpdated.event == "system tags updated"
        assert self.systemTagsUpdated.classType == "SystemTagsUpdated"
        assert self.systemTagsUpdated.className == "SystemTagsUpdated"
        assert self.systemTagsUpdated.isConform == True

    def test_creation(self):
        defaultSystemTagsUpdated = SystemTagsUpdated()
        assert defaultSystemTagsUpdated.id == 0
        assert defaultSystemTagsUpdated.readOnly == True
        assert defaultSystemTagsUpdated.targetTag == ""
        assert defaultSystemTagsUpdated.tagAction == "updated"
        assert defaultSystemTagsUpdated.targetSystemName == ""
        assert defaultSystemTagsUpdated.targetSystemMachine == ""
        assert defaultSystemTagsUpdated.targetSystemComponentCount == 0
        assert defaultSystemTagsUpdated.targetId == 0
        assert defaultSystemTagsUpdated.targetClassUuid == ""
        assert defaultSystemTagsUpdated.targetClassName == ""
        assert defaultSystemTagsUpdated.targetClassId == 0
        assert defaultSystemTagsUpdated.targetClassCode == 0
        assert defaultSystemTagsUpdated.eventType == "systemTagsEvent"
        assert defaultSystemTagsUpdated.event == "system tags updated"
        assert defaultSystemTagsUpdated.eventCode == 0
        assert defaultSystemTagsUpdated.eventLevel == 0
        assert defaultSystemTagsUpdated.classType == "SystemTagsUpdated"
        assert defaultSystemTagsUpdated.className == "SystemTagsUpdated"
        assert defaultSystemTagsUpdated.isConform == True

        with self.assertRaises(SystemTagsUpdated):
            raise defaultSystemTagsUpdated
        with self.assertRaises(SystemTagsEvent):
            raise defaultSystemTagsUpdated
        with self.assertRaises(SystemEvent):
            raise defaultSystemTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise defaultSystemTagsUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemTagsUpdated
        with self.assertRaises(Event):
            raise defaultSystemTagsUpdated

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
                SystemTagsUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemTagsUpdated.to_dict()
        createdSystemTagsUpdated = SystemTagsUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemTagsUpdated, SystemTagsUpdated)
        assert createdSystemTagsUpdated == self.systemTagsUpdated
        assert createdSystemTagsUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemTagsUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemTagsUpdated = SystemTagsUpdated.__init_from_json__(self.systemTagsUpdated.to_json())
        assert isinstance(createdSystemTagsUpdated, SystemTagsUpdated)
        assert createdSystemTagsUpdated == self.systemTagsUpdated

        with self.assertRaises(TypeError):
            SystemTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemTagsUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemTagsUpdated = SystemTagsUpdated.__init_from_bytes__(self.systemTagsUpdated.to_bytes())
        assert isinstance(createdSystemTagsUpdated, SystemTagsUpdated)
        assert createdSystemTagsUpdated == self.systemTagsUpdated

        with self.assertRaises(TypeError):
            SystemTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemTagsUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemTagsUpdated, attributeName, newValue)
            assert getattr(self.systemTagsUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemTagsUpdated, attributeName, badValue)
            assert getattr(self.systemTagsUpdated, attributeName) == newValue

            self.systemTagsUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemTagsUpdated, attributeName, newValue)
            self.systemTagsUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemTagsUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemTagsUpdated, attributeName)
            setattr(self.systemTagsUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemTagsUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemTagsUpdated.check_attributes_conformity() == False
            assert self.systemTagsUpdated.isConform == False
            assert str(self.systemTagsUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemTagsUpdated, f"_{attributeName}", value)
            assert getattr(self.systemTagsUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemTagsUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemTagsUpdated.set_target_from_instance(source) == True
        assert self.systemTagsUpdated.targetId == 55
        assert self.systemTagsUpdated.targetClassUuid == source.uuid
        assert self.systemTagsUpdated.targetClassName == source.className
        assert self.systemTagsUpdated.targetClassId == 12
        assert self.systemTagsUpdated.targetClassCode == 0x120
        assert self.systemTagsUpdated.targetSystemName == source.systemName
        assert self.systemTagsUpdated.targetSystemMachine == source.systemMachine
        assert self.systemTagsUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTagsUpdated.set_target_from_instance(badSource) == False
        assert self.systemTagsUpdated.targetId == 55

        source._systemName = 123
        assert self.systemTagsUpdated.set_target_from_instance(source) == False

        self.systemTagsUpdated.lock()
        assert self.systemTagsUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemTagsUpdated.set_target_from_system(source) == True
        assert self.systemTagsUpdated.targetId == 55
        assert self.systemTagsUpdated.targetClassUuid == source.uuid
        assert self.systemTagsUpdated.targetClassName == source.className
        assert self.systemTagsUpdated.targetClassId == 12
        assert self.systemTagsUpdated.targetClassCode == 0x120
        assert self.systemTagsUpdated.targetSystemName == source.systemName
        assert self.systemTagsUpdated.targetSystemMachine == source.systemMachine
        assert self.systemTagsUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemTagsUpdated.set_target_from_system(badSource) == False
        assert self.systemTagsUpdated.targetId == 55

        source._systemName = 123
        assert self.systemTagsUpdated.set_target_from_system(source) == False

        self.systemTagsUpdated.lock()
        assert self.systemTagsUpdated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemTagsUpdated.update({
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
        assert self.systemTagsUpdated.targetTag == "home"
        assert self.systemTagsUpdated.tagAction == "removed"
        assert self.systemTagsUpdated.targetSystemName == "new-computer"
        assert self.systemTagsUpdated.targetSystemMachine == "arm64"
        assert self.systemTagsUpdated.targetSystemComponentCount == 5
        assert self.systemTagsUpdated.targetId == 43
        assert self.systemTagsUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemTagsUpdated.targetClassName == "NewTarget"
        assert self.systemTagsUpdated.targetClassId == 11
        assert self.systemTagsUpdated.targetClassCode == 257
        assert self.systemTagsUpdated.description == "updated"

        assert self.systemTagsUpdated.update({"unknownKey": 1}) == False
        assert self.systemTagsUpdated.update("not_a_dict") == False
        assert self.systemTagsUpdated.update({"readOnly": True}) == True
        assert self.systemTagsUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemTagsUpdated.to_dict()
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
        assert data["checksum"] == self.systemTagsUpdated.checksum
        assert "checksum" not in self.systemTagsUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemTagsUpdated(readOnly=False)
        assert target.from_dict(self.systemTagsUpdated.to_dict()) == True
        assert target == self.systemTagsUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemTagsUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemTagsUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemTagsUpdated)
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
        assert self.systemTagsUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemTagsUpdated.uuid == "restored-uuid"
        assert self.systemTagsUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemTagsUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemTagsUpdated.checksum
        assert self.systemTagsUpdated.restore_identity({}) == False
        assert self.systemTagsUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemTagsUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemTagsUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemTagsUpdated.clone()
            assert clone.uuid != self.systemTagsUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemTagsUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemTagsUpdated = self.build_systemTagsUpdated(readOnly=True)
        assert lockedSystemTagsUpdated.unlock() == True
        assert lockedSystemTagsUpdated.instanceVersion == 2
        assert lockedSystemTagsUpdated.unlock() == False
        assert lockedSystemTagsUpdated.instanceVersion == 2
