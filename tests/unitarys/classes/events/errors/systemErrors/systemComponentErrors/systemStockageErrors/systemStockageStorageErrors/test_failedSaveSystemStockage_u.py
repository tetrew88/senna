"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedSaveSystemStockage import *

class Test_failedSaveSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedSaveSystemStockage

            attribute:
                failedSaveSystemStockage: class to test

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

    def build_failedSaveSystemStockage(self, readOnly: bool = False):
        return FailedSaveSystemStockage(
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
            eventType="failedSaveSystemStockage",
            event="failed save system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveSystemStockage",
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
            self.failedSaveSystemStockage = self.build_failedSaveSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSaveSystemStockage, FailedSaveSystemStockage)
        assert isinstance(self.failedSaveSystemStockage, SystemStockageStorageError)
        assert isinstance(self.failedSaveSystemStockage, SystemStockageError)
        assert isinstance(self.failedSaveSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedSaveSystemStockage, FailedSaveFolder)
        assert isinstance(self.failedSaveSystemStockage, FolderStorageError)
        assert isinstance(self.failedSaveSystemStockage, FolderError)
        assert isinstance(self.failedSaveSystemStockage, FolderEvent)
        assert isinstance(self.failedSaveSystemStockage, FailedSaveSystemComponent)
        assert isinstance(self.failedSaveSystemStockage, SystemComponentStorageError)
        assert isinstance(self.failedSaveSystemStockage, SystemComponentError)
        assert isinstance(self.failedSaveSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedSaveSystemStockage, ClassStorageError)
        assert isinstance(self.failedSaveSystemStockage, ClassStorageEvent)
        assert isinstance(self.failedSaveSystemStockage, ClassError)
        assert isinstance(self.failedSaveSystemStockage, ClassEvent)
        assert isinstance(self.failedSaveSystemStockage, Error)
        assert isinstance(self.failedSaveSystemStockage, Event)
        assert isinstance(self.failedSaveSystemStockage, MainClass)
        assert isinstance(self.failedSaveSystemStockage, Exception)

        assert self.failedSaveSystemStockage.id == 1
        assert self.failedSaveSystemStockage.storageName == "test storage"
        assert self.failedSaveSystemStockage.storageAction == "saved"
        assert self.failedSaveSystemStockage.targetFolderPath == "data/disk"
        assert self.failedSaveSystemStockage.targetFolderName == "disk"
        assert self.failedSaveSystemStockage.targetFolderSize == 100
        assert self.failedSaveSystemStockage.targetFolderFileCount == 12
        assert self.failedSaveSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedSaveSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedSaveSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedSaveSystemStockage.targetComponentName == "test component"
        assert self.failedSaveSystemStockage.targetComponentType == "graphicCard"
        assert self.failedSaveSystemStockage.targetSystemId == 7
        assert self.failedSaveSystemStockage.targetId == 42
        assert self.failedSaveSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSaveSystemStockage.targetClassName == "TestTarget"
        assert self.failedSaveSystemStockage.targetClassId == 10
        assert self.failedSaveSystemStockage.targetClassCode == 256
        assert self.failedSaveSystemStockage.eventType == "failedSaveSystemStockage"
        assert self.failedSaveSystemStockage.event == "failed save system stockage"
        assert self.failedSaveSystemStockage.classType == "FailedSaveSystemStockage"
        assert self.failedSaveSystemStockage.className == "FailedSaveSystemStockage"
        assert self.failedSaveSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedSaveSystemStockage = FailedSaveSystemStockage()
        assert defaultFailedSaveSystemStockage.id == 0
        assert defaultFailedSaveSystemStockage.readOnly == True
        assert defaultFailedSaveSystemStockage.storageName == ""
        assert defaultFailedSaveSystemStockage.storageAction == "save"
        assert defaultFailedSaveSystemStockage.targetFolderPath == ""
        assert defaultFailedSaveSystemStockage.targetFolderName == ""
        assert defaultFailedSaveSystemStockage.targetFolderSize == -1
        assert defaultFailedSaveSystemStockage.targetFolderFileCount == -1
        assert defaultFailedSaveSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedSaveSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedSaveSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedSaveSystemStockage.targetComponentName == ""
        assert defaultFailedSaveSystemStockage.targetComponentType == ""
        assert defaultFailedSaveSystemStockage.targetSystemId == 0
        assert defaultFailedSaveSystemStockage.targetId == 0
        assert defaultFailedSaveSystemStockage.targetClassUuid == ""
        assert defaultFailedSaveSystemStockage.targetClassName == ""
        assert defaultFailedSaveSystemStockage.targetClassId == 0
        assert defaultFailedSaveSystemStockage.targetClassCode == 0
        assert defaultFailedSaveSystemStockage.eventType == "systemStockageStorageError"
        assert defaultFailedSaveSystemStockage.event == "failed save system stockage"
        assert defaultFailedSaveSystemStockage.eventCode == 500
        assert defaultFailedSaveSystemStockage.eventLevel == 2
        assert defaultFailedSaveSystemStockage.classType == "FailedSaveSystemStockage"
        assert defaultFailedSaveSystemStockage.className == "FailedSaveSystemStockage"
        assert defaultFailedSaveSystemStockage.isConform == True

        with self.assertRaises(FailedSaveSystemStockage):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(SystemStockageStorageError):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(FailedSaveFolder):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(FolderStorageError):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(FailedSaveSystemComponent):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(ClassStorageError):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedSaveSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedSaveSystemStockage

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
                FailedSaveSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSaveSystemStockage.to_dict()
        createdFailedSaveSystemStockage = FailedSaveSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedSaveSystemStockage, FailedSaveSystemStockage)
        assert createdFailedSaveSystemStockage == self.failedSaveSystemStockage
        assert createdFailedSaveSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSaveSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSaveSystemStockage = FailedSaveSystemStockage.__init_from_json__(self.failedSaveSystemStockage.to_json())
        assert isinstance(createdFailedSaveSystemStockage, FailedSaveSystemStockage)
        assert createdFailedSaveSystemStockage == self.failedSaveSystemStockage

        with self.assertRaises(TypeError):
            FailedSaveSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSaveSystemStockage = FailedSaveSystemStockage.__init_from_bytes__(self.failedSaveSystemStockage.to_bytes())
        assert isinstance(createdFailedSaveSystemStockage, FailedSaveSystemStockage)
        assert createdFailedSaveSystemStockage == self.failedSaveSystemStockage

        with self.assertRaises(TypeError):
            FailedSaveSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSaveSystemStockage, attributeName, newValue)
            assert getattr(self.failedSaveSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveSystemStockage, attributeName, badValue)
            assert getattr(self.failedSaveSystemStockage, attributeName) == newValue

            self.failedSaveSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSaveSystemStockage, attributeName, newValue)
            self.failedSaveSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSaveSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedSaveSystemStockage, attributeName)
            setattr(self.failedSaveSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedSaveSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedSaveSystemStockage.check_attributes_conformity() == False
            assert self.failedSaveSystemStockage.isConform == False
            assert str(self.failedSaveSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedSaveSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedSaveSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedSaveSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSaveSystemStockage.set_target_from_instance(source) == True
        assert self.failedSaveSystemStockage.targetId == 55
        assert self.failedSaveSystemStockage.targetClassUuid == source.uuid
        assert self.failedSaveSystemStockage.targetClassName == source.className
        assert self.failedSaveSystemStockage.targetClassId == 12
        assert self.failedSaveSystemStockage.targetClassCode == 0x120
        assert self.failedSaveSystemStockage.targetComponentName == source.componentName
        assert self.failedSaveSystemStockage.targetComponentType == source.componentType
        assert self.failedSaveSystemStockage.targetSystemId == source.systemId
        assert self.failedSaveSystemStockage.targetFolderPath == source.folderPath
        assert self.failedSaveSystemStockage.targetFolderName == source.folderName
        assert self.failedSaveSystemStockage.targetFolderSize == source.folderSize
        assert self.failedSaveSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedSaveSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSaveSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSaveSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedSaveSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedSaveSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedSaveSystemStockage.set_target_from_instance(source) == False

        self.failedSaveSystemStockage.lock()
        assert self.failedSaveSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSaveSystemStockage.set_target_from_component(source) == True
        assert self.failedSaveSystemStockage.targetId == 55
        assert self.failedSaveSystemStockage.targetClassUuid == source.uuid
        assert self.failedSaveSystemStockage.targetClassName == source.className
        assert self.failedSaveSystemStockage.targetClassId == 12
        assert self.failedSaveSystemStockage.targetClassCode == 0x120
        assert self.failedSaveSystemStockage.targetComponentName == source.componentName
        assert self.failedSaveSystemStockage.targetComponentType == source.componentType
        assert self.failedSaveSystemStockage.targetSystemId == source.systemId
        assert self.failedSaveSystemStockage.targetFolderPath == source.folderPath
        assert self.failedSaveSystemStockage.targetFolderName == source.folderName
        assert self.failedSaveSystemStockage.targetFolderSize == source.folderSize
        assert self.failedSaveSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedSaveSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSaveSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSaveSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedSaveSystemStockage.set_target_from_component(badSource) == False
        assert self.failedSaveSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedSaveSystemStockage.set_target_from_component(source) == False

        self.failedSaveSystemStockage.lock()
        assert self.failedSaveSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedSaveSystemStockage.set_target_from_folder(source) == True
        assert self.failedSaveSystemStockage.targetId == 55
        assert self.failedSaveSystemStockage.targetClassUuid == source.uuid
        assert self.failedSaveSystemStockage.targetClassName == source.className
        assert self.failedSaveSystemStockage.targetClassId == 12
        assert self.failedSaveSystemStockage.targetClassCode == 0x120
        assert self.failedSaveSystemStockage.targetComponentName == source.componentName
        assert self.failedSaveSystemStockage.targetComponentType == source.componentType
        assert self.failedSaveSystemStockage.targetSystemId == source.systemId
        assert self.failedSaveSystemStockage.targetFolderPath == source.folderPath
        assert self.failedSaveSystemStockage.targetFolderName == source.folderName
        assert self.failedSaveSystemStockage.targetFolderSize == source.folderSize
        assert self.failedSaveSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedSaveSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSaveSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSaveSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedSaveSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedSaveSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedSaveSystemStockage.set_target_from_folder(source) == False

        self.failedSaveSystemStockage.lock()
        assert self.failedSaveSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSaveSystemStockage.update({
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
        assert self.failedSaveSystemStockage.storageName == "new storage"
        assert self.failedSaveSystemStockage.storageAction == "loaded"
        assert self.failedSaveSystemStockage.targetFolderPath == "data/new"
        assert self.failedSaveSystemStockage.targetFolderName == "new"
        assert self.failedSaveSystemStockage.targetFolderSize == 200
        assert self.failedSaveSystemStockage.targetFolderFileCount == 13
        assert self.failedSaveSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedSaveSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedSaveSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedSaveSystemStockage.targetComponentName == "new component"
        assert self.failedSaveSystemStockage.targetComponentType == "soundCard"
        assert self.failedSaveSystemStockage.targetSystemId == 8
        assert self.failedSaveSystemStockage.targetId == 43
        assert self.failedSaveSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedSaveSystemStockage.targetClassName == "NewTarget"
        assert self.failedSaveSystemStockage.targetClassId == 11
        assert self.failedSaveSystemStockage.targetClassCode == 257
        assert self.failedSaveSystemStockage.description == "updated"

        assert self.failedSaveSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedSaveSystemStockage.update("not_a_dict") == False
        assert self.failedSaveSystemStockage.update({"readOnly": True}) == True
        assert self.failedSaveSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSaveSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedSaveSystemStockage.checksum
        assert "checksum" not in self.failedSaveSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSaveSystemStockage(readOnly=False)
        assert target.from_dict(self.failedSaveSystemStockage.to_dict()) == True
        assert target == self.failedSaveSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSaveSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSaveSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSaveSystemStockage)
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
        assert self.failedSaveSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSaveSystemStockage.uuid == "restored-uuid"
        assert self.failedSaveSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSaveSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSaveSystemStockage.checksum
        assert self.failedSaveSystemStockage.restore_identity({}) == False
        assert self.failedSaveSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSaveSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSaveSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSaveSystemStockage.clone()
            assert clone.uuid != self.failedSaveSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSaveSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSaveSystemStockage = self.build_failedSaveSystemStockage(readOnly=True)
        assert lockedFailedSaveSystemStockage.unlock() == True
        assert lockedFailedSaveSystemStockage.instanceVersion == 2
        assert lockedFailedSaveSystemStockage.unlock() == False
        assert lockedFailedSaveSystemStockage.instanceVersion == 2
