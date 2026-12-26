"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramRegistered import *

class Test_ramRegistered_u(unittest.TestCase):
    """
        testing class of the RamRegistered

            attribute:
                ramRegistered: class to test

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

    def build_ramRegistered(self, readOnly: bool = False):
        return RamRegistered(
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
            eventType="ramRegistered",
            event="ram registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamRegistered",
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
            self.ramRegistered = self.build_ramRegistered()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramRegistered, RamRegistered)
        assert isinstance(self.ramRegistered, RamStorageEvent)
        assert isinstance(self.ramRegistered, RamEvent)
        assert isinstance(self.ramRegistered, SystemStockageRegistered)
        assert isinstance(self.ramRegistered, SystemStockageStorageEvent)
        assert isinstance(self.ramRegistered, SystemStockageEvent)
        assert isinstance(self.ramRegistered, FolderRegistered)
        assert isinstance(self.ramRegistered, FolderStorageEvent)
        assert isinstance(self.ramRegistered, FolderEvent)
        assert isinstance(self.ramRegistered, SystemComponentRegistered)
        assert isinstance(self.ramRegistered, SystemComponentStorageEvent)
        assert isinstance(self.ramRegistered, SystemComponentEvent)
        assert isinstance(self.ramRegistered, ClassStorageEvent)
        assert isinstance(self.ramRegistered, ClassEvent)
        assert isinstance(self.ramRegistered, Event)
        assert isinstance(self.ramRegistered, MainClass)
        assert isinstance(self.ramRegistered, Exception)

        assert self.ramRegistered.id == 1
        assert self.ramRegistered.storageName == "test storage"
        assert self.ramRegistered.storageAction == "saved"
        assert self.ramRegistered.targetFolderPath == "data/disk"
        assert self.ramRegistered.targetFolderName == "disk"
        assert self.ramRegistered.targetFolderSize == 100
        assert self.ramRegistered.targetFolderFileCount == 12
        assert self.ramRegistered.targetStockageTotalMemory == 1000
        assert self.ramRegistered.targetStockageAvailableMemory == 750
        assert self.ramRegistered.targetStockageUsagePercentage == 25.0
        assert self.ramRegistered.targetComponentName == "test component"
        assert self.ramRegistered.targetComponentType == "graphicCard"
        assert self.ramRegistered.targetSystemId == 7
        assert self.ramRegistered.targetId == 42
        assert self.ramRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.ramRegistered.targetClassName == "TestTarget"
        assert self.ramRegistered.targetClassId == 10
        assert self.ramRegistered.targetClassCode == 256
        assert self.ramRegistered.eventType == "ramRegistered"
        assert self.ramRegistered.event == "ram registered"
        assert self.ramRegistered.classType == "RamRegistered"
        assert self.ramRegistered.className == "RamRegistered"
        assert self.ramRegistered.isConform == True

    def test_creation(self):
        defaultRamRegistered = RamRegistered()
        assert defaultRamRegistered.id == 0
        assert defaultRamRegistered.readOnly == True
        assert defaultRamRegistered.storageName == ""
        assert defaultRamRegistered.storageAction == "register"
        assert defaultRamRegistered.targetFolderPath == ""
        assert defaultRamRegistered.targetFolderName == ""
        assert defaultRamRegistered.targetFolderSize == -1
        assert defaultRamRegistered.targetFolderFileCount == -1
        assert defaultRamRegistered.targetStockageTotalMemory == -1
        assert defaultRamRegistered.targetStockageAvailableMemory == -1
        assert defaultRamRegistered.targetStockageUsagePercentage == -1.0
        assert defaultRamRegistered.targetComponentName == ""
        assert defaultRamRegistered.targetComponentType == ""
        assert defaultRamRegistered.targetSystemId == 0
        assert defaultRamRegistered.targetId == 0
        assert defaultRamRegistered.targetClassUuid == ""
        assert defaultRamRegistered.targetClassName == ""
        assert defaultRamRegistered.targetClassId == 0
        assert defaultRamRegistered.targetClassCode == 0
        assert defaultRamRegistered.eventType == "ramStorageEvent"
        assert defaultRamRegistered.event == "ram registered"
        assert defaultRamRegistered.eventCode == 0
        assert defaultRamRegistered.eventLevel == 0
        assert defaultRamRegistered.classType == "RamRegistered"
        assert defaultRamRegistered.className == "RamRegistered"
        assert defaultRamRegistered.isConform == True

        with self.assertRaises(RamRegistered):
            raise defaultRamRegistered
        with self.assertRaises(RamStorageEvent):
            raise defaultRamRegistered
        with self.assertRaises(RamEvent):
            raise defaultRamRegistered
        with self.assertRaises(SystemStockageRegistered):
            raise defaultRamRegistered
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultRamRegistered
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamRegistered
        with self.assertRaises(FolderRegistered):
            raise defaultRamRegistered
        with self.assertRaises(FolderStorageEvent):
            raise defaultRamRegistered
        with self.assertRaises(FolderEvent):
            raise defaultRamRegistered
        with self.assertRaises(SystemComponentRegistered):
            raise defaultRamRegistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultRamRegistered
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamRegistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultRamRegistered
        with self.assertRaises(ClassEvent):
            raise defaultRamRegistered
        with self.assertRaises(Event):
            raise defaultRamRegistered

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
                RamRegistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramRegistered.to_dict()
        createdRamRegistered = RamRegistered.__init_from_dict__(validDict)
        assert isinstance(createdRamRegistered, RamRegistered)
        assert createdRamRegistered == self.ramRegistered
        assert createdRamRegistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamRegistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamRegistered = RamRegistered.__init_from_json__(self.ramRegistered.to_json())
        assert isinstance(createdRamRegistered, RamRegistered)
        assert createdRamRegistered == self.ramRegistered

        with self.assertRaises(TypeError):
            RamRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamRegistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamRegistered = RamRegistered.__init_from_bytes__(self.ramRegistered.to_bytes())
        assert isinstance(createdRamRegistered, RamRegistered)
        assert createdRamRegistered == self.ramRegistered

        with self.assertRaises(TypeError):
            RamRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamRegistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramRegistered, attributeName, newValue)
            assert getattr(self.ramRegistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramRegistered, attributeName, badValue)
            assert getattr(self.ramRegistered, attributeName) == newValue

            self.ramRegistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramRegistered, attributeName, newValue)
            self.ramRegistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramRegistered.check_attributes_conformity() == True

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
            value = getattr(self.ramRegistered, attributeName)
            setattr(self.ramRegistered, f"_{attributeName}", badValue)
            assert getattr(self.ramRegistered, f"check_{attributeName}_conformity")() == False
            assert self.ramRegistered.check_attributes_conformity() == False
            assert self.ramRegistered.isConform == False
            assert str(self.ramRegistered) == NOT_CONFORM_TEXT

            setattr(self.ramRegistered, f"_{attributeName}", value)
            assert getattr(self.ramRegistered, f"check_{attributeName}_conformity")() == True
            assert self.ramRegistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramRegistered.set_target_from_instance(source) == True
        assert self.ramRegistered.targetId == 55
        assert self.ramRegistered.targetClassUuid == source.uuid
        assert self.ramRegistered.targetClassName == source.className
        assert self.ramRegistered.targetClassId == 12
        assert self.ramRegistered.targetClassCode == 0x120
        assert self.ramRegistered.targetComponentName == source.componentName
        assert self.ramRegistered.targetComponentType == source.componentType
        assert self.ramRegistered.targetSystemId == source.systemId
        assert self.ramRegistered.targetFolderPath == ""
        assert self.ramRegistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramRegistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramRegistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramRegistered.set_target_from_instance(badSource) == False
        assert self.ramRegistered.targetId == 55

        source._componentName = 123
        assert self.ramRegistered.set_target_from_instance(source) == False

        self.ramRegistered.lock()
        assert self.ramRegistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramRegistered.set_target_from_component(source) == True
        assert self.ramRegistered.targetId == 55
        assert self.ramRegistered.targetClassUuid == source.uuid
        assert self.ramRegistered.targetClassName == source.className
        assert self.ramRegistered.targetClassId == 12
        assert self.ramRegistered.targetClassCode == 0x120
        assert self.ramRegistered.targetComponentName == source.componentName
        assert self.ramRegistered.targetComponentType == source.componentType
        assert self.ramRegistered.targetSystemId == source.systemId
        assert self.ramRegistered.targetFolderPath == ""
        assert self.ramRegistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramRegistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramRegistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramRegistered.set_target_from_component(badSource) == False
        assert self.ramRegistered.targetId == 55

        source._componentName = 123
        assert self.ramRegistered.set_target_from_component(source) == False

        self.ramRegistered.lock()
        assert self.ramRegistered.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramRegistered.update({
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
        assert self.ramRegistered.storageName == "new storage"
        assert self.ramRegistered.storageAction == "loaded"
        assert self.ramRegistered.targetFolderPath == "data/new"
        assert self.ramRegistered.targetFolderName == "new"
        assert self.ramRegistered.targetFolderSize == 200
        assert self.ramRegistered.targetFolderFileCount == 13
        assert self.ramRegistered.targetStockageTotalMemory == 2000
        assert self.ramRegistered.targetStockageAvailableMemory == 100
        assert self.ramRegistered.targetStockageUsagePercentage == 95.5
        assert self.ramRegistered.targetComponentName == "new component"
        assert self.ramRegistered.targetComponentType == "soundCard"
        assert self.ramRegistered.targetSystemId == 8
        assert self.ramRegistered.targetId == 43
        assert self.ramRegistered.targetClassUuid == "new-target-uuid"
        assert self.ramRegistered.targetClassName == "NewTarget"
        assert self.ramRegistered.targetClassId == 11
        assert self.ramRegistered.targetClassCode == 257
        assert self.ramRegistered.description == "updated"

        assert self.ramRegistered.update({"unknownKey": 1}) == False
        assert self.ramRegistered.update("not_a_dict") == False
        assert self.ramRegistered.update({"readOnly": True}) == True
        assert self.ramRegistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramRegistered.to_dict()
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
        assert data["checksum"] == self.ramRegistered.checksum
        assert "checksum" not in self.ramRegistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamRegistered(readOnly=False)
        assert target.from_dict(self.ramRegistered.to_dict()) == True
        assert target == self.ramRegistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramRegistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramRegistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramRegistered)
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
        assert self.ramRegistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramRegistered.uuid == "restored-uuid"
        assert self.ramRegistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramRegistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramRegistered.checksum
        assert self.ramRegistered.restore_identity({}) == False
        assert self.ramRegistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramRegistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramRegistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramRegistered.clone()
            assert clone.uuid != self.ramRegistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramRegistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamRegistered = self.build_ramRegistered(readOnly=True)
        assert lockedRamRegistered.unlock() == True
        assert lockedRamRegistered.instanceVersion == 2
        assert lockedRamRegistered.unlock() == False
        assert lockedRamRegistered.instanceVersion == 2
