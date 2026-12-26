"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagsUpdated import *

class Test_ramTagsUpdated_u(unittest.TestCase):
    """
        testing class of the RamTagsUpdated

            attribute:
                ramTagsUpdated: class to test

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

    def build_ramTagsUpdated(self, readOnly: bool = False):
        return RamTagsUpdated(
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
            eventType="ramTagsUpdated",
            event="ram tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTagsUpdated",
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
            self.ramTagsUpdated = self.build_ramTagsUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramTagsUpdated, RamTagsUpdated)
        assert isinstance(self.ramTagsUpdated, RamTagsEvent)
        assert isinstance(self.ramTagsUpdated, RamEvent)
        assert isinstance(self.ramTagsUpdated, SystemStockageTagsUpdated)
        assert isinstance(self.ramTagsUpdated, SystemStockageTagsEvent)
        assert isinstance(self.ramTagsUpdated, SystemStockageEvent)
        assert isinstance(self.ramTagsUpdated, FolderTagsUpdated)
        assert isinstance(self.ramTagsUpdated, FolderTagsEvent)
        assert isinstance(self.ramTagsUpdated, FolderEvent)
        assert isinstance(self.ramTagsUpdated, SystemComponentTagsUpdated)
        assert isinstance(self.ramTagsUpdated, SystemComponentTagsEvent)
        assert isinstance(self.ramTagsUpdated, SystemComponentEvent)
        assert isinstance(self.ramTagsUpdated, ClassTagsEvent)
        assert isinstance(self.ramTagsUpdated, ClassEvent)
        assert isinstance(self.ramTagsUpdated, Event)
        assert isinstance(self.ramTagsUpdated, MainClass)
        assert isinstance(self.ramTagsUpdated, Exception)

        assert self.ramTagsUpdated.id == 1
        assert self.ramTagsUpdated.targetTag == "office"
        assert self.ramTagsUpdated.tagAction == "added"
        assert self.ramTagsUpdated.targetFolderPath == "data/disk"
        assert self.ramTagsUpdated.targetFolderName == "disk"
        assert self.ramTagsUpdated.targetFolderSize == 100
        assert self.ramTagsUpdated.targetFolderFileCount == 12
        assert self.ramTagsUpdated.targetStockageTotalMemory == 1000
        assert self.ramTagsUpdated.targetStockageAvailableMemory == 750
        assert self.ramTagsUpdated.targetStockageUsagePercentage == 25.0
        assert self.ramTagsUpdated.targetComponentName == "test component"
        assert self.ramTagsUpdated.targetComponentType == "graphicCard"
        assert self.ramTagsUpdated.targetSystemId == 7
        assert self.ramTagsUpdated.targetId == 42
        assert self.ramTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramTagsUpdated.targetClassName == "TestTarget"
        assert self.ramTagsUpdated.targetClassId == 10
        assert self.ramTagsUpdated.targetClassCode == 256
        assert self.ramTagsUpdated.eventType == "ramTagsUpdated"
        assert self.ramTagsUpdated.event == "ram tags updated"
        assert self.ramTagsUpdated.classType == "RamTagsUpdated"
        assert self.ramTagsUpdated.className == "RamTagsUpdated"
        assert self.ramTagsUpdated.isConform == True

    def test_creation(self):
        defaultRamTagsUpdated = RamTagsUpdated()
        assert defaultRamTagsUpdated.id == 0
        assert defaultRamTagsUpdated.readOnly == True
        assert defaultRamTagsUpdated.targetTag == ""
        assert defaultRamTagsUpdated.tagAction == "updated"
        assert defaultRamTagsUpdated.targetFolderPath == ""
        assert defaultRamTagsUpdated.targetFolderName == ""
        assert defaultRamTagsUpdated.targetFolderSize == -1
        assert defaultRamTagsUpdated.targetFolderFileCount == -1
        assert defaultRamTagsUpdated.targetStockageTotalMemory == -1
        assert defaultRamTagsUpdated.targetStockageAvailableMemory == -1
        assert defaultRamTagsUpdated.targetStockageUsagePercentage == -1.0
        assert defaultRamTagsUpdated.targetComponentName == ""
        assert defaultRamTagsUpdated.targetComponentType == ""
        assert defaultRamTagsUpdated.targetSystemId == 0
        assert defaultRamTagsUpdated.targetId == 0
        assert defaultRamTagsUpdated.targetClassUuid == ""
        assert defaultRamTagsUpdated.targetClassName == ""
        assert defaultRamTagsUpdated.targetClassId == 0
        assert defaultRamTagsUpdated.targetClassCode == 0
        assert defaultRamTagsUpdated.eventType == "ramTagsEvent"
        assert defaultRamTagsUpdated.event == "ram tags updated"
        assert defaultRamTagsUpdated.eventCode == 0
        assert defaultRamTagsUpdated.eventLevel == 0
        assert defaultRamTagsUpdated.classType == "RamTagsUpdated"
        assert defaultRamTagsUpdated.className == "RamTagsUpdated"
        assert defaultRamTagsUpdated.isConform == True

        with self.assertRaises(RamTagsUpdated):
            raise defaultRamTagsUpdated
        with self.assertRaises(RamTagsEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(RamEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(SystemStockageTagsUpdated):
            raise defaultRamTagsUpdated
        with self.assertRaises(SystemStockageTagsEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(FolderTagsUpdated):
            raise defaultRamTagsUpdated
        with self.assertRaises(FolderTagsEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(FolderEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(SystemComponentTagsUpdated):
            raise defaultRamTagsUpdated
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(ClassEvent):
            raise defaultRamTagsUpdated
        with self.assertRaises(Event):
            raise defaultRamTagsUpdated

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
                RamTagsUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramTagsUpdated.to_dict()
        createdRamTagsUpdated = RamTagsUpdated.__init_from_dict__(validDict)
        assert isinstance(createdRamTagsUpdated, RamTagsUpdated)
        assert createdRamTagsUpdated == self.ramTagsUpdated
        assert createdRamTagsUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamTagsUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamTagsUpdated = RamTagsUpdated.__init_from_json__(self.ramTagsUpdated.to_json())
        assert isinstance(createdRamTagsUpdated, RamTagsUpdated)
        assert createdRamTagsUpdated == self.ramTagsUpdated

        with self.assertRaises(TypeError):
            RamTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamTagsUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamTagsUpdated = RamTagsUpdated.__init_from_bytes__(self.ramTagsUpdated.to_bytes())
        assert isinstance(createdRamTagsUpdated, RamTagsUpdated)
        assert createdRamTagsUpdated == self.ramTagsUpdated

        with self.assertRaises(TypeError):
            RamTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamTagsUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramTagsUpdated, attributeName, newValue)
            assert getattr(self.ramTagsUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramTagsUpdated, attributeName, badValue)
            assert getattr(self.ramTagsUpdated, attributeName) == newValue

            self.ramTagsUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramTagsUpdated, attributeName, newValue)
            self.ramTagsUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramTagsUpdated.check_attributes_conformity() == True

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
            value = getattr(self.ramTagsUpdated, attributeName)
            setattr(self.ramTagsUpdated, f"_{attributeName}", badValue)
            assert getattr(self.ramTagsUpdated, f"check_{attributeName}_conformity")() == False
            assert self.ramTagsUpdated.check_attributes_conformity() == False
            assert self.ramTagsUpdated.isConform == False
            assert str(self.ramTagsUpdated) == NOT_CONFORM_TEXT

            setattr(self.ramTagsUpdated, f"_{attributeName}", value)
            assert getattr(self.ramTagsUpdated, f"check_{attributeName}_conformity")() == True
            assert self.ramTagsUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramTagsUpdated.set_target_from_instance(source) == True
        assert self.ramTagsUpdated.targetId == 55
        assert self.ramTagsUpdated.targetClassUuid == source.uuid
        assert self.ramTagsUpdated.targetClassName == source.className
        assert self.ramTagsUpdated.targetClassId == 12
        assert self.ramTagsUpdated.targetClassCode == 0x120
        assert self.ramTagsUpdated.targetComponentName == source.componentName
        assert self.ramTagsUpdated.targetComponentType == source.componentType
        assert self.ramTagsUpdated.targetSystemId == source.systemId
        assert self.ramTagsUpdated.targetFolderPath == ""
        assert self.ramTagsUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagsUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagsUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagsUpdated.set_target_from_instance(badSource) == False
        assert self.ramTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.ramTagsUpdated.set_target_from_instance(source) == False

        self.ramTagsUpdated.lock()
        assert self.ramTagsUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramTagsUpdated.set_target_from_component(source) == True
        assert self.ramTagsUpdated.targetId == 55
        assert self.ramTagsUpdated.targetClassUuid == source.uuid
        assert self.ramTagsUpdated.targetClassName == source.className
        assert self.ramTagsUpdated.targetClassId == 12
        assert self.ramTagsUpdated.targetClassCode == 0x120
        assert self.ramTagsUpdated.targetComponentName == source.componentName
        assert self.ramTagsUpdated.targetComponentType == source.componentType
        assert self.ramTagsUpdated.targetSystemId == source.systemId
        assert self.ramTagsUpdated.targetFolderPath == ""
        assert self.ramTagsUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagsUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagsUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagsUpdated.set_target_from_component(badSource) == False
        assert self.ramTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.ramTagsUpdated.set_target_from_component(source) == False

        self.ramTagsUpdated.lock()
        assert self.ramTagsUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramTagsUpdated.update({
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
        assert self.ramTagsUpdated.targetTag == "home"
        assert self.ramTagsUpdated.tagAction == "removed"
        assert self.ramTagsUpdated.targetFolderPath == "data/new"
        assert self.ramTagsUpdated.targetFolderName == "new"
        assert self.ramTagsUpdated.targetFolderSize == 200
        assert self.ramTagsUpdated.targetFolderFileCount == 13
        assert self.ramTagsUpdated.targetStockageTotalMemory == 2000
        assert self.ramTagsUpdated.targetStockageAvailableMemory == 100
        assert self.ramTagsUpdated.targetStockageUsagePercentage == 95.5
        assert self.ramTagsUpdated.targetComponentName == "new component"
        assert self.ramTagsUpdated.targetComponentType == "soundCard"
        assert self.ramTagsUpdated.targetSystemId == 8
        assert self.ramTagsUpdated.targetId == 43
        assert self.ramTagsUpdated.targetClassUuid == "new-target-uuid"
        assert self.ramTagsUpdated.targetClassName == "NewTarget"
        assert self.ramTagsUpdated.targetClassId == 11
        assert self.ramTagsUpdated.targetClassCode == 257
        assert self.ramTagsUpdated.description == "updated"

        assert self.ramTagsUpdated.update({"unknownKey": 1}) == False
        assert self.ramTagsUpdated.update("not_a_dict") == False
        assert self.ramTagsUpdated.update({"readOnly": True}) == True
        assert self.ramTagsUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramTagsUpdated.to_dict()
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
        assert data["checksum"] == self.ramTagsUpdated.checksum
        assert "checksum" not in self.ramTagsUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamTagsUpdated(readOnly=False)
        assert target.from_dict(self.ramTagsUpdated.to_dict()) == True
        assert target == self.ramTagsUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramTagsUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramTagsUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramTagsUpdated)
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
        assert self.ramTagsUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramTagsUpdated.uuid == "restored-uuid"
        assert self.ramTagsUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramTagsUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramTagsUpdated.checksum
        assert self.ramTagsUpdated.restore_identity({}) == False
        assert self.ramTagsUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramTagsUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramTagsUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramTagsUpdated.clone()
            assert clone.uuid != self.ramTagsUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramTagsUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamTagsUpdated = self.build_ramTagsUpdated(readOnly=True)
        assert lockedRamTagsUpdated.unlock() == True
        assert lockedRamTagsUpdated.instanceVersion == 2
        assert lockedRamTagsUpdated.unlock() == False
        assert lockedRamTagsUpdated.instanceVersion == 2
