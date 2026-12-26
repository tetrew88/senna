"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageSaved import *

class Test_systemStockageSaved_u(unittest.TestCase):
    """
        testing class of the SystemStockageSaved

            attribute:
                systemStockageSaved: class to test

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

    def build_systemStockageSaved(self, readOnly: bool = False):
        return SystemStockageSaved(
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
            eventType="systemStockageSaved",
            event="system stockage saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageSaved",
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
            self.systemStockageSaved = self.build_systemStockageSaved()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageSaved, SystemStockageSaved)
        assert isinstance(self.systemStockageSaved, SystemStockageStorageEvent)
        assert isinstance(self.systemStockageSaved, SystemStockageEvent)
        assert isinstance(self.systemStockageSaved, FolderSaved)
        assert isinstance(self.systemStockageSaved, FolderStorageEvent)
        assert isinstance(self.systemStockageSaved, FolderEvent)
        assert isinstance(self.systemStockageSaved, SystemComponentSaved)
        assert isinstance(self.systemStockageSaved, SystemComponentStorageEvent)
        assert isinstance(self.systemStockageSaved, SystemComponentEvent)
        assert isinstance(self.systemStockageSaved, ClassStorageEvent)
        assert isinstance(self.systemStockageSaved, ClassEvent)
        assert isinstance(self.systemStockageSaved, Event)
        assert isinstance(self.systemStockageSaved, MainClass)
        assert isinstance(self.systemStockageSaved, Exception)

        assert self.systemStockageSaved.id == 1
        assert self.systemStockageSaved.storageName == "test storage"
        assert self.systemStockageSaved.storageAction == "saved"
        assert self.systemStockageSaved.targetFolderPath == "data/disk"
        assert self.systemStockageSaved.targetFolderName == "disk"
        assert self.systemStockageSaved.targetFolderSize == 100
        assert self.systemStockageSaved.targetFolderFileCount == 12
        assert self.systemStockageSaved.targetStockageTotalMemory == 1000
        assert self.systemStockageSaved.targetStockageAvailableMemory == 750
        assert self.systemStockageSaved.targetStockageUsagePercentage == 25.0
        assert self.systemStockageSaved.targetComponentName == "test component"
        assert self.systemStockageSaved.targetComponentType == "graphicCard"
        assert self.systemStockageSaved.targetSystemId == 7
        assert self.systemStockageSaved.targetId == 42
        assert self.systemStockageSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageSaved.targetClassName == "TestTarget"
        assert self.systemStockageSaved.targetClassId == 10
        assert self.systemStockageSaved.targetClassCode == 256
        assert self.systemStockageSaved.eventType == "systemStockageSaved"
        assert self.systemStockageSaved.event == "system stockage saved"
        assert self.systemStockageSaved.classType == "SystemStockageSaved"
        assert self.systemStockageSaved.className == "SystemStockageSaved"
        assert self.systemStockageSaved.isConform == True

    def test_creation(self):
        defaultSystemStockageSaved = SystemStockageSaved()
        assert defaultSystemStockageSaved.id == 0
        assert defaultSystemStockageSaved.readOnly == True
        assert defaultSystemStockageSaved.storageName == ""
        assert defaultSystemStockageSaved.storageAction == "save"
        assert defaultSystemStockageSaved.targetFolderPath == ""
        assert defaultSystemStockageSaved.targetFolderName == ""
        assert defaultSystemStockageSaved.targetFolderSize == -1
        assert defaultSystemStockageSaved.targetFolderFileCount == -1
        assert defaultSystemStockageSaved.targetStockageTotalMemory == -1
        assert defaultSystemStockageSaved.targetStockageAvailableMemory == -1
        assert defaultSystemStockageSaved.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageSaved.targetComponentName == ""
        assert defaultSystemStockageSaved.targetComponentType == ""
        assert defaultSystemStockageSaved.targetSystemId == 0
        assert defaultSystemStockageSaved.targetId == 0
        assert defaultSystemStockageSaved.targetClassUuid == ""
        assert defaultSystemStockageSaved.targetClassName == ""
        assert defaultSystemStockageSaved.targetClassId == 0
        assert defaultSystemStockageSaved.targetClassCode == 0
        assert defaultSystemStockageSaved.eventType == "systemStockageStorageEvent"
        assert defaultSystemStockageSaved.event == "system stockage saved"
        assert defaultSystemStockageSaved.eventCode == 0
        assert defaultSystemStockageSaved.eventLevel == 0
        assert defaultSystemStockageSaved.classType == "SystemStockageSaved"
        assert defaultSystemStockageSaved.className == "SystemStockageSaved"
        assert defaultSystemStockageSaved.isConform == True

        with self.assertRaises(SystemStockageSaved):
            raise defaultSystemStockageSaved
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultSystemStockageSaved
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageSaved
        with self.assertRaises(FolderSaved):
            raise defaultSystemStockageSaved
        with self.assertRaises(FolderStorageEvent):
            raise defaultSystemStockageSaved
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageSaved
        with self.assertRaises(SystemComponentSaved):
            raise defaultSystemStockageSaved
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemStockageSaved
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageSaved
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemStockageSaved
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageSaved
        with self.assertRaises(Event):
            raise defaultSystemStockageSaved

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
                SystemStockageSaved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageSaved.to_dict()
        createdSystemStockageSaved = SystemStockageSaved.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageSaved, SystemStockageSaved)
        assert createdSystemStockageSaved == self.systemStockageSaved
        assert createdSystemStockageSaved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageSaved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageSaved = SystemStockageSaved.__init_from_json__(self.systemStockageSaved.to_json())
        assert isinstance(createdSystemStockageSaved, SystemStockageSaved)
        assert createdSystemStockageSaved == self.systemStockageSaved

        with self.assertRaises(TypeError):
            SystemStockageSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageSaved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageSaved = SystemStockageSaved.__init_from_bytes__(self.systemStockageSaved.to_bytes())
        assert isinstance(createdSystemStockageSaved, SystemStockageSaved)
        assert createdSystemStockageSaved == self.systemStockageSaved

        with self.assertRaises(TypeError):
            SystemStockageSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageSaved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageSaved, attributeName, newValue)
            assert getattr(self.systemStockageSaved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageSaved, attributeName, badValue)
            assert getattr(self.systemStockageSaved, attributeName) == newValue

            self.systemStockageSaved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageSaved, attributeName, newValue)
            self.systemStockageSaved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageSaved.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageSaved, attributeName)
            setattr(self.systemStockageSaved, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageSaved, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageSaved.check_attributes_conformity() == False
            assert self.systemStockageSaved.isConform == False
            assert str(self.systemStockageSaved) == NOT_CONFORM_TEXT

            setattr(self.systemStockageSaved, f"_{attributeName}", value)
            assert getattr(self.systemStockageSaved, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageSaved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageSaved.set_target_from_instance(source) == True
        assert self.systemStockageSaved.targetId == 55
        assert self.systemStockageSaved.targetClassUuid == source.uuid
        assert self.systemStockageSaved.targetClassName == source.className
        assert self.systemStockageSaved.targetClassId == 12
        assert self.systemStockageSaved.targetClassCode == 0x120
        assert self.systemStockageSaved.targetComponentName == source.componentName
        assert self.systemStockageSaved.targetComponentType == source.componentType
        assert self.systemStockageSaved.targetSystemId == source.systemId
        assert self.systemStockageSaved.targetFolderPath == source.folderPath
        assert self.systemStockageSaved.targetFolderName == source.folderName
        assert self.systemStockageSaved.targetFolderSize == source.folderSize
        assert self.systemStockageSaved.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSaved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSaved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSaved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSaved.set_target_from_instance(badSource) == False
        assert self.systemStockageSaved.targetId == 55

        source._componentName = 123
        assert self.systemStockageSaved.set_target_from_instance(source) == False

        self.systemStockageSaved.lock()
        assert self.systemStockageSaved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageSaved.set_target_from_component(source) == True
        assert self.systemStockageSaved.targetId == 55
        assert self.systemStockageSaved.targetClassUuid == source.uuid
        assert self.systemStockageSaved.targetClassName == source.className
        assert self.systemStockageSaved.targetClassId == 12
        assert self.systemStockageSaved.targetClassCode == 0x120
        assert self.systemStockageSaved.targetComponentName == source.componentName
        assert self.systemStockageSaved.targetComponentType == source.componentType
        assert self.systemStockageSaved.targetSystemId == source.systemId
        assert self.systemStockageSaved.targetFolderPath == source.folderPath
        assert self.systemStockageSaved.targetFolderName == source.folderName
        assert self.systemStockageSaved.targetFolderSize == source.folderSize
        assert self.systemStockageSaved.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSaved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSaved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSaved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSaved.set_target_from_component(badSource) == False
        assert self.systemStockageSaved.targetId == 55

        source._componentName = 123
        assert self.systemStockageSaved.set_target_from_component(source) == False

        self.systemStockageSaved.lock()
        assert self.systemStockageSaved.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageSaved.set_target_from_folder(source) == True
        assert self.systemStockageSaved.targetId == 55
        assert self.systemStockageSaved.targetClassUuid == source.uuid
        assert self.systemStockageSaved.targetClassName == source.className
        assert self.systemStockageSaved.targetClassId == 12
        assert self.systemStockageSaved.targetClassCode == 0x120
        assert self.systemStockageSaved.targetComponentName == source.componentName
        assert self.systemStockageSaved.targetComponentType == source.componentType
        assert self.systemStockageSaved.targetSystemId == source.systemId
        assert self.systemStockageSaved.targetFolderPath == source.folderPath
        assert self.systemStockageSaved.targetFolderName == source.folderName
        assert self.systemStockageSaved.targetFolderSize == source.folderSize
        assert self.systemStockageSaved.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageSaved.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageSaved.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageSaved.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageSaved.set_target_from_folder(badSource) == False
        assert self.systemStockageSaved.targetId == 55

        source._componentName = 123
        assert self.systemStockageSaved.set_target_from_folder(source) == False

        self.systemStockageSaved.lock()
        assert self.systemStockageSaved.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageSaved.update({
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
        assert self.systemStockageSaved.storageName == "new storage"
        assert self.systemStockageSaved.storageAction == "loaded"
        assert self.systemStockageSaved.targetFolderPath == "data/new"
        assert self.systemStockageSaved.targetFolderName == "new"
        assert self.systemStockageSaved.targetFolderSize == 200
        assert self.systemStockageSaved.targetFolderFileCount == 13
        assert self.systemStockageSaved.targetStockageTotalMemory == 2000
        assert self.systemStockageSaved.targetStockageAvailableMemory == 100
        assert self.systemStockageSaved.targetStockageUsagePercentage == 95.5
        assert self.systemStockageSaved.targetComponentName == "new component"
        assert self.systemStockageSaved.targetComponentType == "soundCard"
        assert self.systemStockageSaved.targetSystemId == 8
        assert self.systemStockageSaved.targetId == 43
        assert self.systemStockageSaved.targetClassUuid == "new-target-uuid"
        assert self.systemStockageSaved.targetClassName == "NewTarget"
        assert self.systemStockageSaved.targetClassId == 11
        assert self.systemStockageSaved.targetClassCode == 257
        assert self.systemStockageSaved.description == "updated"

        assert self.systemStockageSaved.update({"unknownKey": 1}) == False
        assert self.systemStockageSaved.update("not_a_dict") == False
        assert self.systemStockageSaved.update({"readOnly": True}) == True
        assert self.systemStockageSaved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageSaved.to_dict()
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
        assert data["checksum"] == self.systemStockageSaved.checksum
        assert "checksum" not in self.systemStockageSaved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageSaved(readOnly=False)
        assert target.from_dict(self.systemStockageSaved.to_dict()) == True
        assert target == self.systemStockageSaved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageSaved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageSaved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageSaved)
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
        assert self.systemStockageSaved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageSaved.uuid == "restored-uuid"
        assert self.systemStockageSaved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageSaved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageSaved.checksum
        assert self.systemStockageSaved.restore_identity({}) == False
        assert self.systemStockageSaved.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageSaved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageSaved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageSaved.clone()
            assert clone.uuid != self.systemStockageSaved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageSaved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageSaved = self.build_systemStockageSaved(readOnly=True)
        assert lockedSystemStockageSaved.unlock() == True
        assert lockedSystemStockageSaved.instanceVersion == 2
        assert lockedSystemStockageSaved.unlock() == False
        assert lockedSystemStockageSaved.instanceVersion == 2
