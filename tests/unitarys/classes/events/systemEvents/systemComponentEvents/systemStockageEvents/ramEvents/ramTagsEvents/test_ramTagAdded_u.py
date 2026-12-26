"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagAdded import *

class Test_ramTagAdded_u(unittest.TestCase):
    """
        testing class of the RamTagAdded

            attribute:
                ramTagAdded: class to test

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

    def build_ramTagAdded(self, readOnly: bool = False):
        return RamTagAdded(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="ramTagAdded",
            event="ram tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTagAdded",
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
            self.ramTagAdded = self.build_ramTagAdded()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramTagAdded, RamTagAdded)
        assert isinstance(self.ramTagAdded, RamTagsEvent)
        assert isinstance(self.ramTagAdded, RamEvent)
        assert isinstance(self.ramTagAdded, SystemStockageTagAdded)
        assert isinstance(self.ramTagAdded, SystemStockageTagsEvent)
        assert isinstance(self.ramTagAdded, SystemStockageEvent)
        assert isinstance(self.ramTagAdded, FolderTagAdded)
        assert isinstance(self.ramTagAdded, FolderTagsEvent)
        assert isinstance(self.ramTagAdded, FolderEvent)
        assert isinstance(self.ramTagAdded, SystemComponentTagAdded)
        assert isinstance(self.ramTagAdded, SystemComponentTagsEvent)
        assert isinstance(self.ramTagAdded, SystemComponentEvent)
        assert isinstance(self.ramTagAdded, ClassTagsEvent)
        assert isinstance(self.ramTagAdded, ClassEvent)
        assert isinstance(self.ramTagAdded, Event)
        assert isinstance(self.ramTagAdded, MainClass)
        assert isinstance(self.ramTagAdded, Exception)

        assert self.ramTagAdded.id == 1
        assert self.ramTagAdded.targetTag == "office"
        assert self.ramTagAdded.tagAction == "added"
        assert self.ramTagAdded.targetFolderPath == "data/disk"
        assert self.ramTagAdded.targetFolderName == "disk"
        assert self.ramTagAdded.targetFolderSize == 100
        assert self.ramTagAdded.targetFolderFileCount == 12
        assert self.ramTagAdded.targetStockageTotalMemory == 1000
        assert self.ramTagAdded.targetStockageAvailableMemory == 750
        assert self.ramTagAdded.targetStockageUsagePercentage == 25.0
        assert self.ramTagAdded.targetComponentName == "test component"
        assert self.ramTagAdded.targetComponentType == "graphicCard"
        assert self.ramTagAdded.targetSystemId == 7
        assert self.ramTagAdded.targetId == 42
        assert self.ramTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.ramTagAdded.targetClassName == "TestTarget"
        assert self.ramTagAdded.targetClassId == 10
        assert self.ramTagAdded.targetClassCode == 256
        assert self.ramTagAdded.eventType == "ramTagAdded"
        assert self.ramTagAdded.event == "ram tag added"
        assert self.ramTagAdded.classType == "RamTagAdded"
        assert self.ramTagAdded.className == "RamTagAdded"
        assert self.ramTagAdded.isConform == True

    def test_creation(self):
        defaultRamTagAdded = RamTagAdded()
        assert defaultRamTagAdded.id == 0
        assert defaultRamTagAdded.readOnly == True
        assert defaultRamTagAdded.targetTag == ""
        assert defaultRamTagAdded.tagAction == "added"
        assert defaultRamTagAdded.targetFolderPath == ""
        assert defaultRamTagAdded.targetFolderName == ""
        assert defaultRamTagAdded.targetFolderSize == -1
        assert defaultRamTagAdded.targetFolderFileCount == -1
        assert defaultRamTagAdded.targetStockageTotalMemory == -1
        assert defaultRamTagAdded.targetStockageAvailableMemory == -1
        assert defaultRamTagAdded.targetStockageUsagePercentage == -1.0
        assert defaultRamTagAdded.targetComponentName == ""
        assert defaultRamTagAdded.targetComponentType == ""
        assert defaultRamTagAdded.targetSystemId == 0
        assert defaultRamTagAdded.targetId == 0
        assert defaultRamTagAdded.targetClassUuid == ""
        assert defaultRamTagAdded.targetClassName == ""
        assert defaultRamTagAdded.targetClassId == 0
        assert defaultRamTagAdded.targetClassCode == 0
        assert defaultRamTagAdded.eventType == "ramTagsEvent"
        assert defaultRamTagAdded.event == "ram tag added"
        assert defaultRamTagAdded.eventCode == 0
        assert defaultRamTagAdded.eventLevel == 0
        assert defaultRamTagAdded.classType == "RamTagAdded"
        assert defaultRamTagAdded.className == "RamTagAdded"
        assert defaultRamTagAdded.isConform == True

        with self.assertRaises(RamTagAdded):
            raise defaultRamTagAdded
        with self.assertRaises(RamTagsEvent):
            raise defaultRamTagAdded
        with self.assertRaises(RamEvent):
            raise defaultRamTagAdded
        with self.assertRaises(SystemStockageTagAdded):
            raise defaultRamTagAdded
        with self.assertRaises(SystemStockageTagsEvent):
            raise defaultRamTagAdded
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamTagAdded
        with self.assertRaises(FolderTagAdded):
            raise defaultRamTagAdded
        with self.assertRaises(FolderTagsEvent):
            raise defaultRamTagAdded
        with self.assertRaises(FolderEvent):
            raise defaultRamTagAdded
        with self.assertRaises(SystemComponentTagAdded):
            raise defaultRamTagAdded
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultRamTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise defaultRamTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultRamTagAdded
        with self.assertRaises(Event):
            raise defaultRamTagAdded

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                RamTagAdded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramTagAdded.to_dict()
        createdRamTagAdded = RamTagAdded.__init_from_dict__(validDict)
        assert isinstance(createdRamTagAdded, RamTagAdded)
        assert createdRamTagAdded == self.ramTagAdded
        assert createdRamTagAdded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamTagAdded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamTagAdded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamTagAdded = RamTagAdded.__init_from_json__(self.ramTagAdded.to_json())
        assert isinstance(createdRamTagAdded, RamTagAdded)
        assert createdRamTagAdded == self.ramTagAdded

        with self.assertRaises(TypeError):
            RamTagAdded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamTagAdded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamTagAdded = RamTagAdded.__init_from_bytes__(self.ramTagAdded.to_bytes())
        assert isinstance(createdRamTagAdded, RamTagAdded)
        assert createdRamTagAdded == self.ramTagAdded

        with self.assertRaises(TypeError):
            RamTagAdded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamTagAdded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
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
            setattr(self.ramTagAdded, attributeName, newValue)
            assert getattr(self.ramTagAdded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramTagAdded, attributeName, badValue)
            assert getattr(self.ramTagAdded, attributeName) == newValue

            self.ramTagAdded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramTagAdded, attributeName, newValue)
            self.ramTagAdded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramTagAdded.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
            value = getattr(self.ramTagAdded, attributeName)
            setattr(self.ramTagAdded, f"_{attributeName}", badValue)
            assert getattr(self.ramTagAdded, f"check_{attributeName}_conformity")() == False
            assert self.ramTagAdded.check_attributes_conformity() == False
            assert self.ramTagAdded.isConform == False
            assert str(self.ramTagAdded) == NOT_CONFORM_TEXT

            setattr(self.ramTagAdded, f"_{attributeName}", value)
            assert getattr(self.ramTagAdded, f"check_{attributeName}_conformity")() == True
            assert self.ramTagAdded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramTagAdded.set_target_from_instance(source) == True
        assert self.ramTagAdded.targetId == 55
        assert self.ramTagAdded.targetClassUuid == source.uuid
        assert self.ramTagAdded.targetClassName == source.className
        assert self.ramTagAdded.targetClassId == 12
        assert self.ramTagAdded.targetClassCode == 0x120
        assert self.ramTagAdded.targetComponentName == source.componentName
        assert self.ramTagAdded.targetComponentType == source.componentType
        assert self.ramTagAdded.targetSystemId == source.systemId
        assert self.ramTagAdded.targetFolderPath == ""
        assert self.ramTagAdded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagAdded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagAdded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagAdded.set_target_from_instance(badSource) == False
        assert self.ramTagAdded.targetId == 55

        source._componentName = 123
        assert self.ramTagAdded.set_target_from_instance(source) == False

        self.ramTagAdded.lock()
        assert self.ramTagAdded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramTagAdded.set_target_from_component(source) == True
        assert self.ramTagAdded.targetId == 55
        assert self.ramTagAdded.targetClassUuid == source.uuid
        assert self.ramTagAdded.targetClassName == source.className
        assert self.ramTagAdded.targetClassId == 12
        assert self.ramTagAdded.targetClassCode == 0x120
        assert self.ramTagAdded.targetComponentName == source.componentName
        assert self.ramTagAdded.targetComponentType == source.componentType
        assert self.ramTagAdded.targetSystemId == source.systemId
        assert self.ramTagAdded.targetFolderPath == ""
        assert self.ramTagAdded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagAdded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagAdded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagAdded.set_target_from_component(badSource) == False
        assert self.ramTagAdded.targetId == 55

        source._componentName = 123
        assert self.ramTagAdded.set_target_from_component(source) == False

        self.ramTagAdded.lock()
        assert self.ramTagAdded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramTagAdded.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.ramTagAdded.targetTag == "home"
        assert self.ramTagAdded.tagAction == "removed"
        assert self.ramTagAdded.targetFolderPath == "data/new"
        assert self.ramTagAdded.targetFolderName == "new"
        assert self.ramTagAdded.targetFolderSize == 200
        assert self.ramTagAdded.targetFolderFileCount == 13
        assert self.ramTagAdded.targetStockageTotalMemory == 2000
        assert self.ramTagAdded.targetStockageAvailableMemory == 100
        assert self.ramTagAdded.targetStockageUsagePercentage == 95.5
        assert self.ramTagAdded.targetComponentName == "new component"
        assert self.ramTagAdded.targetComponentType == "soundCard"
        assert self.ramTagAdded.targetSystemId == 8
        assert self.ramTagAdded.targetId == 43
        assert self.ramTagAdded.targetClassUuid == "new-target-uuid"
        assert self.ramTagAdded.targetClassName == "NewTarget"
        assert self.ramTagAdded.targetClassId == 11
        assert self.ramTagAdded.targetClassCode == 257
        assert self.ramTagAdded.description == "updated"

        assert self.ramTagAdded.update({"unknownKey": 1}) == False
        assert self.ramTagAdded.update("not_a_dict") == False
        assert self.ramTagAdded.update({"readOnly": True}) == True
        assert self.ramTagAdded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramTagAdded.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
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
        assert data["checksum"] == self.ramTagAdded.checksum
        assert "checksum" not in self.ramTagAdded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamTagAdded(readOnly=False)
        assert target.from_dict(self.ramTagAdded.to_dict()) == True
        assert target == self.ramTagAdded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramTagAdded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramTagAdded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramTagAdded)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.ramTagAdded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramTagAdded.uuid == "restored-uuid"
        assert self.ramTagAdded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramTagAdded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramTagAdded.checksum
        assert self.ramTagAdded.restore_identity({}) == False
        assert self.ramTagAdded.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramTagAdded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramTagAdded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramTagAdded.clone()
            assert clone.uuid != self.ramTagAdded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramTagAdded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamTagAdded = self.build_ramTagAdded(readOnly=True)
        assert lockedRamTagAdded.unlock() == True
        assert lockedRamTagAdded.instanceVersion == 2
        assert lockedRamTagAdded.unlock() == False
        assert lockedRamTagAdded.instanceVersion == 2
