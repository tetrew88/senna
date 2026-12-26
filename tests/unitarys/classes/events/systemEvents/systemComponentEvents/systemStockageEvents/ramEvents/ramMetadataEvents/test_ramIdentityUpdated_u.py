"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramIdentityUpdated import *

class Test_ramIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the RamIdentityUpdated

            attribute:
                ramIdentityUpdated: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_ramIdentityUpdated(self, readOnly: bool = False):
        return RamIdentityUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
            targetFolderPath="data/disk",
            targetFolderName="disk",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetStockageTotalMemory=1000,
            targetStockageAvailableMemory=750,
            targetStockageUsagePercentage=25.0,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="ramIdentityUpdated",
            event="ram identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamIdentityUpdated",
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
            self.ramIdentityUpdated = self.build_ramIdentityUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramIdentityUpdated, RamIdentityUpdated)
        assert isinstance(self.ramIdentityUpdated, RamMetadataEvent)
        assert isinstance(self.ramIdentityUpdated, RamEvent)
        assert isinstance(self.ramIdentityUpdated, SystemStockageIdentityUpdated)
        assert isinstance(self.ramIdentityUpdated, SystemStockageMetadataEvent)
        assert isinstance(self.ramIdentityUpdated, SystemStockageEvent)
        assert isinstance(self.ramIdentityUpdated, FolderIdentityUpdated)
        assert isinstance(self.ramIdentityUpdated, FolderMetadataEvent)
        assert isinstance(self.ramIdentityUpdated, FolderEvent)
        assert isinstance(self.ramIdentityUpdated, SystemComponentIdentityUpdated)
        assert isinstance(self.ramIdentityUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.ramIdentityUpdated, SystemComponentEvent)
        assert isinstance(self.ramIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.ramIdentityUpdated, ClassEvent)
        assert isinstance(self.ramIdentityUpdated, Event)
        assert isinstance(self.ramIdentityUpdated, MainClass)
        assert isinstance(self.ramIdentityUpdated, Exception)

        assert self.ramIdentityUpdated.id == 1
        assert self.ramIdentityUpdated.modifiedKeys == ["description"]
        assert self.ramIdentityUpdated.metadataField == "description"
        assert self.ramIdentityUpdated.targetFolderPath == "data/disk"
        assert self.ramIdentityUpdated.targetFolderName == "disk"
        assert self.ramIdentityUpdated.targetFolderSize == 100
        assert self.ramIdentityUpdated.targetFolderFileCount == 12
        assert self.ramIdentityUpdated.targetStockageTotalMemory == 1000
        assert self.ramIdentityUpdated.targetStockageAvailableMemory == 750
        assert self.ramIdentityUpdated.targetStockageUsagePercentage == 25.0
        assert self.ramIdentityUpdated.targetComponentName == "test component"
        assert self.ramIdentityUpdated.targetComponentType == "graphicCard"
        assert self.ramIdentityUpdated.targetSystemId == 7
        assert self.ramIdentityUpdated.targetId == 42
        assert self.ramIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramIdentityUpdated.targetClassName == "TestTarget"
        assert self.ramIdentityUpdated.targetClassId == 10
        assert self.ramIdentityUpdated.targetClassCode == 256
        assert self.ramIdentityUpdated.eventType == "ramIdentityUpdated"
        assert self.ramIdentityUpdated.event == "ram identity updated"
        assert self.ramIdentityUpdated.classType == "RamIdentityUpdated"
        assert self.ramIdentityUpdated.className == "RamIdentityUpdated"
        assert self.ramIdentityUpdated.isConform == True

    def test_creation(self):
        defaultRamIdentityUpdated = RamIdentityUpdated()
        assert defaultRamIdentityUpdated.id == 0
        assert defaultRamIdentityUpdated.readOnly == True
        assert defaultRamIdentityUpdated.modifiedKeys == []
        assert defaultRamIdentityUpdated.metadataField == "identity"
        assert defaultRamIdentityUpdated.targetFolderPath == ""
        assert defaultRamIdentityUpdated.targetFolderName == ""
        assert defaultRamIdentityUpdated.targetFolderSize == -1
        assert defaultRamIdentityUpdated.targetFolderFileCount == -1
        assert defaultRamIdentityUpdated.targetStockageTotalMemory == -1
        assert defaultRamIdentityUpdated.targetStockageAvailableMemory == -1
        assert defaultRamIdentityUpdated.targetStockageUsagePercentage == -1.0
        assert defaultRamIdentityUpdated.targetComponentName == ""
        assert defaultRamIdentityUpdated.targetComponentType == ""
        assert defaultRamIdentityUpdated.targetSystemId == 0
        assert defaultRamIdentityUpdated.targetId == 0
        assert defaultRamIdentityUpdated.targetClassUuid == ""
        assert defaultRamIdentityUpdated.targetClassName == ""
        assert defaultRamIdentityUpdated.targetClassId == 0
        assert defaultRamIdentityUpdated.targetClassCode == 0
        assert defaultRamIdentityUpdated.eventType == "ramMetadataEvent"
        assert defaultRamIdentityUpdated.event == "ram identity updated"
        assert defaultRamIdentityUpdated.eventCode == 0
        assert defaultRamIdentityUpdated.eventLevel == 0
        assert defaultRamIdentityUpdated.classType == "RamIdentityUpdated"
        assert defaultRamIdentityUpdated.className == "RamIdentityUpdated"
        assert defaultRamIdentityUpdated.isConform == True

        with self.assertRaises(RamIdentityUpdated):
            raise defaultRamIdentityUpdated
        with self.assertRaises(RamMetadataEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(RamEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(SystemStockageIdentityUpdated):
            raise defaultRamIdentityUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(FolderIdentityUpdated):
            raise defaultRamIdentityUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(FolderEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(SystemComponentIdentityUpdated):
            raise defaultRamIdentityUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise defaultRamIdentityUpdated
        with self.assertRaises(Event):
            raise defaultRamIdentityUpdated

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
            ("targetFolderPath", 123),
            ("targetFolderName", 123),
            ("targetFolderSize", "bad_int"),
            ("targetFolderFileCount", "bad_int"),
            ("targetStockageTotalMemory", "bad_int"),
            ("targetStockageAvailableMemory", "bad_int"),
            ("targetStockageUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                RamIdentityUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramIdentityUpdated.to_dict()
        createdRamIdentityUpdated = RamIdentityUpdated.__init_from_dict__(validDict)
        assert isinstance(createdRamIdentityUpdated, RamIdentityUpdated)
        assert createdRamIdentityUpdated == self.ramIdentityUpdated
        assert createdRamIdentityUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamIdentityUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamIdentityUpdated = RamIdentityUpdated.__init_from_json__(self.ramIdentityUpdated.to_json())
        assert isinstance(createdRamIdentityUpdated, RamIdentityUpdated)
        assert createdRamIdentityUpdated == self.ramIdentityUpdated

        with self.assertRaises(TypeError):
            RamIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamIdentityUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamIdentityUpdated = RamIdentityUpdated.__init_from_bytes__(self.ramIdentityUpdated.to_bytes())
        assert isinstance(createdRamIdentityUpdated, RamIdentityUpdated)
        assert createdRamIdentityUpdated == self.ramIdentityUpdated

        with self.assertRaises(TypeError):
            RamIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamIdentityUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("modifiedKeys", ["tags"], "bad_list"),
            ("metadataField", "tags", 123),
            ("targetFolderPath", "data/new", 123),
            ("targetFolderName", "new", 123),
            ("targetFolderSize", 200, "bad_int"),
            ("targetFolderFileCount", 13, "bad_int"),
            ("targetStockageTotalMemory", 2000, "bad_int"),
            ("targetStockageAvailableMemory", 100, "bad_int"),
            ("targetStockageUsagePercentage", 95.5, "bad_float"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.ramIdentityUpdated, attributeName, newValue)
            assert getattr(self.ramIdentityUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramIdentityUpdated, attributeName, badValue)
            assert getattr(self.ramIdentityUpdated, attributeName) == newValue

            self.ramIdentityUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramIdentityUpdated, attributeName, newValue)
            self.ramIdentityUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramIdentityUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
            ("targetFolderPath", 123),
            ("targetFolderName", 123),
            ("targetFolderSize", "bad_int"),
            ("targetFolderFileCount", "bad_int"),
            ("targetStockageTotalMemory", "bad_int"),
            ("targetStockageAvailableMemory", "bad_int"),
            ("targetStockageUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.ramIdentityUpdated, attributeName)
            setattr(self.ramIdentityUpdated, f"_{attributeName}", badValue)
            assert getattr(self.ramIdentityUpdated, f"check_{attributeName}_conformity")() == False
            assert self.ramIdentityUpdated.check_attributes_conformity() == False
            assert self.ramIdentityUpdated.isConform == False
            assert str(self.ramIdentityUpdated) == NOT_CONFORM_TEXT

            setattr(self.ramIdentityUpdated, f"_{attributeName}", value)
            assert getattr(self.ramIdentityUpdated, f"check_{attributeName}_conformity")() == True
            assert self.ramIdentityUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramIdentityUpdated.set_target_from_instance(source) == True
        assert self.ramIdentityUpdated.targetId == 55
        assert self.ramIdentityUpdated.targetClassUuid == source.uuid
        assert self.ramIdentityUpdated.targetClassName == source.className
        assert self.ramIdentityUpdated.targetClassId == 12
        assert self.ramIdentityUpdated.targetClassCode == 0x120
        assert self.ramIdentityUpdated.targetComponentName == source.componentName
        assert self.ramIdentityUpdated.targetComponentType == source.componentType
        assert self.ramIdentityUpdated.targetSystemId == source.systemId
        assert self.ramIdentityUpdated.targetFolderPath == ""
        assert self.ramIdentityUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramIdentityUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramIdentityUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramIdentityUpdated.set_target_from_instance(badSource) == False
        assert self.ramIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.ramIdentityUpdated.set_target_from_instance(source) == False

        self.ramIdentityUpdated.lock()
        assert self.ramIdentityUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramIdentityUpdated.set_target_from_component(source) == True
        assert self.ramIdentityUpdated.targetId == 55
        assert self.ramIdentityUpdated.targetClassUuid == source.uuid
        assert self.ramIdentityUpdated.targetClassName == source.className
        assert self.ramIdentityUpdated.targetClassId == 12
        assert self.ramIdentityUpdated.targetClassCode == 0x120
        assert self.ramIdentityUpdated.targetComponentName == source.componentName
        assert self.ramIdentityUpdated.targetComponentType == source.componentType
        assert self.ramIdentityUpdated.targetSystemId == source.systemId
        assert self.ramIdentityUpdated.targetFolderPath == ""
        assert self.ramIdentityUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramIdentityUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramIdentityUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramIdentityUpdated.set_target_from_component(badSource) == False
        assert self.ramIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.ramIdentityUpdated.set_target_from_component(source) == False

        self.ramIdentityUpdated.lock()
        assert self.ramIdentityUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramIdentityUpdated.update({
            "modifiedKeys": ["tags"],
            "metadataField": "tags",
            "targetFolderPath": "data/new",
            "targetFolderName": "new",
            "targetFolderSize": 200,
            "targetFolderFileCount": 13,
            "targetStockageTotalMemory": 2000,
            "targetStockageAvailableMemory": 100,
            "targetStockageUsagePercentage": 95.5,
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.ramIdentityUpdated.modifiedKeys == ["tags"]
        assert self.ramIdentityUpdated.metadataField == "tags"
        assert self.ramIdentityUpdated.targetFolderPath == "data/new"
        assert self.ramIdentityUpdated.targetFolderName == "new"
        assert self.ramIdentityUpdated.targetFolderSize == 200
        assert self.ramIdentityUpdated.targetFolderFileCount == 13
        assert self.ramIdentityUpdated.targetStockageTotalMemory == 2000
        assert self.ramIdentityUpdated.targetStockageAvailableMemory == 100
        assert self.ramIdentityUpdated.targetStockageUsagePercentage == 95.5
        assert self.ramIdentityUpdated.targetComponentName == "new component"
        assert self.ramIdentityUpdated.targetComponentType == "soundCard"
        assert self.ramIdentityUpdated.targetSystemId == 8
        assert self.ramIdentityUpdated.targetId == 43
        assert self.ramIdentityUpdated.targetClassUuid == "new-target-uuid"
        assert self.ramIdentityUpdated.targetClassName == "NewTarget"
        assert self.ramIdentityUpdated.targetClassId == 11
        assert self.ramIdentityUpdated.targetClassCode == 257
        assert self.ramIdentityUpdated.description == "updated"

        assert self.ramIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.ramIdentityUpdated.update("not_a_dict") == False
        assert self.ramIdentityUpdated.update({"readOnly": True}) == True
        assert self.ramIdentityUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramIdentityUpdated.to_dict()
        assert data["modifiedKeys"] == ["description"]
        assert data["metadataField"] == "description"
        assert data["targetFolderPath"] == "data/disk"
        assert data["targetFolderName"] == "disk"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12
        assert data["targetStockageTotalMemory"] == 1000
        assert data["targetStockageAvailableMemory"] == 750
        assert data["targetStockageUsagePercentage"] == 25.0
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.ramIdentityUpdated.checksum
        assert "checksum" not in self.ramIdentityUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamIdentityUpdated(readOnly=False)
        assert target.from_dict(self.ramIdentityUpdated.to_dict()) == True
        assert target == self.ramIdentityUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramIdentityUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramIdentityUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramIdentityUpdated)
        assert "metadataField: description" in text
        assert "targetFolderPath: data/disk" in text
        assert "targetFolderName: disk" in text
        assert "targetFolderSize: 100" in text
        assert "targetFolderFileCount: 12" in text
        assert "targetStockageTotalMemory: 1000" in text
        assert "targetStockageAvailableMemory: 750" in text
        assert "targetStockageUsagePercentage: 25.0" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.ramIdentityUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramIdentityUpdated.uuid == "restored-uuid"
        assert self.ramIdentityUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramIdentityUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramIdentityUpdated.checksum
        assert self.ramIdentityUpdated.restore_identity({}) == False
        assert self.ramIdentityUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramIdentityUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramIdentityUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramIdentityUpdated.clone()
            assert clone.uuid != self.ramIdentityUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramIdentityUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamIdentityUpdated = self.build_ramIdentityUpdated(readOnly=True)
        assert lockedRamIdentityUpdated.unlock() == True
        assert lockedRamIdentityUpdated.instanceVersion == 2
        assert lockedRamIdentityUpdated.unlock() == False
        assert lockedRamIdentityUpdated.instanceVersion == 2
