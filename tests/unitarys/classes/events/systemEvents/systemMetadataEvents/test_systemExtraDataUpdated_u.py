"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemExtraDataUpdated import *

class Test_systemExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the SystemExtraDataUpdated

            attribute:
                systemExtraDataUpdated: class to test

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

    def build_systemExtraDataUpdated(self, readOnly: bool = False):
        return SystemExtraDataUpdated(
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
            eventType="systemExtraDataUpdated",
            event="system extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemExtraDataUpdated",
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
            self.systemExtraDataUpdated = self.build_systemExtraDataUpdated()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemExtraDataUpdated, SystemExtraDataUpdated)
        assert isinstance(self.systemExtraDataUpdated, SystemMetadataEvent)
        assert isinstance(self.systemExtraDataUpdated, SystemEvent)
        assert isinstance(self.systemExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.systemExtraDataUpdated, ClassEvent)
        assert isinstance(self.systemExtraDataUpdated, Event)
        assert isinstance(self.systemExtraDataUpdated, MainClass)
        assert isinstance(self.systemExtraDataUpdated, Exception)

        assert self.systemExtraDataUpdated.id == 1
        assert self.systemExtraDataUpdated.modifiedKeys == ["description"]
        assert self.systemExtraDataUpdated.metadataField == "description"
        assert self.systemExtraDataUpdated.targetSystemName == "office-computer"
        assert self.systemExtraDataUpdated.targetSystemMachine == "AMD64"
        assert self.systemExtraDataUpdated.targetSystemComponentCount == 4
        assert self.systemExtraDataUpdated.targetId == 42
        assert self.systemExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemExtraDataUpdated.targetClassName == "TestTarget"
        assert self.systemExtraDataUpdated.targetClassId == 10
        assert self.systemExtraDataUpdated.targetClassCode == 256
        assert self.systemExtraDataUpdated.eventType == "systemExtraDataUpdated"
        assert self.systemExtraDataUpdated.event == "system extra data updated"
        assert self.systemExtraDataUpdated.classType == "SystemExtraDataUpdated"
        assert self.systemExtraDataUpdated.className == "SystemExtraDataUpdated"
        assert self.systemExtraDataUpdated.isConform == True

    def test_creation(self):
        defaultSystemExtraDataUpdated = SystemExtraDataUpdated()
        assert defaultSystemExtraDataUpdated.id == 0
        assert defaultSystemExtraDataUpdated.readOnly == True
        assert defaultSystemExtraDataUpdated.modifiedKeys == []
        assert defaultSystemExtraDataUpdated.metadataField == "extraData"
        assert defaultSystemExtraDataUpdated.targetSystemName == ""
        assert defaultSystemExtraDataUpdated.targetSystemMachine == ""
        assert defaultSystemExtraDataUpdated.targetSystemComponentCount == 0
        assert defaultSystemExtraDataUpdated.targetId == 0
        assert defaultSystemExtraDataUpdated.targetClassUuid == ""
        assert defaultSystemExtraDataUpdated.targetClassName == ""
        assert defaultSystemExtraDataUpdated.targetClassId == 0
        assert defaultSystemExtraDataUpdated.targetClassCode == 0
        assert defaultSystemExtraDataUpdated.eventType == "systemMetadataEvent"
        assert defaultSystemExtraDataUpdated.event == "system extra data updated"
        assert defaultSystemExtraDataUpdated.eventCode == 0
        assert defaultSystemExtraDataUpdated.eventLevel == 0
        assert defaultSystemExtraDataUpdated.classType == "SystemExtraDataUpdated"
        assert defaultSystemExtraDataUpdated.className == "SystemExtraDataUpdated"
        assert defaultSystemExtraDataUpdated.isConform == True

        with self.assertRaises(SystemExtraDataUpdated):
            raise defaultSystemExtraDataUpdated
        with self.assertRaises(SystemMetadataEvent):
            raise defaultSystemExtraDataUpdated
        with self.assertRaises(SystemEvent):
            raise defaultSystemExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultSystemExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemExtraDataUpdated
        with self.assertRaises(Event):
            raise defaultSystemExtraDataUpdated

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
                SystemExtraDataUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemExtraDataUpdated.to_dict()
        createdSystemExtraDataUpdated = SystemExtraDataUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemExtraDataUpdated, SystemExtraDataUpdated)
        assert createdSystemExtraDataUpdated == self.systemExtraDataUpdated
        assert createdSystemExtraDataUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemExtraDataUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemExtraDataUpdated = SystemExtraDataUpdated.__init_from_json__(self.systemExtraDataUpdated.to_json())
        assert isinstance(createdSystemExtraDataUpdated, SystemExtraDataUpdated)
        assert createdSystemExtraDataUpdated == self.systemExtraDataUpdated

        with self.assertRaises(TypeError):
            SystemExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemExtraDataUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemExtraDataUpdated = SystemExtraDataUpdated.__init_from_bytes__(self.systemExtraDataUpdated.to_bytes())
        assert isinstance(createdSystemExtraDataUpdated, SystemExtraDataUpdated)
        assert createdSystemExtraDataUpdated == self.systemExtraDataUpdated

        with self.assertRaises(TypeError):
            SystemExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemExtraDataUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemExtraDataUpdated, attributeName, newValue)
            assert getattr(self.systemExtraDataUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemExtraDataUpdated, attributeName, badValue)
            assert getattr(self.systemExtraDataUpdated, attributeName) == newValue

            self.systemExtraDataUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemExtraDataUpdated, attributeName, newValue)
            self.systemExtraDataUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemExtraDataUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemExtraDataUpdated, attributeName)
            setattr(self.systemExtraDataUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemExtraDataUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemExtraDataUpdated.check_attributes_conformity() == False
            assert self.systemExtraDataUpdated.isConform == False
            assert str(self.systemExtraDataUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemExtraDataUpdated, f"_{attributeName}", value)
            assert getattr(self.systemExtraDataUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemExtraDataUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemExtraDataUpdated.set_target_from_instance(source) == True
        assert self.systemExtraDataUpdated.targetId == 55
        assert self.systemExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemExtraDataUpdated.targetClassName == source.className
        assert self.systemExtraDataUpdated.targetClassId == 12
        assert self.systemExtraDataUpdated.targetClassCode == 0x120
        assert self.systemExtraDataUpdated.targetSystemName == source.systemName
        assert self.systemExtraDataUpdated.targetSystemMachine == source.systemMachine
        assert self.systemExtraDataUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemExtraDataUpdated.set_target_from_instance(badSource) == False
        assert self.systemExtraDataUpdated.targetId == 55

        source._systemName = 123
        assert self.systemExtraDataUpdated.set_target_from_instance(source) == False

        self.systemExtraDataUpdated.lock()
        assert self.systemExtraDataUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemExtraDataUpdated.set_target_from_system(source) == True
        assert self.systemExtraDataUpdated.targetId == 55
        assert self.systemExtraDataUpdated.targetClassUuid == source.uuid
        assert self.systemExtraDataUpdated.targetClassName == source.className
        assert self.systemExtraDataUpdated.targetClassId == 12
        assert self.systemExtraDataUpdated.targetClassCode == 0x120
        assert self.systemExtraDataUpdated.targetSystemName == source.systemName
        assert self.systemExtraDataUpdated.targetSystemMachine == source.systemMachine
        assert self.systemExtraDataUpdated.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemExtraDataUpdated.set_target_from_system(badSource) == False
        assert self.systemExtraDataUpdated.targetId == 55

        source._systemName = 123
        assert self.systemExtraDataUpdated.set_target_from_system(source) == False

        self.systemExtraDataUpdated.lock()
        assert self.systemExtraDataUpdated.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemExtraDataUpdated.update({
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
        assert self.systemExtraDataUpdated.modifiedKeys == ["tags"]
        assert self.systemExtraDataUpdated.metadataField == "tags"
        assert self.systemExtraDataUpdated.targetSystemName == "new-computer"
        assert self.systemExtraDataUpdated.targetSystemMachine == "arm64"
        assert self.systemExtraDataUpdated.targetSystemComponentCount == 5
        assert self.systemExtraDataUpdated.targetId == 43
        assert self.systemExtraDataUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemExtraDataUpdated.targetClassName == "NewTarget"
        assert self.systemExtraDataUpdated.targetClassId == 11
        assert self.systemExtraDataUpdated.targetClassCode == 257
        assert self.systemExtraDataUpdated.description == "updated"

        assert self.systemExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.systemExtraDataUpdated.update("not_a_dict") == False
        assert self.systemExtraDataUpdated.update({"readOnly": True}) == True
        assert self.systemExtraDataUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemExtraDataUpdated.to_dict()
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
        assert data["checksum"] == self.systemExtraDataUpdated.checksum
        assert "checksum" not in self.systemExtraDataUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemExtraDataUpdated(readOnly=False)
        assert target.from_dict(self.systemExtraDataUpdated.to_dict()) == True
        assert target == self.systemExtraDataUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemExtraDataUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemExtraDataUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemExtraDataUpdated)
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
        assert self.systemExtraDataUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemExtraDataUpdated.uuid == "restored-uuid"
        assert self.systemExtraDataUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemExtraDataUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemExtraDataUpdated.checksum
        assert self.systemExtraDataUpdated.restore_identity({}) == False
        assert self.systemExtraDataUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemExtraDataUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemExtraDataUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemExtraDataUpdated.clone()
            assert clone.uuid != self.systemExtraDataUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemExtraDataUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemExtraDataUpdated = self.build_systemExtraDataUpdated(readOnly=True)
        assert lockedSystemExtraDataUpdated.unlock() == True
        assert lockedSystemExtraDataUpdated.instanceVersion == 2
        assert lockedSystemExtraDataUpdated.unlock() == False
        assert lockedSystemExtraDataUpdated.instanceVersion == 2
