"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedUnregisterRam import *

class Test_failedUnregisterRam_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterRam

            attribute:
                failedUnregisterRam: class to test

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

    def build_failedUnregisterRam(self, readOnly: bool = False):
        return FailedUnregisterRam(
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
            eventType="failedUnregisterRam",
            event="failed unregister ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterRam",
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
            self.failedUnregisterRam = self.build_failedUnregisterRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterRam, FailedUnregisterRam)
        assert isinstance(self.failedUnregisterRam, RamStorageError)
        assert isinstance(self.failedUnregisterRam, RamError)
        assert isinstance(self.failedUnregisterRam, RamEvent)
        assert isinstance(self.failedUnregisterRam, FailedUnregisterSystemStockage)
        assert isinstance(self.failedUnregisterRam, SystemStockageStorageError)
        assert isinstance(self.failedUnregisterRam, SystemStockageError)
        assert isinstance(self.failedUnregisterRam, SystemStockageEvent)
        assert isinstance(self.failedUnregisterRam, FailedUnregisterFolder)
        assert isinstance(self.failedUnregisterRam, FolderStorageError)
        assert isinstance(self.failedUnregisterRam, FolderError)
        assert isinstance(self.failedUnregisterRam, FolderEvent)
        assert isinstance(self.failedUnregisterRam, FailedUnregisterSystemComponent)
        assert isinstance(self.failedUnregisterRam, SystemComponentStorageError)
        assert isinstance(self.failedUnregisterRam, SystemComponentError)
        assert isinstance(self.failedUnregisterRam, SystemComponentEvent)
        assert isinstance(self.failedUnregisterRam, ClassStorageError)
        assert isinstance(self.failedUnregisterRam, ClassStorageEvent)
        assert isinstance(self.failedUnregisterRam, ClassError)
        assert isinstance(self.failedUnregisterRam, ClassEvent)
        assert isinstance(self.failedUnregisterRam, Error)
        assert isinstance(self.failedUnregisterRam, Event)
        assert isinstance(self.failedUnregisterRam, MainClass)
        assert isinstance(self.failedUnregisterRam, Exception)

        assert self.failedUnregisterRam.id == 1
        assert self.failedUnregisterRam.storageName == "test storage"
        assert self.failedUnregisterRam.storageAction == "saved"
        assert self.failedUnregisterRam.targetFolderPath == "data/disk"
        assert self.failedUnregisterRam.targetFolderName == "disk"
        assert self.failedUnregisterRam.targetFolderSize == 100
        assert self.failedUnregisterRam.targetFolderFileCount == 12
        assert self.failedUnregisterRam.targetStockageTotalMemory == 1000
        assert self.failedUnregisterRam.targetStockageAvailableMemory == 750
        assert self.failedUnregisterRam.targetStockageUsagePercentage == 25.0
        assert self.failedUnregisterRam.targetComponentName == "test component"
        assert self.failedUnregisterRam.targetComponentType == "graphicCard"
        assert self.failedUnregisterRam.targetSystemId == 7
        assert self.failedUnregisterRam.targetId == 42
        assert self.failedUnregisterRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnregisterRam.targetClassName == "TestTarget"
        assert self.failedUnregisterRam.targetClassId == 10
        assert self.failedUnregisterRam.targetClassCode == 256
        assert self.failedUnregisterRam.eventType == "failedUnregisterRam"
        assert self.failedUnregisterRam.event == "failed unregister ram"
        assert self.failedUnregisterRam.classType == "FailedUnregisterRam"
        assert self.failedUnregisterRam.className == "FailedUnregisterRam"
        assert self.failedUnregisterRam.isConform == True

    def test_creation(self):
        defaultFailedUnregisterRam = FailedUnregisterRam()
        assert defaultFailedUnregisterRam.id == 0
        assert defaultFailedUnregisterRam.readOnly == True
        assert defaultFailedUnregisterRam.storageName == ""
        assert defaultFailedUnregisterRam.storageAction == "unregister"
        assert defaultFailedUnregisterRam.targetFolderPath == ""
        assert defaultFailedUnregisterRam.targetFolderName == ""
        assert defaultFailedUnregisterRam.targetFolderSize == -1
        assert defaultFailedUnregisterRam.targetFolderFileCount == -1
        assert defaultFailedUnregisterRam.targetStockageTotalMemory == -1
        assert defaultFailedUnregisterRam.targetStockageAvailableMemory == -1
        assert defaultFailedUnregisterRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedUnregisterRam.targetComponentName == ""
        assert defaultFailedUnregisterRam.targetComponentType == ""
        assert defaultFailedUnregisterRam.targetSystemId == 0
        assert defaultFailedUnregisterRam.targetId == 0
        assert defaultFailedUnregisterRam.targetClassUuid == ""
        assert defaultFailedUnregisterRam.targetClassName == ""
        assert defaultFailedUnregisterRam.targetClassId == 0
        assert defaultFailedUnregisterRam.targetClassCode == 0
        assert defaultFailedUnregisterRam.eventType == "ramStorageError"
        assert defaultFailedUnregisterRam.event == "failed unregister ram"
        assert defaultFailedUnregisterRam.eventCode == 500
        assert defaultFailedUnregisterRam.eventLevel == 2
        assert defaultFailedUnregisterRam.classType == "FailedUnregisterRam"
        assert defaultFailedUnregisterRam.className == "FailedUnregisterRam"
        assert defaultFailedUnregisterRam.isConform == True

        with self.assertRaises(FailedUnregisterRam):
            raise defaultFailedUnregisterRam
        with self.assertRaises(RamStorageError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(RamError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(RamEvent):
            raise defaultFailedUnregisterRam
        with self.assertRaises(FailedUnregisterSystemStockage):
            raise defaultFailedUnregisterRam
        with self.assertRaises(SystemStockageStorageError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUnregisterRam
        with self.assertRaises(FailedUnregisterFolder):
            raise defaultFailedUnregisterRam
        with self.assertRaises(FolderStorageError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(FolderError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedUnregisterRam
        with self.assertRaises(FailedUnregisterSystemComponent):
            raise defaultFailedUnregisterRam
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnregisterRam
        with self.assertRaises(ClassStorageError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedUnregisterRam
        with self.assertRaises(ClassError):
            raise defaultFailedUnregisterRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnregisterRam
        with self.assertRaises(Error):
            raise defaultFailedUnregisterRam
        with self.assertRaises(Event):
            raise defaultFailedUnregisterRam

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
                FailedUnregisterRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterRam.to_dict()
        createdFailedUnregisterRam = FailedUnregisterRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnregisterRam, FailedUnregisterRam)
        assert createdFailedUnregisterRam == self.failedUnregisterRam
        assert createdFailedUnregisterRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnregisterRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnregisterRam = FailedUnregisterRam.__init_from_json__(self.failedUnregisterRam.to_json())
        assert isinstance(createdFailedUnregisterRam, FailedUnregisterRam)
        assert createdFailedUnregisterRam == self.failedUnregisterRam

        with self.assertRaises(TypeError):
            FailedUnregisterRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnregisterRam = FailedUnregisterRam.__init_from_bytes__(self.failedUnregisterRam.to_bytes())
        assert isinstance(createdFailedUnregisterRam, FailedUnregisterRam)
        assert createdFailedUnregisterRam == self.failedUnregisterRam

        with self.assertRaises(TypeError):
            FailedUnregisterRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnregisterRam, attributeName, newValue)
            assert getattr(self.failedUnregisterRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterRam, attributeName, badValue)
            assert getattr(self.failedUnregisterRam, attributeName) == newValue

            self.failedUnregisterRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnregisterRam, attributeName, newValue)
            self.failedUnregisterRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnregisterRam.check_attributes_conformity() == True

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
            value = getattr(self.failedUnregisterRam, attributeName)
            setattr(self.failedUnregisterRam, f"_{attributeName}", badValue)
            assert getattr(self.failedUnregisterRam, f"check_{attributeName}_conformity")() == False
            assert self.failedUnregisterRam.check_attributes_conformity() == False
            assert self.failedUnregisterRam.isConform == False
            assert str(self.failedUnregisterRam) == NOT_CONFORM_TEXT

            setattr(self.failedUnregisterRam, f"_{attributeName}", value)
            assert getattr(self.failedUnregisterRam, f"check_{attributeName}_conformity")() == True
            assert self.failedUnregisterRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnregisterRam.set_target_from_instance(source) == True
        assert self.failedUnregisterRam.targetId == 55
        assert self.failedUnregisterRam.targetClassUuid == source.uuid
        assert self.failedUnregisterRam.targetClassName == source.className
        assert self.failedUnregisterRam.targetClassId == 12
        assert self.failedUnregisterRam.targetClassCode == 0x120
        assert self.failedUnregisterRam.targetComponentName == source.componentName
        assert self.failedUnregisterRam.targetComponentType == source.componentType
        assert self.failedUnregisterRam.targetSystemId == source.systemId
        assert self.failedUnregisterRam.targetFolderPath == ""
        assert self.failedUnregisterRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnregisterRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnregisterRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUnregisterRam.set_target_from_instance(badSource) == False
        assert self.failedUnregisterRam.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterRam.set_target_from_instance(source) == False

        self.failedUnregisterRam.lock()
        assert self.failedUnregisterRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnregisterRam.set_target_from_component(source) == True
        assert self.failedUnregisterRam.targetId == 55
        assert self.failedUnregisterRam.targetClassUuid == source.uuid
        assert self.failedUnregisterRam.targetClassName == source.className
        assert self.failedUnregisterRam.targetClassId == 12
        assert self.failedUnregisterRam.targetClassCode == 0x120
        assert self.failedUnregisterRam.targetComponentName == source.componentName
        assert self.failedUnregisterRam.targetComponentType == source.componentType
        assert self.failedUnregisterRam.targetSystemId == source.systemId
        assert self.failedUnregisterRam.targetFolderPath == ""
        assert self.failedUnregisterRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnregisterRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnregisterRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUnregisterRam.set_target_from_component(badSource) == False
        assert self.failedUnregisterRam.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterRam.set_target_from_component(source) == False

        self.failedUnregisterRam.lock()
        assert self.failedUnregisterRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnregisterRam.update({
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
        assert self.failedUnregisterRam.storageName == "new storage"
        assert self.failedUnregisterRam.storageAction == "loaded"
        assert self.failedUnregisterRam.targetFolderPath == "data/new"
        assert self.failedUnregisterRam.targetFolderName == "new"
        assert self.failedUnregisterRam.targetFolderSize == 200
        assert self.failedUnregisterRam.targetFolderFileCount == 13
        assert self.failedUnregisterRam.targetStockageTotalMemory == 2000
        assert self.failedUnregisterRam.targetStockageAvailableMemory == 100
        assert self.failedUnregisterRam.targetStockageUsagePercentage == 95.5
        assert self.failedUnregisterRam.targetComponentName == "new component"
        assert self.failedUnregisterRam.targetComponentType == "soundCard"
        assert self.failedUnregisterRam.targetSystemId == 8
        assert self.failedUnregisterRam.targetId == 43
        assert self.failedUnregisterRam.targetClassUuid == "new-target-uuid"
        assert self.failedUnregisterRam.targetClassName == "NewTarget"
        assert self.failedUnregisterRam.targetClassId == 11
        assert self.failedUnregisterRam.targetClassCode == 257
        assert self.failedUnregisterRam.description == "updated"

        assert self.failedUnregisterRam.update({"unknownKey": 1}) == False
        assert self.failedUnregisterRam.update("not_a_dict") == False
        assert self.failedUnregisterRam.update({"readOnly": True}) == True
        assert self.failedUnregisterRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnregisterRam.to_dict()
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
        assert data["checksum"] == self.failedUnregisterRam.checksum
        assert "checksum" not in self.failedUnregisterRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnregisterRam(readOnly=False)
        assert target.from_dict(self.failedUnregisterRam.to_dict()) == True
        assert target == self.failedUnregisterRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnregisterRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnregisterRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnregisterRam)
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
        assert self.failedUnregisterRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnregisterRam.uuid == "restored-uuid"
        assert self.failedUnregisterRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnregisterRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnregisterRam.checksum
        assert self.failedUnregisterRam.restore_identity({}) == False
        assert self.failedUnregisterRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnregisterRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnregisterRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnregisterRam.clone()
            assert clone.uuid != self.failedUnregisterRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnregisterRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnregisterRam = self.build_failedUnregisterRam(readOnly=True)
        assert lockedFailedUnregisterRam.unlock() == True
        assert lockedFailedUnregisterRam.instanceVersion == 2
        assert lockedFailedUnregisterRam.unlock() == False
        assert lockedFailedUnregisterRam.instanceVersion == 2
