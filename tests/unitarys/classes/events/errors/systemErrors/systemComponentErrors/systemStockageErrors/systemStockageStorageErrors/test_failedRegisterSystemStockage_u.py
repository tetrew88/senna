"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedRegisterSystemStockage import *

class Test_failedRegisterSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedRegisterSystemStockage

            attribute:
                failedRegisterSystemStockage: class to test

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

    def build_failedRegisterSystemStockage(self, readOnly: bool = False):
        return FailedRegisterSystemStockage(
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
            eventType="failedRegisterSystemStockage",
            event="failed register system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterSystemStockage",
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
            self.failedRegisterSystemStockage = self.build_failedRegisterSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRegisterSystemStockage, FailedRegisterSystemStockage)
        assert isinstance(self.failedRegisterSystemStockage, SystemStockageStorageError)
        assert isinstance(self.failedRegisterSystemStockage, SystemStockageError)
        assert isinstance(self.failedRegisterSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedRegisterSystemStockage, FailedRegisterFolder)
        assert isinstance(self.failedRegisterSystemStockage, FolderStorageError)
        assert isinstance(self.failedRegisterSystemStockage, FolderError)
        assert isinstance(self.failedRegisterSystemStockage, FolderEvent)
        assert isinstance(self.failedRegisterSystemStockage, FailedRegisterSystemComponent)
        assert isinstance(self.failedRegisterSystemStockage, SystemComponentStorageError)
        assert isinstance(self.failedRegisterSystemStockage, SystemComponentError)
        assert isinstance(self.failedRegisterSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedRegisterSystemStockage, ClassStorageError)
        assert isinstance(self.failedRegisterSystemStockage, ClassStorageEvent)
        assert isinstance(self.failedRegisterSystemStockage, ClassError)
        assert isinstance(self.failedRegisterSystemStockage, ClassEvent)
        assert isinstance(self.failedRegisterSystemStockage, Error)
        assert isinstance(self.failedRegisterSystemStockage, Event)
        assert isinstance(self.failedRegisterSystemStockage, MainClass)
        assert isinstance(self.failedRegisterSystemStockage, Exception)

        assert self.failedRegisterSystemStockage.id == 1
        assert self.failedRegisterSystemStockage.storageName == "test storage"
        assert self.failedRegisterSystemStockage.storageAction == "saved"
        assert self.failedRegisterSystemStockage.targetFolderPath == "data/disk"
        assert self.failedRegisterSystemStockage.targetFolderName == "disk"
        assert self.failedRegisterSystemStockage.targetFolderSize == 100
        assert self.failedRegisterSystemStockage.targetFolderFileCount == 12
        assert self.failedRegisterSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedRegisterSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedRegisterSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedRegisterSystemStockage.targetComponentName == "test component"
        assert self.failedRegisterSystemStockage.targetComponentType == "graphicCard"
        assert self.failedRegisterSystemStockage.targetSystemId == 7
        assert self.failedRegisterSystemStockage.targetId == 42
        assert self.failedRegisterSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRegisterSystemStockage.targetClassName == "TestTarget"
        assert self.failedRegisterSystemStockage.targetClassId == 10
        assert self.failedRegisterSystemStockage.targetClassCode == 256
        assert self.failedRegisterSystemStockage.eventType == "failedRegisterSystemStockage"
        assert self.failedRegisterSystemStockage.event == "failed register system stockage"
        assert self.failedRegisterSystemStockage.classType == "FailedRegisterSystemStockage"
        assert self.failedRegisterSystemStockage.className == "FailedRegisterSystemStockage"
        assert self.failedRegisterSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedRegisterSystemStockage = FailedRegisterSystemStockage()
        assert defaultFailedRegisterSystemStockage.id == 0
        assert defaultFailedRegisterSystemStockage.readOnly == True
        assert defaultFailedRegisterSystemStockage.storageName == ""
        assert defaultFailedRegisterSystemStockage.storageAction == "register"
        assert defaultFailedRegisterSystemStockage.targetFolderPath == ""
        assert defaultFailedRegisterSystemStockage.targetFolderName == ""
        assert defaultFailedRegisterSystemStockage.targetFolderSize == -1
        assert defaultFailedRegisterSystemStockage.targetFolderFileCount == -1
        assert defaultFailedRegisterSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedRegisterSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedRegisterSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedRegisterSystemStockage.targetComponentName == ""
        assert defaultFailedRegisterSystemStockage.targetComponentType == ""
        assert defaultFailedRegisterSystemStockage.targetSystemId == 0
        assert defaultFailedRegisterSystemStockage.targetId == 0
        assert defaultFailedRegisterSystemStockage.targetClassUuid == ""
        assert defaultFailedRegisterSystemStockage.targetClassName == ""
        assert defaultFailedRegisterSystemStockage.targetClassId == 0
        assert defaultFailedRegisterSystemStockage.targetClassCode == 0
        assert defaultFailedRegisterSystemStockage.eventType == "systemStockageStorageError"
        assert defaultFailedRegisterSystemStockage.event == "failed register system stockage"
        assert defaultFailedRegisterSystemStockage.eventCode == 500
        assert defaultFailedRegisterSystemStockage.eventLevel == 2
        assert defaultFailedRegisterSystemStockage.classType == "FailedRegisterSystemStockage"
        assert defaultFailedRegisterSystemStockage.className == "FailedRegisterSystemStockage"
        assert defaultFailedRegisterSystemStockage.isConform == True

        with self.assertRaises(FailedRegisterSystemStockage):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(SystemStockageStorageError):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(FailedRegisterFolder):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(FolderStorageError):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(FailedRegisterSystemComponent):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(ClassStorageError):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedRegisterSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedRegisterSystemStockage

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
                FailedRegisterSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRegisterSystemStockage.to_dict()
        createdFailedRegisterSystemStockage = FailedRegisterSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedRegisterSystemStockage, FailedRegisterSystemStockage)
        assert createdFailedRegisterSystemStockage == self.failedRegisterSystemStockage
        assert createdFailedRegisterSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRegisterSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRegisterSystemStockage = FailedRegisterSystemStockage.__init_from_json__(self.failedRegisterSystemStockage.to_json())
        assert isinstance(createdFailedRegisterSystemStockage, FailedRegisterSystemStockage)
        assert createdFailedRegisterSystemStockage == self.failedRegisterSystemStockage

        with self.assertRaises(TypeError):
            FailedRegisterSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRegisterSystemStockage = FailedRegisterSystemStockage.__init_from_bytes__(self.failedRegisterSystemStockage.to_bytes())
        assert isinstance(createdFailedRegisterSystemStockage, FailedRegisterSystemStockage)
        assert createdFailedRegisterSystemStockage == self.failedRegisterSystemStockage

        with self.assertRaises(TypeError):
            FailedRegisterSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRegisterSystemStockage, attributeName, newValue)
            assert getattr(self.failedRegisterSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterSystemStockage, attributeName, badValue)
            assert getattr(self.failedRegisterSystemStockage, attributeName) == newValue

            self.failedRegisterSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRegisterSystemStockage, attributeName, newValue)
            self.failedRegisterSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRegisterSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedRegisterSystemStockage, attributeName)
            setattr(self.failedRegisterSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedRegisterSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedRegisterSystemStockage.check_attributes_conformity() == False
            assert self.failedRegisterSystemStockage.isConform == False
            assert str(self.failedRegisterSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedRegisterSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedRegisterSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedRegisterSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRegisterSystemStockage.set_target_from_instance(source) == True
        assert self.failedRegisterSystemStockage.targetId == 55
        assert self.failedRegisterSystemStockage.targetClassUuid == source.uuid
        assert self.failedRegisterSystemStockage.targetClassName == source.className
        assert self.failedRegisterSystemStockage.targetClassId == 12
        assert self.failedRegisterSystemStockage.targetClassCode == 0x120
        assert self.failedRegisterSystemStockage.targetComponentName == source.componentName
        assert self.failedRegisterSystemStockage.targetComponentType == source.componentType
        assert self.failedRegisterSystemStockage.targetSystemId == source.systemId
        assert self.failedRegisterSystemStockage.targetFolderPath == source.folderPath
        assert self.failedRegisterSystemStockage.targetFolderName == source.folderName
        assert self.failedRegisterSystemStockage.targetFolderSize == source.folderSize
        assert self.failedRegisterSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedRegisterSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRegisterSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRegisterSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRegisterSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedRegisterSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedRegisterSystemStockage.set_target_from_instance(source) == False

        self.failedRegisterSystemStockage.lock()
        assert self.failedRegisterSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRegisterSystemStockage.set_target_from_component(source) == True
        assert self.failedRegisterSystemStockage.targetId == 55
        assert self.failedRegisterSystemStockage.targetClassUuid == source.uuid
        assert self.failedRegisterSystemStockage.targetClassName == source.className
        assert self.failedRegisterSystemStockage.targetClassId == 12
        assert self.failedRegisterSystemStockage.targetClassCode == 0x120
        assert self.failedRegisterSystemStockage.targetComponentName == source.componentName
        assert self.failedRegisterSystemStockage.targetComponentType == source.componentType
        assert self.failedRegisterSystemStockage.targetSystemId == source.systemId
        assert self.failedRegisterSystemStockage.targetFolderPath == source.folderPath
        assert self.failedRegisterSystemStockage.targetFolderName == source.folderName
        assert self.failedRegisterSystemStockage.targetFolderSize == source.folderSize
        assert self.failedRegisterSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedRegisterSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRegisterSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRegisterSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRegisterSystemStockage.set_target_from_component(badSource) == False
        assert self.failedRegisterSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedRegisterSystemStockage.set_target_from_component(source) == False

        self.failedRegisterSystemStockage.lock()
        assert self.failedRegisterSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedRegisterSystemStockage.set_target_from_folder(source) == True
        assert self.failedRegisterSystemStockage.targetId == 55
        assert self.failedRegisterSystemStockage.targetClassUuid == source.uuid
        assert self.failedRegisterSystemStockage.targetClassName == source.className
        assert self.failedRegisterSystemStockage.targetClassId == 12
        assert self.failedRegisterSystemStockage.targetClassCode == 0x120
        assert self.failedRegisterSystemStockage.targetComponentName == source.componentName
        assert self.failedRegisterSystemStockage.targetComponentType == source.componentType
        assert self.failedRegisterSystemStockage.targetSystemId == source.systemId
        assert self.failedRegisterSystemStockage.targetFolderPath == source.folderPath
        assert self.failedRegisterSystemStockage.targetFolderName == source.folderName
        assert self.failedRegisterSystemStockage.targetFolderSize == source.folderSize
        assert self.failedRegisterSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedRegisterSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRegisterSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRegisterSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedRegisterSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedRegisterSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedRegisterSystemStockage.set_target_from_folder(source) == False

        self.failedRegisterSystemStockage.lock()
        assert self.failedRegisterSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRegisterSystemStockage.update({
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
        assert self.failedRegisterSystemStockage.storageName == "new storage"
        assert self.failedRegisterSystemStockage.storageAction == "loaded"
        assert self.failedRegisterSystemStockage.targetFolderPath == "data/new"
        assert self.failedRegisterSystemStockage.targetFolderName == "new"
        assert self.failedRegisterSystemStockage.targetFolderSize == 200
        assert self.failedRegisterSystemStockage.targetFolderFileCount == 13
        assert self.failedRegisterSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedRegisterSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedRegisterSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedRegisterSystemStockage.targetComponentName == "new component"
        assert self.failedRegisterSystemStockage.targetComponentType == "soundCard"
        assert self.failedRegisterSystemStockage.targetSystemId == 8
        assert self.failedRegisterSystemStockage.targetId == 43
        assert self.failedRegisterSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedRegisterSystemStockage.targetClassName == "NewTarget"
        assert self.failedRegisterSystemStockage.targetClassId == 11
        assert self.failedRegisterSystemStockage.targetClassCode == 257
        assert self.failedRegisterSystemStockage.description == "updated"

        assert self.failedRegisterSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedRegisterSystemStockage.update("not_a_dict") == False
        assert self.failedRegisterSystemStockage.update({"readOnly": True}) == True
        assert self.failedRegisterSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRegisterSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedRegisterSystemStockage.checksum
        assert "checksum" not in self.failedRegisterSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRegisterSystemStockage(readOnly=False)
        assert target.from_dict(self.failedRegisterSystemStockage.to_dict()) == True
        assert target == self.failedRegisterSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRegisterSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRegisterSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRegisterSystemStockage)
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
        assert self.failedRegisterSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRegisterSystemStockage.uuid == "restored-uuid"
        assert self.failedRegisterSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRegisterSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRegisterSystemStockage.checksum
        assert self.failedRegisterSystemStockage.restore_identity({}) == False
        assert self.failedRegisterSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRegisterSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRegisterSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRegisterSystemStockage.clone()
            assert clone.uuid != self.failedRegisterSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRegisterSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRegisterSystemStockage = self.build_failedRegisterSystemStockage(readOnly=True)
        assert lockedFailedRegisterSystemStockage.unlock() == True
        assert lockedFailedRegisterSystemStockage.instanceVersion == 2
        assert lockedFailedRegisterSystemStockage.unlock() == False
        assert lockedFailedRegisterSystemStockage.instanceVersion == 2
