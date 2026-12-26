"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStorageEvents.systemStockageRegistered import *

class Test_systemStockageRegistered_u(unittest.TestCase):
    """
        testing class of the SystemStockageRegistered

            attribute:
                systemStockageRegistered: class to test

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

    def build_systemStockageRegistered(self, readOnly: bool = False):
        return SystemStockageRegistered(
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
            eventType="systemStockageRegistered",
            event="system stockage registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageRegistered",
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
            self.systemStockageRegistered = self.build_systemStockageRegistered()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageRegistered, SystemStockageRegistered)
        assert isinstance(self.systemStockageRegistered, SystemStockageStorageEvent)
        assert isinstance(self.systemStockageRegistered, SystemStockageEvent)
        assert isinstance(self.systemStockageRegistered, FolderRegistered)
        assert isinstance(self.systemStockageRegistered, FolderStorageEvent)
        assert isinstance(self.systemStockageRegistered, FolderEvent)
        assert isinstance(self.systemStockageRegistered, SystemComponentRegistered)
        assert isinstance(self.systemStockageRegistered, SystemComponentStorageEvent)
        assert isinstance(self.systemStockageRegistered, SystemComponentEvent)
        assert isinstance(self.systemStockageRegistered, ClassStorageEvent)
        assert isinstance(self.systemStockageRegistered, ClassEvent)
        assert isinstance(self.systemStockageRegistered, Event)
        assert isinstance(self.systemStockageRegistered, MainClass)
        assert isinstance(self.systemStockageRegistered, Exception)

        assert self.systemStockageRegistered.id == 1
        assert self.systemStockageRegistered.storageName == "test storage"
        assert self.systemStockageRegistered.storageAction == "saved"
        assert self.systemStockageRegistered.targetFolderPath == "data/disk"
        assert self.systemStockageRegistered.targetFolderName == "disk"
        assert self.systemStockageRegistered.targetFolderSize == 100
        assert self.systemStockageRegistered.targetFolderFileCount == 12
        assert self.systemStockageRegistered.targetStockageTotalMemory == 1000
        assert self.systemStockageRegistered.targetStockageAvailableMemory == 750
        assert self.systemStockageRegistered.targetStockageUsagePercentage == 25.0
        assert self.systemStockageRegistered.targetComponentName == "test component"
        assert self.systemStockageRegistered.targetComponentType == "graphicCard"
        assert self.systemStockageRegistered.targetSystemId == 7
        assert self.systemStockageRegistered.targetId == 42
        assert self.systemStockageRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageRegistered.targetClassName == "TestTarget"
        assert self.systemStockageRegistered.targetClassId == 10
        assert self.systemStockageRegistered.targetClassCode == 256
        assert self.systemStockageRegistered.eventType == "systemStockageRegistered"
        assert self.systemStockageRegistered.event == "system stockage registered"
        assert self.systemStockageRegistered.classType == "SystemStockageRegistered"
        assert self.systemStockageRegistered.className == "SystemStockageRegistered"
        assert self.systemStockageRegistered.isConform == True

    def test_creation(self):
        defaultSystemStockageRegistered = SystemStockageRegistered()
        assert defaultSystemStockageRegistered.id == 0
        assert defaultSystemStockageRegistered.readOnly == True
        assert defaultSystemStockageRegistered.storageName == ""
        assert defaultSystemStockageRegistered.storageAction == "register"
        assert defaultSystemStockageRegistered.targetFolderPath == ""
        assert defaultSystemStockageRegistered.targetFolderName == ""
        assert defaultSystemStockageRegistered.targetFolderSize == -1
        assert defaultSystemStockageRegistered.targetFolderFileCount == -1
        assert defaultSystemStockageRegistered.targetStockageTotalMemory == -1
        assert defaultSystemStockageRegistered.targetStockageAvailableMemory == -1
        assert defaultSystemStockageRegistered.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageRegistered.targetComponentName == ""
        assert defaultSystemStockageRegistered.targetComponentType == ""
        assert defaultSystemStockageRegistered.targetSystemId == 0
        assert defaultSystemStockageRegistered.targetId == 0
        assert defaultSystemStockageRegistered.targetClassUuid == ""
        assert defaultSystemStockageRegistered.targetClassName == ""
        assert defaultSystemStockageRegistered.targetClassId == 0
        assert defaultSystemStockageRegistered.targetClassCode == 0
        assert defaultSystemStockageRegistered.eventType == "systemStockageStorageEvent"
        assert defaultSystemStockageRegistered.event == "system stockage registered"
        assert defaultSystemStockageRegistered.eventCode == 0
        assert defaultSystemStockageRegistered.eventLevel == 0
        assert defaultSystemStockageRegistered.classType == "SystemStockageRegistered"
        assert defaultSystemStockageRegistered.className == "SystemStockageRegistered"
        assert defaultSystemStockageRegistered.isConform == True

        with self.assertRaises(SystemStockageRegistered):
            raise defaultSystemStockageRegistered
        with self.assertRaises(SystemStockageStorageEvent):
            raise defaultSystemStockageRegistered
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageRegistered
        with self.assertRaises(FolderRegistered):
            raise defaultSystemStockageRegistered
        with self.assertRaises(FolderStorageEvent):
            raise defaultSystemStockageRegistered
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageRegistered
        with self.assertRaises(SystemComponentRegistered):
            raise defaultSystemStockageRegistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultSystemStockageRegistered
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageRegistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemStockageRegistered
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageRegistered
        with self.assertRaises(Event):
            raise defaultSystemStockageRegistered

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
                SystemStockageRegistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageRegistered.to_dict()
        createdSystemStockageRegistered = SystemStockageRegistered.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageRegistered, SystemStockageRegistered)
        assert createdSystemStockageRegistered == self.systemStockageRegistered
        assert createdSystemStockageRegistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageRegistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageRegistered = SystemStockageRegistered.__init_from_json__(self.systemStockageRegistered.to_json())
        assert isinstance(createdSystemStockageRegistered, SystemStockageRegistered)
        assert createdSystemStockageRegistered == self.systemStockageRegistered

        with self.assertRaises(TypeError):
            SystemStockageRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageRegistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageRegistered = SystemStockageRegistered.__init_from_bytes__(self.systemStockageRegistered.to_bytes())
        assert isinstance(createdSystemStockageRegistered, SystemStockageRegistered)
        assert createdSystemStockageRegistered == self.systemStockageRegistered

        with self.assertRaises(TypeError):
            SystemStockageRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageRegistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockageRegistered, attributeName, newValue)
            assert getattr(self.systemStockageRegistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageRegistered, attributeName, badValue)
            assert getattr(self.systemStockageRegistered, attributeName) == newValue

            self.systemStockageRegistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageRegistered, attributeName, newValue)
            self.systemStockageRegistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageRegistered.check_attributes_conformity() == True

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
            value = getattr(self.systemStockageRegistered, attributeName)
            setattr(self.systemStockageRegistered, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageRegistered, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageRegistered.check_attributes_conformity() == False
            assert self.systemStockageRegistered.isConform == False
            assert str(self.systemStockageRegistered) == NOT_CONFORM_TEXT

            setattr(self.systemStockageRegistered, f"_{attributeName}", value)
            assert getattr(self.systemStockageRegistered, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageRegistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageRegistered.set_target_from_instance(source) == True
        assert self.systemStockageRegistered.targetId == 55
        assert self.systemStockageRegistered.targetClassUuid == source.uuid
        assert self.systemStockageRegistered.targetClassName == source.className
        assert self.systemStockageRegistered.targetClassId == 12
        assert self.systemStockageRegistered.targetClassCode == 0x120
        assert self.systemStockageRegistered.targetComponentName == source.componentName
        assert self.systemStockageRegistered.targetComponentType == source.componentType
        assert self.systemStockageRegistered.targetSystemId == source.systemId
        assert self.systemStockageRegistered.targetFolderPath == source.folderPath
        assert self.systemStockageRegistered.targetFolderName == source.folderName
        assert self.systemStockageRegistered.targetFolderSize == source.folderSize
        assert self.systemStockageRegistered.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageRegistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageRegistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageRegistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageRegistered.set_target_from_instance(badSource) == False
        assert self.systemStockageRegistered.targetId == 55

        source._componentName = 123
        assert self.systemStockageRegistered.set_target_from_instance(source) == False

        self.systemStockageRegistered.lock()
        assert self.systemStockageRegistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageRegistered.set_target_from_component(source) == True
        assert self.systemStockageRegistered.targetId == 55
        assert self.systemStockageRegistered.targetClassUuid == source.uuid
        assert self.systemStockageRegistered.targetClassName == source.className
        assert self.systemStockageRegistered.targetClassId == 12
        assert self.systemStockageRegistered.targetClassCode == 0x120
        assert self.systemStockageRegistered.targetComponentName == source.componentName
        assert self.systemStockageRegistered.targetComponentType == source.componentType
        assert self.systemStockageRegistered.targetSystemId == source.systemId
        assert self.systemStockageRegistered.targetFolderPath == source.folderPath
        assert self.systemStockageRegistered.targetFolderName == source.folderName
        assert self.systemStockageRegistered.targetFolderSize == source.folderSize
        assert self.systemStockageRegistered.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageRegistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageRegistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageRegistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageRegistered.set_target_from_component(badSource) == False
        assert self.systemStockageRegistered.targetId == 55

        source._componentName = 123
        assert self.systemStockageRegistered.set_target_from_component(source) == False

        self.systemStockageRegistered.lock()
        assert self.systemStockageRegistered.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageRegistered.set_target_from_folder(source) == True
        assert self.systemStockageRegistered.targetId == 55
        assert self.systemStockageRegistered.targetClassUuid == source.uuid
        assert self.systemStockageRegistered.targetClassName == source.className
        assert self.systemStockageRegistered.targetClassId == 12
        assert self.systemStockageRegistered.targetClassCode == 0x120
        assert self.systemStockageRegistered.targetComponentName == source.componentName
        assert self.systemStockageRegistered.targetComponentType == source.componentType
        assert self.systemStockageRegistered.targetSystemId == source.systemId
        assert self.systemStockageRegistered.targetFolderPath == source.folderPath
        assert self.systemStockageRegistered.targetFolderName == source.folderName
        assert self.systemStockageRegistered.targetFolderSize == source.folderSize
        assert self.systemStockageRegistered.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageRegistered.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageRegistered.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageRegistered.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageRegistered.set_target_from_folder(badSource) == False
        assert self.systemStockageRegistered.targetId == 55

        source._componentName = 123
        assert self.systemStockageRegistered.set_target_from_folder(source) == False

        self.systemStockageRegistered.lock()
        assert self.systemStockageRegistered.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageRegistered.update({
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
        assert self.systemStockageRegistered.storageName == "new storage"
        assert self.systemStockageRegistered.storageAction == "loaded"
        assert self.systemStockageRegistered.targetFolderPath == "data/new"
        assert self.systemStockageRegistered.targetFolderName == "new"
        assert self.systemStockageRegistered.targetFolderSize == 200
        assert self.systemStockageRegistered.targetFolderFileCount == 13
        assert self.systemStockageRegistered.targetStockageTotalMemory == 2000
        assert self.systemStockageRegistered.targetStockageAvailableMemory == 100
        assert self.systemStockageRegistered.targetStockageUsagePercentage == 95.5
        assert self.systemStockageRegistered.targetComponentName == "new component"
        assert self.systemStockageRegistered.targetComponentType == "soundCard"
        assert self.systemStockageRegistered.targetSystemId == 8
        assert self.systemStockageRegistered.targetId == 43
        assert self.systemStockageRegistered.targetClassUuid == "new-target-uuid"
        assert self.systemStockageRegistered.targetClassName == "NewTarget"
        assert self.systemStockageRegistered.targetClassId == 11
        assert self.systemStockageRegistered.targetClassCode == 257
        assert self.systemStockageRegistered.description == "updated"

        assert self.systemStockageRegistered.update({"unknownKey": 1}) == False
        assert self.systemStockageRegistered.update("not_a_dict") == False
        assert self.systemStockageRegistered.update({"readOnly": True}) == True
        assert self.systemStockageRegistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageRegistered.to_dict()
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
        assert data["checksum"] == self.systemStockageRegistered.checksum
        assert "checksum" not in self.systemStockageRegistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageRegistered(readOnly=False)
        assert target.from_dict(self.systemStockageRegistered.to_dict()) == True
        assert target == self.systemStockageRegistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageRegistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageRegistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageRegistered)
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
        assert self.systemStockageRegistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageRegistered.uuid == "restored-uuid"
        assert self.systemStockageRegistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageRegistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageRegistered.checksum
        assert self.systemStockageRegistered.restore_identity({}) == False
        assert self.systemStockageRegistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageRegistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageRegistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageRegistered.clone()
            assert clone.uuid != self.systemStockageRegistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageRegistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageRegistered = self.build_systemStockageRegistered(readOnly=True)
        assert lockedSystemStockageRegistered.unlock() == True
        assert lockedSystemStockageRegistered.instanceVersion == 2
        assert lockedSystemStockageRegistered.unlock() == False
        assert lockedSystemStockageRegistered.instanceVersion == 2
