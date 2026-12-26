"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramSaved import *

class Test_ramSaved_u(unittest.TestCase):
    """
        testing class of the RamSaved

            attribute:
                ramSaved: class to test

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

    def build_ramSaved(self, readOnly: bool = False):
        return RamSaved(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="ramSaved",
            event="ram saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSaved",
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
            self.ramSaved = self.build_ramSaved()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramSaved, RamSaved)
        assert isinstance(self.ramSaved, RamStorageEvent)
        assert isinstance(self.ramSaved, RamEvent)
        assert isinstance(self.ramSaved, SystemStockageSaved)
        assert isinstance(self.ramSaved, SystemStockageStorageEvent)
        assert isinstance(self.ramSaved, SystemStockageEvent)
        assert isinstance(self.ramSaved, FolderSaved)
        assert isinstance(self.ramSaved, FolderStorageEvent)
        assert isinstance(self.ramSaved, FolderEvent)
        assert isinstance(self.ramSaved, SystemComponentSaved)
        assert isinstance(self.ramSaved, SystemComponentStorageEvent)
        assert isinstance(self.ramSaved, SystemComponentEvent)
        assert isinstance(self.ramSaved, ClassStorageEvent)
        assert isinstance(self.ramSaved, ClassEvent)
        assert isinstance(self.ramSaved, Event)
        assert isinstance(self.ramSaved, MainClass)
        assert isinstance(self.ramSaved, Exception)

        assert self.ramSaved.id == 1
        assert self.ramSaved.storageName == "test storage"
        assert self.ramSaved.storageAction == "saved"
        assert self.ramSaved.targetFolderPath == "data/disk"
        assert self.ramSaved.targetFolderName == "disk"
        assert self.ramSaved.targetFolderSize == 100
        assert self.ramSaved.targetFolderFileCount == 12
        assert self.ramSaved.targetStockageTotalMemory == 1000
        assert self.ramSaved.targetStockageAvailableMemory == 750
        assert self.ramSaved.targetStockageUsagePercentage == 25.0
        assert self.ramSaved.targetComponentName == "test component"
        assert self.ramSaved.targetComponentType == "graphicCard"
        assert self.ramSaved.targetSystemId == 7
        assert self.ramSaved.targetId == 42
        assert self.ramSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.ramSaved.targetClassName == "TestTarget"
        assert self.ramSaved.targetClassId == 10
        assert self.ramSaved.targetClassCode == 256
        assert self.ramSaved.eventType == "ramSaved"
        assert self.ramSaved.event == "ram saved"
        assert self.ramSaved.classType == "RamSaved"
        assert self.ramSaved.className == "RamSaved"
        assert self.ramSaved.isConform == True

    def test_creation(self):
        defaultRamSaved = RamSaved()
        assert defaultRamSaved.id == 0
        assert defaultRamSaved.readOnly == True
        assert defaultRamSaved.storageName == ""
        assert defaultRamSaved.storageAction == "save"
        assert defaultRamSaved.targetFolderPath == ""
        assert defaultRamSaved.targetFolderName == ""
        assert defaultRamSaved.targetFolderSize == -1
        assert defaultRamSaved.targetFolderFileCount == -1
        assert defaultRamSaved.targetStockageTotalMemory == -1
        assert defaultRamSaved.targetStockageAvailableMemory == -1
        assert defaultRamSaved.targetStockageUsagePercentage == -1.0
        assert defaultRamSaved.targetComponentName == ""
        assert defaultRamSaved.targetComponentType == ""
        assert defaultRamSaved.targetSystemId == 0
        assert defaultRamSaved.targetId == 0
        assert defaultRamSaved.targetClassUuid == ""
        assert defaultRamSaved.targetClassName == ""
        assert defaultRamSaved.targetClassId == 0
        assert defaultRamSaved.targetClassCode == 0
        assert defaultRamSaved.eventType == "ramStorageEvent"
        assert defaultRamSaved.event == "ram saved"
        assert defaultRamSaved.eventCode == 0
        assert defaultRamSaved.eventLevel == 0
        assert defaultRamSaved.classType == "RamSaved"
        assert defaultRamSaved.className == "RamSaved"
        assert defaultRamSaved.isConform == True

        with self.assertRaises(RamSaved):
            raise defaultRamSaved
        with self.assertRaises(RamStorageEvent):
            raise defaultRamSaved
        with self.assertRaises(RamEvent):
            raise defaultRamSaved
        with self.assertRaises(SystemStockageSaved):
            raise defaultRamSaved
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultRamSaved
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamSaved
        with self.assertRaises(FolderSaved):
            raise defaultRamSaved
        with self.assertRaises(FolderStorageEvent):
            raise defaultRamSaved
        with self.assertRaises(FolderEvent):
            raise defaultRamSaved
        with self.assertRaises(SystemComponentSaved):
            raise defaultRamSaved
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultRamSaved
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamSaved
        with self.assertRaises(ClassStorageEvent):
            raise defaultRamSaved
        with self.assertRaises(ClassEvent):
            raise defaultRamSaved
        with self.assertRaises(Event):
            raise defaultRamSaved

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                RamSaved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramSaved.to_dict()
        createdRamSaved = RamSaved.__init_from_dict__(validDict)
        assert isinstance(createdRamSaved, RamSaved)
        assert createdRamSaved == self.ramSaved
        assert createdRamSaved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamSaved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamSaved = RamSaved.__init_from_json__(self.ramSaved.to_json())
        assert isinstance(createdRamSaved, RamSaved)
        assert createdRamSaved == self.ramSaved

        with self.assertRaises(TypeError):
            RamSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamSaved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamSaved = RamSaved.__init_from_bytes__(self.ramSaved.to_bytes())
        assert isinstance(createdRamSaved, RamSaved)
        assert createdRamSaved == self.ramSaved

        with self.assertRaises(TypeError):
            RamSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamSaved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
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
            setattr(self.ramSaved, attributeName, newValue)
            assert getattr(self.ramSaved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramSaved, attributeName, badValue)
            assert getattr(self.ramSaved, attributeName) == newValue

            self.ramSaved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramSaved, attributeName, newValue)
            self.ramSaved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramSaved.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
            value = getattr(self.ramSaved, attributeName)
            setattr(self.ramSaved, f"_{attributeName}", badValue)
            assert getattr(self.ramSaved, f"check_{attributeName}_conformity")() == False
            assert self.ramSaved.check_attributes_conformity() == False
            assert self.ramSaved.isConform == False
            assert str(self.ramSaved) == NOT_CONFORM_TEXT

            setattr(self.ramSaved, f"_{attributeName}", value)
            assert getattr(self.ramSaved, f"check_{attributeName}_conformity")() == True
            assert self.ramSaved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramSaved.set_target_from_instance(source) == True
        assert self.ramSaved.targetId == 55
        assert self.ramSaved.targetClassUuid == source.uuid
        assert self.ramSaved.targetClassName == source.className
        assert self.ramSaved.targetClassId == 12
        assert self.ramSaved.targetClassCode == 0x120
        assert self.ramSaved.targetComponentName == source.componentName
        assert self.ramSaved.targetComponentType == source.componentType
        assert self.ramSaved.targetSystemId == source.systemId
        assert self.ramSaved.targetFolderPath == ""
        assert self.ramSaved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSaved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSaved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSaved.set_target_from_instance(badSource) == False
        assert self.ramSaved.targetId == 55

        source._componentName = 123
        assert self.ramSaved.set_target_from_instance(source) == False

        self.ramSaved.lock()
        assert self.ramSaved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramSaved.set_target_from_component(source) == True
        assert self.ramSaved.targetId == 55
        assert self.ramSaved.targetClassUuid == source.uuid
        assert self.ramSaved.targetClassName == source.className
        assert self.ramSaved.targetClassId == 12
        assert self.ramSaved.targetClassCode == 0x120
        assert self.ramSaved.targetComponentName == source.componentName
        assert self.ramSaved.targetComponentType == source.componentType
        assert self.ramSaved.targetSystemId == source.systemId
        assert self.ramSaved.targetFolderPath == ""
        assert self.ramSaved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSaved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSaved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSaved.set_target_from_component(badSource) == False
        assert self.ramSaved.targetId == 55

        source._componentName = 123
        assert self.ramSaved.set_target_from_component(source) == False

        self.ramSaved.lock()
        assert self.ramSaved.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramSaved.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.ramSaved.storageName == "new storage"
        assert self.ramSaved.storageAction == "loaded"
        assert self.ramSaved.targetFolderPath == "data/new"
        assert self.ramSaved.targetFolderName == "new"
        assert self.ramSaved.targetFolderSize == 200
        assert self.ramSaved.targetFolderFileCount == 13
        assert self.ramSaved.targetStockageTotalMemory == 2000
        assert self.ramSaved.targetStockageAvailableMemory == 100
        assert self.ramSaved.targetStockageUsagePercentage == 95.5
        assert self.ramSaved.targetComponentName == "new component"
        assert self.ramSaved.targetComponentType == "soundCard"
        assert self.ramSaved.targetSystemId == 8
        assert self.ramSaved.targetId == 43
        assert self.ramSaved.targetClassUuid == "new-target-uuid"
        assert self.ramSaved.targetClassName == "NewTarget"
        assert self.ramSaved.targetClassId == 11
        assert self.ramSaved.targetClassCode == 257
        assert self.ramSaved.description == "updated"

        assert self.ramSaved.update({"unknownKey": 1}) == False
        assert self.ramSaved.update("not_a_dict") == False
        assert self.ramSaved.update({"readOnly": True}) == True
        assert self.ramSaved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramSaved.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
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
        assert data["checksum"] == self.ramSaved.checksum
        assert "checksum" not in self.ramSaved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamSaved(readOnly=False)
        assert target.from_dict(self.ramSaved.to_dict()) == True
        assert target == self.ramSaved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramSaved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramSaved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramSaved)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.ramSaved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramSaved.uuid == "restored-uuid"
        assert self.ramSaved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramSaved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramSaved.checksum
        assert self.ramSaved.restore_identity({}) == False
        assert self.ramSaved.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramSaved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramSaved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramSaved.clone()
            assert clone.uuid != self.ramSaved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramSaved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamSaved = self.build_ramSaved(readOnly=True)
        assert lockedRamSaved.unlock() == True
        assert lockedRamSaved.instanceVersion == 2
        assert lockedRamSaved.unlock() == False
        assert lockedRamSaved.instanceVersion == 2
