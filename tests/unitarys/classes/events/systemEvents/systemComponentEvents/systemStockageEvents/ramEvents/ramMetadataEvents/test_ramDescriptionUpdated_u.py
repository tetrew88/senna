"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramDescriptionUpdated import *

class Test_ramDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the RamDescriptionUpdated

            attribute:
                ramDescriptionUpdated: class to test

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

    def build_ramDescriptionUpdated(self, readOnly: bool = False):
        return RamDescriptionUpdated(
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
            eventType="ramDescriptionUpdated",
            event="ram description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamDescriptionUpdated",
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
            self.ramDescriptionUpdated = self.build_ramDescriptionUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramDescriptionUpdated, RamDescriptionUpdated)
        assert isinstance(self.ramDescriptionUpdated, RamMetadataEvent)
        assert isinstance(self.ramDescriptionUpdated, RamEvent)
        assert isinstance(self.ramDescriptionUpdated, SystemStockageDescriptionUpdated)
        assert isinstance(self.ramDescriptionUpdated, SystemStockageMetadataEvent)
        assert isinstance(self.ramDescriptionUpdated, SystemStockageEvent)
        assert isinstance(self.ramDescriptionUpdated, FolderDescriptionUpdated)
        assert isinstance(self.ramDescriptionUpdated, FolderMetadataEvent)
        assert isinstance(self.ramDescriptionUpdated, FolderEvent)
        assert isinstance(self.ramDescriptionUpdated, SystemComponentDescriptionUpdated)
        assert isinstance(self.ramDescriptionUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.ramDescriptionUpdated, SystemComponentEvent)
        assert isinstance(self.ramDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.ramDescriptionUpdated, ClassEvent)
        assert isinstance(self.ramDescriptionUpdated, Event)
        assert isinstance(self.ramDescriptionUpdated, MainClass)
        assert isinstance(self.ramDescriptionUpdated, Exception)

        assert self.ramDescriptionUpdated.id == 1
        assert self.ramDescriptionUpdated.modifiedKeys == ["description"]
        assert self.ramDescriptionUpdated.metadataField == "description"
        assert self.ramDescriptionUpdated.targetFolderPath == "data/disk"
        assert self.ramDescriptionUpdated.targetFolderName == "disk"
        assert self.ramDescriptionUpdated.targetFolderSize == 100
        assert self.ramDescriptionUpdated.targetFolderFileCount == 12
        assert self.ramDescriptionUpdated.targetStockageTotalMemory == 1000
        assert self.ramDescriptionUpdated.targetStockageAvailableMemory == 750
        assert self.ramDescriptionUpdated.targetStockageUsagePercentage == 25.0
        assert self.ramDescriptionUpdated.targetComponentName == "test component"
        assert self.ramDescriptionUpdated.targetComponentType == "graphicCard"
        assert self.ramDescriptionUpdated.targetSystemId == 7
        assert self.ramDescriptionUpdated.targetId == 42
        assert self.ramDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramDescriptionUpdated.targetClassName == "TestTarget"
        assert self.ramDescriptionUpdated.targetClassId == 10
        assert self.ramDescriptionUpdated.targetClassCode == 256
        assert self.ramDescriptionUpdated.eventType == "ramDescriptionUpdated"
        assert self.ramDescriptionUpdated.event == "ram description updated"
        assert self.ramDescriptionUpdated.classType == "RamDescriptionUpdated"
        assert self.ramDescriptionUpdated.className == "RamDescriptionUpdated"
        assert self.ramDescriptionUpdated.isConform == True

    def test_creation(self):
        defaultRamDescriptionUpdated = RamDescriptionUpdated()
        assert defaultRamDescriptionUpdated.id == 0
        assert defaultRamDescriptionUpdated.readOnly == True
        assert defaultRamDescriptionUpdated.modifiedKeys == []
        assert defaultRamDescriptionUpdated.metadataField == "description"
        assert defaultRamDescriptionUpdated.targetFolderPath == ""
        assert defaultRamDescriptionUpdated.targetFolderName == ""
        assert defaultRamDescriptionUpdated.targetFolderSize == -1
        assert defaultRamDescriptionUpdated.targetFolderFileCount == -1
        assert defaultRamDescriptionUpdated.targetStockageTotalMemory == -1
        assert defaultRamDescriptionUpdated.targetStockageAvailableMemory == -1
        assert defaultRamDescriptionUpdated.targetStockageUsagePercentage == -1.0
        assert defaultRamDescriptionUpdated.targetComponentName == ""
        assert defaultRamDescriptionUpdated.targetComponentType == ""
        assert defaultRamDescriptionUpdated.targetSystemId == 0
        assert defaultRamDescriptionUpdated.targetId == 0
        assert defaultRamDescriptionUpdated.targetClassUuid == ""
        assert defaultRamDescriptionUpdated.targetClassName == ""
        assert defaultRamDescriptionUpdated.targetClassId == 0
        assert defaultRamDescriptionUpdated.targetClassCode == 0
        assert defaultRamDescriptionUpdated.eventType == "ramMetadataEvent"
        assert defaultRamDescriptionUpdated.event == "ram description updated"
        assert defaultRamDescriptionUpdated.eventCode == 0
        assert defaultRamDescriptionUpdated.eventLevel == 0
        assert defaultRamDescriptionUpdated.classType == "RamDescriptionUpdated"
        assert defaultRamDescriptionUpdated.className == "RamDescriptionUpdated"
        assert defaultRamDescriptionUpdated.isConform == True

        with self.assertRaises(RamDescriptionUpdated):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(RamMetadataEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(RamEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(SystemStockageDescriptionUpdated):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(FolderDescriptionUpdated):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(FolderMetadataEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(FolderEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise defaultRamDescriptionUpdated
        with self.assertRaises(Event):
            raise defaultRamDescriptionUpdated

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
                RamDescriptionUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramDescriptionUpdated.to_dict()
        createdRamDescriptionUpdated = RamDescriptionUpdated.__init_from_dict__(validDict)
        assert isinstance(createdRamDescriptionUpdated, RamDescriptionUpdated)
        assert createdRamDescriptionUpdated == self.ramDescriptionUpdated
        assert createdRamDescriptionUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamDescriptionUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamDescriptionUpdated = RamDescriptionUpdated.__init_from_json__(self.ramDescriptionUpdated.to_json())
        assert isinstance(createdRamDescriptionUpdated, RamDescriptionUpdated)
        assert createdRamDescriptionUpdated == self.ramDescriptionUpdated

        with self.assertRaises(TypeError):
            RamDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamDescriptionUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamDescriptionUpdated = RamDescriptionUpdated.__init_from_bytes__(self.ramDescriptionUpdated.to_bytes())
        assert isinstance(createdRamDescriptionUpdated, RamDescriptionUpdated)
        assert createdRamDescriptionUpdated == self.ramDescriptionUpdated

        with self.assertRaises(TypeError):
            RamDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamDescriptionUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramDescriptionUpdated, attributeName, newValue)
            assert getattr(self.ramDescriptionUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramDescriptionUpdated, attributeName, badValue)
            assert getattr(self.ramDescriptionUpdated, attributeName) == newValue

            self.ramDescriptionUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramDescriptionUpdated, attributeName, newValue)
            self.ramDescriptionUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramDescriptionUpdated.check_attributes_conformity() == True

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
            value = getattr(self.ramDescriptionUpdated, attributeName)
            setattr(self.ramDescriptionUpdated, f"_{attributeName}", badValue)
            assert getattr(self.ramDescriptionUpdated, f"check_{attributeName}_conformity")() == False
            assert self.ramDescriptionUpdated.check_attributes_conformity() == False
            assert self.ramDescriptionUpdated.isConform == False
            assert str(self.ramDescriptionUpdated) == NOT_CONFORM_TEXT

            setattr(self.ramDescriptionUpdated, f"_{attributeName}", value)
            assert getattr(self.ramDescriptionUpdated, f"check_{attributeName}_conformity")() == True
            assert self.ramDescriptionUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramDescriptionUpdated.set_target_from_instance(source) == True
        assert self.ramDescriptionUpdated.targetId == 55
        assert self.ramDescriptionUpdated.targetClassUuid == source.uuid
        assert self.ramDescriptionUpdated.targetClassName == source.className
        assert self.ramDescriptionUpdated.targetClassId == 12
        assert self.ramDescriptionUpdated.targetClassCode == 0x120
        assert self.ramDescriptionUpdated.targetComponentName == source.componentName
        assert self.ramDescriptionUpdated.targetComponentType == source.componentType
        assert self.ramDescriptionUpdated.targetSystemId == source.systemId
        assert self.ramDescriptionUpdated.targetFolderPath == ""
        assert self.ramDescriptionUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramDescriptionUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramDescriptionUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramDescriptionUpdated.set_target_from_instance(badSource) == False
        assert self.ramDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.ramDescriptionUpdated.set_target_from_instance(source) == False

        self.ramDescriptionUpdated.lock()
        assert self.ramDescriptionUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramDescriptionUpdated.set_target_from_component(source) == True
        assert self.ramDescriptionUpdated.targetId == 55
        assert self.ramDescriptionUpdated.targetClassUuid == source.uuid
        assert self.ramDescriptionUpdated.targetClassName == source.className
        assert self.ramDescriptionUpdated.targetClassId == 12
        assert self.ramDescriptionUpdated.targetClassCode == 0x120
        assert self.ramDescriptionUpdated.targetComponentName == source.componentName
        assert self.ramDescriptionUpdated.targetComponentType == source.componentType
        assert self.ramDescriptionUpdated.targetSystemId == source.systemId
        assert self.ramDescriptionUpdated.targetFolderPath == ""
        assert self.ramDescriptionUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramDescriptionUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramDescriptionUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramDescriptionUpdated.set_target_from_component(badSource) == False
        assert self.ramDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.ramDescriptionUpdated.set_target_from_component(source) == False

        self.ramDescriptionUpdated.lock()
        assert self.ramDescriptionUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramDescriptionUpdated.update({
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
        assert self.ramDescriptionUpdated.modifiedKeys == ["tags"]
        assert self.ramDescriptionUpdated.metadataField == "tags"
        assert self.ramDescriptionUpdated.targetFolderPath == "data/new"
        assert self.ramDescriptionUpdated.targetFolderName == "new"
        assert self.ramDescriptionUpdated.targetFolderSize == 200
        assert self.ramDescriptionUpdated.targetFolderFileCount == 13
        assert self.ramDescriptionUpdated.targetStockageTotalMemory == 2000
        assert self.ramDescriptionUpdated.targetStockageAvailableMemory == 100
        assert self.ramDescriptionUpdated.targetStockageUsagePercentage == 95.5
        assert self.ramDescriptionUpdated.targetComponentName == "new component"
        assert self.ramDescriptionUpdated.targetComponentType == "soundCard"
        assert self.ramDescriptionUpdated.targetSystemId == 8
        assert self.ramDescriptionUpdated.targetId == 43
        assert self.ramDescriptionUpdated.targetClassUuid == "new-target-uuid"
        assert self.ramDescriptionUpdated.targetClassName == "NewTarget"
        assert self.ramDescriptionUpdated.targetClassId == 11
        assert self.ramDescriptionUpdated.targetClassCode == 257
        assert self.ramDescriptionUpdated.description == "updated"

        assert self.ramDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.ramDescriptionUpdated.update("not_a_dict") == False
        assert self.ramDescriptionUpdated.update({"readOnly": True}) == True
        assert self.ramDescriptionUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramDescriptionUpdated.to_dict()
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
        assert data["checksum"] == self.ramDescriptionUpdated.checksum
        assert "checksum" not in self.ramDescriptionUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamDescriptionUpdated(readOnly=False)
        assert target.from_dict(self.ramDescriptionUpdated.to_dict()) == True
        assert target == self.ramDescriptionUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramDescriptionUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramDescriptionUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramDescriptionUpdated)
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
        assert self.ramDescriptionUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramDescriptionUpdated.uuid == "restored-uuid"
        assert self.ramDescriptionUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramDescriptionUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramDescriptionUpdated.checksum
        assert self.ramDescriptionUpdated.restore_identity({}) == False
        assert self.ramDescriptionUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramDescriptionUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramDescriptionUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramDescriptionUpdated.clone()
            assert clone.uuid != self.ramDescriptionUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramDescriptionUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamDescriptionUpdated = self.build_ramDescriptionUpdated(readOnly=True)
        assert lockedRamDescriptionUpdated.unlock() == True
        assert lockedRamDescriptionUpdated.instanceVersion == 2
        assert lockedRamDescriptionUpdated.unlock() == False
        assert lockedRamDescriptionUpdated.instanceVersion == 2
