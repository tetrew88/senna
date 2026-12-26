"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedLoadRam import *

class Test_failedLoadRam_u(unittest.TestCase):
    """
        testing class of the FailedLoadRam

            attribute:
                failedLoadRam: class to test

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

    def build_failedLoadRam(self, readOnly: bool = False):
        return FailedLoadRam(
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
            eventType="failedLoadRam",
            event="failed load ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadRam",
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
            self.failedLoadRam = self.build_failedLoadRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLoadRam, FailedLoadRam)
        assert isinstance(self.failedLoadRam, RamStorageError)
        assert isinstance(self.failedLoadRam, RamError)
        assert isinstance(self.failedLoadRam, RamEvent)
        assert isinstance(self.failedLoadRam, FailedLoadSystemStockage)
        assert isinstance(self.failedLoadRam, SystemStockageStorageError)
        assert isinstance(self.failedLoadRam, SystemStockageError)
        assert isinstance(self.failedLoadRam, SystemStockageEvent)
        assert isinstance(self.failedLoadRam, FailedLoadFolder)
        assert isinstance(self.failedLoadRam, FolderStorageError)
        assert isinstance(self.failedLoadRam, FolderError)
        assert isinstance(self.failedLoadRam, FolderEvent)
        assert isinstance(self.failedLoadRam, FailedLoadSystemComponent)
        assert isinstance(self.failedLoadRam, SystemComponentStorageError)
        assert isinstance(self.failedLoadRam, SystemComponentError)
        assert isinstance(self.failedLoadRam, SystemComponentEvent)
        assert isinstance(self.failedLoadRam, ClassStorageError)
        assert isinstance(self.failedLoadRam, ClassStorageEvent)
        assert isinstance(self.failedLoadRam, ClassError)
        assert isinstance(self.failedLoadRam, ClassEvent)
        assert isinstance(self.failedLoadRam, Error)
        assert isinstance(self.failedLoadRam, Event)
        assert isinstance(self.failedLoadRam, MainClass)
        assert isinstance(self.failedLoadRam, Exception)

        assert self.failedLoadRam.id == 1
        assert self.failedLoadRam.storageName == "test storage"
        assert self.failedLoadRam.storageAction == "saved"
        assert self.failedLoadRam.targetFolderPath == "data/disk"
        assert self.failedLoadRam.targetFolderName == "disk"
        assert self.failedLoadRam.targetFolderSize == 100
        assert self.failedLoadRam.targetFolderFileCount == 12
        assert self.failedLoadRam.targetStockageTotalMemory == 1000
        assert self.failedLoadRam.targetStockageAvailableMemory == 750
        assert self.failedLoadRam.targetStockageUsagePercentage == 25.0
        assert self.failedLoadRam.targetComponentName == "test component"
        assert self.failedLoadRam.targetComponentType == "graphicCard"
        assert self.failedLoadRam.targetSystemId == 7
        assert self.failedLoadRam.targetId == 42
        assert self.failedLoadRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLoadRam.targetClassName == "TestTarget"
        assert self.failedLoadRam.targetClassId == 10
        assert self.failedLoadRam.targetClassCode == 256
        assert self.failedLoadRam.eventType == "failedLoadRam"
        assert self.failedLoadRam.event == "failed load ram"
        assert self.failedLoadRam.classType == "FailedLoadRam"
        assert self.failedLoadRam.className == "FailedLoadRam"
        assert self.failedLoadRam.isConform == True

    def test_creation(self):
        defaultFailedLoadRam = FailedLoadRam()
        assert defaultFailedLoadRam.id == 0
        assert defaultFailedLoadRam.readOnly == True
        assert defaultFailedLoadRam.storageName == ""
        assert defaultFailedLoadRam.storageAction == "load"
        assert defaultFailedLoadRam.targetFolderPath == ""
        assert defaultFailedLoadRam.targetFolderName == ""
        assert defaultFailedLoadRam.targetFolderSize == -1
        assert defaultFailedLoadRam.targetFolderFileCount == -1
        assert defaultFailedLoadRam.targetStockageTotalMemory == -1
        assert defaultFailedLoadRam.targetStockageAvailableMemory == -1
        assert defaultFailedLoadRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedLoadRam.targetComponentName == ""
        assert defaultFailedLoadRam.targetComponentType == ""
        assert defaultFailedLoadRam.targetSystemId == 0
        assert defaultFailedLoadRam.targetId == 0
        assert defaultFailedLoadRam.targetClassUuid == ""
        assert defaultFailedLoadRam.targetClassName == ""
        assert defaultFailedLoadRam.targetClassId == 0
        assert defaultFailedLoadRam.targetClassCode == 0
        assert defaultFailedLoadRam.eventType == "ramStorageError"
        assert defaultFailedLoadRam.event == "failed load ram"
        assert defaultFailedLoadRam.eventCode == 500
        assert defaultFailedLoadRam.eventLevel == 2
        assert defaultFailedLoadRam.classType == "FailedLoadRam"
        assert defaultFailedLoadRam.className == "FailedLoadRam"
        assert defaultFailedLoadRam.isConform == True

        with self.assertRaises(FailedLoadRam):
            raise defaultFailedLoadRam
        with self.assertRaises(RamStorageError):
            raise defaultFailedLoadRam
        with self.assertRaises(RamError):
            raise defaultFailedLoadRam
        with self.assertRaises(RamEvent):
            raise defaultFailedLoadRam
        with self.assertRaises(FailedLoadSystemStockage):
            raise defaultFailedLoadRam
        with self.assertRaises(SystemStockageStorageError):
            raise defaultFailedLoadRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedLoadRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedLoadRam
        with self.assertRaises(FailedLoadFolder):
            raise defaultFailedLoadRam
        with self.assertRaises(FolderStorageError):
            raise defaultFailedLoadRam
        with self.assertRaises(FolderError):
            raise defaultFailedLoadRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedLoadRam
        with self.assertRaises(FailedLoadSystemComponent):
            raise defaultFailedLoadRam
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedLoadRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLoadRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLoadRam
        with self.assertRaises(ClassStorageError):
            raise defaultFailedLoadRam
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedLoadRam
        with self.assertRaises(ClassError):
            raise defaultFailedLoadRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedLoadRam
        with self.assertRaises(Error):
            raise defaultFailedLoadRam
        with self.assertRaises(Event):
            raise defaultFailedLoadRam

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
                FailedLoadRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLoadRam.to_dict()
        createdFailedLoadRam = FailedLoadRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedLoadRam, FailedLoadRam)
        assert createdFailedLoadRam == self.failedLoadRam
        assert createdFailedLoadRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLoadRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLoadRam = FailedLoadRam.__init_from_json__(self.failedLoadRam.to_json())
        assert isinstance(createdFailedLoadRam, FailedLoadRam)
        assert createdFailedLoadRam == self.failedLoadRam

        with self.assertRaises(TypeError):
            FailedLoadRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLoadRam = FailedLoadRam.__init_from_bytes__(self.failedLoadRam.to_bytes())
        assert isinstance(createdFailedLoadRam, FailedLoadRam)
        assert createdFailedLoadRam == self.failedLoadRam

        with self.assertRaises(TypeError):
            FailedLoadRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLoadRam, attributeName, newValue)
            assert getattr(self.failedLoadRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadRam, attributeName, badValue)
            assert getattr(self.failedLoadRam, attributeName) == newValue

            self.failedLoadRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLoadRam, attributeName, newValue)
            self.failedLoadRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLoadRam.check_attributes_conformity() == True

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
            value = getattr(self.failedLoadRam, attributeName)
            setattr(self.failedLoadRam, f"_{attributeName}", badValue)
            assert getattr(self.failedLoadRam, f"check_{attributeName}_conformity")() == False
            assert self.failedLoadRam.check_attributes_conformity() == False
            assert self.failedLoadRam.isConform == False
            assert str(self.failedLoadRam) == NOT_CONFORM_TEXT

            setattr(self.failedLoadRam, f"_{attributeName}", value)
            assert getattr(self.failedLoadRam, f"check_{attributeName}_conformity")() == True
            assert self.failedLoadRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLoadRam.set_target_from_instance(source) == True
        assert self.failedLoadRam.targetId == 55
        assert self.failedLoadRam.targetClassUuid == source.uuid
        assert self.failedLoadRam.targetClassName == source.className
        assert self.failedLoadRam.targetClassId == 12
        assert self.failedLoadRam.targetClassCode == 0x120
        assert self.failedLoadRam.targetComponentName == source.componentName
        assert self.failedLoadRam.targetComponentType == source.componentType
        assert self.failedLoadRam.targetSystemId == source.systemId
        assert self.failedLoadRam.targetFolderPath == ""
        assert self.failedLoadRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLoadRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLoadRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedLoadRam.set_target_from_instance(badSource) == False
        assert self.failedLoadRam.targetId == 55

        source._componentName = 123
        assert self.failedLoadRam.set_target_from_instance(source) == False

        self.failedLoadRam.lock()
        assert self.failedLoadRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLoadRam.set_target_from_component(source) == True
        assert self.failedLoadRam.targetId == 55
        assert self.failedLoadRam.targetClassUuid == source.uuid
        assert self.failedLoadRam.targetClassName == source.className
        assert self.failedLoadRam.targetClassId == 12
        assert self.failedLoadRam.targetClassCode == 0x120
        assert self.failedLoadRam.targetComponentName == source.componentName
        assert self.failedLoadRam.targetComponentType == source.componentType
        assert self.failedLoadRam.targetSystemId == source.systemId
        assert self.failedLoadRam.targetFolderPath == ""
        assert self.failedLoadRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLoadRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLoadRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedLoadRam.set_target_from_component(badSource) == False
        assert self.failedLoadRam.targetId == 55

        source._componentName = 123
        assert self.failedLoadRam.set_target_from_component(source) == False

        self.failedLoadRam.lock()
        assert self.failedLoadRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLoadRam.update({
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
        assert self.failedLoadRam.storageName == "new storage"
        assert self.failedLoadRam.storageAction == "loaded"
        assert self.failedLoadRam.targetFolderPath == "data/new"
        assert self.failedLoadRam.targetFolderName == "new"
        assert self.failedLoadRam.targetFolderSize == 200
        assert self.failedLoadRam.targetFolderFileCount == 13
        assert self.failedLoadRam.targetStockageTotalMemory == 2000
        assert self.failedLoadRam.targetStockageAvailableMemory == 100
        assert self.failedLoadRam.targetStockageUsagePercentage == 95.5
        assert self.failedLoadRam.targetComponentName == "new component"
        assert self.failedLoadRam.targetComponentType == "soundCard"
        assert self.failedLoadRam.targetSystemId == 8
        assert self.failedLoadRam.targetId == 43
        assert self.failedLoadRam.targetClassUuid == "new-target-uuid"
        assert self.failedLoadRam.targetClassName == "NewTarget"
        assert self.failedLoadRam.targetClassId == 11
        assert self.failedLoadRam.targetClassCode == 257
        assert self.failedLoadRam.description == "updated"

        assert self.failedLoadRam.update({"unknownKey": 1}) == False
        assert self.failedLoadRam.update("not_a_dict") == False
        assert self.failedLoadRam.update({"readOnly": True}) == True
        assert self.failedLoadRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLoadRam.to_dict()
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
        assert data["checksum"] == self.failedLoadRam.checksum
        assert "checksum" not in self.failedLoadRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLoadRam(readOnly=False)
        assert target.from_dict(self.failedLoadRam.to_dict()) == True
        assert target == self.failedLoadRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLoadRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLoadRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLoadRam)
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
        assert self.failedLoadRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLoadRam.uuid == "restored-uuid"
        assert self.failedLoadRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLoadRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLoadRam.checksum
        assert self.failedLoadRam.restore_identity({}) == False
        assert self.failedLoadRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLoadRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLoadRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLoadRam.clone()
            assert clone.uuid != self.failedLoadRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLoadRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLoadRam = self.build_failedLoadRam(readOnly=True)
        assert lockedFailedLoadRam.unlock() == True
        assert lockedFailedLoadRam.instanceVersion == 2
        assert lockedFailedLoadRam.unlock() == False
        assert lockedFailedLoadRam.instanceVersion == 2
