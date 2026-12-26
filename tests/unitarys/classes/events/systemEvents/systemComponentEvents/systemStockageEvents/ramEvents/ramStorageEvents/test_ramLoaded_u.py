"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramLoaded import *

class Test_ramLoaded_u(unittest.TestCase):
    """
        testing class of the RamLoaded

            attribute:
                ramLoaded: class to test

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

    def build_ramLoaded(self, readOnly: bool = False):
        return RamLoaded(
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
            eventType="ramLoaded",
            event="ram loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamLoaded",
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
            self.ramLoaded = self.build_ramLoaded()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramLoaded, RamLoaded)
        assert isinstance(self.ramLoaded, RamStorageEvent)
        assert isinstance(self.ramLoaded, RamEvent)
        assert isinstance(self.ramLoaded, SystemStockageLoaded)
        assert isinstance(self.ramLoaded, SystemStockageStorageEvent)
        assert isinstance(self.ramLoaded, SystemStockageEvent)
        assert isinstance(self.ramLoaded, FolderLoaded)
        assert isinstance(self.ramLoaded, FolderStorageEvent)
        assert isinstance(self.ramLoaded, FolderEvent)
        assert isinstance(self.ramLoaded, SystemComponentLoaded)
        assert isinstance(self.ramLoaded, SystemComponentStorageEvent)
        assert isinstance(self.ramLoaded, SystemComponentEvent)
        assert isinstance(self.ramLoaded, ClassStorageEvent)
        assert isinstance(self.ramLoaded, ClassEvent)
        assert isinstance(self.ramLoaded, Event)
        assert isinstance(self.ramLoaded, MainClass)
        assert isinstance(self.ramLoaded, Exception)

        assert self.ramLoaded.id == 1
        assert self.ramLoaded.storageName == "test storage"
        assert self.ramLoaded.storageAction == "saved"
        assert self.ramLoaded.targetFolderPath == "data/disk"
        assert self.ramLoaded.targetFolderName == "disk"
        assert self.ramLoaded.targetFolderSize == 100
        assert self.ramLoaded.targetFolderFileCount == 12
        assert self.ramLoaded.targetStockageTotalMemory == 1000
        assert self.ramLoaded.targetStockageAvailableMemory == 750
        assert self.ramLoaded.targetStockageUsagePercentage == 25.0
        assert self.ramLoaded.targetComponentName == "test component"
        assert self.ramLoaded.targetComponentType == "graphicCard"
        assert self.ramLoaded.targetSystemId == 7
        assert self.ramLoaded.targetId == 42
        assert self.ramLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.ramLoaded.targetClassName == "TestTarget"
        assert self.ramLoaded.targetClassId == 10
        assert self.ramLoaded.targetClassCode == 256
        assert self.ramLoaded.eventType == "ramLoaded"
        assert self.ramLoaded.event == "ram loaded"
        assert self.ramLoaded.classType == "RamLoaded"
        assert self.ramLoaded.className == "RamLoaded"
        assert self.ramLoaded.isConform == True

    def test_creation(self):
        defaultRamLoaded = RamLoaded()
        assert defaultRamLoaded.id == 0
        assert defaultRamLoaded.readOnly == True
        assert defaultRamLoaded.storageName == ""
        assert defaultRamLoaded.storageAction == "load"
        assert defaultRamLoaded.targetFolderPath == ""
        assert defaultRamLoaded.targetFolderName == ""
        assert defaultRamLoaded.targetFolderSize == -1
        assert defaultRamLoaded.targetFolderFileCount == -1
        assert defaultRamLoaded.targetStockageTotalMemory == -1
        assert defaultRamLoaded.targetStockageAvailableMemory == -1
        assert defaultRamLoaded.targetStockageUsagePercentage == -1.0
        assert defaultRamLoaded.targetComponentName == ""
        assert defaultRamLoaded.targetComponentType == ""
        assert defaultRamLoaded.targetSystemId == 0
        assert defaultRamLoaded.targetId == 0
        assert defaultRamLoaded.targetClassUuid == ""
        assert defaultRamLoaded.targetClassName == ""
        assert defaultRamLoaded.targetClassId == 0
        assert defaultRamLoaded.targetClassCode == 0
        assert defaultRamLoaded.eventType == "ramStorageEvent"
        assert defaultRamLoaded.event == "ram loaded"
        assert defaultRamLoaded.eventCode == 0
        assert defaultRamLoaded.eventLevel == 0
        assert defaultRamLoaded.classType == "RamLoaded"
        assert defaultRamLoaded.className == "RamLoaded"
        assert defaultRamLoaded.isConform == True

        with self.assertRaises(RamLoaded):
            raise defaultRamLoaded
        with self.assertRaises(RamStorageEvent):
            raise defaultRamLoaded
        with self.assertRaises(RamEvent):
            raise defaultRamLoaded
        with self.assertRaises(SystemStockageLoaded):
            raise defaultRamLoaded
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultRamLoaded
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamLoaded
        with self.assertRaises(FolderLoaded):
            raise defaultRamLoaded
        with self.assertRaises(FolderStorageEvent):
            raise defaultRamLoaded
        with self.assertRaises(FolderEvent):
            raise defaultRamLoaded
        with self.assertRaises(SystemComponentLoaded):
            raise defaultRamLoaded
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultRamLoaded
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamLoaded
        with self.assertRaises(ClassStorageEvent):
            raise defaultRamLoaded
        with self.assertRaises(ClassEvent):
            raise defaultRamLoaded
        with self.assertRaises(Event):
            raise defaultRamLoaded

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
                RamLoaded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramLoaded.to_dict()
        createdRamLoaded = RamLoaded.__init_from_dict__(validDict)
        assert isinstance(createdRamLoaded, RamLoaded)
        assert createdRamLoaded == self.ramLoaded
        assert createdRamLoaded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamLoaded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamLoaded = RamLoaded.__init_from_json__(self.ramLoaded.to_json())
        assert isinstance(createdRamLoaded, RamLoaded)
        assert createdRamLoaded == self.ramLoaded

        with self.assertRaises(TypeError):
            RamLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamLoaded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamLoaded = RamLoaded.__init_from_bytes__(self.ramLoaded.to_bytes())
        assert isinstance(createdRamLoaded, RamLoaded)
        assert createdRamLoaded == self.ramLoaded

        with self.assertRaises(TypeError):
            RamLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamLoaded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramLoaded, attributeName, newValue)
            assert getattr(self.ramLoaded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramLoaded, attributeName, badValue)
            assert getattr(self.ramLoaded, attributeName) == newValue

            self.ramLoaded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramLoaded, attributeName, newValue)
            self.ramLoaded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramLoaded.check_attributes_conformity() == True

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
            value = getattr(self.ramLoaded, attributeName)
            setattr(self.ramLoaded, f"_{attributeName}", badValue)
            assert getattr(self.ramLoaded, f"check_{attributeName}_conformity")() == False
            assert self.ramLoaded.check_attributes_conformity() == False
            assert self.ramLoaded.isConform == False
            assert str(self.ramLoaded) == NOT_CONFORM_TEXT

            setattr(self.ramLoaded, f"_{attributeName}", value)
            assert getattr(self.ramLoaded, f"check_{attributeName}_conformity")() == True
            assert self.ramLoaded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramLoaded.set_target_from_instance(source) == True
        assert self.ramLoaded.targetId == 55
        assert self.ramLoaded.targetClassUuid == source.uuid
        assert self.ramLoaded.targetClassName == source.className
        assert self.ramLoaded.targetClassId == 12
        assert self.ramLoaded.targetClassCode == 0x120
        assert self.ramLoaded.targetComponentName == source.componentName
        assert self.ramLoaded.targetComponentType == source.componentType
        assert self.ramLoaded.targetSystemId == source.systemId
        assert self.ramLoaded.targetFolderPath == ""
        assert self.ramLoaded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLoaded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLoaded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramLoaded.set_target_from_instance(badSource) == False
        assert self.ramLoaded.targetId == 55

        source._componentName = 123
        assert self.ramLoaded.set_target_from_instance(source) == False

        self.ramLoaded.lock()
        assert self.ramLoaded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramLoaded.set_target_from_component(source) == True
        assert self.ramLoaded.targetId == 55
        assert self.ramLoaded.targetClassUuid == source.uuid
        assert self.ramLoaded.targetClassName == source.className
        assert self.ramLoaded.targetClassId == 12
        assert self.ramLoaded.targetClassCode == 0x120
        assert self.ramLoaded.targetComponentName == source.componentName
        assert self.ramLoaded.targetComponentType == source.componentType
        assert self.ramLoaded.targetSystemId == source.systemId
        assert self.ramLoaded.targetFolderPath == ""
        assert self.ramLoaded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLoaded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLoaded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramLoaded.set_target_from_component(badSource) == False
        assert self.ramLoaded.targetId == 55

        source._componentName = 123
        assert self.ramLoaded.set_target_from_component(source) == False

        self.ramLoaded.lock()
        assert self.ramLoaded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramLoaded.update({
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
        assert self.ramLoaded.storageName == "new storage"
        assert self.ramLoaded.storageAction == "loaded"
        assert self.ramLoaded.targetFolderPath == "data/new"
        assert self.ramLoaded.targetFolderName == "new"
        assert self.ramLoaded.targetFolderSize == 200
        assert self.ramLoaded.targetFolderFileCount == 13
        assert self.ramLoaded.targetStockageTotalMemory == 2000
        assert self.ramLoaded.targetStockageAvailableMemory == 100
        assert self.ramLoaded.targetStockageUsagePercentage == 95.5
        assert self.ramLoaded.targetComponentName == "new component"
        assert self.ramLoaded.targetComponentType == "soundCard"
        assert self.ramLoaded.targetSystemId == 8
        assert self.ramLoaded.targetId == 43
        assert self.ramLoaded.targetClassUuid == "new-target-uuid"
        assert self.ramLoaded.targetClassName == "NewTarget"
        assert self.ramLoaded.targetClassId == 11
        assert self.ramLoaded.targetClassCode == 257
        assert self.ramLoaded.description == "updated"

        assert self.ramLoaded.update({"unknownKey": 1}) == False
        assert self.ramLoaded.update("not_a_dict") == False
        assert self.ramLoaded.update({"readOnly": True}) == True
        assert self.ramLoaded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramLoaded.to_dict()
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
        assert data["checksum"] == self.ramLoaded.checksum
        assert "checksum" not in self.ramLoaded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamLoaded(readOnly=False)
        assert target.from_dict(self.ramLoaded.to_dict()) == True
        assert target == self.ramLoaded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramLoaded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramLoaded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramLoaded)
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
        assert self.ramLoaded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramLoaded.uuid == "restored-uuid"
        assert self.ramLoaded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramLoaded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramLoaded.checksum
        assert self.ramLoaded.restore_identity({}) == False
        assert self.ramLoaded.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramLoaded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramLoaded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramLoaded.clone()
            assert clone.uuid != self.ramLoaded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramLoaded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamLoaded = self.build_ramLoaded(readOnly=True)
        assert lockedRamLoaded.unlock() == True
        assert lockedRamLoaded.instanceVersion == 2
        assert lockedRamLoaded.unlock() == False
        assert lockedRamLoaded.instanceVersion == 2
