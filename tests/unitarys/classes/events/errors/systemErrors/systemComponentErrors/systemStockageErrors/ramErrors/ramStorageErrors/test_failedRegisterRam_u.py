"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedRegisterRam import *

class Test_failedRegisterRam_u(unittest.TestCase):
    """
        testing class of the FailedRegisterRam

            attribute:
                failedRegisterRam: class to test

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

    def build_failedRegisterRam(self, readOnly: bool = False):
        return FailedRegisterRam(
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
            eventType="failedRegisterRam",
            event="failed register ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterRam",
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
            self.failedRegisterRam = self.build_failedRegisterRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRegisterRam, FailedRegisterRam)
        assert isinstance(self.failedRegisterRam, RamStorageError)
        assert isinstance(self.failedRegisterRam, RamError)
        assert isinstance(self.failedRegisterRam, RamEvent)
        assert isinstance(self.failedRegisterRam, FailedRegisterSystemStockage)
        assert isinstance(self.failedRegisterRam, SystemStockageStorageError)
        assert isinstance(self.failedRegisterRam, SystemStockageError)
        assert isinstance(self.failedRegisterRam, SystemStockageEvent)
        assert isinstance(self.failedRegisterRam, FailedRegisterFolder)
        assert isinstance(self.failedRegisterRam, FolderStorageError)
        assert isinstance(self.failedRegisterRam, FolderError)
        assert isinstance(self.failedRegisterRam, FolderEvent)
        assert isinstance(self.failedRegisterRam, FailedRegisterSystemComponent)
        assert isinstance(self.failedRegisterRam, SystemComponentStorageError)
        assert isinstance(self.failedRegisterRam, SystemComponentError)
        assert isinstance(self.failedRegisterRam, SystemComponentEvent)
        assert isinstance(self.failedRegisterRam, ClassStorageError)
        assert isinstance(self.failedRegisterRam, ClassStorageEvent)
        assert isinstance(self.failedRegisterRam, ClassError)
        assert isinstance(self.failedRegisterRam, ClassEvent)
        assert isinstance(self.failedRegisterRam, Error)
        assert isinstance(self.failedRegisterRam, Event)
        assert isinstance(self.failedRegisterRam, MainClass)
        assert isinstance(self.failedRegisterRam, Exception)

        assert self.failedRegisterRam.id == 1
        assert self.failedRegisterRam.storageName == "test storage"
        assert self.failedRegisterRam.storageAction == "saved"
        assert self.failedRegisterRam.targetFolderPath == "data/disk"
        assert self.failedRegisterRam.targetFolderName == "disk"
        assert self.failedRegisterRam.targetFolderSize == 100
        assert self.failedRegisterRam.targetFolderFileCount == 12
        assert self.failedRegisterRam.targetStockageTotalMemory == 1000
        assert self.failedRegisterRam.targetStockageAvailableMemory == 750
        assert self.failedRegisterRam.targetStockageUsagePercentage == 25.0
        assert self.failedRegisterRam.targetComponentName == "test component"
        assert self.failedRegisterRam.targetComponentType == "graphicCard"
        assert self.failedRegisterRam.targetSystemId == 7
        assert self.failedRegisterRam.targetId == 42
        assert self.failedRegisterRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRegisterRam.targetClassName == "TestTarget"
        assert self.failedRegisterRam.targetClassId == 10
        assert self.failedRegisterRam.targetClassCode == 256
        assert self.failedRegisterRam.eventType == "failedRegisterRam"
        assert self.failedRegisterRam.event == "failed register ram"
        assert self.failedRegisterRam.classType == "FailedRegisterRam"
        assert self.failedRegisterRam.className == "FailedRegisterRam"
        assert self.failedRegisterRam.isConform == True

    def test_creation(self):
        defaultFailedRegisterRam = FailedRegisterRam()
        assert defaultFailedRegisterRam.id == 0
        assert defaultFailedRegisterRam.readOnly == True
        assert defaultFailedRegisterRam.storageName == ""
        assert defaultFailedRegisterRam.storageAction == "register"
        assert defaultFailedRegisterRam.targetFolderPath == ""
        assert defaultFailedRegisterRam.targetFolderName == ""
        assert defaultFailedRegisterRam.targetFolderSize == -1
        assert defaultFailedRegisterRam.targetFolderFileCount == -1
        assert defaultFailedRegisterRam.targetStockageTotalMemory == -1
        assert defaultFailedRegisterRam.targetStockageAvailableMemory == -1
        assert defaultFailedRegisterRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedRegisterRam.targetComponentName == ""
        assert defaultFailedRegisterRam.targetComponentType == ""
        assert defaultFailedRegisterRam.targetSystemId == 0
        assert defaultFailedRegisterRam.targetId == 0
        assert defaultFailedRegisterRam.targetClassUuid == ""
        assert defaultFailedRegisterRam.targetClassName == ""
        assert defaultFailedRegisterRam.targetClassId == 0
        assert defaultFailedRegisterRam.targetClassCode == 0
        assert defaultFailedRegisterRam.eventType == "ramStorageError"
        assert defaultFailedRegisterRam.event == "failed register ram"
        assert defaultFailedRegisterRam.eventCode == 500
        assert defaultFailedRegisterRam.eventLevel == 2
        assert defaultFailedRegisterRam.classType == "FailedRegisterRam"
        assert defaultFailedRegisterRam.className == "FailedRegisterRam"
        assert defaultFailedRegisterRam.isConform == True

        with self.assertRaises(FailedRegisterRam):
            raise defaultFailedRegisterRam
        with self.assertRaises(RamStorageError):
            raise defaultFailedRegisterRam
        with self.assertRaises(RamError):
            raise defaultFailedRegisterRam
        with self.assertRaises(RamEvent):
            raise defaultFailedRegisterRam
        with self.assertRaises(FailedRegisterSystemStockage):
            raise defaultFailedRegisterRam
        with self.assertRaises(SystemStockageStorageError):
            raise defaultFailedRegisterRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedRegisterRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedRegisterRam
        with self.assertRaises(FailedRegisterFolder):
            raise defaultFailedRegisterRam
        with self.assertRaises(FolderStorageError):
            raise defaultFailedRegisterRam
        with self.assertRaises(FolderError):
            raise defaultFailedRegisterRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedRegisterRam
        with self.assertRaises(FailedRegisterSystemComponent):
            raise defaultFailedRegisterRam
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedRegisterRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRegisterRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRegisterRam
        with self.assertRaises(ClassStorageError):
            raise defaultFailedRegisterRam
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedRegisterRam
        with self.assertRaises(ClassError):
            raise defaultFailedRegisterRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedRegisterRam
        with self.assertRaises(Error):
            raise defaultFailedRegisterRam
        with self.assertRaises(Event):
            raise defaultFailedRegisterRam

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
                FailedRegisterRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRegisterRam.to_dict()
        createdFailedRegisterRam = FailedRegisterRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedRegisterRam, FailedRegisterRam)
        assert createdFailedRegisterRam == self.failedRegisterRam
        assert createdFailedRegisterRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRegisterRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRegisterRam = FailedRegisterRam.__init_from_json__(self.failedRegisterRam.to_json())
        assert isinstance(createdFailedRegisterRam, FailedRegisterRam)
        assert createdFailedRegisterRam == self.failedRegisterRam

        with self.assertRaises(TypeError):
            FailedRegisterRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRegisterRam = FailedRegisterRam.__init_from_bytes__(self.failedRegisterRam.to_bytes())
        assert isinstance(createdFailedRegisterRam, FailedRegisterRam)
        assert createdFailedRegisterRam == self.failedRegisterRam

        with self.assertRaises(TypeError):
            FailedRegisterRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRegisterRam, attributeName, newValue)
            assert getattr(self.failedRegisterRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterRam, attributeName, badValue)
            assert getattr(self.failedRegisterRam, attributeName) == newValue

            self.failedRegisterRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRegisterRam, attributeName, newValue)
            self.failedRegisterRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRegisterRam.check_attributes_conformity() == True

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
            value = getattr(self.failedRegisterRam, attributeName)
            setattr(self.failedRegisterRam, f"_{attributeName}", badValue)
            assert getattr(self.failedRegisterRam, f"check_{attributeName}_conformity")() == False
            assert self.failedRegisterRam.check_attributes_conformity() == False
            assert self.failedRegisterRam.isConform == False
            assert str(self.failedRegisterRam) == NOT_CONFORM_TEXT

            setattr(self.failedRegisterRam, f"_{attributeName}", value)
            assert getattr(self.failedRegisterRam, f"check_{attributeName}_conformity")() == True
            assert self.failedRegisterRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRegisterRam.set_target_from_instance(source) == True
        assert self.failedRegisterRam.targetId == 55
        assert self.failedRegisterRam.targetClassUuid == source.uuid
        assert self.failedRegisterRam.targetClassName == source.className
        assert self.failedRegisterRam.targetClassId == 12
        assert self.failedRegisterRam.targetClassCode == 0x120
        assert self.failedRegisterRam.targetComponentName == source.componentName
        assert self.failedRegisterRam.targetComponentType == source.componentType
        assert self.failedRegisterRam.targetSystemId == source.systemId
        assert self.failedRegisterRam.targetFolderPath == ""
        assert self.failedRegisterRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRegisterRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRegisterRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedRegisterRam.set_target_from_instance(badSource) == False
        assert self.failedRegisterRam.targetId == 55

        source._componentName = 123
        assert self.failedRegisterRam.set_target_from_instance(source) == False

        self.failedRegisterRam.lock()
        assert self.failedRegisterRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRegisterRam.set_target_from_component(source) == True
        assert self.failedRegisterRam.targetId == 55
        assert self.failedRegisterRam.targetClassUuid == source.uuid
        assert self.failedRegisterRam.targetClassName == source.className
        assert self.failedRegisterRam.targetClassId == 12
        assert self.failedRegisterRam.targetClassCode == 0x120
        assert self.failedRegisterRam.targetComponentName == source.componentName
        assert self.failedRegisterRam.targetComponentType == source.componentType
        assert self.failedRegisterRam.targetSystemId == source.systemId
        assert self.failedRegisterRam.targetFolderPath == ""
        assert self.failedRegisterRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRegisterRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRegisterRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedRegisterRam.set_target_from_component(badSource) == False
        assert self.failedRegisterRam.targetId == 55

        source._componentName = 123
        assert self.failedRegisterRam.set_target_from_component(source) == False

        self.failedRegisterRam.lock()
        assert self.failedRegisterRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRegisterRam.update({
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
        assert self.failedRegisterRam.storageName == "new storage"
        assert self.failedRegisterRam.storageAction == "loaded"
        assert self.failedRegisterRam.targetFolderPath == "data/new"
        assert self.failedRegisterRam.targetFolderName == "new"
        assert self.failedRegisterRam.targetFolderSize == 200
        assert self.failedRegisterRam.targetFolderFileCount == 13
        assert self.failedRegisterRam.targetStockageTotalMemory == 2000
        assert self.failedRegisterRam.targetStockageAvailableMemory == 100
        assert self.failedRegisterRam.targetStockageUsagePercentage == 95.5
        assert self.failedRegisterRam.targetComponentName == "new component"
        assert self.failedRegisterRam.targetComponentType == "soundCard"
        assert self.failedRegisterRam.targetSystemId == 8
        assert self.failedRegisterRam.targetId == 43
        assert self.failedRegisterRam.targetClassUuid == "new-target-uuid"
        assert self.failedRegisterRam.targetClassName == "NewTarget"
        assert self.failedRegisterRam.targetClassId == 11
        assert self.failedRegisterRam.targetClassCode == 257
        assert self.failedRegisterRam.description == "updated"

        assert self.failedRegisterRam.update({"unknownKey": 1}) == False
        assert self.failedRegisterRam.update("not_a_dict") == False
        assert self.failedRegisterRam.update({"readOnly": True}) == True
        assert self.failedRegisterRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRegisterRam.to_dict()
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
        assert data["checksum"] == self.failedRegisterRam.checksum
        assert "checksum" not in self.failedRegisterRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRegisterRam(readOnly=False)
        assert target.from_dict(self.failedRegisterRam.to_dict()) == True
        assert target == self.failedRegisterRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRegisterRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRegisterRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRegisterRam)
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
        assert self.failedRegisterRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRegisterRam.uuid == "restored-uuid"
        assert self.failedRegisterRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRegisterRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRegisterRam.checksum
        assert self.failedRegisterRam.restore_identity({}) == False
        assert self.failedRegisterRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRegisterRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRegisterRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRegisterRam.clone()
            assert clone.uuid != self.failedRegisterRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRegisterRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRegisterRam = self.build_failedRegisterRam(readOnly=True)
        assert lockedFailedRegisterRam.unlock() == True
        assert lockedFailedRegisterRam.instanceVersion == 2
        assert lockedFailedRegisterRam.unlock() == False
        assert lockedFailedRegisterRam.instanceVersion == 2
