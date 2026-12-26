"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramExtraDataUpdated import *

class Test_ramExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the RamExtraDataUpdated

            attribute:
                ramExtraDataUpdated: class to test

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

    def build_ramExtraDataUpdated(self, readOnly: bool = False):
        return RamExtraDataUpdated(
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
            eventType="ramExtraDataUpdated",
            event="ram extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamExtraDataUpdated",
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
            self.ramExtraDataUpdated = self.build_ramExtraDataUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramExtraDataUpdated, RamExtraDataUpdated)
        assert isinstance(self.ramExtraDataUpdated, RamMetadataEvent)
        assert isinstance(self.ramExtraDataUpdated, RamEvent)
        assert isinstance(self.ramExtraDataUpdated, SystemStockageExtraDataUpdated)
        assert isinstance(self.ramExtraDataUpdated, SystemStockageMetadataEvent)
        assert isinstance(self.ramExtraDataUpdated, SystemStockageEvent)
        assert isinstance(self.ramExtraDataUpdated, FolderExtraDataUpdated)
        assert isinstance(self.ramExtraDataUpdated, FolderMetadataEvent)
        assert isinstance(self.ramExtraDataUpdated, FolderEvent)
        assert isinstance(self.ramExtraDataUpdated, SystemComponentExtraDataUpdated)
        assert isinstance(self.ramExtraDataUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.ramExtraDataUpdated, SystemComponentEvent)
        assert isinstance(self.ramExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.ramExtraDataUpdated, ClassEvent)
        assert isinstance(self.ramExtraDataUpdated, Event)
        assert isinstance(self.ramExtraDataUpdated, MainClass)
        assert isinstance(self.ramExtraDataUpdated, Exception)

        assert self.ramExtraDataUpdated.id == 1
        assert self.ramExtraDataUpdated.modifiedKeys == ["description"]
        assert self.ramExtraDataUpdated.metadataField == "description"
        assert self.ramExtraDataUpdated.targetFolderPath == "data/disk"
        assert self.ramExtraDataUpdated.targetFolderName == "disk"
        assert self.ramExtraDataUpdated.targetFolderSize == 100
        assert self.ramExtraDataUpdated.targetFolderFileCount == 12
        assert self.ramExtraDataUpdated.targetStockageTotalMemory == 1000
        assert self.ramExtraDataUpdated.targetStockageAvailableMemory == 750
        assert self.ramExtraDataUpdated.targetStockageUsagePercentage == 25.0
        assert self.ramExtraDataUpdated.targetComponentName == "test component"
        assert self.ramExtraDataUpdated.targetComponentType == "graphicCard"
        assert self.ramExtraDataUpdated.targetSystemId == 7
        assert self.ramExtraDataUpdated.targetId == 42
        assert self.ramExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramExtraDataUpdated.targetClassName == "TestTarget"
        assert self.ramExtraDataUpdated.targetClassId == 10
        assert self.ramExtraDataUpdated.targetClassCode == 256
        assert self.ramExtraDataUpdated.eventType == "ramExtraDataUpdated"
        assert self.ramExtraDataUpdated.event == "ram extra data updated"
        assert self.ramExtraDataUpdated.classType == "RamExtraDataUpdated"
        assert self.ramExtraDataUpdated.className == "RamExtraDataUpdated"
        assert self.ramExtraDataUpdated.isConform == True

    def test_creation(self):
        defaultRamExtraDataUpdated = RamExtraDataUpdated()
        assert defaultRamExtraDataUpdated.id == 0
        assert defaultRamExtraDataUpdated.readOnly == True
        assert defaultRamExtraDataUpdated.modifiedKeys == []
        assert defaultRamExtraDataUpdated.metadataField == "extraData"
        assert defaultRamExtraDataUpdated.targetFolderPath == ""
        assert defaultRamExtraDataUpdated.targetFolderName == ""
        assert defaultRamExtraDataUpdated.targetFolderSize == -1
        assert defaultRamExtraDataUpdated.targetFolderFileCount == -1
        assert defaultRamExtraDataUpdated.targetStockageTotalMemory == -1
        assert defaultRamExtraDataUpdated.targetStockageAvailableMemory == -1
        assert defaultRamExtraDataUpdated.targetStockageUsagePercentage == -1.0
        assert defaultRamExtraDataUpdated.targetComponentName == ""
        assert defaultRamExtraDataUpdated.targetComponentType == ""
        assert defaultRamExtraDataUpdated.targetSystemId == 0
        assert defaultRamExtraDataUpdated.targetId == 0
        assert defaultRamExtraDataUpdated.targetClassUuid == ""
        assert defaultRamExtraDataUpdated.targetClassName == ""
        assert defaultRamExtraDataUpdated.targetClassId == 0
        assert defaultRamExtraDataUpdated.targetClassCode == 0
        assert defaultRamExtraDataUpdated.eventType == "ramMetadataEvent"
        assert defaultRamExtraDataUpdated.event == "ram extra data updated"
        assert defaultRamExtraDataUpdated.eventCode == 0
        assert defaultRamExtraDataUpdated.eventLevel == 0
        assert defaultRamExtraDataUpdated.classType == "RamExtraDataUpdated"
        assert defaultRamExtraDataUpdated.className == "RamExtraDataUpdated"
        assert defaultRamExtraDataUpdated.isConform == True

        with self.assertRaises(RamExtraDataUpdated):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(RamMetadataEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(RamEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(SystemStockageExtraDataUpdated):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(FolderExtraDataUpdated):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(FolderEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(SystemComponentExtraDataUpdated):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise defaultRamExtraDataUpdated
        with self.assertRaises(Event):
            raise defaultRamExtraDataUpdated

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
                RamExtraDataUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramExtraDataUpdated.to_dict()
        createdRamExtraDataUpdated = RamExtraDataUpdated.__init_from_dict__(validDict)
        assert isinstance(createdRamExtraDataUpdated, RamExtraDataUpdated)
        assert createdRamExtraDataUpdated == self.ramExtraDataUpdated
        assert createdRamExtraDataUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamExtraDataUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamExtraDataUpdated = RamExtraDataUpdated.__init_from_json__(self.ramExtraDataUpdated.to_json())
        assert isinstance(createdRamExtraDataUpdated, RamExtraDataUpdated)
        assert createdRamExtraDataUpdated == self.ramExtraDataUpdated

        with self.assertRaises(TypeError):
            RamExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamExtraDataUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamExtraDataUpdated = RamExtraDataUpdated.__init_from_bytes__(self.ramExtraDataUpdated.to_bytes())
        assert isinstance(createdRamExtraDataUpdated, RamExtraDataUpdated)
        assert createdRamExtraDataUpdated == self.ramExtraDataUpdated

        with self.assertRaises(TypeError):
            RamExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamExtraDataUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramExtraDataUpdated, attributeName, newValue)
            assert getattr(self.ramExtraDataUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramExtraDataUpdated, attributeName, badValue)
            assert getattr(self.ramExtraDataUpdated, attributeName) == newValue

            self.ramExtraDataUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramExtraDataUpdated, attributeName, newValue)
            self.ramExtraDataUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramExtraDataUpdated.check_attributes_conformity() == True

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
            value = getattr(self.ramExtraDataUpdated, attributeName)
            setattr(self.ramExtraDataUpdated, f"_{attributeName}", badValue)
            assert getattr(self.ramExtraDataUpdated, f"check_{attributeName}_conformity")() == False
            assert self.ramExtraDataUpdated.check_attributes_conformity() == False
            assert self.ramExtraDataUpdated.isConform == False
            assert str(self.ramExtraDataUpdated) == NOT_CONFORM_TEXT

            setattr(self.ramExtraDataUpdated, f"_{attributeName}", value)
            assert getattr(self.ramExtraDataUpdated, f"check_{attributeName}_conformity")() == True
            assert self.ramExtraDataUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramExtraDataUpdated.set_target_from_instance(source) == True
        assert self.ramExtraDataUpdated.targetId == 55
        assert self.ramExtraDataUpdated.targetClassUuid == source.uuid
        assert self.ramExtraDataUpdated.targetClassName == source.className
        assert self.ramExtraDataUpdated.targetClassId == 12
        assert self.ramExtraDataUpdated.targetClassCode == 0x120
        assert self.ramExtraDataUpdated.targetComponentName == source.componentName
        assert self.ramExtraDataUpdated.targetComponentType == source.componentType
        assert self.ramExtraDataUpdated.targetSystemId == source.systemId
        assert self.ramExtraDataUpdated.targetFolderPath == ""
        assert self.ramExtraDataUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramExtraDataUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramExtraDataUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramExtraDataUpdated.set_target_from_instance(badSource) == False
        assert self.ramExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.ramExtraDataUpdated.set_target_from_instance(source) == False

        self.ramExtraDataUpdated.lock()
        assert self.ramExtraDataUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramExtraDataUpdated.set_target_from_component(source) == True
        assert self.ramExtraDataUpdated.targetId == 55
        assert self.ramExtraDataUpdated.targetClassUuid == source.uuid
        assert self.ramExtraDataUpdated.targetClassName == source.className
        assert self.ramExtraDataUpdated.targetClassId == 12
        assert self.ramExtraDataUpdated.targetClassCode == 0x120
        assert self.ramExtraDataUpdated.targetComponentName == source.componentName
        assert self.ramExtraDataUpdated.targetComponentType == source.componentType
        assert self.ramExtraDataUpdated.targetSystemId == source.systemId
        assert self.ramExtraDataUpdated.targetFolderPath == ""
        assert self.ramExtraDataUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramExtraDataUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramExtraDataUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramExtraDataUpdated.set_target_from_component(badSource) == False
        assert self.ramExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.ramExtraDataUpdated.set_target_from_component(source) == False

        self.ramExtraDataUpdated.lock()
        assert self.ramExtraDataUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramExtraDataUpdated.update({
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
        assert self.ramExtraDataUpdated.modifiedKeys == ["tags"]
        assert self.ramExtraDataUpdated.metadataField == "tags"
        assert self.ramExtraDataUpdated.targetFolderPath == "data/new"
        assert self.ramExtraDataUpdated.targetFolderName == "new"
        assert self.ramExtraDataUpdated.targetFolderSize == 200
        assert self.ramExtraDataUpdated.targetFolderFileCount == 13
        assert self.ramExtraDataUpdated.targetStockageTotalMemory == 2000
        assert self.ramExtraDataUpdated.targetStockageAvailableMemory == 100
        assert self.ramExtraDataUpdated.targetStockageUsagePercentage == 95.5
        assert self.ramExtraDataUpdated.targetComponentName == "new component"
        assert self.ramExtraDataUpdated.targetComponentType == "soundCard"
        assert self.ramExtraDataUpdated.targetSystemId == 8
        assert self.ramExtraDataUpdated.targetId == 43
        assert self.ramExtraDataUpdated.targetClassUuid == "new-target-uuid"
        assert self.ramExtraDataUpdated.targetClassName == "NewTarget"
        assert self.ramExtraDataUpdated.targetClassId == 11
        assert self.ramExtraDataUpdated.targetClassCode == 257
        assert self.ramExtraDataUpdated.description == "updated"

        assert self.ramExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.ramExtraDataUpdated.update("not_a_dict") == False
        assert self.ramExtraDataUpdated.update({"readOnly": True}) == True
        assert self.ramExtraDataUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramExtraDataUpdated.to_dict()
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
        assert data["checksum"] == self.ramExtraDataUpdated.checksum
        assert "checksum" not in self.ramExtraDataUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamExtraDataUpdated(readOnly=False)
        assert target.from_dict(self.ramExtraDataUpdated.to_dict()) == True
        assert target == self.ramExtraDataUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramExtraDataUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramExtraDataUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramExtraDataUpdated)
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
        assert self.ramExtraDataUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramExtraDataUpdated.uuid == "restored-uuid"
        assert self.ramExtraDataUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramExtraDataUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramExtraDataUpdated.checksum
        assert self.ramExtraDataUpdated.restore_identity({}) == False
        assert self.ramExtraDataUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramExtraDataUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramExtraDataUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramExtraDataUpdated.clone()
            assert clone.uuid != self.ramExtraDataUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramExtraDataUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamExtraDataUpdated = self.build_ramExtraDataUpdated(readOnly=True)
        assert lockedRamExtraDataUpdated.unlock() == True
        assert lockedRamExtraDataUpdated.instanceVersion == 2
        assert lockedRamExtraDataUpdated.unlock() == False
        assert lockedRamExtraDataUpdated.instanceVersion == 2
