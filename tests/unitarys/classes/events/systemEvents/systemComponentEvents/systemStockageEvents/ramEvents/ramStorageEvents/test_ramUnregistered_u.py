"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramUnregistered import *

class Test_ramUnregistered_u(unittest.TestCase):
    """
        testing class of the RamUnregistered

            attribute:
                ramUnregistered: class to test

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

    def build_ramUnregistered(self, readOnly: bool = False):
        return RamUnregistered(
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
            eventType="ramUnregistered",
            event="ram unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamUnregistered",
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
            self.ramUnregistered = self.build_ramUnregistered()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramUnregistered, RamUnregistered)
        assert isinstance(self.ramUnregistered, RamStorageEvent)
        assert isinstance(self.ramUnregistered, RamEvent)
        assert isinstance(self.ramUnregistered, SystemStockageUnregistered)
        assert isinstance(self.ramUnregistered, SystemStockageStorageEvent)
        assert isinstance(self.ramUnregistered, SystemStockageEvent)
        assert isinstance(self.ramUnregistered, FolderUnregistered)
        assert isinstance(self.ramUnregistered, FolderStorageEvent)
        assert isinstance(self.ramUnregistered, FolderEvent)
        assert isinstance(self.ramUnregistered, SystemComponentUnregistered)
        assert isinstance(self.ramUnregistered, SystemComponentStorageEvent)
        assert isinstance(self.ramUnregistered, SystemComponentEvent)
        assert isinstance(self.ramUnregistered, ClassStorageEvent)
        assert isinstance(self.ramUnregistered, ClassEvent)
        assert isinstance(self.ramUnregistered, Event)
        assert isinstance(self.ramUnregistered, MainClass)
        assert isinstance(self.ramUnregistered, Exception)

        assert self.ramUnregistered.id == 1
        assert self.ramUnregistered.storageName == "test storage"
        assert self.ramUnregistered.storageAction == "saved"
        assert self.ramUnregistered.targetFolderPath == "data/disk"
        assert self.ramUnregistered.targetFolderName == "disk"
        assert self.ramUnregistered.targetFolderSize == 100
        assert self.ramUnregistered.targetFolderFileCount == 12
        assert self.ramUnregistered.targetStockageTotalMemory == 1000
        assert self.ramUnregistered.targetStockageAvailableMemory == 750
        assert self.ramUnregistered.targetStockageUsagePercentage == 25.0
        assert self.ramUnregistered.targetComponentName == "test component"
        assert self.ramUnregistered.targetComponentType == "graphicCard"
        assert self.ramUnregistered.targetSystemId == 7
        assert self.ramUnregistered.targetId == 42
        assert self.ramUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.ramUnregistered.targetClassName == "TestTarget"
        assert self.ramUnregistered.targetClassId == 10
        assert self.ramUnregistered.targetClassCode == 256
        assert self.ramUnregistered.eventType == "ramUnregistered"
        assert self.ramUnregistered.event == "ram unregistered"
        assert self.ramUnregistered.classType == "RamUnregistered"
        assert self.ramUnregistered.className == "RamUnregistered"
        assert self.ramUnregistered.isConform == True

    def test_creation(self):
        defaultRamUnregistered = RamUnregistered()
        assert defaultRamUnregistered.id == 0
        assert defaultRamUnregistered.readOnly == True
        assert defaultRamUnregistered.storageName == ""
        assert defaultRamUnregistered.storageAction == "unregister"
        assert defaultRamUnregistered.targetFolderPath == ""
        assert defaultRamUnregistered.targetFolderName == ""
        assert defaultRamUnregistered.targetFolderSize == -1
        assert defaultRamUnregistered.targetFolderFileCount == -1
        assert defaultRamUnregistered.targetStockageTotalMemory == -1
        assert defaultRamUnregistered.targetStockageAvailableMemory == -1
        assert defaultRamUnregistered.targetStockageUsagePercentage == -1.0
        assert defaultRamUnregistered.targetComponentName == ""
        assert defaultRamUnregistered.targetComponentType == ""
        assert defaultRamUnregistered.targetSystemId == 0
        assert defaultRamUnregistered.targetId == 0
        assert defaultRamUnregistered.targetClassUuid == ""
        assert defaultRamUnregistered.targetClassName == ""
        assert defaultRamUnregistered.targetClassId == 0
        assert defaultRamUnregistered.targetClassCode == 0
        assert defaultRamUnregistered.eventType == "ramStorageEvent"
        assert defaultRamUnregistered.event == "ram unregistered"
        assert defaultRamUnregistered.eventCode == 0
        assert defaultRamUnregistered.eventLevel == 0
        assert defaultRamUnregistered.classType == "RamUnregistered"
        assert defaultRamUnregistered.className == "RamUnregistered"
        assert defaultRamUnregistered.isConform == True

        with self.assertRaises(RamUnregistered):
            raise defaultRamUnregistered
        with self.assertRaises(RamStorageEvent):
            raise defaultRamUnregistered
        with self.assertRaises(RamEvent):
            raise defaultRamUnregistered
        with self.assertRaises(SystemStockageUnregistered):
            raise defaultRamUnregistered
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultRamUnregistered
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamUnregistered
        with self.assertRaises(FolderUnregistered):
            raise defaultRamUnregistered
        with self.assertRaises(FolderStorageEvent):
            raise defaultRamUnregistered
        with self.assertRaises(FolderEvent):
            raise defaultRamUnregistered
        with self.assertRaises(SystemComponentUnregistered):
            raise defaultRamUnregistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultRamUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultRamUnregistered
        with self.assertRaises(ClassEvent):
            raise defaultRamUnregistered
        with self.assertRaises(Event):
            raise defaultRamUnregistered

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
                RamUnregistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramUnregistered.to_dict()
        createdRamUnregistered = RamUnregistered.__init_from_dict__(validDict)
        assert isinstance(createdRamUnregistered, RamUnregistered)
        assert createdRamUnregistered == self.ramUnregistered
        assert createdRamUnregistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamUnregistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamUnregistered = RamUnregistered.__init_from_json__(self.ramUnregistered.to_json())
        assert isinstance(createdRamUnregistered, RamUnregistered)
        assert createdRamUnregistered == self.ramUnregistered

        with self.assertRaises(TypeError):
            RamUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamUnregistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamUnregistered = RamUnregistered.__init_from_bytes__(self.ramUnregistered.to_bytes())
        assert isinstance(createdRamUnregistered, RamUnregistered)
        assert createdRamUnregistered == self.ramUnregistered

        with self.assertRaises(TypeError):
            RamUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamUnregistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramUnregistered, attributeName, newValue)
            assert getattr(self.ramUnregistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramUnregistered, attributeName, badValue)
            assert getattr(self.ramUnregistered, attributeName) == newValue

            self.ramUnregistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramUnregistered, attributeName, newValue)
            self.ramUnregistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramUnregistered.check_attributes_conformity() == True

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
            value = getattr(self.ramUnregistered, attributeName)
            setattr(self.ramUnregistered, f"_{attributeName}", badValue)
            assert getattr(self.ramUnregistered, f"check_{attributeName}_conformity")() == False
            assert self.ramUnregistered.check_attributes_conformity() == False
            assert self.ramUnregistered.isConform == False
            assert str(self.ramUnregistered) == NOT_CONFORM_TEXT

            setattr(self.ramUnregistered, f"_{attributeName}", value)
            assert getattr(self.ramUnregistered, f"check_{attributeName}_conformity")() == True
            assert self.ramUnregistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramUnregistered.set_target_from_instance(source) == True
        assert self.ramUnregistered.targetId == 55
        assert self.ramUnregistered.targetClassUuid == source.uuid
        assert self.ramUnregistered.targetClassName == source.className
        assert self.ramUnregistered.targetClassId == 12
        assert self.ramUnregistered.targetClassCode == 0x120
        assert self.ramUnregistered.targetComponentName == source.componentName
        assert self.ramUnregistered.targetComponentType == source.componentType
        assert self.ramUnregistered.targetSystemId == source.systemId
        assert self.ramUnregistered.targetFolderPath == ""
        assert self.ramUnregistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUnregistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUnregistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramUnregistered.set_target_from_instance(badSource) == False
        assert self.ramUnregistered.targetId == 55

        source._componentName = 123
        assert self.ramUnregistered.set_target_from_instance(source) == False

        self.ramUnregistered.lock()
        assert self.ramUnregistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramUnregistered.set_target_from_component(source) == True
        assert self.ramUnregistered.targetId == 55
        assert self.ramUnregistered.targetClassUuid == source.uuid
        assert self.ramUnregistered.targetClassName == source.className
        assert self.ramUnregistered.targetClassId == 12
        assert self.ramUnregistered.targetClassCode == 0x120
        assert self.ramUnregistered.targetComponentName == source.componentName
        assert self.ramUnregistered.targetComponentType == source.componentType
        assert self.ramUnregistered.targetSystemId == source.systemId
        assert self.ramUnregistered.targetFolderPath == ""
        assert self.ramUnregistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUnregistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUnregistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramUnregistered.set_target_from_component(badSource) == False
        assert self.ramUnregistered.targetId == 55

        source._componentName = 123
        assert self.ramUnregistered.set_target_from_component(source) == False

        self.ramUnregistered.lock()
        assert self.ramUnregistered.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramUnregistered.update({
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
        assert self.ramUnregistered.storageName == "new storage"
        assert self.ramUnregistered.storageAction == "loaded"
        assert self.ramUnregistered.targetFolderPath == "data/new"
        assert self.ramUnregistered.targetFolderName == "new"
        assert self.ramUnregistered.targetFolderSize == 200
        assert self.ramUnregistered.targetFolderFileCount == 13
        assert self.ramUnregistered.targetStockageTotalMemory == 2000
        assert self.ramUnregistered.targetStockageAvailableMemory == 100
        assert self.ramUnregistered.targetStockageUsagePercentage == 95.5
        assert self.ramUnregistered.targetComponentName == "new component"
        assert self.ramUnregistered.targetComponentType == "soundCard"
        assert self.ramUnregistered.targetSystemId == 8
        assert self.ramUnregistered.targetId == 43
        assert self.ramUnregistered.targetClassUuid == "new-target-uuid"
        assert self.ramUnregistered.targetClassName == "NewTarget"
        assert self.ramUnregistered.targetClassId == 11
        assert self.ramUnregistered.targetClassCode == 257
        assert self.ramUnregistered.description == "updated"

        assert self.ramUnregistered.update({"unknownKey": 1}) == False
        assert self.ramUnregistered.update("not_a_dict") == False
        assert self.ramUnregistered.update({"readOnly": True}) == True
        assert self.ramUnregistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramUnregistered.to_dict()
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
        assert data["checksum"] == self.ramUnregistered.checksum
        assert "checksum" not in self.ramUnregistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamUnregistered(readOnly=False)
        assert target.from_dict(self.ramUnregistered.to_dict()) == True
        assert target == self.ramUnregistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramUnregistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramUnregistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramUnregistered)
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
        assert self.ramUnregistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramUnregistered.uuid == "restored-uuid"
        assert self.ramUnregistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramUnregistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramUnregistered.checksum
        assert self.ramUnregistered.restore_identity({}) == False
        assert self.ramUnregistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramUnregistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramUnregistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramUnregistered.clone()
            assert clone.uuid != self.ramUnregistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramUnregistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamUnregistered = self.build_ramUnregistered(readOnly=True)
        assert lockedRamUnregistered.unlock() == True
        assert lockedRamUnregistered.instanceVersion == 2
        assert lockedRamUnregistered.unlock() == False
        assert lockedRamUnregistered.instanceVersion == 2
