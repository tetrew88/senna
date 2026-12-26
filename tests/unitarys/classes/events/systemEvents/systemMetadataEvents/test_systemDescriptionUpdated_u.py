"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemDescriptionUpdated import *

class Test_systemDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the SystemDescriptionUpdated

            attribute:
                systemDescriptionUpdated: class to test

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

    def build_systemDescriptionUpdated(self, readOnly: bool = False):
        return SystemDescriptionUpdated(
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
            eventType="systemDescriptionUpdated",
            event="system description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDescriptionUpdated",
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
            self.systemDescriptionUpdated = self.build_systemDescriptionUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemDescriptionUpdated, SystemDescriptionUpdated)
        assert isinstance(self.systemDescriptionUpdated, SystemMetadataEvent)
        assert isinstance(self.systemDescriptionUpdated, SystemEvent)
        assert isinstance(self.systemDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.systemDescriptionUpdated, ClassEvent)
        assert isinstance(self.systemDescriptionUpdated, Event)
        assert isinstance(self.systemDescriptionUpdated, MainClass)
        assert isinstance(self.systemDescriptionUpdated, Exception)

        assert self.systemDescriptionUpdated.id == 1
        assert self.systemDescriptionUpdated.modifiedKeys == ["description"]
        assert self.systemDescriptionUpdated.metadataField == "description"
        assert self.systemDescriptionUpdated.targetSystemName == "office-computer"
        assert self.systemDescriptionUpdated.targetSystemMachine == "AMD64"
        assert self.systemDescriptionUpdated.targetSystemComponentCount == 4
        assert self.systemDescriptionUpdated.targetId == 42
        assert self.systemDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemDescriptionUpdated.targetClassName == "TestTarget"
        assert self.systemDescriptionUpdated.targetClassId == 10
        assert self.systemDescriptionUpdated.targetClassCode == 256
        assert self.systemDescriptionUpdated.eventType == "systemDescriptionUpdated"
        assert self.systemDescriptionUpdated.event == "system description updated"
        assert self.systemDescriptionUpdated.classType == "SystemDescriptionUpdated"
        assert self.systemDescriptionUpdated.className == "SystemDescriptionUpdated"
        assert self.systemDescriptionUpdated.isConform == True

    def test_creation(self):
        defaultSystemDescriptionUpdated = SystemDescriptionUpdated()
        assert defaultSystemDescriptionUpdated.id == 0
        assert defaultSystemDescriptionUpdated.readOnly == True
        assert defaultSystemDescriptionUpdated.modifiedKeys == []
        assert defaultSystemDescriptionUpdated.metadataField == "description"
        assert defaultSystemDescriptionUpdated.targetSystemName == ""
        assert defaultSystemDescriptionUpdated.targetSystemMachine == ""
        assert defaultSystemDescriptionUpdated.targetSystemComponentCount == 0
        assert defaultSystemDescriptionUpdated.targetId == 0
        assert defaultSystemDescriptionUpdated.targetClassUuid == ""
        assert defaultSystemDescriptionUpdated.targetClassName == ""
        assert defaultSystemDescriptionUpdated.targetClassId == 0
        assert defaultSystemDescriptionUpdated.targetClassCode == 0
        assert defaultSystemDescriptionUpdated.eventType == "systemMetadataEvent"
        assert defaultSystemDescriptionUpdated.event == "system description updated"
        assert defaultSystemDescriptionUpdated.eventCode == 0
        assert defaultSystemDescriptionUpdated.eventLevel == 0
        assert defaultSystemDescriptionUpdated.classType == "SystemDescriptionUpdated"
        assert defaultSystemDescriptionUpdated.className == "SystemDescriptionUpdated"
        assert defaultSystemDescriptionUpdated.isConform == True

        with self.assertRaises(SystemDescriptionUpdated):
            raise defaultSystemDescriptionUpdated
        with self.assertRaises(SystemMetadataEvent):
            raise defaultSystemDescriptionUpdated
        with self.assertRaises(SystemEvent):
            raise defaultSystemDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemDescriptionUpdated
        with self.assertRaises(Event):
            raise defaultSystemDescriptionUpdated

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
                SystemDescriptionUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemDescriptionUpdated.to_dict()
        createdSystemDescriptionUpdated = SystemDescriptionUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemDescriptionUpdated, SystemDescriptionUpdated)
        assert createdSystemDescriptionUpdated == self.systemDescriptionUpdated
        assert createdSystemDescriptionUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemDescriptionUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemDescriptionUpdated = SystemDescriptionUpdated.__init_from_json__(self.systemDescriptionUpdated.to_json())
        assert isinstance(createdSystemDescriptionUpdated, SystemDescriptionUpdated)
        assert createdSystemDescriptionUpdated == self.systemDescriptionUpdated

        with self.assertRaises(TypeError):
            SystemDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemDescriptionUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemDescriptionUpdated = SystemDescriptionUpdated.__init_from_bytes__(self.systemDescriptionUpdated.to_bytes())
        assert isinstance(createdSystemDescriptionUpdated, SystemDescriptionUpdated)
        assert createdSystemDescriptionUpdated == self.systemDescriptionUpdated

        with self.assertRaises(TypeError):
            SystemDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemDescriptionUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemDescriptionUpdated, attributeName, newValue)
            assert getattr(self.systemDescriptionUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemDescriptionUpdated, attributeName, badValue)
            assert getattr(self.systemDescriptionUpdated, attributeName) == newValue

            self.systemDescriptionUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemDescriptionUpdated, attributeName, newValue)
            self.systemDescriptionUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemDescriptionUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemDescriptionUpdated, attributeName)
            setattr(self.systemDescriptionUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemDescriptionUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemDescriptionUpdated.check_attributes_conformity() == False
            assert self.systemDescriptionUpdated.isConform == False
            assert str(self.systemDescriptionUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemDescriptionUpdated, f"_{attributeName}", value)
            assert getattr(self.systemDescriptionUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemDescriptionUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemDescriptionUpdated.set_target_from_instance(source) == True
        assert self.systemDescriptionUpdated.targetId == 55
        assert self.systemDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemDescriptionUpdated.targetClassName == source.className
        assert self.systemDescriptionUpdated.targetClassId == 12
        assert self.systemDescriptionUpdated.targetClassCode == 0x120
        assert self.systemDescriptionUpdated.targetSystemName == source.systemName
        assert self.systemDescriptionUpdated.targetSystemMachine == source.systemMachine
        assert self.systemDescriptionUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemDescriptionUpdated.set_target_from_instance(badSource) == False
        assert self.systemDescriptionUpdated.targetId == 55

        source._systemName = 123
        assert self.systemDescriptionUpdated.set_target_from_instance(source) == False

        self.systemDescriptionUpdated.lock()
        assert self.systemDescriptionUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemDescriptionUpdated.set_target_from_system(source) == True
        assert self.systemDescriptionUpdated.targetId == 55
        assert self.systemDescriptionUpdated.targetClassUuid == source.uuid
        assert self.systemDescriptionUpdated.targetClassName == source.className
        assert self.systemDescriptionUpdated.targetClassId == 12
        assert self.systemDescriptionUpdated.targetClassCode == 0x120
        assert self.systemDescriptionUpdated.targetSystemName == source.systemName
        assert self.systemDescriptionUpdated.targetSystemMachine == source.systemMachine
        assert self.systemDescriptionUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemDescriptionUpdated.set_target_from_system(badSource) == False
        assert self.systemDescriptionUpdated.targetId == 55

        source._systemName = 123
        assert self.systemDescriptionUpdated.set_target_from_system(source) == False

        self.systemDescriptionUpdated.lock()
        assert self.systemDescriptionUpdated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemDescriptionUpdated.update({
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
        assert self.systemDescriptionUpdated.modifiedKeys == ["tags"]
        assert self.systemDescriptionUpdated.metadataField == "tags"
        assert self.systemDescriptionUpdated.targetSystemName == "new-computer"
        assert self.systemDescriptionUpdated.targetSystemMachine == "arm64"
        assert self.systemDescriptionUpdated.targetSystemComponentCount == 5
        assert self.systemDescriptionUpdated.targetId == 43
        assert self.systemDescriptionUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemDescriptionUpdated.targetClassName == "NewTarget"
        assert self.systemDescriptionUpdated.targetClassId == 11
        assert self.systemDescriptionUpdated.targetClassCode == 257
        assert self.systemDescriptionUpdated.description == "updated"

        assert self.systemDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.systemDescriptionUpdated.update("not_a_dict") == False
        assert self.systemDescriptionUpdated.update({"readOnly": True}) == True
        assert self.systemDescriptionUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemDescriptionUpdated.to_dict()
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
        assert data["checksum"] == self.systemDescriptionUpdated.checksum
        assert "checksum" not in self.systemDescriptionUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemDescriptionUpdated(readOnly=False)
        assert target.from_dict(self.systemDescriptionUpdated.to_dict()) == True
        assert target == self.systemDescriptionUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemDescriptionUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemDescriptionUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemDescriptionUpdated)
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
        assert self.systemDescriptionUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemDescriptionUpdated.uuid == "restored-uuid"
        assert self.systemDescriptionUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemDescriptionUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemDescriptionUpdated.checksum
        assert self.systemDescriptionUpdated.restore_identity({}) == False
        assert self.systemDescriptionUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemDescriptionUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemDescriptionUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemDescriptionUpdated.clone()
            assert clone.uuid != self.systemDescriptionUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemDescriptionUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemDescriptionUpdated = self.build_systemDescriptionUpdated(readOnly=True)
        assert lockedSystemDescriptionUpdated.unlock() == True
        assert lockedSystemDescriptionUpdated.instanceVersion == 2
        assert lockedSystemDescriptionUpdated.unlock() == False
        assert lockedSystemDescriptionUpdated.instanceVersion == 2
