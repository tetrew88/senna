"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemIdentityUpdated import *

class Test_systemIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the SystemIdentityUpdated

            attribute:
                systemIdentityUpdated: class to test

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

    def build_systemIdentityUpdated(self, readOnly: bool = False):
        return SystemIdentityUpdated(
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
            eventType="systemIdentityUpdated",
            event="system identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemIdentityUpdated",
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
            self.systemIdentityUpdated = self.build_systemIdentityUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemIdentityUpdated, SystemIdentityUpdated)
        assert isinstance(self.systemIdentityUpdated, SystemMetadataEvent)
        assert isinstance(self.systemIdentityUpdated, SystemEvent)
        assert isinstance(self.systemIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.systemIdentityUpdated, ClassEvent)
        assert isinstance(self.systemIdentityUpdated, Event)
        assert isinstance(self.systemIdentityUpdated, MainClass)
        assert isinstance(self.systemIdentityUpdated, Exception)

        assert self.systemIdentityUpdated.id == 1
        assert self.systemIdentityUpdated.modifiedKeys == ["description"]
        assert self.systemIdentityUpdated.metadataField == "description"
        assert self.systemIdentityUpdated.targetSystemName == "office-computer"
        assert self.systemIdentityUpdated.targetSystemMachine == "AMD64"
        assert self.systemIdentityUpdated.targetSystemComponentCount == 4
        assert self.systemIdentityUpdated.targetId == 42
        assert self.systemIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemIdentityUpdated.targetClassName == "TestTarget"
        assert self.systemIdentityUpdated.targetClassId == 10
        assert self.systemIdentityUpdated.targetClassCode == 256
        assert self.systemIdentityUpdated.eventType == "systemIdentityUpdated"
        assert self.systemIdentityUpdated.event == "system identity updated"
        assert self.systemIdentityUpdated.classType == "SystemIdentityUpdated"
        assert self.systemIdentityUpdated.className == "SystemIdentityUpdated"
        assert self.systemIdentityUpdated.isConform == True

    def test_creation(self):
        defaultSystemIdentityUpdated = SystemIdentityUpdated()
        assert defaultSystemIdentityUpdated.id == 0
        assert defaultSystemIdentityUpdated.readOnly == True
        assert defaultSystemIdentityUpdated.modifiedKeys == []
        assert defaultSystemIdentityUpdated.metadataField == "identity"
        assert defaultSystemIdentityUpdated.targetSystemName == ""
        assert defaultSystemIdentityUpdated.targetSystemMachine == ""
        assert defaultSystemIdentityUpdated.targetSystemComponentCount == 0
        assert defaultSystemIdentityUpdated.targetId == 0
        assert defaultSystemIdentityUpdated.targetClassUuid == ""
        assert defaultSystemIdentityUpdated.targetClassName == ""
        assert defaultSystemIdentityUpdated.targetClassId == 0
        assert defaultSystemIdentityUpdated.targetClassCode == 0
        assert defaultSystemIdentityUpdated.eventType == "systemMetadataEvent"
        assert defaultSystemIdentityUpdated.event == "system identity updated"
        assert defaultSystemIdentityUpdated.eventCode == 0
        assert defaultSystemIdentityUpdated.eventLevel == 0
        assert defaultSystemIdentityUpdated.classType == "SystemIdentityUpdated"
        assert defaultSystemIdentityUpdated.className == "SystemIdentityUpdated"
        assert defaultSystemIdentityUpdated.isConform == True

        with self.assertRaises(SystemIdentityUpdated):
            raise defaultSystemIdentityUpdated
        with self.assertRaises(SystemMetadataEvent):
            raise defaultSystemIdentityUpdated
        with self.assertRaises(SystemEvent):
            raise defaultSystemIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemIdentityUpdated
        with self.assertRaises(Event):
            raise defaultSystemIdentityUpdated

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
                SystemIdentityUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemIdentityUpdated.to_dict()
        createdSystemIdentityUpdated = SystemIdentityUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemIdentityUpdated, SystemIdentityUpdated)
        assert createdSystemIdentityUpdated == self.systemIdentityUpdated
        assert createdSystemIdentityUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemIdentityUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemIdentityUpdated = SystemIdentityUpdated.__init_from_json__(self.systemIdentityUpdated.to_json())
        assert isinstance(createdSystemIdentityUpdated, SystemIdentityUpdated)
        assert createdSystemIdentityUpdated == self.systemIdentityUpdated

        with self.assertRaises(TypeError):
            SystemIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemIdentityUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemIdentityUpdated = SystemIdentityUpdated.__init_from_bytes__(self.systemIdentityUpdated.to_bytes())
        assert isinstance(createdSystemIdentityUpdated, SystemIdentityUpdated)
        assert createdSystemIdentityUpdated == self.systemIdentityUpdated

        with self.assertRaises(TypeError):
            SystemIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemIdentityUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemIdentityUpdated, attributeName, newValue)
            assert getattr(self.systemIdentityUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemIdentityUpdated, attributeName, badValue)
            assert getattr(self.systemIdentityUpdated, attributeName) == newValue

            self.systemIdentityUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemIdentityUpdated, attributeName, newValue)
            self.systemIdentityUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemIdentityUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemIdentityUpdated, attributeName)
            setattr(self.systemIdentityUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemIdentityUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemIdentityUpdated.check_attributes_conformity() == False
            assert self.systemIdentityUpdated.isConform == False
            assert str(self.systemIdentityUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemIdentityUpdated, f"_{attributeName}", value)
            assert getattr(self.systemIdentityUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemIdentityUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemIdentityUpdated.set_target_from_instance(source) == True
        assert self.systemIdentityUpdated.targetId == 55
        assert self.systemIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemIdentityUpdated.targetClassName == source.className
        assert self.systemIdentityUpdated.targetClassId == 12
        assert self.systemIdentityUpdated.targetClassCode == 0x120
        assert self.systemIdentityUpdated.targetSystemName == source.systemName
        assert self.systemIdentityUpdated.targetSystemMachine == source.systemMachine
        assert self.systemIdentityUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemIdentityUpdated.set_target_from_instance(badSource) == False
        assert self.systemIdentityUpdated.targetId == 55

        source._systemName = 123
        assert self.systemIdentityUpdated.set_target_from_instance(source) == False

        self.systemIdentityUpdated.lock()
        assert self.systemIdentityUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemIdentityUpdated.set_target_from_system(source) == True
        assert self.systemIdentityUpdated.targetId == 55
        assert self.systemIdentityUpdated.targetClassUuid == source.uuid
        assert self.systemIdentityUpdated.targetClassName == source.className
        assert self.systemIdentityUpdated.targetClassId == 12
        assert self.systemIdentityUpdated.targetClassCode == 0x120
        assert self.systemIdentityUpdated.targetSystemName == source.systemName
        assert self.systemIdentityUpdated.targetSystemMachine == source.systemMachine
        assert self.systemIdentityUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemIdentityUpdated.set_target_from_system(badSource) == False
        assert self.systemIdentityUpdated.targetId == 55

        source._systemName = 123
        assert self.systemIdentityUpdated.set_target_from_system(source) == False

        self.systemIdentityUpdated.lock()
        assert self.systemIdentityUpdated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemIdentityUpdated.update({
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
        assert self.systemIdentityUpdated.modifiedKeys == ["tags"]
        assert self.systemIdentityUpdated.metadataField == "tags"
        assert self.systemIdentityUpdated.targetSystemName == "new-computer"
        assert self.systemIdentityUpdated.targetSystemMachine == "arm64"
        assert self.systemIdentityUpdated.targetSystemComponentCount == 5
        assert self.systemIdentityUpdated.targetId == 43
        assert self.systemIdentityUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemIdentityUpdated.targetClassName == "NewTarget"
        assert self.systemIdentityUpdated.targetClassId == 11
        assert self.systemIdentityUpdated.targetClassCode == 257
        assert self.systemIdentityUpdated.description == "updated"

        assert self.systemIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.systemIdentityUpdated.update("not_a_dict") == False
        assert self.systemIdentityUpdated.update({"readOnly": True}) == True
        assert self.systemIdentityUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemIdentityUpdated.to_dict()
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
        assert data["checksum"] == self.systemIdentityUpdated.checksum
        assert "checksum" not in self.systemIdentityUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemIdentityUpdated(readOnly=False)
        assert target.from_dict(self.systemIdentityUpdated.to_dict()) == True
        assert target == self.systemIdentityUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemIdentityUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemIdentityUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemIdentityUpdated)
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
        assert self.systemIdentityUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemIdentityUpdated.uuid == "restored-uuid"
        assert self.systemIdentityUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemIdentityUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemIdentityUpdated.checksum
        assert self.systemIdentityUpdated.restore_identity({}) == False
        assert self.systemIdentityUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemIdentityUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemIdentityUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemIdentityUpdated.clone()
            assert clone.uuid != self.systemIdentityUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemIdentityUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemIdentityUpdated = self.build_systemIdentityUpdated(readOnly=True)
        assert lockedSystemIdentityUpdated.unlock() == True
        assert lockedSystemIdentityUpdated.instanceVersion == 2
        assert lockedSystemIdentityUpdated.unlock() == False
        assert lockedSystemIdentityUpdated.instanceVersion == 2
