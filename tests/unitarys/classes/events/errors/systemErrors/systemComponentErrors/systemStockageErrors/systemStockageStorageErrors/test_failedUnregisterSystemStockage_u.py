"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedUnregisterSystemStockage import *

class Test_failedUnregisterSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterSystemStockage

            attribute:
                failedUnregisterSystemStockage: class to test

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

    def build_failedUnregisterSystemStockage(self, readOnly: bool = False):
        return FailedUnregisterSystemStockage(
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
            eventType="failedUnregisterSystemStockage",
            event="failed unregister system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterSystemStockage",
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
            self.failedUnregisterSystemStockage = self.build_failedUnregisterSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterSystemStockage, FailedUnregisterSystemStockage)
        assert isinstance(self.failedUnregisterSystemStockage, SystemStockageStorageError)
        assert isinstance(self.failedUnregisterSystemStockage, SystemStockageError)
        assert isinstance(self.failedUnregisterSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedUnregisterSystemStockage, FailedUnregisterFolder)
        assert isinstance(self.failedUnregisterSystemStockage, FolderStorageError)
        assert isinstance(self.failedUnregisterSystemStockage, FolderError)
        assert isinstance(self.failedUnregisterSystemStockage, FolderEvent)
        assert isinstance(self.failedUnregisterSystemStockage, FailedUnregisterSystemComponent)
        assert isinstance(self.failedUnregisterSystemStockage, SystemComponentStorageError)
        assert isinstance(self.failedUnregisterSystemStockage, SystemComponentError)
        assert isinstance(self.failedUnregisterSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedUnregisterSystemStockage, ClassStorageError)
        assert isinstance(self.failedUnregisterSystemStockage, ClassStorageEvent)
        assert isinstance(self.failedUnregisterSystemStockage, ClassError)
        assert isinstance(self.failedUnregisterSystemStockage, ClassEvent)
        assert isinstance(self.failedUnregisterSystemStockage, Error)
        assert isinstance(self.failedUnregisterSystemStockage, Event)
        assert isinstance(self.failedUnregisterSystemStockage, MainClass)
        assert isinstance(self.failedUnregisterSystemStockage, Exception)

        assert self.failedUnregisterSystemStockage.id == 1
        assert self.failedUnregisterSystemStockage.storageName == "test storage"
        assert self.failedUnregisterSystemStockage.storageAction == "saved"
        assert self.failedUnregisterSystemStockage.targetFolderPath == "data/disk"
        assert self.failedUnregisterSystemStockage.targetFolderName == "disk"
        assert self.failedUnregisterSystemStockage.targetFolderSize == 100
        assert self.failedUnregisterSystemStockage.targetFolderFileCount == 12
        assert self.failedUnregisterSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedUnregisterSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedUnregisterSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedUnregisterSystemStockage.targetComponentName == "test component"
        assert self.failedUnregisterSystemStockage.targetComponentType == "graphicCard"
        assert self.failedUnregisterSystemStockage.targetSystemId == 7
        assert self.failedUnregisterSystemStockage.targetId == 42
        assert self.failedUnregisterSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnregisterSystemStockage.targetClassName == "TestTarget"
        assert self.failedUnregisterSystemStockage.targetClassId == 10
        assert self.failedUnregisterSystemStockage.targetClassCode == 256
        assert self.failedUnregisterSystemStockage.eventType == "failedUnregisterSystemStockage"
        assert self.failedUnregisterSystemStockage.event == "failed unregister system stockage"
        assert self.failedUnregisterSystemStockage.classType == "FailedUnregisterSystemStockage"
        assert self.failedUnregisterSystemStockage.className == "FailedUnregisterSystemStockage"
        assert self.failedUnregisterSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedUnregisterSystemStockage = FailedUnregisterSystemStockage()
        assert defaultFailedUnregisterSystemStockage.id == 0
        assert defaultFailedUnregisterSystemStockage.readOnly == True
        assert defaultFailedUnregisterSystemStockage.storageName == ""
        assert defaultFailedUnregisterSystemStockage.storageAction == "unregister"
        assert defaultFailedUnregisterSystemStockage.targetFolderPath == ""
        assert defaultFailedUnregisterSystemStockage.targetFolderName == ""
        assert defaultFailedUnregisterSystemStockage.targetFolderSize == -1
        assert defaultFailedUnregisterSystemStockage.targetFolderFileCount == -1
        assert defaultFailedUnregisterSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedUnregisterSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedUnregisterSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedUnregisterSystemStockage.targetComponentName == ""
        assert defaultFailedUnregisterSystemStockage.targetComponentType == ""
        assert defaultFailedUnregisterSystemStockage.targetSystemId == 0
        assert defaultFailedUnregisterSystemStockage.targetId == 0
        assert defaultFailedUnregisterSystemStockage.targetClassUuid == ""
        assert defaultFailedUnregisterSystemStockage.targetClassName == ""
        assert defaultFailedUnregisterSystemStockage.targetClassId == 0
        assert defaultFailedUnregisterSystemStockage.targetClassCode == 0
        assert defaultFailedUnregisterSystemStockage.eventType == "systemStockageStorageError"
        assert defaultFailedUnregisterSystemStockage.event == "failed unregister system stockage"
        assert defaultFailedUnregisterSystemStockage.eventCode == 500
        assert defaultFailedUnregisterSystemStockage.eventLevel == 2
        assert defaultFailedUnregisterSystemStockage.classType == "FailedUnregisterSystemStockage"
        assert defaultFailedUnregisterSystemStockage.className == "FailedUnregisterSystemStockage"
        assert defaultFailedUnregisterSystemStockage.isConform == True

        with self.assertRaises(FailedUnregisterSystemStockage):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(SystemStockageStorageError):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(FailedUnregisterFolder):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(FolderStorageError):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(FailedUnregisterSystemComponent):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(ClassStorageError):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedUnregisterSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedUnregisterSystemStockage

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
                FailedUnregisterSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterSystemStockage.to_dict()
        createdFailedUnregisterSystemStockage = FailedUnregisterSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnregisterSystemStockage, FailedUnregisterSystemStockage)
        assert createdFailedUnregisterSystemStockage == self.failedUnregisterSystemStockage
        assert createdFailedUnregisterSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnregisterSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnregisterSystemStockage = FailedUnregisterSystemStockage.__init_from_json__(self.failedUnregisterSystemStockage.to_json())
        assert isinstance(createdFailedUnregisterSystemStockage, FailedUnregisterSystemStockage)
        assert createdFailedUnregisterSystemStockage == self.failedUnregisterSystemStockage

        with self.assertRaises(TypeError):
            FailedUnregisterSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnregisterSystemStockage = FailedUnregisterSystemStockage.__init_from_bytes__(self.failedUnregisterSystemStockage.to_bytes())
        assert isinstance(createdFailedUnregisterSystemStockage, FailedUnregisterSystemStockage)
        assert createdFailedUnregisterSystemStockage == self.failedUnregisterSystemStockage

        with self.assertRaises(TypeError):
            FailedUnregisterSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnregisterSystemStockage, attributeName, newValue)
            assert getattr(self.failedUnregisterSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterSystemStockage, attributeName, badValue)
            assert getattr(self.failedUnregisterSystemStockage, attributeName) == newValue

            self.failedUnregisterSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnregisterSystemStockage, attributeName, newValue)
            self.failedUnregisterSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnregisterSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedUnregisterSystemStockage, attributeName)
            setattr(self.failedUnregisterSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedUnregisterSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedUnregisterSystemStockage.check_attributes_conformity() == False
            assert self.failedUnregisterSystemStockage.isConform == False
            assert str(self.failedUnregisterSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedUnregisterSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedUnregisterSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedUnregisterSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnregisterSystemStockage.set_target_from_instance(source) == True
        assert self.failedUnregisterSystemStockage.targetId == 55
        assert self.failedUnregisterSystemStockage.targetClassUuid == source.uuid
        assert self.failedUnregisterSystemStockage.targetClassName == source.className
        assert self.failedUnregisterSystemStockage.targetClassId == 12
        assert self.failedUnregisterSystemStockage.targetClassCode == 0x120
        assert self.failedUnregisterSystemStockage.targetComponentName == source.componentName
        assert self.failedUnregisterSystemStockage.targetComponentType == source.componentType
        assert self.failedUnregisterSystemStockage.targetSystemId == source.systemId
        assert self.failedUnregisterSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUnregisterSystemStockage.targetFolderName == source.folderName
        assert self.failedUnregisterSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUnregisterSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUnregisterSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnregisterSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnregisterSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUnregisterSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedUnregisterSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterSystemStockage.set_target_from_instance(source) == False

        self.failedUnregisterSystemStockage.lock()
        assert self.failedUnregisterSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnregisterSystemStockage.set_target_from_component(source) == True
        assert self.failedUnregisterSystemStockage.targetId == 55
        assert self.failedUnregisterSystemStockage.targetClassUuid == source.uuid
        assert self.failedUnregisterSystemStockage.targetClassName == source.className
        assert self.failedUnregisterSystemStockage.targetClassId == 12
        assert self.failedUnregisterSystemStockage.targetClassCode == 0x120
        assert self.failedUnregisterSystemStockage.targetComponentName == source.componentName
        assert self.failedUnregisterSystemStockage.targetComponentType == source.componentType
        assert self.failedUnregisterSystemStockage.targetSystemId == source.systemId
        assert self.failedUnregisterSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUnregisterSystemStockage.targetFolderName == source.folderName
        assert self.failedUnregisterSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUnregisterSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUnregisterSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnregisterSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnregisterSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUnregisterSystemStockage.set_target_from_component(badSource) == False
        assert self.failedUnregisterSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterSystemStockage.set_target_from_component(source) == False

        self.failedUnregisterSystemStockage.lock()
        assert self.failedUnregisterSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedUnregisterSystemStockage.set_target_from_folder(source) == True
        assert self.failedUnregisterSystemStockage.targetId == 55
        assert self.failedUnregisterSystemStockage.targetClassUuid == source.uuid
        assert self.failedUnregisterSystemStockage.targetClassName == source.className
        assert self.failedUnregisterSystemStockage.targetClassId == 12
        assert self.failedUnregisterSystemStockage.targetClassCode == 0x120
        assert self.failedUnregisterSystemStockage.targetComponentName == source.componentName
        assert self.failedUnregisterSystemStockage.targetComponentType == source.componentType
        assert self.failedUnregisterSystemStockage.targetSystemId == source.systemId
        assert self.failedUnregisterSystemStockage.targetFolderPath == source.folderPath
        assert self.failedUnregisterSystemStockage.targetFolderName == source.folderName
        assert self.failedUnregisterSystemStockage.targetFolderSize == source.folderSize
        assert self.failedUnregisterSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedUnregisterSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnregisterSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnregisterSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedUnregisterSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedUnregisterSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterSystemStockage.set_target_from_folder(source) == False

        self.failedUnregisterSystemStockage.lock()
        assert self.failedUnregisterSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnregisterSystemStockage.update({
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
        assert self.failedUnregisterSystemStockage.storageName == "new storage"
        assert self.failedUnregisterSystemStockage.storageAction == "loaded"
        assert self.failedUnregisterSystemStockage.targetFolderPath == "data/new"
        assert self.failedUnregisterSystemStockage.targetFolderName == "new"
        assert self.failedUnregisterSystemStockage.targetFolderSize == 200
        assert self.failedUnregisterSystemStockage.targetFolderFileCount == 13
        assert self.failedUnregisterSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedUnregisterSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedUnregisterSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedUnregisterSystemStockage.targetComponentName == "new component"
        assert self.failedUnregisterSystemStockage.targetComponentType == "soundCard"
        assert self.failedUnregisterSystemStockage.targetSystemId == 8
        assert self.failedUnregisterSystemStockage.targetId == 43
        assert self.failedUnregisterSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedUnregisterSystemStockage.targetClassName == "NewTarget"
        assert self.failedUnregisterSystemStockage.targetClassId == 11
        assert self.failedUnregisterSystemStockage.targetClassCode == 257
        assert self.failedUnregisterSystemStockage.description == "updated"

        assert self.failedUnregisterSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedUnregisterSystemStockage.update("not_a_dict") == False
        assert self.failedUnregisterSystemStockage.update({"readOnly": True}) == True
        assert self.failedUnregisterSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnregisterSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedUnregisterSystemStockage.checksum
        assert "checksum" not in self.failedUnregisterSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnregisterSystemStockage(readOnly=False)
        assert target.from_dict(self.failedUnregisterSystemStockage.to_dict()) == True
        assert target == self.failedUnregisterSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnregisterSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnregisterSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnregisterSystemStockage)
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
        assert self.failedUnregisterSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnregisterSystemStockage.uuid == "restored-uuid"
        assert self.failedUnregisterSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnregisterSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnregisterSystemStockage.checksum
        assert self.failedUnregisterSystemStockage.restore_identity({}) == False
        assert self.failedUnregisterSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnregisterSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnregisterSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnregisterSystemStockage.clone()
            assert clone.uuid != self.failedUnregisterSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnregisterSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnregisterSystemStockage = self.build_failedUnregisterSystemStockage(readOnly=True)
        assert lockedFailedUnregisterSystemStockage.unlock() == True
        assert lockedFailedUnregisterSystemStockage.instanceVersion == 2
        assert lockedFailedUnregisterSystemStockage.unlock() == False
        assert lockedFailedUnregisterSystemStockage.instanceVersion == 2
