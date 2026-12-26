"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramSourceNameUpdated import *

class Test_ramSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the RamSourceNameUpdated

            attribute:
                ramSourceNameUpdated: class to test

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

    def build_ramSourceNameUpdated(self, readOnly: bool = False):
        return RamSourceNameUpdated(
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
            eventType="ramSourceNameUpdated",
            event="ram source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSourceNameUpdated",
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
            self.ramSourceNameUpdated = self.build_ramSourceNameUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramSourceNameUpdated, RamSourceNameUpdated)
        assert isinstance(self.ramSourceNameUpdated, RamMetadataEvent)
        assert isinstance(self.ramSourceNameUpdated, RamEvent)
        assert isinstance(self.ramSourceNameUpdated, SystemStockageSourceNameUpdated)
        assert isinstance(self.ramSourceNameUpdated, SystemStockageMetadataEvent)
        assert isinstance(self.ramSourceNameUpdated, SystemStockageEvent)
        assert isinstance(self.ramSourceNameUpdated, FolderSourceNameUpdated)
        assert isinstance(self.ramSourceNameUpdated, FolderMetadataEvent)
        assert isinstance(self.ramSourceNameUpdated, FolderEvent)
        assert isinstance(self.ramSourceNameUpdated, SystemComponentSourceNameUpdated)
        assert isinstance(self.ramSourceNameUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.ramSourceNameUpdated, SystemComponentEvent)
        assert isinstance(self.ramSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.ramSourceNameUpdated, ClassEvent)
        assert isinstance(self.ramSourceNameUpdated, Event)
        assert isinstance(self.ramSourceNameUpdated, MainClass)
        assert isinstance(self.ramSourceNameUpdated, Exception)

        assert self.ramSourceNameUpdated.id == 1
        assert self.ramSourceNameUpdated.modifiedKeys == ["description"]
        assert self.ramSourceNameUpdated.metadataField == "description"
        assert self.ramSourceNameUpdated.targetFolderPath == "data/disk"
        assert self.ramSourceNameUpdated.targetFolderName == "disk"
        assert self.ramSourceNameUpdated.targetFolderSize == 100
        assert self.ramSourceNameUpdated.targetFolderFileCount == 12
        assert self.ramSourceNameUpdated.targetStockageTotalMemory == 1000
        assert self.ramSourceNameUpdated.targetStockageAvailableMemory == 750
        assert self.ramSourceNameUpdated.targetStockageUsagePercentage == 25.0
        assert self.ramSourceNameUpdated.targetComponentName == "test component"
        assert self.ramSourceNameUpdated.targetComponentType == "graphicCard"
        assert self.ramSourceNameUpdated.targetSystemId == 7
        assert self.ramSourceNameUpdated.targetId == 42
        assert self.ramSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramSourceNameUpdated.targetClassName == "TestTarget"
        assert self.ramSourceNameUpdated.targetClassId == 10
        assert self.ramSourceNameUpdated.targetClassCode == 256
        assert self.ramSourceNameUpdated.eventType == "ramSourceNameUpdated"
        assert self.ramSourceNameUpdated.event == "ram source name updated"
        assert self.ramSourceNameUpdated.classType == "RamSourceNameUpdated"
        assert self.ramSourceNameUpdated.className == "RamSourceNameUpdated"
        assert self.ramSourceNameUpdated.isConform == True

    def test_creation(self):
        defaultRamSourceNameUpdated = RamSourceNameUpdated()
        assert defaultRamSourceNameUpdated.id == 0
        assert defaultRamSourceNameUpdated.readOnly == True
        assert defaultRamSourceNameUpdated.modifiedKeys == []
        assert defaultRamSourceNameUpdated.metadataField == "sourceName"
        assert defaultRamSourceNameUpdated.targetFolderPath == ""
        assert defaultRamSourceNameUpdated.targetFolderName == ""
        assert defaultRamSourceNameUpdated.targetFolderSize == -1
        assert defaultRamSourceNameUpdated.targetFolderFileCount == -1
        assert defaultRamSourceNameUpdated.targetStockageTotalMemory == -1
        assert defaultRamSourceNameUpdated.targetStockageAvailableMemory == -1
        assert defaultRamSourceNameUpdated.targetStockageUsagePercentage == -1.0
        assert defaultRamSourceNameUpdated.targetComponentName == ""
        assert defaultRamSourceNameUpdated.targetComponentType == ""
        assert defaultRamSourceNameUpdated.targetSystemId == 0
        assert defaultRamSourceNameUpdated.targetId == 0
        assert defaultRamSourceNameUpdated.targetClassUuid == ""
        assert defaultRamSourceNameUpdated.targetClassName == ""
        assert defaultRamSourceNameUpdated.targetClassId == 0
        assert defaultRamSourceNameUpdated.targetClassCode == 0
        assert defaultRamSourceNameUpdated.eventType == "ramMetadataEvent"
        assert defaultRamSourceNameUpdated.event == "ram source name updated"
        assert defaultRamSourceNameUpdated.eventCode == 0
        assert defaultRamSourceNameUpdated.eventLevel == 0
        assert defaultRamSourceNameUpdated.classType == "RamSourceNameUpdated"
        assert defaultRamSourceNameUpdated.className == "RamSourceNameUpdated"
        assert defaultRamSourceNameUpdated.isConform == True

        with self.assertRaises(RamSourceNameUpdated):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(RamMetadataEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(RamEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(SystemStockageSourceNameUpdated):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(FolderSourceNameUpdated):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(FolderEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(SystemComponentSourceNameUpdated):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise defaultRamSourceNameUpdated
        with self.assertRaises(Event):
            raise defaultRamSourceNameUpdated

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
                RamSourceNameUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramSourceNameUpdated.to_dict()
        createdRamSourceNameUpdated = RamSourceNameUpdated.__init_from_dict__(validDict)
        assert isinstance(createdRamSourceNameUpdated, RamSourceNameUpdated)
        assert createdRamSourceNameUpdated == self.ramSourceNameUpdated
        assert createdRamSourceNameUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamSourceNameUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamSourceNameUpdated = RamSourceNameUpdated.__init_from_json__(self.ramSourceNameUpdated.to_json())
        assert isinstance(createdRamSourceNameUpdated, RamSourceNameUpdated)
        assert createdRamSourceNameUpdated == self.ramSourceNameUpdated

        with self.assertRaises(TypeError):
            RamSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamSourceNameUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamSourceNameUpdated = RamSourceNameUpdated.__init_from_bytes__(self.ramSourceNameUpdated.to_bytes())
        assert isinstance(createdRamSourceNameUpdated, RamSourceNameUpdated)
        assert createdRamSourceNameUpdated == self.ramSourceNameUpdated

        with self.assertRaises(TypeError):
            RamSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamSourceNameUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramSourceNameUpdated, attributeName, newValue)
            assert getattr(self.ramSourceNameUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramSourceNameUpdated, attributeName, badValue)
            assert getattr(self.ramSourceNameUpdated, attributeName) == newValue

            self.ramSourceNameUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramSourceNameUpdated, attributeName, newValue)
            self.ramSourceNameUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramSourceNameUpdated.check_attributes_conformity() == True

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
            value = getattr(self.ramSourceNameUpdated, attributeName)
            setattr(self.ramSourceNameUpdated, f"_{attributeName}", badValue)
            assert getattr(self.ramSourceNameUpdated, f"check_{attributeName}_conformity")() == False
            assert self.ramSourceNameUpdated.check_attributes_conformity() == False
            assert self.ramSourceNameUpdated.isConform == False
            assert str(self.ramSourceNameUpdated) == NOT_CONFORM_TEXT

            setattr(self.ramSourceNameUpdated, f"_{attributeName}", value)
            assert getattr(self.ramSourceNameUpdated, f"check_{attributeName}_conformity")() == True
            assert self.ramSourceNameUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramSourceNameUpdated.set_target_from_instance(source) == True
        assert self.ramSourceNameUpdated.targetId == 55
        assert self.ramSourceNameUpdated.targetClassUuid == source.uuid
        assert self.ramSourceNameUpdated.targetClassName == source.className
        assert self.ramSourceNameUpdated.targetClassId == 12
        assert self.ramSourceNameUpdated.targetClassCode == 0x120
        assert self.ramSourceNameUpdated.targetComponentName == source.componentName
        assert self.ramSourceNameUpdated.targetComponentType == source.componentType
        assert self.ramSourceNameUpdated.targetSystemId == source.systemId
        assert self.ramSourceNameUpdated.targetFolderPath == ""
        assert self.ramSourceNameUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSourceNameUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSourceNameUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSourceNameUpdated.set_target_from_instance(badSource) == False
        assert self.ramSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.ramSourceNameUpdated.set_target_from_instance(source) == False

        self.ramSourceNameUpdated.lock()
        assert self.ramSourceNameUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramSourceNameUpdated.set_target_from_component(source) == True
        assert self.ramSourceNameUpdated.targetId == 55
        assert self.ramSourceNameUpdated.targetClassUuid == source.uuid
        assert self.ramSourceNameUpdated.targetClassName == source.className
        assert self.ramSourceNameUpdated.targetClassId == 12
        assert self.ramSourceNameUpdated.targetClassCode == 0x120
        assert self.ramSourceNameUpdated.targetComponentName == source.componentName
        assert self.ramSourceNameUpdated.targetComponentType == source.componentType
        assert self.ramSourceNameUpdated.targetSystemId == source.systemId
        assert self.ramSourceNameUpdated.targetFolderPath == ""
        assert self.ramSourceNameUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSourceNameUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSourceNameUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSourceNameUpdated.set_target_from_component(badSource) == False
        assert self.ramSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.ramSourceNameUpdated.set_target_from_component(source) == False

        self.ramSourceNameUpdated.lock()
        assert self.ramSourceNameUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramSourceNameUpdated.update({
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
        assert self.ramSourceNameUpdated.modifiedKeys == ["tags"]
        assert self.ramSourceNameUpdated.metadataField == "tags"
        assert self.ramSourceNameUpdated.targetFolderPath == "data/new"
        assert self.ramSourceNameUpdated.targetFolderName == "new"
        assert self.ramSourceNameUpdated.targetFolderSize == 200
        assert self.ramSourceNameUpdated.targetFolderFileCount == 13
        assert self.ramSourceNameUpdated.targetStockageTotalMemory == 2000
        assert self.ramSourceNameUpdated.targetStockageAvailableMemory == 100
        assert self.ramSourceNameUpdated.targetStockageUsagePercentage == 95.5
        assert self.ramSourceNameUpdated.targetComponentName == "new component"
        assert self.ramSourceNameUpdated.targetComponentType == "soundCard"
        assert self.ramSourceNameUpdated.targetSystemId == 8
        assert self.ramSourceNameUpdated.targetId == 43
        assert self.ramSourceNameUpdated.targetClassUuid == "new-target-uuid"
        assert self.ramSourceNameUpdated.targetClassName == "NewTarget"
        assert self.ramSourceNameUpdated.targetClassId == 11
        assert self.ramSourceNameUpdated.targetClassCode == 257
        assert self.ramSourceNameUpdated.description == "updated"

        assert self.ramSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.ramSourceNameUpdated.update("not_a_dict") == False
        assert self.ramSourceNameUpdated.update({"readOnly": True}) == True
        assert self.ramSourceNameUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramSourceNameUpdated.to_dict()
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
        assert data["checksum"] == self.ramSourceNameUpdated.checksum
        assert "checksum" not in self.ramSourceNameUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamSourceNameUpdated(readOnly=False)
        assert target.from_dict(self.ramSourceNameUpdated.to_dict()) == True
        assert target == self.ramSourceNameUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramSourceNameUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramSourceNameUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramSourceNameUpdated)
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
        assert self.ramSourceNameUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramSourceNameUpdated.uuid == "restored-uuid"
        assert self.ramSourceNameUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramSourceNameUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramSourceNameUpdated.checksum
        assert self.ramSourceNameUpdated.restore_identity({}) == False
        assert self.ramSourceNameUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramSourceNameUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramSourceNameUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramSourceNameUpdated.clone()
            assert clone.uuid != self.ramSourceNameUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramSourceNameUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamSourceNameUpdated = self.build_ramSourceNameUpdated(readOnly=True)
        assert lockedRamSourceNameUpdated.unlock() == True
        assert lockedRamSourceNameUpdated.instanceVersion == 2
        assert lockedRamSourceNameUpdated.unlock() == False
        assert lockedRamSourceNameUpdated.instanceVersion == 2
