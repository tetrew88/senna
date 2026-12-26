"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageUnregistered import *

class Test_systemStockageUnregistered_u(unittest.TestCase):
    """
        testing class of the SystemStockageUnregistered

            attribute:
                systemStockageUnregistered: class to test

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
                set_target_from_folder
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemStockageUnregistered(self, readOnly: bool = False):
        return SystemStockageUnregistered(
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
            eventType="systemStockageUnregistered",
            event="system stockage unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageUnregistered",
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
            self.systemStockageUnregistered = self.build_systemStockageUnregistered()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageUnregistered, SystemStockageUnregistered)
        assert isinstance(self.systemStockageUnregistered, SystemStockageStorageEvent)
        assert isinstance(self.systemStockageUnregistered, SystemStockageEvent)
        assert isinstance(self.systemStockageUnregistered, FolderUnregistered)
        assert isinstance(self.systemStockageUnregistered, FolderStorageEvent)
        assert isinstance(self.systemStockageUnregistered, FolderEvent)
        assert isinstance(self.systemStockageUnregistered, SystemComponentUnregistered)
        assert isinstance(self.systemStockageUnregistered, SystemComponentStorageEvent)
        assert isinstance(self.systemStockageUnregistered, SystemComponentEvent)
        assert isinstance(self.systemStockageUnregistered, ClassStorageEvent)
        assert isinstance(self.systemStockageUnregistered, ClassEvent)
        assert isinstance(self.systemStockageUnregistered, Event)
        assert isinstance(self.systemStockageUnregistered, MainClass)
        assert isinstance(self.systemStockageUnregistered, Exception)

        assert self.systemStockageUnregistered.id == 1
        assert self.systemStockageUnregistered.storageName == "test storage"
        assert self.systemStockageUnregistered.storageAction == "saved"
        assert self.systemStockageUnregistered.targetFolderPath == "data/disk"
        assert self.systemStockageUnregistered.targetFolderName == "disk"
        assert self.systemStockageUnregistered.targetFolderSize == 100
        assert self.systemStockageUnregistered.targetFolderFileCount == 12
        assert self.systemStockageUnregistered.targetStockageTotalMemory == 1000
        assert self.systemStockageUnregistered.targetStockageAvailableMemory == 750
        assert self.systemStockageUnregistered.targetStockageUsagePercentage == 25.0
        assert self.systemStockageUnregistered.targetComponentName == "test component"
        assert self.systemStockageUnregistered.targetComponentType == "graphicCard"
        assert self.systemStockageUnregistered.targetSystemId == 7
        assert self.systemStockageUnregistered.targetId == 42
        assert self.systemStockageUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageUnregistered.targetClassName == "TestTarget"
        assert self.systemStockageUnregistered.targetClassId == 10
        assert self.systemStockageUnregistered.targetClassCode == 256
        assert self.systemStockageUnregistered.eventType == "systemStockageUnregistered"
        assert self.systemStockageUnregistered.event == "system stockage unregistered"
        assert self.systemStockageUnregistered.classType == "SystemStockageUnregistered"
        assert self.systemStockageUnregistered.className == "SystemStockageUnregistered"
        assert self.systemStockageUnregistered.isConform == True

    def test_creation(self):
        defaultSystemStockageUnregistered = SystemStockageUnregistered()
        assert defaultSystemStockageUnregistered.id == 0
        assert defaultSystemStockageUnregistered.readOnly == True
        assert defaultSystemStockageUnregistered.storageName == ""
        assert defaultSystemStockageUnregistered.storageAction == "unregister"
        assert defaultSystemStockageUnregistered.targetFolderPath == ""
        assert defaultSystemStockageUnregistered.targetFolderName == ""
        assert defaultSystemStockageUnregistered.targetFolderSize == -1
        assert defaultSystemStockageUnregistered.targetFolderFileCount == -1
        assert defaultSystemStockageUnregistered.targetStockageTotalMemory == -1
        assert defaultSystemStockageUnregistered.targetStockageAvailableMemory == -1
        assert defaultSystemStockageUnregistered.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageUnregistered.targetComponentName == ""
        assert defaultSystemStockageUnregistered.targetComponentType == ""
        assert defaultSystemStockageUnregistered.targetSystemId == 0
        assert defaultSystemStockageUnregistered.targetId == 0
        assert defaultSystemStockageUnregistered.targetClassUuid == ""
        assert defaultSystemStockageUnregistered.targetClassName == ""
        assert defaultSystemStockageUnregistered.targetClassId == 0
        assert defaultSystemStockageUnregistered.targetClassCode == 0
        assert defaultSystemStockageUnregistered.eventType == "systemStockageStorageEvent"
        assert defaultSystemStockageUnregistered.event == "system stockage unregistered"
        assert defaultSystemStockageUnregistered.eventCode == 0
        assert defaultSystemStockageUnregistered.eventLevel == 0
        assert defaultSystemStockageUnregistered.classType == "SystemStockageUnregistered"
        assert defaultSystemStockageUnregistered.className == "SystemStockageUnregistered"
        assert defaultSystemStockageUnregistered.isConform == True

        with self.assertRaises(SystemStockageUnregistered):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(FolderUnregistered):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(FolderStorageEvent):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(SystemComponentUnregistered):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageUnregistered
        with self.assertRaises(Event):
            raise defaultSystemStockageUnregistered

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
                SystemStockageUnregistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageUnregistered.to_dict()
        createdSystemStockageUnregistered = SystemStockageUnregistered.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageUnregistered, SystemStockageUnregistered)
        assert createdSystemStockageUnregistered == self.systemStockageUnregistered
        assert createdSystemStockageUnregistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnregistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageUnregistered = SystemStockageUnregistered.__init_from_json__(self.systemStockageUnregistered.to_json())
        assert isinstance(createdSystemStockageUnregistered, SystemStockageUnregistered)
        assert createdSystemStockageUnregistered == self.systemStockageUnregistered

        with self.assertRaises(TypeError):
            SystemStockageUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnregistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageUnregistered = SystemStockageUnregistered.__init_from_bytes__(self.systemStockageUnregistered.to_bytes())
        assert isinstance(createdSystemStockageUnregistered, SystemStockageUnregistered)
        assert createdSystemStockageUnregistered == self.systemStockageUnregistered

        with self.assertRaises(TypeError):
            SystemStockageUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageUnregistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageUnregistered, attributeName, newValue)
            assert getattr(self.systemStockageUnregistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageUnregistered, attributeName, badValue)
            assert getattr(self.systemStockageUnregistered, attributeName) == newValue

            self.systemStockageUnregistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageUnregistered, attributeName, newValue)
            self.systemStockageUnregistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageUnregistered.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageUnregistered, attributeName)
            setattr(self.systemStockageUnregistered, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageUnregistered, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageUnregistered.check_attributes_conformity() == False
            assert self.systemStockageUnregistered.isConform == False
            assert str(self.systemStockageUnregistered) == NOT_CONFORM_TEXT

            setattr(self.systemStockageUnregistered, f"_{attributeName}", value)
            assert getattr(self.systemStockageUnregistered, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageUnregistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageUnregistered.set_target_from_instance(source) == True
        assert self.systemStockageUnregistered.targetId == 55
        assert self.systemStockageUnregistered.targetClassUuid == source.uuid
        assert self.systemStockageUnregistered.targetClassName == source.className
        assert self.systemStockageUnregistered.targetClassId == 12
        assert self.systemStockageUnregistered.targetClassCode == 0x120
        assert self.systemStockageUnregistered.targetComponentName == source.componentName
        assert self.systemStockageUnregistered.targetComponentType == source.componentType
        assert self.systemStockageUnregistered.targetSystemId == source.systemId
        assert self.systemStockageUnregistered.targetFolderPath == source.folderPath
        assert self.systemStockageUnregistered.targetFolderName == source.folderName
        assert self.systemStockageUnregistered.targetFolderSize == source.folderSize
        assert self.systemStockageUnregistered.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnregistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnregistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnregistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnregistered.set_target_from_instance(badSource) == False
        assert self.systemStockageUnregistered.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnregistered.set_target_from_instance(source) == False

        self.systemStockageUnregistered.lock()
        assert self.systemStockageUnregistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageUnregistered.set_target_from_component(source) == True
        assert self.systemStockageUnregistered.targetId == 55
        assert self.systemStockageUnregistered.targetClassUuid == source.uuid
        assert self.systemStockageUnregistered.targetClassName == source.className
        assert self.systemStockageUnregistered.targetClassId == 12
        assert self.systemStockageUnregistered.targetClassCode == 0x120
        assert self.systemStockageUnregistered.targetComponentName == source.componentName
        assert self.systemStockageUnregistered.targetComponentType == source.componentType
        assert self.systemStockageUnregistered.targetSystemId == source.systemId
        assert self.systemStockageUnregistered.targetFolderPath == source.folderPath
        assert self.systemStockageUnregistered.targetFolderName == source.folderName
        assert self.systemStockageUnregistered.targetFolderSize == source.folderSize
        assert self.systemStockageUnregistered.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnregistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnregistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnregistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnregistered.set_target_from_component(badSource) == False
        assert self.systemStockageUnregistered.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnregistered.set_target_from_component(source) == False

        self.systemStockageUnregistered.lock()
        assert self.systemStockageUnregistered.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageUnregistered.set_target_from_folder(source) == True
        assert self.systemStockageUnregistered.targetId == 55
        assert self.systemStockageUnregistered.targetClassUuid == source.uuid
        assert self.systemStockageUnregistered.targetClassName == source.className
        assert self.systemStockageUnregistered.targetClassId == 12
        assert self.systemStockageUnregistered.targetClassCode == 0x120
        assert self.systemStockageUnregistered.targetComponentName == source.componentName
        assert self.systemStockageUnregistered.targetComponentType == source.componentType
        assert self.systemStockageUnregistered.targetSystemId == source.systemId
        assert self.systemStockageUnregistered.targetFolderPath == source.folderPath
        assert self.systemStockageUnregistered.targetFolderName == source.folderName
        assert self.systemStockageUnregistered.targetFolderSize == source.folderSize
        assert self.systemStockageUnregistered.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageUnregistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageUnregistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageUnregistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageUnregistered.set_target_from_folder(badSource) == False
        assert self.systemStockageUnregistered.targetId == 55

        source._componentName = 123
        assert self.systemStockageUnregistered.set_target_from_folder(source) == False

        self.systemStockageUnregistered.lock()
        assert self.systemStockageUnregistered.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageUnregistered.update({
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
        assert self.systemStockageUnregistered.storageName == "new storage"
        assert self.systemStockageUnregistered.storageAction == "loaded"
        assert self.systemStockageUnregistered.targetFolderPath == "data/new"
        assert self.systemStockageUnregistered.targetFolderName == "new"
        assert self.systemStockageUnregistered.targetFolderSize == 200
        assert self.systemStockageUnregistered.targetFolderFileCount == 13
        assert self.systemStockageUnregistered.targetStockageTotalMemory == 2000
        assert self.systemStockageUnregistered.targetStockageAvailableMemory == 100
        assert self.systemStockageUnregistered.targetStockageUsagePercentage == 95.5
        assert self.systemStockageUnregistered.targetComponentName == "new component"
        assert self.systemStockageUnregistered.targetComponentType == "soundCard"
        assert self.systemStockageUnregistered.targetSystemId == 8
        assert self.systemStockageUnregistered.targetId == 43
        assert self.systemStockageUnregistered.targetClassUuid == "new-target-uuid"
        assert self.systemStockageUnregistered.targetClassName == "NewTarget"
        assert self.systemStockageUnregistered.targetClassId == 11
        assert self.systemStockageUnregistered.targetClassCode == 257
        assert self.systemStockageUnregistered.description == "updated"

        assert self.systemStockageUnregistered.update({"unknownKey": 1}) == False
        assert self.systemStockageUnregistered.update("not_a_dict") == False
        assert self.systemStockageUnregistered.update({"readOnly": True}) == True
        assert self.systemStockageUnregistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageUnregistered.to_dict()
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
        assert data["checksum"] == self.systemStockageUnregistered.checksum
        assert "checksum" not in self.systemStockageUnregistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageUnregistered(readOnly=False)
        assert target.from_dict(self.systemStockageUnregistered.to_dict()) == True
        assert target == self.systemStockageUnregistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageUnregistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageUnregistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageUnregistered)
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
        assert self.systemStockageUnregistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageUnregistered.uuid == "restored-uuid"
        assert self.systemStockageUnregistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageUnregistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageUnregistered.checksum
        assert self.systemStockageUnregistered.restore_identity({}) == False
        assert self.systemStockageUnregistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageUnregistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageUnregistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageUnregistered.clone()
            assert clone.uuid != self.systemStockageUnregistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageUnregistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageUnregistered = self.build_systemStockageUnregistered(readOnly=True)
        assert lockedSystemStockageUnregistered.unlock() == True
        assert lockedSystemStockageUnregistered.instanceVersion == 2
        assert lockedSystemStockageUnregistered.unlock() == False
        assert lockedSystemStockageUnregistered.instanceVersion == 2
