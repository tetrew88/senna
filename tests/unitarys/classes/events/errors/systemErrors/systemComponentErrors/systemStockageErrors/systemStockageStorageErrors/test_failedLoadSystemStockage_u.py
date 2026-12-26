"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedLoadSystemStockage import *

class Test_failedLoadSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedLoadSystemStockage

            attribute:
                failedLoadSystemStockage: class to test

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

    def build_failedLoadSystemStockage(self, readOnly: bool = False):
        return FailedLoadSystemStockage(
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
            eventType="failedLoadSystemStockage",
            event="failed load system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadSystemStockage",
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
            self.failedLoadSystemStockage = self.build_failedLoadSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLoadSystemStockage, FailedLoadSystemStockage)
        assert isinstance(self.failedLoadSystemStockage, SystemStockageStorageError)
        assert isinstance(self.failedLoadSystemStockage, SystemStockageError)
        assert isinstance(self.failedLoadSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedLoadSystemStockage, FailedLoadFolder)
        assert isinstance(self.failedLoadSystemStockage, FolderStorageError)
        assert isinstance(self.failedLoadSystemStockage, FolderError)
        assert isinstance(self.failedLoadSystemStockage, FolderEvent)
        assert isinstance(self.failedLoadSystemStockage, FailedLoadSystemComponent)
        assert isinstance(self.failedLoadSystemStockage, SystemComponentStorageError)
        assert isinstance(self.failedLoadSystemStockage, SystemComponentError)
        assert isinstance(self.failedLoadSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedLoadSystemStockage, ClassStorageError)
        assert isinstance(self.failedLoadSystemStockage, ClassStorageEvent)
        assert isinstance(self.failedLoadSystemStockage, ClassError)
        assert isinstance(self.failedLoadSystemStockage, ClassEvent)
        assert isinstance(self.failedLoadSystemStockage, Error)
        assert isinstance(self.failedLoadSystemStockage, Event)
        assert isinstance(self.failedLoadSystemStockage, MainClass)
        assert isinstance(self.failedLoadSystemStockage, Exception)

        assert self.failedLoadSystemStockage.id == 1
        assert self.failedLoadSystemStockage.storageName == "test storage"
        assert self.failedLoadSystemStockage.storageAction == "saved"
        assert self.failedLoadSystemStockage.targetFolderPath == "data/disk"
        assert self.failedLoadSystemStockage.targetFolderName == "disk"
        assert self.failedLoadSystemStockage.targetFolderSize == 100
        assert self.failedLoadSystemStockage.targetFolderFileCount == 12
        assert self.failedLoadSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedLoadSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedLoadSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedLoadSystemStockage.targetComponentName == "test component"
        assert self.failedLoadSystemStockage.targetComponentType == "graphicCard"
        assert self.failedLoadSystemStockage.targetSystemId == 7
        assert self.failedLoadSystemStockage.targetId == 42
        assert self.failedLoadSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLoadSystemStockage.targetClassName == "TestTarget"
        assert self.failedLoadSystemStockage.targetClassId == 10
        assert self.failedLoadSystemStockage.targetClassCode == 256
        assert self.failedLoadSystemStockage.eventType == "failedLoadSystemStockage"
        assert self.failedLoadSystemStockage.event == "failed load system stockage"
        assert self.failedLoadSystemStockage.classType == "FailedLoadSystemStockage"
        assert self.failedLoadSystemStockage.className == "FailedLoadSystemStockage"
        assert self.failedLoadSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedLoadSystemStockage = FailedLoadSystemStockage()
        assert defaultFailedLoadSystemStockage.id == 0
        assert defaultFailedLoadSystemStockage.readOnly == True
        assert defaultFailedLoadSystemStockage.storageName == ""
        assert defaultFailedLoadSystemStockage.storageAction == "load"
        assert defaultFailedLoadSystemStockage.targetFolderPath == ""
        assert defaultFailedLoadSystemStockage.targetFolderName == ""
        assert defaultFailedLoadSystemStockage.targetFolderSize == -1
        assert defaultFailedLoadSystemStockage.targetFolderFileCount == -1
        assert defaultFailedLoadSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedLoadSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedLoadSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedLoadSystemStockage.targetComponentName == ""
        assert defaultFailedLoadSystemStockage.targetComponentType == ""
        assert defaultFailedLoadSystemStockage.targetSystemId == 0
        assert defaultFailedLoadSystemStockage.targetId == 0
        assert defaultFailedLoadSystemStockage.targetClassUuid == ""
        assert defaultFailedLoadSystemStockage.targetClassName == ""
        assert defaultFailedLoadSystemStockage.targetClassId == 0
        assert defaultFailedLoadSystemStockage.targetClassCode == 0
        assert defaultFailedLoadSystemStockage.eventType == "systemStockageStorageError"
        assert defaultFailedLoadSystemStockage.event == "failed load system stockage"
        assert defaultFailedLoadSystemStockage.eventCode == 500
        assert defaultFailedLoadSystemStockage.eventLevel == 2
        assert defaultFailedLoadSystemStockage.classType == "FailedLoadSystemStockage"
        assert defaultFailedLoadSystemStockage.className == "FailedLoadSystemStockage"
        assert defaultFailedLoadSystemStockage.isConform == True

        with self.assertRaises(FailedLoadSystemStockage):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(SystemStockageStorageError):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(FailedLoadFolder):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(FolderStorageError):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(FailedLoadSystemComponent):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(ClassStorageError):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedLoadSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedLoadSystemStockage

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
                FailedLoadSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLoadSystemStockage.to_dict()
        createdFailedLoadSystemStockage = FailedLoadSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedLoadSystemStockage, FailedLoadSystemStockage)
        assert createdFailedLoadSystemStockage == self.failedLoadSystemStockage
        assert createdFailedLoadSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLoadSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLoadSystemStockage = FailedLoadSystemStockage.__init_from_json__(self.failedLoadSystemStockage.to_json())
        assert isinstance(createdFailedLoadSystemStockage, FailedLoadSystemStockage)
        assert createdFailedLoadSystemStockage == self.failedLoadSystemStockage

        with self.assertRaises(TypeError):
            FailedLoadSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLoadSystemStockage = FailedLoadSystemStockage.__init_from_bytes__(self.failedLoadSystemStockage.to_bytes())
        assert isinstance(createdFailedLoadSystemStockage, FailedLoadSystemStockage)
        assert createdFailedLoadSystemStockage == self.failedLoadSystemStockage

        with self.assertRaises(TypeError):
            FailedLoadSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLoadSystemStockage, attributeName, newValue)
            assert getattr(self.failedLoadSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadSystemStockage, attributeName, badValue)
            assert getattr(self.failedLoadSystemStockage, attributeName) == newValue

            self.failedLoadSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLoadSystemStockage, attributeName, newValue)
            self.failedLoadSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLoadSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedLoadSystemStockage, attributeName)
            setattr(self.failedLoadSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedLoadSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedLoadSystemStockage.check_attributes_conformity() == False
            assert self.failedLoadSystemStockage.isConform == False
            assert str(self.failedLoadSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedLoadSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedLoadSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedLoadSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLoadSystemStockage.set_target_from_instance(source) == True
        assert self.failedLoadSystemStockage.targetId == 55
        assert self.failedLoadSystemStockage.targetClassUuid == source.uuid
        assert self.failedLoadSystemStockage.targetClassName == source.className
        assert self.failedLoadSystemStockage.targetClassId == 12
        assert self.failedLoadSystemStockage.targetClassCode == 0x120
        assert self.failedLoadSystemStockage.targetComponentName == source.componentName
        assert self.failedLoadSystemStockage.targetComponentType == source.componentType
        assert self.failedLoadSystemStockage.targetSystemId == source.systemId
        assert self.failedLoadSystemStockage.targetFolderPath == source.folderPath
        assert self.failedLoadSystemStockage.targetFolderName == source.folderName
        assert self.failedLoadSystemStockage.targetFolderSize == source.folderSize
        assert self.failedLoadSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedLoadSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLoadSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLoadSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedLoadSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedLoadSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedLoadSystemStockage.set_target_from_instance(source) == False

        self.failedLoadSystemStockage.lock()
        assert self.failedLoadSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLoadSystemStockage.set_target_from_component(source) == True
        assert self.failedLoadSystemStockage.targetId == 55
        assert self.failedLoadSystemStockage.targetClassUuid == source.uuid
        assert self.failedLoadSystemStockage.targetClassName == source.className
        assert self.failedLoadSystemStockage.targetClassId == 12
        assert self.failedLoadSystemStockage.targetClassCode == 0x120
        assert self.failedLoadSystemStockage.targetComponentName == source.componentName
        assert self.failedLoadSystemStockage.targetComponentType == source.componentType
        assert self.failedLoadSystemStockage.targetSystemId == source.systemId
        assert self.failedLoadSystemStockage.targetFolderPath == source.folderPath
        assert self.failedLoadSystemStockage.targetFolderName == source.folderName
        assert self.failedLoadSystemStockage.targetFolderSize == source.folderSize
        assert self.failedLoadSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedLoadSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLoadSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLoadSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedLoadSystemStockage.set_target_from_component(badSource) == False
        assert self.failedLoadSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedLoadSystemStockage.set_target_from_component(source) == False

        self.failedLoadSystemStockage.lock()
        assert self.failedLoadSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedLoadSystemStockage.set_target_from_folder(source) == True
        assert self.failedLoadSystemStockage.targetId == 55
        assert self.failedLoadSystemStockage.targetClassUuid == source.uuid
        assert self.failedLoadSystemStockage.targetClassName == source.className
        assert self.failedLoadSystemStockage.targetClassId == 12
        assert self.failedLoadSystemStockage.targetClassCode == 0x120
        assert self.failedLoadSystemStockage.targetComponentName == source.componentName
        assert self.failedLoadSystemStockage.targetComponentType == source.componentType
        assert self.failedLoadSystemStockage.targetSystemId == source.systemId
        assert self.failedLoadSystemStockage.targetFolderPath == source.folderPath
        assert self.failedLoadSystemStockage.targetFolderName == source.folderName
        assert self.failedLoadSystemStockage.targetFolderSize == source.folderSize
        assert self.failedLoadSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedLoadSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLoadSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLoadSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedLoadSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedLoadSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedLoadSystemStockage.set_target_from_folder(source) == False

        self.failedLoadSystemStockage.lock()
        assert self.failedLoadSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLoadSystemStockage.update({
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
        assert self.failedLoadSystemStockage.storageName == "new storage"
        assert self.failedLoadSystemStockage.storageAction == "loaded"
        assert self.failedLoadSystemStockage.targetFolderPath == "data/new"
        assert self.failedLoadSystemStockage.targetFolderName == "new"
        assert self.failedLoadSystemStockage.targetFolderSize == 200
        assert self.failedLoadSystemStockage.targetFolderFileCount == 13
        assert self.failedLoadSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedLoadSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedLoadSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedLoadSystemStockage.targetComponentName == "new component"
        assert self.failedLoadSystemStockage.targetComponentType == "soundCard"
        assert self.failedLoadSystemStockage.targetSystemId == 8
        assert self.failedLoadSystemStockage.targetId == 43
        assert self.failedLoadSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedLoadSystemStockage.targetClassName == "NewTarget"
        assert self.failedLoadSystemStockage.targetClassId == 11
        assert self.failedLoadSystemStockage.targetClassCode == 257
        assert self.failedLoadSystemStockage.description == "updated"

        assert self.failedLoadSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedLoadSystemStockage.update("not_a_dict") == False
        assert self.failedLoadSystemStockage.update({"readOnly": True}) == True
        assert self.failedLoadSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLoadSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedLoadSystemStockage.checksum
        assert "checksum" not in self.failedLoadSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLoadSystemStockage(readOnly=False)
        assert target.from_dict(self.failedLoadSystemStockage.to_dict()) == True
        assert target == self.failedLoadSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLoadSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLoadSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLoadSystemStockage)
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
        assert self.failedLoadSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLoadSystemStockage.uuid == "restored-uuid"
        assert self.failedLoadSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLoadSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLoadSystemStockage.checksum
        assert self.failedLoadSystemStockage.restore_identity({}) == False
        assert self.failedLoadSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLoadSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLoadSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLoadSystemStockage.clone()
            assert clone.uuid != self.failedLoadSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLoadSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLoadSystemStockage = self.build_failedLoadSystemStockage(readOnly=True)
        assert lockedFailedLoadSystemStockage.unlock() == True
        assert lockedFailedLoadSystemStockage.instanceVersion == 2
        assert lockedFailedLoadSystemStockage.unlock() == False
        assert lockedFailedLoadSystemStockage.instanceVersion == 2
