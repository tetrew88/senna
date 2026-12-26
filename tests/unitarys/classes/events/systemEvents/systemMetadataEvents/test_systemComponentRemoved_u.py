"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentRemoved import *

class Test_systemComponentRemoved_u(unittest.TestCase):
    """
        testing class of the SystemComponentRemoved

            attribute:
                systemComponentRemoved: class to test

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

    def build_systemComponentRemoved(self, readOnly: bool = False):
        return SystemComponentRemoved(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentRemoved",
            event="system component removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentRemoved",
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
            self.systemComponentRemoved = self.build_systemComponentRemoved()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentRemoved, SystemComponentRemoved)
        assert isinstance(self.systemComponentRemoved, SystemMetadataEvent)
        assert isinstance(self.systemComponentRemoved, SystemEvent)
        assert isinstance(self.systemComponentRemoved, ClassMetadataEvent)
        assert isinstance(self.systemComponentRemoved, ClassEvent)
        assert isinstance(self.systemComponentRemoved, Event)
        assert isinstance(self.systemComponentRemoved, MainClass)
        assert isinstance(self.systemComponentRemoved, Exception)

        assert self.systemComponentRemoved.id == 1
        assert self.systemComponentRemoved.modifiedKeys == ["description"]
        assert self.systemComponentRemoved.metadataField == "description"
        assert self.systemComponentRemoved.targetSystemName == "office-computer"
        assert self.systemComponentRemoved.targetSystemMachine == "AMD64"
        assert self.systemComponentRemoved.targetSystemComponentCount == 4
        assert self.systemComponentRemoved.targetId == 42
        assert self.systemComponentRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentRemoved.targetClassName == "TestTarget"
        assert self.systemComponentRemoved.targetClassId == 10
        assert self.systemComponentRemoved.targetClassCode == 256
        assert self.systemComponentRemoved.eventType == "systemComponentRemoved"
        assert self.systemComponentRemoved.event == "system component removed"
        assert self.systemComponentRemoved.classType == "SystemComponentRemoved"
        assert self.systemComponentRemoved.className == "SystemComponentRemoved"
        assert self.systemComponentRemoved.isConform == True

    def test_creation(self):
        defaultSystemComponentRemoved = SystemComponentRemoved()
        assert defaultSystemComponentRemoved.id == 0
        assert defaultSystemComponentRemoved.readOnly == True
        assert defaultSystemComponentRemoved.modifiedKeys == []
        assert defaultSystemComponentRemoved.metadataField == "systemComponents"
        assert defaultSystemComponentRemoved.targetSystemName == ""
        assert defaultSystemComponentRemoved.targetSystemMachine == ""
        assert defaultSystemComponentRemoved.targetSystemComponentCount == 0
        assert defaultSystemComponentRemoved.targetId == 0
        assert defaultSystemComponentRemoved.targetClassUuid == ""
        assert defaultSystemComponentRemoved.targetClassName == ""
        assert defaultSystemComponentRemoved.targetClassId == 0
        assert defaultSystemComponentRemoved.targetClassCode == 0
        assert defaultSystemComponentRemoved.eventType == "systemMetadataEvent"
        assert defaultSystemComponentRemoved.event == "component removed from the system"
        assert defaultSystemComponentRemoved.eventCode == 0
        assert defaultSystemComponentRemoved.eventLevel == 0
        assert defaultSystemComponentRemoved.classType == "SystemComponentRemoved"
        assert defaultSystemComponentRemoved.className == "SystemComponentRemoved"
        assert defaultSystemComponentRemoved.isConform == True

        with self.assertRaises(SystemComponentRemoved):
            raise defaultSystemComponentRemoved
        with self.assertRaises(SystemMetadataEvent):
            raise defaultSystemComponentRemoved
        with self.assertRaises(SystemEvent):
            raise defaultSystemComponentRemoved
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentRemoved
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentRemoved
        with self.assertRaises(Event):
            raise defaultSystemComponentRemoved

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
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
                SystemComponentRemoved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentRemoved.to_dict()
        createdSystemComponentRemoved = SystemComponentRemoved.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentRemoved, SystemComponentRemoved)
        assert createdSystemComponentRemoved == self.systemComponentRemoved
        assert createdSystemComponentRemoved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentRemoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentRemoved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentRemoved = SystemComponentRemoved.__init_from_json__(self.systemComponentRemoved.to_json())
        assert isinstance(createdSystemComponentRemoved, SystemComponentRemoved)
        assert createdSystemComponentRemoved == self.systemComponentRemoved

        with self.assertRaises(TypeError):
            SystemComponentRemoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentRemoved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentRemoved = SystemComponentRemoved.__init_from_bytes__(self.systemComponentRemoved.to_bytes())
        assert isinstance(createdSystemComponentRemoved, SystemComponentRemoved)
        assert createdSystemComponentRemoved == self.systemComponentRemoved

        with self.assertRaises(TypeError):
            SystemComponentRemoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentRemoved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("modifiedKeys", ["tags"], "bad_list"),
            ("metadataField", "tags", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentRemoved, attributeName, newValue)
            assert getattr(self.systemComponentRemoved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentRemoved, attributeName, badValue)
            assert getattr(self.systemComponentRemoved, attributeName) == newValue

            self.systemComponentRemoved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentRemoved, attributeName, newValue)
            self.systemComponentRemoved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentRemoved.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentRemoved, attributeName)
            setattr(self.systemComponentRemoved, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentRemoved, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentRemoved.check_attributes_conformity() == False
            assert self.systemComponentRemoved.isConform == False
            assert str(self.systemComponentRemoved) == NOT_CONFORM_TEXT

            setattr(self.systemComponentRemoved, f"_{attributeName}", value)
            assert getattr(self.systemComponentRemoved, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentRemoved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentRemoved.set_target_from_instance(source) == True
        assert self.systemComponentRemoved.targetId == 55
        assert self.systemComponentRemoved.targetClassUuid == source.uuid
        assert self.systemComponentRemoved.targetClassName == source.className
        assert self.systemComponentRemoved.targetClassId == 12
        assert self.systemComponentRemoved.targetClassCode == 0x120
        assert self.systemComponentRemoved.targetSystemName == source.systemName
        assert self.systemComponentRemoved.targetSystemMachine == source.systemMachine
        assert self.systemComponentRemoved.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComponentRemoved.set_target_from_instance(badSource) == False
        assert self.systemComponentRemoved.targetId == 55

        source._systemName = 123
        assert self.systemComponentRemoved.set_target_from_instance(source) == False

        self.systemComponentRemoved.lock()
        assert self.systemComponentRemoved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemComponentRemoved.set_target_from_system(source) == True
        assert self.systemComponentRemoved.targetId == 55
        assert self.systemComponentRemoved.targetClassUuid == source.uuid
        assert self.systemComponentRemoved.targetClassName == source.className
        assert self.systemComponentRemoved.targetClassId == 12
        assert self.systemComponentRemoved.targetClassCode == 0x120
        assert self.systemComponentRemoved.targetSystemName == source.systemName
        assert self.systemComponentRemoved.targetSystemMachine == source.systemMachine
        assert self.systemComponentRemoved.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComponentRemoved.set_target_from_system(badSource) == False
        assert self.systemComponentRemoved.targetId == 55

        source._systemName = 123
        assert self.systemComponentRemoved.set_target_from_system(source) == False

        self.systemComponentRemoved.lock()
        assert self.systemComponentRemoved.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentRemoved.update({
            "modifiedKeys": ["tags"],
            "metadataField": "tags",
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
        assert self.systemComponentRemoved.modifiedKeys == ["tags"]
        assert self.systemComponentRemoved.metadataField == "tags"
        assert self.systemComponentRemoved.targetSystemName == "new-computer"
        assert self.systemComponentRemoved.targetSystemMachine == "arm64"
        assert self.systemComponentRemoved.targetSystemComponentCount == 5
        assert self.systemComponentRemoved.targetId == 43
        assert self.systemComponentRemoved.targetClassUuid == "new-target-uuid"
        assert self.systemComponentRemoved.targetClassName == "NewTarget"
        assert self.systemComponentRemoved.targetClassId == 11
        assert self.systemComponentRemoved.targetClassCode == 257
        assert self.systemComponentRemoved.description == "updated"

        assert self.systemComponentRemoved.update({"unknownKey": 1}) == False
        assert self.systemComponentRemoved.update("not_a_dict") == False
        assert self.systemComponentRemoved.update({"readOnly": True}) == True
        assert self.systemComponentRemoved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentRemoved.to_dict()
        assert data["modifiedKeys"] == ["description"]
        assert data["metadataField"] == "description"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentRemoved.checksum
        assert "checksum" not in self.systemComponentRemoved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentRemoved(readOnly=False)
        assert target.from_dict(self.systemComponentRemoved.to_dict()) == True
        assert target == self.systemComponentRemoved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentRemoved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentRemoved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentRemoved)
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
        assert self.systemComponentRemoved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentRemoved.uuid == "restored-uuid"
        assert self.systemComponentRemoved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentRemoved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentRemoved.checksum
        assert self.systemComponentRemoved.restore_identity({}) == False
        assert self.systemComponentRemoved.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentRemoved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentRemoved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentRemoved.clone()
            assert clone.uuid != self.systemComponentRemoved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentRemoved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentRemoved = self.build_systemComponentRemoved(readOnly=True)
        assert lockedSystemComponentRemoved.unlock() == True
        assert lockedSystemComponentRemoved.instanceVersion == 2
        assert lockedSystemComponentRemoved.unlock() == False
        assert lockedSystemComponentRemoved.instanceVersion == 2
