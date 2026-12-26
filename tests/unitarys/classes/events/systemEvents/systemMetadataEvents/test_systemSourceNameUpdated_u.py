"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemSourceNameUpdated import *

class Test_systemSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the SystemSourceNameUpdated

            attribute:
                systemSourceNameUpdated: class to test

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

    def build_systemSourceNameUpdated(self, readOnly: bool = False):
        return SystemSourceNameUpdated(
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
            eventType="systemSourceNameUpdated",
            event="system source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSourceNameUpdated",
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
            self.systemSourceNameUpdated = self.build_systemSourceNameUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemSourceNameUpdated, SystemSourceNameUpdated)
        assert isinstance(self.systemSourceNameUpdated, SystemMetadataEvent)
        assert isinstance(self.systemSourceNameUpdated, SystemEvent)
        assert isinstance(self.systemSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.systemSourceNameUpdated, ClassEvent)
        assert isinstance(self.systemSourceNameUpdated, Event)
        assert isinstance(self.systemSourceNameUpdated, MainClass)
        assert isinstance(self.systemSourceNameUpdated, Exception)

        assert self.systemSourceNameUpdated.id == 1
        assert self.systemSourceNameUpdated.modifiedKeys == ["description"]
        assert self.systemSourceNameUpdated.metadataField == "description"
        assert self.systemSourceNameUpdated.targetSystemName == "office-computer"
        assert self.systemSourceNameUpdated.targetSystemMachine == "AMD64"
        assert self.systemSourceNameUpdated.targetSystemComponentCount == 4
        assert self.systemSourceNameUpdated.targetId == 42
        assert self.systemSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemSourceNameUpdated.targetClassName == "TestTarget"
        assert self.systemSourceNameUpdated.targetClassId == 10
        assert self.systemSourceNameUpdated.targetClassCode == 256
        assert self.systemSourceNameUpdated.eventType == "systemSourceNameUpdated"
        assert self.systemSourceNameUpdated.event == "system source name updated"
        assert self.systemSourceNameUpdated.classType == "SystemSourceNameUpdated"
        assert self.systemSourceNameUpdated.className == "SystemSourceNameUpdated"
        assert self.systemSourceNameUpdated.isConform == True

    def test_creation(self):
        defaultSystemSourceNameUpdated = SystemSourceNameUpdated()
        assert defaultSystemSourceNameUpdated.id == 0
        assert defaultSystemSourceNameUpdated.readOnly == True
        assert defaultSystemSourceNameUpdated.modifiedKeys == []
        assert defaultSystemSourceNameUpdated.metadataField == "sourceName"
        assert defaultSystemSourceNameUpdated.targetSystemName == ""
        assert defaultSystemSourceNameUpdated.targetSystemMachine == ""
        assert defaultSystemSourceNameUpdated.targetSystemComponentCount == 0
        assert defaultSystemSourceNameUpdated.targetId == 0
        assert defaultSystemSourceNameUpdated.targetClassUuid == ""
        assert defaultSystemSourceNameUpdated.targetClassName == ""
        assert defaultSystemSourceNameUpdated.targetClassId == 0
        assert defaultSystemSourceNameUpdated.targetClassCode == 0
        assert defaultSystemSourceNameUpdated.eventType == "systemMetadataEvent"
        assert defaultSystemSourceNameUpdated.event == "system source name updated"
        assert defaultSystemSourceNameUpdated.eventCode == 0
        assert defaultSystemSourceNameUpdated.eventLevel == 0
        assert defaultSystemSourceNameUpdated.classType == "SystemSourceNameUpdated"
        assert defaultSystemSourceNameUpdated.className == "SystemSourceNameUpdated"
        assert defaultSystemSourceNameUpdated.isConform == True

        with self.assertRaises(SystemSourceNameUpdated):
            raise defaultSystemSourceNameUpdated
        with self.assertRaises(SystemMetadataEvent):
            raise defaultSystemSourceNameUpdated
        with self.assertRaises(SystemEvent):
            raise defaultSystemSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemSourceNameUpdated
        with self.assertRaises(Event):
            raise defaultSystemSourceNameUpdated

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
                SystemSourceNameUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemSourceNameUpdated.to_dict()
        createdSystemSourceNameUpdated = SystemSourceNameUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemSourceNameUpdated, SystemSourceNameUpdated)
        assert createdSystemSourceNameUpdated == self.systemSourceNameUpdated
        assert createdSystemSourceNameUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemSourceNameUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemSourceNameUpdated = SystemSourceNameUpdated.__init_from_json__(self.systemSourceNameUpdated.to_json())
        assert isinstance(createdSystemSourceNameUpdated, SystemSourceNameUpdated)
        assert createdSystemSourceNameUpdated == self.systemSourceNameUpdated

        with self.assertRaises(TypeError):
            SystemSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemSourceNameUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemSourceNameUpdated = SystemSourceNameUpdated.__init_from_bytes__(self.systemSourceNameUpdated.to_bytes())
        assert isinstance(createdSystemSourceNameUpdated, SystemSourceNameUpdated)
        assert createdSystemSourceNameUpdated == self.systemSourceNameUpdated

        with self.assertRaises(TypeError):
            SystemSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemSourceNameUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemSourceNameUpdated, attributeName, newValue)
            assert getattr(self.systemSourceNameUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemSourceNameUpdated, attributeName, badValue)
            assert getattr(self.systemSourceNameUpdated, attributeName) == newValue

            self.systemSourceNameUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemSourceNameUpdated, attributeName, newValue)
            self.systemSourceNameUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemSourceNameUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemSourceNameUpdated, attributeName)
            setattr(self.systemSourceNameUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemSourceNameUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemSourceNameUpdated.check_attributes_conformity() == False
            assert self.systemSourceNameUpdated.isConform == False
            assert str(self.systemSourceNameUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemSourceNameUpdated, f"_{attributeName}", value)
            assert getattr(self.systemSourceNameUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemSourceNameUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemSourceNameUpdated.set_target_from_instance(source) == True
        assert self.systemSourceNameUpdated.targetId == 55
        assert self.systemSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemSourceNameUpdated.targetClassName == source.className
        assert self.systemSourceNameUpdated.targetClassId == 12
        assert self.systemSourceNameUpdated.targetClassCode == 0x120
        assert self.systemSourceNameUpdated.targetSystemName == source.systemName
        assert self.systemSourceNameUpdated.targetSystemMachine == source.systemMachine
        assert self.systemSourceNameUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSourceNameUpdated.set_target_from_instance(badSource) == False
        assert self.systemSourceNameUpdated.targetId == 55

        source._systemName = 123
        assert self.systemSourceNameUpdated.set_target_from_instance(source) == False

        self.systemSourceNameUpdated.lock()
        assert self.systemSourceNameUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemSourceNameUpdated.set_target_from_system(source) == True
        assert self.systemSourceNameUpdated.targetId == 55
        assert self.systemSourceNameUpdated.targetClassUuid == source.uuid
        assert self.systemSourceNameUpdated.targetClassName == source.className
        assert self.systemSourceNameUpdated.targetClassId == 12
        assert self.systemSourceNameUpdated.targetClassCode == 0x120
        assert self.systemSourceNameUpdated.targetSystemName == source.systemName
        assert self.systemSourceNameUpdated.targetSystemMachine == source.systemMachine
        assert self.systemSourceNameUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSourceNameUpdated.set_target_from_system(badSource) == False
        assert self.systemSourceNameUpdated.targetId == 55

        source._systemName = 123
        assert self.systemSourceNameUpdated.set_target_from_system(source) == False

        self.systemSourceNameUpdated.lock()
        assert self.systemSourceNameUpdated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemSourceNameUpdated.update({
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
        assert self.systemSourceNameUpdated.modifiedKeys == ["tags"]
        assert self.systemSourceNameUpdated.metadataField == "tags"
        assert self.systemSourceNameUpdated.targetSystemName == "new-computer"
        assert self.systemSourceNameUpdated.targetSystemMachine == "arm64"
        assert self.systemSourceNameUpdated.targetSystemComponentCount == 5
        assert self.systemSourceNameUpdated.targetId == 43
        assert self.systemSourceNameUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemSourceNameUpdated.targetClassName == "NewTarget"
        assert self.systemSourceNameUpdated.targetClassId == 11
        assert self.systemSourceNameUpdated.targetClassCode == 257
        assert self.systemSourceNameUpdated.description == "updated"

        assert self.systemSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.systemSourceNameUpdated.update("not_a_dict") == False
        assert self.systemSourceNameUpdated.update({"readOnly": True}) == True
        assert self.systemSourceNameUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemSourceNameUpdated.to_dict()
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
        assert data["checksum"] == self.systemSourceNameUpdated.checksum
        assert "checksum" not in self.systemSourceNameUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemSourceNameUpdated(readOnly=False)
        assert target.from_dict(self.systemSourceNameUpdated.to_dict()) == True
        assert target == self.systemSourceNameUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemSourceNameUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemSourceNameUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemSourceNameUpdated)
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
        assert self.systemSourceNameUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemSourceNameUpdated.uuid == "restored-uuid"
        assert self.systemSourceNameUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemSourceNameUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemSourceNameUpdated.checksum
        assert self.systemSourceNameUpdated.restore_identity({}) == False
        assert self.systemSourceNameUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemSourceNameUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemSourceNameUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemSourceNameUpdated.clone()
            assert clone.uuid != self.systemSourceNameUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemSourceNameUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemSourceNameUpdated = self.build_systemSourceNameUpdated(readOnly=True)
        assert lockedSystemSourceNameUpdated.unlock() == True
        assert lockedSystemSourceNameUpdated.instanceVersion == 2
        assert lockedSystemSourceNameUpdated.unlock() == False
        assert lockedSystemSourceNameUpdated.instanceVersion == 2
