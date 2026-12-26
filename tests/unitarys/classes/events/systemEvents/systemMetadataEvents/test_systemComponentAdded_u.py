"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentAdded import *

class Test_systemComponentAdded_u(unittest.TestCase):
    """
        testing class of the SystemComponentAdded

            attribute:
                systemComponentAdded: class to test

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

    def build_systemComponentAdded(self, readOnly: bool = False):
        return SystemComponentAdded(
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
            eventType="systemComponentAdded",
            event="system component added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAdded",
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
            self.systemComponentAdded = self.build_systemComponentAdded()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentAdded, SystemComponentAdded)
        assert isinstance(self.systemComponentAdded, SystemMetadataEvent)
        assert isinstance(self.systemComponentAdded, SystemEvent)
        assert isinstance(self.systemComponentAdded, ClassMetadataEvent)
        assert isinstance(self.systemComponentAdded, ClassEvent)
        assert isinstance(self.systemComponentAdded, Event)
        assert isinstance(self.systemComponentAdded, MainClass)
        assert isinstance(self.systemComponentAdded, Exception)

        assert self.systemComponentAdded.id == 1
        assert self.systemComponentAdded.modifiedKeys == ["description"]
        assert self.systemComponentAdded.metadataField == "description"
        assert self.systemComponentAdded.targetSystemName == "office-computer"
        assert self.systemComponentAdded.targetSystemMachine == "AMD64"
        assert self.systemComponentAdded.targetSystemComponentCount == 4
        assert self.systemComponentAdded.targetId == 42
        assert self.systemComponentAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentAdded.targetClassName == "TestTarget"
        assert self.systemComponentAdded.targetClassId == 10
        assert self.systemComponentAdded.targetClassCode == 256
        assert self.systemComponentAdded.eventType == "systemComponentAdded"
        assert self.systemComponentAdded.event == "system component added"
        assert self.systemComponentAdded.classType == "SystemComponentAdded"
        assert self.systemComponentAdded.className == "SystemComponentAdded"
        assert self.systemComponentAdded.isConform == True

    def test_creation(self):
        defaultSystemComponentAdded = SystemComponentAdded()
        assert defaultSystemComponentAdded.id == 0
        assert defaultSystemComponentAdded.readOnly == True
        assert defaultSystemComponentAdded.modifiedKeys == []
        assert defaultSystemComponentAdded.metadataField == "systemComponents"
        assert defaultSystemComponentAdded.targetSystemName == ""
        assert defaultSystemComponentAdded.targetSystemMachine == ""
        assert defaultSystemComponentAdded.targetSystemComponentCount == 0
        assert defaultSystemComponentAdded.targetId == 0
        assert defaultSystemComponentAdded.targetClassUuid == ""
        assert defaultSystemComponentAdded.targetClassName == ""
        assert defaultSystemComponentAdded.targetClassId == 0
        assert defaultSystemComponentAdded.targetClassCode == 0
        assert defaultSystemComponentAdded.eventType == "systemMetadataEvent"
        assert defaultSystemComponentAdded.event == "component added to the system"
        assert defaultSystemComponentAdded.eventCode == 0
        assert defaultSystemComponentAdded.eventLevel == 0
        assert defaultSystemComponentAdded.classType == "SystemComponentAdded"
        assert defaultSystemComponentAdded.className == "SystemComponentAdded"
        assert defaultSystemComponentAdded.isConform == True

        with self.assertRaises(SystemComponentAdded):
            raise defaultSystemComponentAdded
        with self.assertRaises(SystemMetadataEvent):
            raise defaultSystemComponentAdded
        with self.assertRaises(SystemEvent):
            raise defaultSystemComponentAdded
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemComponentAdded
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentAdded
        with self.assertRaises(Event):
            raise defaultSystemComponentAdded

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
                SystemComponentAdded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentAdded.to_dict()
        createdSystemComponentAdded = SystemComponentAdded.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentAdded, SystemComponentAdded)
        assert createdSystemComponentAdded == self.systemComponentAdded
        assert createdSystemComponentAdded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentAdded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentAdded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentAdded = SystemComponentAdded.__init_from_json__(self.systemComponentAdded.to_json())
        assert isinstance(createdSystemComponentAdded, SystemComponentAdded)
        assert createdSystemComponentAdded == self.systemComponentAdded

        with self.assertRaises(TypeError):
            SystemComponentAdded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentAdded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentAdded = SystemComponentAdded.__init_from_bytes__(self.systemComponentAdded.to_bytes())
        assert isinstance(createdSystemComponentAdded, SystemComponentAdded)
        assert createdSystemComponentAdded == self.systemComponentAdded

        with self.assertRaises(TypeError):
            SystemComponentAdded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentAdded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentAdded, attributeName, newValue)
            assert getattr(self.systemComponentAdded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentAdded, attributeName, badValue)
            assert getattr(self.systemComponentAdded, attributeName) == newValue

            self.systemComponentAdded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentAdded, attributeName, newValue)
            self.systemComponentAdded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentAdded.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentAdded, attributeName)
            setattr(self.systemComponentAdded, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentAdded, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentAdded.check_attributes_conformity() == False
            assert self.systemComponentAdded.isConform == False
            assert str(self.systemComponentAdded) == NOT_CONFORM_TEXT

            setattr(self.systemComponentAdded, f"_{attributeName}", value)
            assert getattr(self.systemComponentAdded, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentAdded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentAdded.set_target_from_instance(source) == True
        assert self.systemComponentAdded.targetId == 55
        assert self.systemComponentAdded.targetClassUuid == source.uuid
        assert self.systemComponentAdded.targetClassName == source.className
        assert self.systemComponentAdded.targetClassId == 12
        assert self.systemComponentAdded.targetClassCode == 0x120
        assert self.systemComponentAdded.targetSystemName == source.systemName
        assert self.systemComponentAdded.targetSystemMachine == source.systemMachine
        assert self.systemComponentAdded.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComponentAdded.set_target_from_instance(badSource) == False
        assert self.systemComponentAdded.targetId == 55

        source._systemName = 123
        assert self.systemComponentAdded.set_target_from_instance(source) == False

        self.systemComponentAdded.lock()
        assert self.systemComponentAdded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemComponentAdded.set_target_from_system(source) == True
        assert self.systemComponentAdded.targetId == 55
        assert self.systemComponentAdded.targetClassUuid == source.uuid
        assert self.systemComponentAdded.targetClassName == source.className
        assert self.systemComponentAdded.targetClassId == 12
        assert self.systemComponentAdded.targetClassCode == 0x120
        assert self.systemComponentAdded.targetSystemName == source.systemName
        assert self.systemComponentAdded.targetSystemMachine == source.systemMachine
        assert self.systemComponentAdded.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComponentAdded.set_target_from_system(badSource) == False
        assert self.systemComponentAdded.targetId == 55

        source._systemName = 123
        assert self.systemComponentAdded.set_target_from_system(source) == False

        self.systemComponentAdded.lock()
        assert self.systemComponentAdded.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentAdded.update({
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
        assert self.systemComponentAdded.modifiedKeys == ["tags"]
        assert self.systemComponentAdded.metadataField == "tags"
        assert self.systemComponentAdded.targetSystemName == "new-computer"
        assert self.systemComponentAdded.targetSystemMachine == "arm64"
        assert self.systemComponentAdded.targetSystemComponentCount == 5
        assert self.systemComponentAdded.targetId == 43
        assert self.systemComponentAdded.targetClassUuid == "new-target-uuid"
        assert self.systemComponentAdded.targetClassName == "NewTarget"
        assert self.systemComponentAdded.targetClassId == 11
        assert self.systemComponentAdded.targetClassCode == 257
        assert self.systemComponentAdded.description == "updated"

        assert self.systemComponentAdded.update({"unknownKey": 1}) == False
        assert self.systemComponentAdded.update("not_a_dict") == False
        assert self.systemComponentAdded.update({"readOnly": True}) == True
        assert self.systemComponentAdded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentAdded.to_dict()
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
        assert data["checksum"] == self.systemComponentAdded.checksum
        assert "checksum" not in self.systemComponentAdded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentAdded(readOnly=False)
        assert target.from_dict(self.systemComponentAdded.to_dict()) == True
        assert target == self.systemComponentAdded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentAdded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentAdded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentAdded)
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
        assert self.systemComponentAdded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentAdded.uuid == "restored-uuid"
        assert self.systemComponentAdded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentAdded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentAdded.checksum
        assert self.systemComponentAdded.restore_identity({}) == False
        assert self.systemComponentAdded.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentAdded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentAdded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentAdded.clone()
            assert clone.uuid != self.systemComponentAdded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentAdded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentAdded = self.build_systemComponentAdded(readOnly=True)
        assert lockedSystemComponentAdded.unlock() == True
        assert lockedSystemComponentAdded.instanceVersion == 2
        assert lockedSystemComponentAdded.unlock() == False
        assert lockedSystemComponentAdded.instanceVersion == 2
