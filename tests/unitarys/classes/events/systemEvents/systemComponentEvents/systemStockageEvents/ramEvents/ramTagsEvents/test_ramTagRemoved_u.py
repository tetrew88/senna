"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagRemoved import *

class Test_ramTagRemoved_u(unittest.TestCase):
    """
        testing class of the RamTagRemoved

            attribute:
                ramTagRemoved: class to test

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

    def build_ramTagRemoved(self, readOnly: bool = False):
        return RamTagRemoved(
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
            eventType="ramTagRemoved",
            event="ram tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTagRemoved",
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
            self.ramTagRemoved = self.build_ramTagRemoved()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramTagRemoved, RamTagRemoved)
        assert isinstance(self.ramTagRemoved, RamTagsEvent)
        assert isinstance(self.ramTagRemoved, RamEvent)
        assert isinstance(self.ramTagRemoved, SystemStockageTagRemoved)
        assert isinstance(self.ramTagRemoved, SystemStockageTagsEvent)
        assert isinstance(self.ramTagRemoved, SystemStockageEvent)
        assert isinstance(self.ramTagRemoved, FolderTagRemoved)
        assert isinstance(self.ramTagRemoved, FolderTagsEvent)
        assert isinstance(self.ramTagRemoved, FolderEvent)
        assert isinstance(self.ramTagRemoved, SystemComponentTagRemoved)
        assert isinstance(self.ramTagRemoved, SystemComponentTagsEvent)
        assert isinstance(self.ramTagRemoved, SystemComponentEvent)
        assert isinstance(self.ramTagRemoved, ClassTagsEvent)
        assert isinstance(self.ramTagRemoved, ClassEvent)
        assert isinstance(self.ramTagRemoved, Event)
        assert isinstance(self.ramTagRemoved, MainClass)
        assert isinstance(self.ramTagRemoved, Exception)

        assert self.ramTagRemoved.id == 1
        assert self.ramTagRemoved.targetTag == "office"
        assert self.ramTagRemoved.tagAction == "added"
        assert self.ramTagRemoved.targetFolderPath == "data/disk"
        assert self.ramTagRemoved.targetFolderName == "disk"
        assert self.ramTagRemoved.targetFolderSize == 100
        assert self.ramTagRemoved.targetFolderFileCount == 12
        assert self.ramTagRemoved.targetStockageTotalMemory == 1000
        assert self.ramTagRemoved.targetStockageAvailableMemory == 750
        assert self.ramTagRemoved.targetStockageUsagePercentage == 25.0
        assert self.ramTagRemoved.targetComponentName == "test component"
        assert self.ramTagRemoved.targetComponentType == "graphicCard"
        assert self.ramTagRemoved.targetSystemId == 7
        assert self.ramTagRemoved.targetId == 42
        assert self.ramTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.ramTagRemoved.targetClassName == "TestTarget"
        assert self.ramTagRemoved.targetClassId == 10
        assert self.ramTagRemoved.targetClassCode == 256
        assert self.ramTagRemoved.eventType == "ramTagRemoved"
        assert self.ramTagRemoved.event == "ram tag removed"
        assert self.ramTagRemoved.classType == "RamTagRemoved"
        assert self.ramTagRemoved.className == "RamTagRemoved"
        assert self.ramTagRemoved.isConform == True

    def test_creation(self):
        defaultRamTagRemoved = RamTagRemoved()
        assert defaultRamTagRemoved.id == 0
        assert defaultRamTagRemoved.readOnly == True
        assert defaultRamTagRemoved.targetTag == ""
        assert defaultRamTagRemoved.tagAction == "removed"
        assert defaultRamTagRemoved.targetFolderPath == ""
        assert defaultRamTagRemoved.targetFolderName == ""
        assert defaultRamTagRemoved.targetFolderSize == -1
        assert defaultRamTagRemoved.targetFolderFileCount == -1
        assert defaultRamTagRemoved.targetStockageTotalMemory == -1
        assert defaultRamTagRemoved.targetStockageAvailableMemory == -1
        assert defaultRamTagRemoved.targetStockageUsagePercentage == -1.0
        assert defaultRamTagRemoved.targetComponentName == ""
        assert defaultRamTagRemoved.targetComponentType == ""
        assert defaultRamTagRemoved.targetSystemId == 0
        assert defaultRamTagRemoved.targetId == 0
        assert defaultRamTagRemoved.targetClassUuid == ""
        assert defaultRamTagRemoved.targetClassName == ""
        assert defaultRamTagRemoved.targetClassId == 0
        assert defaultRamTagRemoved.targetClassCode == 0
        assert defaultRamTagRemoved.eventType == "ramTagsEvent"
        assert defaultRamTagRemoved.event == "ram tag removed"
        assert defaultRamTagRemoved.eventCode == 0
        assert defaultRamTagRemoved.eventLevel == 0
        assert defaultRamTagRemoved.classType == "RamTagRemoved"
        assert defaultRamTagRemoved.className == "RamTagRemoved"
        assert defaultRamTagRemoved.isConform == True

        with self.assertRaises(RamTagRemoved):
            raise defaultRamTagRemoved
        with self.assertRaises(RamTagsEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(RamEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(SystemStockageTagRemoved):
            raise defaultRamTagRemoved
        with self.assertRaises(SystemStockageTagsEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(FolderTagRemoved):
            raise defaultRamTagRemoved
        with self.assertRaises(FolderTagsEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(FolderEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(SystemComponentTagRemoved):
            raise defaultRamTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultRamTagRemoved
        with self.assertRaises(Event):
            raise defaultRamTagRemoved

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
                RamTagRemoved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramTagRemoved.to_dict()
        createdRamTagRemoved = RamTagRemoved.__init_from_dict__(validDict)
        assert isinstance(createdRamTagRemoved, RamTagRemoved)
        assert createdRamTagRemoved == self.ramTagRemoved
        assert createdRamTagRemoved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamTagRemoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamTagRemoved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamTagRemoved = RamTagRemoved.__init_from_json__(self.ramTagRemoved.to_json())
        assert isinstance(createdRamTagRemoved, RamTagRemoved)
        assert createdRamTagRemoved == self.ramTagRemoved

        with self.assertRaises(TypeError):
            RamTagRemoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamTagRemoved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamTagRemoved = RamTagRemoved.__init_from_bytes__(self.ramTagRemoved.to_bytes())
        assert isinstance(createdRamTagRemoved, RamTagRemoved)
        assert createdRamTagRemoved == self.ramTagRemoved

        with self.assertRaises(TypeError):
            RamTagRemoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamTagRemoved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramTagRemoved, attributeName, newValue)
            assert getattr(self.ramTagRemoved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramTagRemoved, attributeName, badValue)
            assert getattr(self.ramTagRemoved, attributeName) == newValue

            self.ramTagRemoved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramTagRemoved, attributeName, newValue)
            self.ramTagRemoved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramTagRemoved.check_attributes_conformity() == True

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
            value = getattr(self.ramTagRemoved, attributeName)
            setattr(self.ramTagRemoved, f"_{attributeName}", badValue)
            assert getattr(self.ramTagRemoved, f"check_{attributeName}_conformity")() == False
            assert self.ramTagRemoved.check_attributes_conformity() == False
            assert self.ramTagRemoved.isConform == False
            assert str(self.ramTagRemoved) == NOT_CONFORM_TEXT

            setattr(self.ramTagRemoved, f"_{attributeName}", value)
            assert getattr(self.ramTagRemoved, f"check_{attributeName}_conformity")() == True
            assert self.ramTagRemoved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramTagRemoved.set_target_from_instance(source) == True
        assert self.ramTagRemoved.targetId == 55
        assert self.ramTagRemoved.targetClassUuid == source.uuid
        assert self.ramTagRemoved.targetClassName == source.className
        assert self.ramTagRemoved.targetClassId == 12
        assert self.ramTagRemoved.targetClassCode == 0x120
        assert self.ramTagRemoved.targetComponentName == source.componentName
        assert self.ramTagRemoved.targetComponentType == source.componentType
        assert self.ramTagRemoved.targetSystemId == source.systemId
        assert self.ramTagRemoved.targetFolderPath == ""
        assert self.ramTagRemoved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagRemoved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagRemoved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagRemoved.set_target_from_instance(badSource) == False
        assert self.ramTagRemoved.targetId == 55

        source._componentName = 123
        assert self.ramTagRemoved.set_target_from_instance(source) == False

        self.ramTagRemoved.lock()
        assert self.ramTagRemoved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramTagRemoved.set_target_from_component(source) == True
        assert self.ramTagRemoved.targetId == 55
        assert self.ramTagRemoved.targetClassUuid == source.uuid
        assert self.ramTagRemoved.targetClassName == source.className
        assert self.ramTagRemoved.targetClassId == 12
        assert self.ramTagRemoved.targetClassCode == 0x120
        assert self.ramTagRemoved.targetComponentName == source.componentName
        assert self.ramTagRemoved.targetComponentType == source.componentType
        assert self.ramTagRemoved.targetSystemId == source.systemId
        assert self.ramTagRemoved.targetFolderPath == ""
        assert self.ramTagRemoved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagRemoved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagRemoved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagRemoved.set_target_from_component(badSource) == False
        assert self.ramTagRemoved.targetId == 55

        source._componentName = 123
        assert self.ramTagRemoved.set_target_from_component(source) == False

        self.ramTagRemoved.lock()
        assert self.ramTagRemoved.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramTagRemoved.update({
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
        assert self.ramTagRemoved.targetTag == "home"
        assert self.ramTagRemoved.tagAction == "removed"
        assert self.ramTagRemoved.targetFolderPath == "data/new"
        assert self.ramTagRemoved.targetFolderName == "new"
        assert self.ramTagRemoved.targetFolderSize == 200
        assert self.ramTagRemoved.targetFolderFileCount == 13
        assert self.ramTagRemoved.targetStockageTotalMemory == 2000
        assert self.ramTagRemoved.targetStockageAvailableMemory == 100
        assert self.ramTagRemoved.targetStockageUsagePercentage == 95.5
        assert self.ramTagRemoved.targetComponentName == "new component"
        assert self.ramTagRemoved.targetComponentType == "soundCard"
        assert self.ramTagRemoved.targetSystemId == 8
        assert self.ramTagRemoved.targetId == 43
        assert self.ramTagRemoved.targetClassUuid == "new-target-uuid"
        assert self.ramTagRemoved.targetClassName == "NewTarget"
        assert self.ramTagRemoved.targetClassId == 11
        assert self.ramTagRemoved.targetClassCode == 257
        assert self.ramTagRemoved.description == "updated"

        assert self.ramTagRemoved.update({"unknownKey": 1}) == False
        assert self.ramTagRemoved.update("not_a_dict") == False
        assert self.ramTagRemoved.update({"readOnly": True}) == True
        assert self.ramTagRemoved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramTagRemoved.to_dict()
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
        assert data["checksum"] == self.ramTagRemoved.checksum
        assert "checksum" not in self.ramTagRemoved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamTagRemoved(readOnly=False)
        assert target.from_dict(self.ramTagRemoved.to_dict()) == True
        assert target == self.ramTagRemoved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramTagRemoved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramTagRemoved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramTagRemoved)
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
        assert self.ramTagRemoved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramTagRemoved.uuid == "restored-uuid"
        assert self.ramTagRemoved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramTagRemoved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramTagRemoved.checksum
        assert self.ramTagRemoved.restore_identity({}) == False
        assert self.ramTagRemoved.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramTagRemoved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramTagRemoved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramTagRemoved.clone()
            assert clone.uuid != self.ramTagRemoved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramTagRemoved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamTagRemoved = self.build_ramTagRemoved(readOnly=True)
        assert lockedRamTagRemoved.unlock() == True
        assert lockedRamTagRemoved.instanceVersion == 2
        assert lockedRamTagRemoved.unlock() == False
        assert lockedRamTagRemoved.instanceVersion == 2
