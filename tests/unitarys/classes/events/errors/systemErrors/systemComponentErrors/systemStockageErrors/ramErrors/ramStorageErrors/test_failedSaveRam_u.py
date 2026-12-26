"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedSaveRam import *

class Test_failedSaveRam_u(unittest.TestCase):
    """
        testing class of the FailedSaveRam

            attribute:
                failedSaveRam: class to test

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

    def build_failedSaveRam(self, readOnly: bool = False):
        return FailedSaveRam(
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
            eventType="failedSaveRam",
            event="failed save ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveRam",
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
            self.failedSaveRam = self.build_failedSaveRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSaveRam, FailedSaveRam)
        assert isinstance(self.failedSaveRam, RamStorageError)
        assert isinstance(self.failedSaveRam, RamError)
        assert isinstance(self.failedSaveRam, RamEvent)
        assert isinstance(self.failedSaveRam, FailedSaveSystemStockage)
        assert isinstance(self.failedSaveRam, SystemStockageStorageError)
        assert isinstance(self.failedSaveRam, SystemStockageError)
        assert isinstance(self.failedSaveRam, SystemStockageEvent)
        assert isinstance(self.failedSaveRam, FailedSaveFolder)
        assert isinstance(self.failedSaveRam, FolderStorageError)
        assert isinstance(self.failedSaveRam, FolderError)
        assert isinstance(self.failedSaveRam, FolderEvent)
        assert isinstance(self.failedSaveRam, FailedSaveSystemComponent)
        assert isinstance(self.failedSaveRam, SystemComponentStorageError)
        assert isinstance(self.failedSaveRam, SystemComponentError)
        assert isinstance(self.failedSaveRam, SystemComponentEvent)
        assert isinstance(self.failedSaveRam, ClassStorageError)
        assert isinstance(self.failedSaveRam, ClassStorageEvent)
        assert isinstance(self.failedSaveRam, ClassError)
        assert isinstance(self.failedSaveRam, ClassEvent)
        assert isinstance(self.failedSaveRam, Error)
        assert isinstance(self.failedSaveRam, Event)
        assert isinstance(self.failedSaveRam, MainClass)
        assert isinstance(self.failedSaveRam, Exception)

        assert self.failedSaveRam.id == 1
        assert self.failedSaveRam.storageName == "test storage"
        assert self.failedSaveRam.storageAction == "saved"
        assert self.failedSaveRam.targetFolderPath == "data/disk"
        assert self.failedSaveRam.targetFolderName == "disk"
        assert self.failedSaveRam.targetFolderSize == 100
        assert self.failedSaveRam.targetFolderFileCount == 12
        assert self.failedSaveRam.targetStockageTotalMemory == 1000
        assert self.failedSaveRam.targetStockageAvailableMemory == 750
        assert self.failedSaveRam.targetStockageUsagePercentage == 25.0
        assert self.failedSaveRam.targetComponentName == "test component"
        assert self.failedSaveRam.targetComponentType == "graphicCard"
        assert self.failedSaveRam.targetSystemId == 7
        assert self.failedSaveRam.targetId == 42
        assert self.failedSaveRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSaveRam.targetClassName == "TestTarget"
        assert self.failedSaveRam.targetClassId == 10
        assert self.failedSaveRam.targetClassCode == 256
        assert self.failedSaveRam.eventType == "failedSaveRam"
        assert self.failedSaveRam.event == "failed save ram"
        assert self.failedSaveRam.classType == "FailedSaveRam"
        assert self.failedSaveRam.className == "FailedSaveRam"
        assert self.failedSaveRam.isConform == True

    def test_creation(self):
        defaultFailedSaveRam = FailedSaveRam()
        assert defaultFailedSaveRam.id == 0
        assert defaultFailedSaveRam.readOnly == True
        assert defaultFailedSaveRam.storageName == ""
        assert defaultFailedSaveRam.storageAction == "save"
        assert defaultFailedSaveRam.targetFolderPath == ""
        assert defaultFailedSaveRam.targetFolderName == ""
        assert defaultFailedSaveRam.targetFolderSize == -1
        assert defaultFailedSaveRam.targetFolderFileCount == -1
        assert defaultFailedSaveRam.targetStockageTotalMemory == -1
        assert defaultFailedSaveRam.targetStockageAvailableMemory == -1
        assert defaultFailedSaveRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedSaveRam.targetComponentName == ""
        assert defaultFailedSaveRam.targetComponentType == ""
        assert defaultFailedSaveRam.targetSystemId == 0
        assert defaultFailedSaveRam.targetId == 0
        assert defaultFailedSaveRam.targetClassUuid == ""
        assert defaultFailedSaveRam.targetClassName == ""
        assert defaultFailedSaveRam.targetClassId == 0
        assert defaultFailedSaveRam.targetClassCode == 0
        assert defaultFailedSaveRam.eventType == "ramStorageError"
        assert defaultFailedSaveRam.event == "failed save ram"
        assert defaultFailedSaveRam.eventCode == 500
        assert defaultFailedSaveRam.eventLevel == 2
        assert defaultFailedSaveRam.classType == "FailedSaveRam"
        assert defaultFailedSaveRam.className == "FailedSaveRam"
        assert defaultFailedSaveRam.isConform == True

        with self.assertRaises(FailedSaveRam):
            raise defaultFailedSaveRam
        with self.assertRaises(RamStorageError):
            raise defaultFailedSaveRam
        with self.assertRaises(RamError):
            raise defaultFailedSaveRam
        with self.assertRaises(RamEvent):
            raise defaultFailedSaveRam
        with self.assertRaises(FailedSaveSystemStockage):
            raise defaultFailedSaveRam
        with self.assertRaises(SystemStockageStorageError):
            raise defaultFailedSaveRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedSaveRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedSaveRam
        with self.assertRaises(FailedSaveFolder):
            raise defaultFailedSaveRam
        with self.assertRaises(FolderStorageError):
            raise defaultFailedSaveRam
        with self.assertRaises(FolderError):
            raise defaultFailedSaveRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedSaveRam
        with self.assertRaises(FailedSaveSystemComponent):
            raise defaultFailedSaveRam
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedSaveRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSaveRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSaveRam
        with self.assertRaises(ClassStorageError):
            raise defaultFailedSaveRam
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedSaveRam
        with self.assertRaises(ClassError):
            raise defaultFailedSaveRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedSaveRam
        with self.assertRaises(Error):
            raise defaultFailedSaveRam
        with self.assertRaises(Event):
            raise defaultFailedSaveRam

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
                FailedSaveRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSaveRam.to_dict()
        createdFailedSaveRam = FailedSaveRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedSaveRam, FailedSaveRam)
        assert createdFailedSaveRam == self.failedSaveRam
        assert createdFailedSaveRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSaveRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSaveRam = FailedSaveRam.__init_from_json__(self.failedSaveRam.to_json())
        assert isinstance(createdFailedSaveRam, FailedSaveRam)
        assert createdFailedSaveRam == self.failedSaveRam

        with self.assertRaises(TypeError):
            FailedSaveRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSaveRam = FailedSaveRam.__init_from_bytes__(self.failedSaveRam.to_bytes())
        assert isinstance(createdFailedSaveRam, FailedSaveRam)
        assert createdFailedSaveRam == self.failedSaveRam

        with self.assertRaises(TypeError):
            FailedSaveRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSaveRam, attributeName, newValue)
            assert getattr(self.failedSaveRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveRam, attributeName, badValue)
            assert getattr(self.failedSaveRam, attributeName) == newValue

            self.failedSaveRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSaveRam, attributeName, newValue)
            self.failedSaveRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSaveRam.check_attributes_conformity() == True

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
            value = getattr(self.failedSaveRam, attributeName)
            setattr(self.failedSaveRam, f"_{attributeName}", badValue)
            assert getattr(self.failedSaveRam, f"check_{attributeName}_conformity")() == False
            assert self.failedSaveRam.check_attributes_conformity() == False
            assert self.failedSaveRam.isConform == False
            assert str(self.failedSaveRam) == NOT_CONFORM_TEXT

            setattr(self.failedSaveRam, f"_{attributeName}", value)
            assert getattr(self.failedSaveRam, f"check_{attributeName}_conformity")() == True
            assert self.failedSaveRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSaveRam.set_target_from_instance(source) == True
        assert self.failedSaveRam.targetId == 55
        assert self.failedSaveRam.targetClassUuid == source.uuid
        assert self.failedSaveRam.targetClassName == source.className
        assert self.failedSaveRam.targetClassId == 12
        assert self.failedSaveRam.targetClassCode == 0x120
        assert self.failedSaveRam.targetComponentName == source.componentName
        assert self.failedSaveRam.targetComponentType == source.componentType
        assert self.failedSaveRam.targetSystemId == source.systemId
        assert self.failedSaveRam.targetFolderPath == ""
        assert self.failedSaveRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSaveRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSaveRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedSaveRam.set_target_from_instance(badSource) == False
        assert self.failedSaveRam.targetId == 55

        source._componentName = 123
        assert self.failedSaveRam.set_target_from_instance(source) == False

        self.failedSaveRam.lock()
        assert self.failedSaveRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSaveRam.set_target_from_component(source) == True
        assert self.failedSaveRam.targetId == 55
        assert self.failedSaveRam.targetClassUuid == source.uuid
        assert self.failedSaveRam.targetClassName == source.className
        assert self.failedSaveRam.targetClassId == 12
        assert self.failedSaveRam.targetClassCode == 0x120
        assert self.failedSaveRam.targetComponentName == source.componentName
        assert self.failedSaveRam.targetComponentType == source.componentType
        assert self.failedSaveRam.targetSystemId == source.systemId
        assert self.failedSaveRam.targetFolderPath == ""
        assert self.failedSaveRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSaveRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSaveRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedSaveRam.set_target_from_component(badSource) == False
        assert self.failedSaveRam.targetId == 55

        source._componentName = 123
        assert self.failedSaveRam.set_target_from_component(source) == False

        self.failedSaveRam.lock()
        assert self.failedSaveRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSaveRam.update({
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
        assert self.failedSaveRam.storageName == "new storage"
        assert self.failedSaveRam.storageAction == "loaded"
        assert self.failedSaveRam.targetFolderPath == "data/new"
        assert self.failedSaveRam.targetFolderName == "new"
        assert self.failedSaveRam.targetFolderSize == 200
        assert self.failedSaveRam.targetFolderFileCount == 13
        assert self.failedSaveRam.targetStockageTotalMemory == 2000
        assert self.failedSaveRam.targetStockageAvailableMemory == 100
        assert self.failedSaveRam.targetStockageUsagePercentage == 95.5
        assert self.failedSaveRam.targetComponentName == "new component"
        assert self.failedSaveRam.targetComponentType == "soundCard"
        assert self.failedSaveRam.targetSystemId == 8
        assert self.failedSaveRam.targetId == 43
        assert self.failedSaveRam.targetClassUuid == "new-target-uuid"
        assert self.failedSaveRam.targetClassName == "NewTarget"
        assert self.failedSaveRam.targetClassId == 11
        assert self.failedSaveRam.targetClassCode == 257
        assert self.failedSaveRam.description == "updated"

        assert self.failedSaveRam.update({"unknownKey": 1}) == False
        assert self.failedSaveRam.update("not_a_dict") == False
        assert self.failedSaveRam.update({"readOnly": True}) == True
        assert self.failedSaveRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSaveRam.to_dict()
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
        assert data["checksum"] == self.failedSaveRam.checksum
        assert "checksum" not in self.failedSaveRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSaveRam(readOnly=False)
        assert target.from_dict(self.failedSaveRam.to_dict()) == True
        assert target == self.failedSaveRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSaveRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSaveRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSaveRam)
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
        assert self.failedSaveRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSaveRam.uuid == "restored-uuid"
        assert self.failedSaveRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSaveRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSaveRam.checksum
        assert self.failedSaveRam.restore_identity({}) == False
        assert self.failedSaveRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSaveRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSaveRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSaveRam.clone()
            assert clone.uuid != self.failedSaveRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSaveRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSaveRam = self.build_failedSaveRam(readOnly=True)
        assert lockedFailedSaveRam.unlock() == True
        assert lockedFailedSaveRam.instanceVersion == 2
        assert lockedFailedSaveRam.unlock() == False
        assert lockedFailedSaveRam.instanceVersion == 2
