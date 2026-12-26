"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageLoaded import *

class Test_systemStockageLoaded_u(unittest.TestCase):
    """
        testing class of the SystemStockageLoaded

            attribute:
                systemStockageLoaded: class to test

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

    def build_systemStockageLoaded(self, readOnly: bool = False):
        return SystemStockageLoaded(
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
            eventType="systemStockageLoaded",
            event="system stockage loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageLoaded",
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
            self.systemStockageLoaded = self.build_systemStockageLoaded()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageLoaded, SystemStockageLoaded)
        assert isinstance(self.systemStockageLoaded, SystemStockageStorageEvent)
        assert isinstance(self.systemStockageLoaded, SystemStockageEvent)
        assert isinstance(self.systemStockageLoaded, FolderLoaded)
        assert isinstance(self.systemStockageLoaded, FolderStorageEvent)
        assert isinstance(self.systemStockageLoaded, FolderEvent)
        assert isinstance(self.systemStockageLoaded, SystemComponentLoaded)
        assert isinstance(self.systemStockageLoaded, SystemComponentStorageEvent)
        assert isinstance(self.systemStockageLoaded, SystemComponentEvent)
        assert isinstance(self.systemStockageLoaded, ClassStorageEvent)
        assert isinstance(self.systemStockageLoaded, ClassEvent)
        assert isinstance(self.systemStockageLoaded, Event)
        assert isinstance(self.systemStockageLoaded, MainClass)
        assert isinstance(self.systemStockageLoaded, Exception)

        assert self.systemStockageLoaded.id == 1
        assert self.systemStockageLoaded.storageName == "test storage"
        assert self.systemStockageLoaded.storageAction == "saved"
        assert self.systemStockageLoaded.targetFolderPath == "data/disk"
        assert self.systemStockageLoaded.targetFolderName == "disk"
        assert self.systemStockageLoaded.targetFolderSize == 100
        assert self.systemStockageLoaded.targetFolderFileCount == 12
        assert self.systemStockageLoaded.targetStockageTotalMemory == 1000
        assert self.systemStockageLoaded.targetStockageAvailableMemory == 750
        assert self.systemStockageLoaded.targetStockageUsagePercentage == 25.0
        assert self.systemStockageLoaded.targetComponentName == "test component"
        assert self.systemStockageLoaded.targetComponentType == "graphicCard"
        assert self.systemStockageLoaded.targetSystemId == 7
        assert self.systemStockageLoaded.targetId == 42
        assert self.systemStockageLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageLoaded.targetClassName == "TestTarget"
        assert self.systemStockageLoaded.targetClassId == 10
        assert self.systemStockageLoaded.targetClassCode == 256
        assert self.systemStockageLoaded.eventType == "systemStockageLoaded"
        assert self.systemStockageLoaded.event == "system stockage loaded"
        assert self.systemStockageLoaded.classType == "SystemStockageLoaded"
        assert self.systemStockageLoaded.className == "SystemStockageLoaded"
        assert self.systemStockageLoaded.isConform == True

    def test_creation(self):
        defaultSystemStockageLoaded = SystemStockageLoaded()
        assert defaultSystemStockageLoaded.id == 0
        assert defaultSystemStockageLoaded.readOnly == True
        assert defaultSystemStockageLoaded.storageName == ""
        assert defaultSystemStockageLoaded.storageAction == "load"
        assert defaultSystemStockageLoaded.targetFolderPath == ""
        assert defaultSystemStockageLoaded.targetFolderName == ""
        assert defaultSystemStockageLoaded.targetFolderSize == -1
        assert defaultSystemStockageLoaded.targetFolderFileCount == -1
        assert defaultSystemStockageLoaded.targetStockageTotalMemory == -1
        assert defaultSystemStockageLoaded.targetStockageAvailableMemory == -1
        assert defaultSystemStockageLoaded.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageLoaded.targetComponentName == ""
        assert defaultSystemStockageLoaded.targetComponentType == ""
        assert defaultSystemStockageLoaded.targetSystemId == 0
        assert defaultSystemStockageLoaded.targetId == 0
        assert defaultSystemStockageLoaded.targetClassUuid == ""
        assert defaultSystemStockageLoaded.targetClassName == ""
        assert defaultSystemStockageLoaded.targetClassId == 0
        assert defaultSystemStockageLoaded.targetClassCode == 0
        assert defaultSystemStockageLoaded.eventType == "systemStockageStorageEvent"
        assert defaultSystemStockageLoaded.event == "system stockage loaded"
        assert defaultSystemStockageLoaded.eventCode == 0
        assert defaultSystemStockageLoaded.eventLevel == 0
        assert defaultSystemStockageLoaded.classType == "SystemStockageLoaded"
        assert defaultSystemStockageLoaded.className == "SystemStockageLoaded"
        assert defaultSystemStockageLoaded.isConform == True

        with self.assertRaises(SystemStockageLoaded):
            raise defaultSystemStockageLoaded
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultSystemStockageLoaded
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageLoaded
        with self.assertRaises(FolderLoaded):
            raise defaultSystemStockageLoaded
        with self.assertRaises(FolderStorageEvent):
            raise defaultSystemStockageLoaded
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageLoaded
        with self.assertRaises(SystemComponentLoaded):
            raise defaultSystemStockageLoaded
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemStockageLoaded
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageLoaded
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemStockageLoaded
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageLoaded
        with self.assertRaises(Event):
            raise defaultSystemStockageLoaded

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
                SystemStockageLoaded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageLoaded.to_dict()
        createdSystemStockageLoaded = SystemStockageLoaded.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageLoaded, SystemStockageLoaded)
        assert createdSystemStockageLoaded == self.systemStockageLoaded
        assert createdSystemStockageLoaded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageLoaded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageLoaded = SystemStockageLoaded.__init_from_json__(self.systemStockageLoaded.to_json())
        assert isinstance(createdSystemStockageLoaded, SystemStockageLoaded)
        assert createdSystemStockageLoaded == self.systemStockageLoaded

        with self.assertRaises(TypeError):
            SystemStockageLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageLoaded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageLoaded = SystemStockageLoaded.__init_from_bytes__(self.systemStockageLoaded.to_bytes())
        assert isinstance(createdSystemStockageLoaded, SystemStockageLoaded)
        assert createdSystemStockageLoaded == self.systemStockageLoaded

        with self.assertRaises(TypeError):
            SystemStockageLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageLoaded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageLoaded, attributeName, newValue)
            assert getattr(self.systemStockageLoaded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageLoaded, attributeName, badValue)
            assert getattr(self.systemStockageLoaded, attributeName) == newValue

            self.systemStockageLoaded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageLoaded, attributeName, newValue)
            self.systemStockageLoaded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageLoaded.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageLoaded, attributeName)
            setattr(self.systemStockageLoaded, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageLoaded, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageLoaded.check_attributes_conformity() == False
            assert self.systemStockageLoaded.isConform == False
            assert str(self.systemStockageLoaded) == NOT_CONFORM_TEXT

            setattr(self.systemStockageLoaded, f"_{attributeName}", value)
            assert getattr(self.systemStockageLoaded, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageLoaded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageLoaded.set_target_from_instance(source) == True
        assert self.systemStockageLoaded.targetId == 55
        assert self.systemStockageLoaded.targetClassUuid == source.uuid
        assert self.systemStockageLoaded.targetClassName == source.className
        assert self.systemStockageLoaded.targetClassId == 12
        assert self.systemStockageLoaded.targetClassCode == 0x120
        assert self.systemStockageLoaded.targetComponentName == source.componentName
        assert self.systemStockageLoaded.targetComponentType == source.componentType
        assert self.systemStockageLoaded.targetSystemId == source.systemId
        assert self.systemStockageLoaded.targetFolderPath == source.folderPath
        assert self.systemStockageLoaded.targetFolderName == source.folderName
        assert self.systemStockageLoaded.targetFolderSize == source.folderSize
        assert self.systemStockageLoaded.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLoaded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLoaded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLoaded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLoaded.set_target_from_instance(badSource) == False
        assert self.systemStockageLoaded.targetId == 55

        source._componentName = 123
        assert self.systemStockageLoaded.set_target_from_instance(source) == False

        self.systemStockageLoaded.lock()
        assert self.systemStockageLoaded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageLoaded.set_target_from_component(source) == True
        assert self.systemStockageLoaded.targetId == 55
        assert self.systemStockageLoaded.targetClassUuid == source.uuid
        assert self.systemStockageLoaded.targetClassName == source.className
        assert self.systemStockageLoaded.targetClassId == 12
        assert self.systemStockageLoaded.targetClassCode == 0x120
        assert self.systemStockageLoaded.targetComponentName == source.componentName
        assert self.systemStockageLoaded.targetComponentType == source.componentType
        assert self.systemStockageLoaded.targetSystemId == source.systemId
        assert self.systemStockageLoaded.targetFolderPath == source.folderPath
        assert self.systemStockageLoaded.targetFolderName == source.folderName
        assert self.systemStockageLoaded.targetFolderSize == source.folderSize
        assert self.systemStockageLoaded.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLoaded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLoaded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLoaded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLoaded.set_target_from_component(badSource) == False
        assert self.systemStockageLoaded.targetId == 55

        source._componentName = 123
        assert self.systemStockageLoaded.set_target_from_component(source) == False

        self.systemStockageLoaded.lock()
        assert self.systemStockageLoaded.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageLoaded.set_target_from_folder(source) == True
        assert self.systemStockageLoaded.targetId == 55
        assert self.systemStockageLoaded.targetClassUuid == source.uuid
        assert self.systemStockageLoaded.targetClassName == source.className
        assert self.systemStockageLoaded.targetClassId == 12
        assert self.systemStockageLoaded.targetClassCode == 0x120
        assert self.systemStockageLoaded.targetComponentName == source.componentName
        assert self.systemStockageLoaded.targetComponentType == source.componentType
        assert self.systemStockageLoaded.targetSystemId == source.systemId
        assert self.systemStockageLoaded.targetFolderPath == source.folderPath
        assert self.systemStockageLoaded.targetFolderName == source.folderName
        assert self.systemStockageLoaded.targetFolderSize == source.folderSize
        assert self.systemStockageLoaded.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageLoaded.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageLoaded.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageLoaded.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageLoaded.set_target_from_folder(badSource) == False
        assert self.systemStockageLoaded.targetId == 55

        source._componentName = 123
        assert self.systemStockageLoaded.set_target_from_folder(source) == False

        self.systemStockageLoaded.lock()
        assert self.systemStockageLoaded.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageLoaded.update({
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
        assert self.systemStockageLoaded.storageName == "new storage"
        assert self.systemStockageLoaded.storageAction == "loaded"
        assert self.systemStockageLoaded.targetFolderPath == "data/new"
        assert self.systemStockageLoaded.targetFolderName == "new"
        assert self.systemStockageLoaded.targetFolderSize == 200
        assert self.systemStockageLoaded.targetFolderFileCount == 13
        assert self.systemStockageLoaded.targetStockageTotalMemory == 2000
        assert self.systemStockageLoaded.targetStockageAvailableMemory == 100
        assert self.systemStockageLoaded.targetStockageUsagePercentage == 95.5
        assert self.systemStockageLoaded.targetComponentName == "new component"
        assert self.systemStockageLoaded.targetComponentType == "soundCard"
        assert self.systemStockageLoaded.targetSystemId == 8
        assert self.systemStockageLoaded.targetId == 43
        assert self.systemStockageLoaded.targetClassUuid == "new-target-uuid"
        assert self.systemStockageLoaded.targetClassName == "NewTarget"
        assert self.systemStockageLoaded.targetClassId == 11
        assert self.systemStockageLoaded.targetClassCode == 257
        assert self.systemStockageLoaded.description == "updated"

        assert self.systemStockageLoaded.update({"unknownKey": 1}) == False
        assert self.systemStockageLoaded.update("not_a_dict") == False
        assert self.systemStockageLoaded.update({"readOnly": True}) == True
        assert self.systemStockageLoaded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageLoaded.to_dict()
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
        assert data["checksum"] == self.systemStockageLoaded.checksum
        assert "checksum" not in self.systemStockageLoaded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageLoaded(readOnly=False)
        assert target.from_dict(self.systemStockageLoaded.to_dict()) == True
        assert target == self.systemStockageLoaded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageLoaded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageLoaded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageLoaded)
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
        assert self.systemStockageLoaded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageLoaded.uuid == "restored-uuid"
        assert self.systemStockageLoaded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageLoaded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageLoaded.checksum
        assert self.systemStockageLoaded.restore_identity({}) == False
        assert self.systemStockageLoaded.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageLoaded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageLoaded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageLoaded.clone()
            assert clone.uuid != self.systemStockageLoaded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageLoaded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageLoaded = self.build_systemStockageLoaded(readOnly=True)
        assert lockedSystemStockageLoaded.unlock() == True
        assert lockedSystemStockageLoaded.instanceVersion == 2
        assert lockedSystemStockageLoaded.unlock() == False
        assert lockedSystemStockageLoaded.instanceVersion == 2
