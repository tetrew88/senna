"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramStorageEvent import *

class Test_ramStorageEvent_u(unittest.TestCase):
    """
        testing class of the RamStorageEvent

            attribute:
                ramStorageEvent: class to test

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

    def build_ramStorageEvent(self, readOnly: bool = False):
        return RamStorageEvent(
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
            eventType="ramStorageEvent",
            event="ram storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamStorageEvent",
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
            self.ramStorageEvent = self.build_ramStorageEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramStorageEvent, RamStorageEvent)
        assert isinstance(self.ramStorageEvent, RamEvent)
        assert isinstance(self.ramStorageEvent, SystemStockageStorageEvent)
        assert isinstance(self.ramStorageEvent, SystemStockageEvent)
        assert isinstance(self.ramStorageEvent, FolderStorageEvent)
        assert isinstance(self.ramStorageEvent, FolderEvent)
        assert isinstance(self.ramStorageEvent, SystemComponentStorageEvent)
        assert isinstance(self.ramStorageEvent, SystemComponentEvent)
        assert isinstance(self.ramStorageEvent, ClassStorageEvent)
        assert isinstance(self.ramStorageEvent, ClassEvent)
        assert isinstance(self.ramStorageEvent, Event)
        assert isinstance(self.ramStorageEvent, MainClass)
        assert isinstance(self.ramStorageEvent, Exception)

        assert self.ramStorageEvent.id == 1
        assert self.ramStorageEvent.storageName == "test storage"
        assert self.ramStorageEvent.storageAction == "saved"
        assert self.ramStorageEvent.targetFolderPath == "data/disk"
        assert self.ramStorageEvent.targetFolderName == "disk"
        assert self.ramStorageEvent.targetFolderSize == 100
        assert self.ramStorageEvent.targetFolderFileCount == 12
        assert self.ramStorageEvent.targetStockageTotalMemory == 1000
        assert self.ramStorageEvent.targetStockageAvailableMemory == 750
        assert self.ramStorageEvent.targetStockageUsagePercentage == 25.0
        assert self.ramStorageEvent.targetComponentName == "test component"
        assert self.ramStorageEvent.targetComponentType == "graphicCard"
        assert self.ramStorageEvent.targetSystemId == 7
        assert self.ramStorageEvent.targetId == 42
        assert self.ramStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramStorageEvent.targetClassName == "TestTarget"
        assert self.ramStorageEvent.targetClassId == 10
        assert self.ramStorageEvent.targetClassCode == 256
        assert self.ramStorageEvent.eventType == "ramStorageEvent"
        assert self.ramStorageEvent.event == "ram storage event"
        assert self.ramStorageEvent.classType == "RamStorageEvent"
        assert self.ramStorageEvent.className == "RamStorageEvent"
        assert self.ramStorageEvent.isConform == True

    def test_creation(self):
        defaultRamStorageEvent = RamStorageEvent()
        assert defaultRamStorageEvent.id == 0
        assert defaultRamStorageEvent.readOnly == True
        assert defaultRamStorageEvent.storageName == ""
        assert defaultRamStorageEvent.storageAction == ""
        assert defaultRamStorageEvent.targetFolderPath == ""
        assert defaultRamStorageEvent.targetFolderName == ""
        assert defaultRamStorageEvent.targetFolderSize == -1
        assert defaultRamStorageEvent.targetFolderFileCount == -1
        assert defaultRamStorageEvent.targetStockageTotalMemory == -1
        assert defaultRamStorageEvent.targetStockageAvailableMemory == -1
        assert defaultRamStorageEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamStorageEvent.targetComponentName == ""
        assert defaultRamStorageEvent.targetComponentType == ""
        assert defaultRamStorageEvent.targetSystemId == 0
        assert defaultRamStorageEvent.targetId == 0
        assert defaultRamStorageEvent.targetClassUuid == ""
        assert defaultRamStorageEvent.targetClassName == ""
        assert defaultRamStorageEvent.targetClassId == 0
        assert defaultRamStorageEvent.targetClassCode == 0
        assert defaultRamStorageEvent.eventType == "ramStorageEvent"
        assert defaultRamStorageEvent.event == "ram storage event"
        assert defaultRamStorageEvent.eventCode == 0
        assert defaultRamStorageEvent.eventLevel == 0
        assert defaultRamStorageEvent.classType == "RamStorageEvent"
        assert defaultRamStorageEvent.className == "RamStorageEvent"
        assert defaultRamStorageEvent.isConform == True

        with self.assertRaises(RamStorageEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(RamEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(FolderStorageEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamStorageEvent
        with self.assertRaises(Event):
            raise defaultRamStorageEvent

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
                RamStorageEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramStorageEvent.to_dict()
        createdRamStorageEvent = RamStorageEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamStorageEvent, RamStorageEvent)
        assert createdRamStorageEvent == self.ramStorageEvent
        assert createdRamStorageEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamStorageEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamStorageEvent = RamStorageEvent.__init_from_json__(self.ramStorageEvent.to_json())
        assert isinstance(createdRamStorageEvent, RamStorageEvent)
        assert createdRamStorageEvent == self.ramStorageEvent

        with self.assertRaises(TypeError):
            RamStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamStorageEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamStorageEvent = RamStorageEvent.__init_from_bytes__(self.ramStorageEvent.to_bytes())
        assert isinstance(createdRamStorageEvent, RamStorageEvent)
        assert createdRamStorageEvent == self.ramStorageEvent

        with self.assertRaises(TypeError):
            RamStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamStorageEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramStorageEvent, attributeName, newValue)
            assert getattr(self.ramStorageEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramStorageEvent, attributeName, badValue)
            assert getattr(self.ramStorageEvent, attributeName) == newValue

            self.ramStorageEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramStorageEvent, attributeName, newValue)
            self.ramStorageEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramStorageEvent.check_attributes_conformity() == True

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
            value = getattr(self.ramStorageEvent, attributeName)
            setattr(self.ramStorageEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramStorageEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramStorageEvent.check_attributes_conformity() == False
            assert self.ramStorageEvent.isConform == False
            assert str(self.ramStorageEvent) == NOT_CONFORM_TEXT

            setattr(self.ramStorageEvent, f"_{attributeName}", value)
            assert getattr(self.ramStorageEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramStorageEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramStorageEvent.set_target_from_instance(source) == True
        assert self.ramStorageEvent.targetId == 55
        assert self.ramStorageEvent.targetClassUuid == source.uuid
        assert self.ramStorageEvent.targetClassName == source.className
        assert self.ramStorageEvent.targetClassId == 12
        assert self.ramStorageEvent.targetClassCode == 0x120
        assert self.ramStorageEvent.targetComponentName == source.componentName
        assert self.ramStorageEvent.targetComponentType == source.componentType
        assert self.ramStorageEvent.targetSystemId == source.systemId
        assert self.ramStorageEvent.targetFolderPath == ""
        assert self.ramStorageEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStorageEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStorageEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStorageEvent.set_target_from_instance(badSource) == False
        assert self.ramStorageEvent.targetId == 55

        source._componentName = 123
        assert self.ramStorageEvent.set_target_from_instance(source) == False

        self.ramStorageEvent.lock()
        assert self.ramStorageEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramStorageEvent.set_target_from_component(source) == True
        assert self.ramStorageEvent.targetId == 55
        assert self.ramStorageEvent.targetClassUuid == source.uuid
        assert self.ramStorageEvent.targetClassName == source.className
        assert self.ramStorageEvent.targetClassId == 12
        assert self.ramStorageEvent.targetClassCode == 0x120
        assert self.ramStorageEvent.targetComponentName == source.componentName
        assert self.ramStorageEvent.targetComponentType == source.componentType
        assert self.ramStorageEvent.targetSystemId == source.systemId
        assert self.ramStorageEvent.targetFolderPath == ""
        assert self.ramStorageEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStorageEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStorageEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStorageEvent.set_target_from_component(badSource) == False
        assert self.ramStorageEvent.targetId == 55

        source._componentName = 123
        assert self.ramStorageEvent.set_target_from_component(source) == False

        self.ramStorageEvent.lock()
        assert self.ramStorageEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramStorageEvent.update({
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
        assert self.ramStorageEvent.storageName == "new storage"
        assert self.ramStorageEvent.storageAction == "loaded"
        assert self.ramStorageEvent.targetFolderPath == "data/new"
        assert self.ramStorageEvent.targetFolderName == "new"
        assert self.ramStorageEvent.targetFolderSize == 200
        assert self.ramStorageEvent.targetFolderFileCount == 13
        assert self.ramStorageEvent.targetStockageTotalMemory == 2000
        assert self.ramStorageEvent.targetStockageAvailableMemory == 100
        assert self.ramStorageEvent.targetStockageUsagePercentage == 95.5
        assert self.ramStorageEvent.targetComponentName == "new component"
        assert self.ramStorageEvent.targetComponentType == "soundCard"
        assert self.ramStorageEvent.targetSystemId == 8
        assert self.ramStorageEvent.targetId == 43
        assert self.ramStorageEvent.targetClassUuid == "new-target-uuid"
        assert self.ramStorageEvent.targetClassName == "NewTarget"
        assert self.ramStorageEvent.targetClassId == 11
        assert self.ramStorageEvent.targetClassCode == 257
        assert self.ramStorageEvent.description == "updated"

        assert self.ramStorageEvent.update({"unknownKey": 1}) == False
        assert self.ramStorageEvent.update("not_a_dict") == False
        assert self.ramStorageEvent.update({"readOnly": True}) == True
        assert self.ramStorageEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramStorageEvent.to_dict()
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
        assert data["checksum"] == self.ramStorageEvent.checksum
        assert "checksum" not in self.ramStorageEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamStorageEvent(readOnly=False)
        assert target.from_dict(self.ramStorageEvent.to_dict()) == True
        assert target == self.ramStorageEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramStorageEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramStorageEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramStorageEvent)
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
        assert self.ramStorageEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramStorageEvent.uuid == "restored-uuid"
        assert self.ramStorageEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramStorageEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramStorageEvent.checksum
        assert self.ramStorageEvent.restore_identity({}) == False
        assert self.ramStorageEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramStorageEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramStorageEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramStorageEvent.clone()
            assert clone.uuid != self.ramStorageEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramStorageEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamStorageEvent = self.build_ramStorageEvent(readOnly=True)
        assert lockedRamStorageEvent.unlock() == True
        assert lockedRamStorageEvent.instanceVersion == 2
        assert lockedRamStorageEvent.unlock() == False
        assert lockedRamStorageEvent.instanceVersion == 2
