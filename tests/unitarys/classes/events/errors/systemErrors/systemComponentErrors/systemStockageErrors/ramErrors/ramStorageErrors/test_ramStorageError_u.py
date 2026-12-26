"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.ramStorageError import *

class Test_ramStorageError_u(unittest.TestCase):
    """
        testing class of the RamStorageError

            attribute:
                ramStorageError: class to test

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

    def build_ramStorageError(self, readOnly: bool = False):
        return RamStorageError(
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
            eventType="ramStorageError",
            event="ram storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamStorageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamStorageError",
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
            self.ramStorageError = self.build_ramStorageError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramStorageError, RamStorageError)
        assert isinstance(self.ramStorageError, RamError)
        assert isinstance(self.ramStorageError, RamEvent)
        assert isinstance(self.ramStorageError, SystemStockageStorageError)
        assert isinstance(self.ramStorageError, SystemStockageError)
        assert isinstance(self.ramStorageError, SystemStockageEvent)
        assert isinstance(self.ramStorageError, FolderStorageError)
        assert isinstance(self.ramStorageError, FolderError)
        assert isinstance(self.ramStorageError, FolderEvent)
        assert isinstance(self.ramStorageError, SystemComponentStorageError)
        assert isinstance(self.ramStorageError, SystemComponentError)
        assert isinstance(self.ramStorageError, SystemComponentEvent)
        assert isinstance(self.ramStorageError, ClassStorageError)
        assert isinstance(self.ramStorageError, ClassStorageEvent)
        assert isinstance(self.ramStorageError, ClassError)
        assert isinstance(self.ramStorageError, ClassEvent)
        assert isinstance(self.ramStorageError, Error)
        assert isinstance(self.ramStorageError, Event)
        assert isinstance(self.ramStorageError, MainClass)
        assert isinstance(self.ramStorageError, Exception)

        assert self.ramStorageError.id == 1
        assert self.ramStorageError.storageName == "test storage"
        assert self.ramStorageError.storageAction == "saved"
        assert self.ramStorageError.targetFolderPath == "data/disk"
        assert self.ramStorageError.targetFolderName == "disk"
        assert self.ramStorageError.targetFolderSize == 100
        assert self.ramStorageError.targetFolderFileCount == 12
        assert self.ramStorageError.targetStockageTotalMemory == 1000
        assert self.ramStorageError.targetStockageAvailableMemory == 750
        assert self.ramStorageError.targetStockageUsagePercentage == 25.0
        assert self.ramStorageError.targetComponentName == "test component"
        assert self.ramStorageError.targetComponentType == "graphicCard"
        assert self.ramStorageError.targetSystemId == 7
        assert self.ramStorageError.targetId == 42
        assert self.ramStorageError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramStorageError.targetClassName == "TestTarget"
        assert self.ramStorageError.targetClassId == 10
        assert self.ramStorageError.targetClassCode == 256
        assert self.ramStorageError.eventType == "ramStorageError"
        assert self.ramStorageError.event == "ram storage error"
        assert self.ramStorageError.classType == "RamStorageError"
        assert self.ramStorageError.className == "RamStorageError"
        assert self.ramStorageError.isConform == True

    def test_creation(self):
        defaultRamStorageError = RamStorageError()
        assert defaultRamStorageError.id == 0
        assert defaultRamStorageError.readOnly == True
        assert defaultRamStorageError.storageName == ""
        assert defaultRamStorageError.storageAction == ""
        assert defaultRamStorageError.targetFolderPath == ""
        assert defaultRamStorageError.targetFolderName == ""
        assert defaultRamStorageError.targetFolderSize == -1
        assert defaultRamStorageError.targetFolderFileCount == -1
        assert defaultRamStorageError.targetStockageTotalMemory == -1
        assert defaultRamStorageError.targetStockageAvailableMemory == -1
        assert defaultRamStorageError.targetStockageUsagePercentage == -1.0
        assert defaultRamStorageError.targetComponentName == ""
        assert defaultRamStorageError.targetComponentType == ""
        assert defaultRamStorageError.targetSystemId == 0
        assert defaultRamStorageError.targetId == 0
        assert defaultRamStorageError.targetClassUuid == ""
        assert defaultRamStorageError.targetClassName == ""
        assert defaultRamStorageError.targetClassId == 0
        assert defaultRamStorageError.targetClassCode == 0
        assert defaultRamStorageError.eventType == "ramStorageError"
        assert defaultRamStorageError.event == "ram storage error"
        assert defaultRamStorageError.eventCode == 500
        assert defaultRamStorageError.eventLevel == 2
        assert defaultRamStorageError.classType == "RamStorageError"
        assert defaultRamStorageError.className == "RamStorageError"
        assert defaultRamStorageError.isConform == True

        with self.assertRaises(RamStorageError):
            raise defaultRamStorageError
        with self.assertRaises(RamError):
            raise defaultRamStorageError
        with self.assertRaises(RamEvent):
            raise defaultRamStorageError
        with self.assertRaises(SystemStockageStorageError):
            raise defaultRamStorageError
        with self.assertRaises(SystemStockageError):
            raise defaultRamStorageError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamStorageError
        with self.assertRaises(FolderStorageError):
            raise defaultRamStorageError
        with self.assertRaises(FolderError):
            raise defaultRamStorageError
        with self.assertRaises(FolderEvent):
            raise defaultRamStorageError
        with self.assertRaises(SystemComponentStorageError):
            raise defaultRamStorageError
        with self.assertRaises(SystemComponentError):
            raise defaultRamStorageError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamStorageError
        with self.assertRaises(ClassStorageError):
            raise defaultRamStorageError
        with self.assertRaises(ClassStorageEvent):
            raise defaultRamStorageError
        with self.assertRaises(ClassError):
            raise defaultRamStorageError
        with self.assertRaises(ClassEvent):
            raise defaultRamStorageError
        with self.assertRaises(Error):
            raise defaultRamStorageError
        with self.assertRaises(Event):
            raise defaultRamStorageError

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
                RamStorageError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramStorageError.to_dict()
        createdRamStorageError = RamStorageError.__init_from_dict__(validDict)
        assert isinstance(createdRamStorageError, RamStorageError)
        assert createdRamStorageError == self.ramStorageError
        assert createdRamStorageError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamStorageError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamStorageError = RamStorageError.__init_from_json__(self.ramStorageError.to_json())
        assert isinstance(createdRamStorageError, RamStorageError)
        assert createdRamStorageError == self.ramStorageError

        with self.assertRaises(TypeError):
            RamStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamStorageError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamStorageError = RamStorageError.__init_from_bytes__(self.ramStorageError.to_bytes())
        assert isinstance(createdRamStorageError, RamStorageError)
        assert createdRamStorageError == self.ramStorageError

        with self.assertRaises(TypeError):
            RamStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamStorageError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramStorageError, attributeName, newValue)
            assert getattr(self.ramStorageError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramStorageError, attributeName, badValue)
            assert getattr(self.ramStorageError, attributeName) == newValue

            self.ramStorageError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramStorageError, attributeName, newValue)
            self.ramStorageError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramStorageError.check_attributes_conformity() == True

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
            value = getattr(self.ramStorageError, attributeName)
            setattr(self.ramStorageError, f"_{attributeName}", badValue)
            assert getattr(self.ramStorageError, f"check_{attributeName}_conformity")() == False
            assert self.ramStorageError.check_attributes_conformity() == False
            assert self.ramStorageError.isConform == False
            assert str(self.ramStorageError) == NOT_CONFORM_TEXT

            setattr(self.ramStorageError, f"_{attributeName}", value)
            assert getattr(self.ramStorageError, f"check_{attributeName}_conformity")() == True
            assert self.ramStorageError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramStorageError.set_target_from_instance(source) == True
        assert self.ramStorageError.targetId == 55
        assert self.ramStorageError.targetClassUuid == source.uuid
        assert self.ramStorageError.targetClassName == source.className
        assert self.ramStorageError.targetClassId == 12
        assert self.ramStorageError.targetClassCode == 0x120
        assert self.ramStorageError.targetComponentName == source.componentName
        assert self.ramStorageError.targetComponentType == source.componentType
        assert self.ramStorageError.targetSystemId == source.systemId
        assert self.ramStorageError.targetFolderPath == ""
        assert self.ramStorageError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStorageError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStorageError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStorageError.set_target_from_instance(badSource) == False
        assert self.ramStorageError.targetId == 55

        source._componentName = 123
        assert self.ramStorageError.set_target_from_instance(source) == False

        self.ramStorageError.lock()
        assert self.ramStorageError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramStorageError.set_target_from_component(source) == True
        assert self.ramStorageError.targetId == 55
        assert self.ramStorageError.targetClassUuid == source.uuid
        assert self.ramStorageError.targetClassName == source.className
        assert self.ramStorageError.targetClassId == 12
        assert self.ramStorageError.targetClassCode == 0x120
        assert self.ramStorageError.targetComponentName == source.componentName
        assert self.ramStorageError.targetComponentType == source.componentType
        assert self.ramStorageError.targetSystemId == source.systemId
        assert self.ramStorageError.targetFolderPath == ""
        assert self.ramStorageError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStorageError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStorageError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStorageError.set_target_from_component(badSource) == False
        assert self.ramStorageError.targetId == 55

        source._componentName = 123
        assert self.ramStorageError.set_target_from_component(source) == False

        self.ramStorageError.lock()
        assert self.ramStorageError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramStorageError.update({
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
        assert self.ramStorageError.storageName == "new storage"
        assert self.ramStorageError.storageAction == "loaded"
        assert self.ramStorageError.targetFolderPath == "data/new"
        assert self.ramStorageError.targetFolderName == "new"
        assert self.ramStorageError.targetFolderSize == 200
        assert self.ramStorageError.targetFolderFileCount == 13
        assert self.ramStorageError.targetStockageTotalMemory == 2000
        assert self.ramStorageError.targetStockageAvailableMemory == 100
        assert self.ramStorageError.targetStockageUsagePercentage == 95.5
        assert self.ramStorageError.targetComponentName == "new component"
        assert self.ramStorageError.targetComponentType == "soundCard"
        assert self.ramStorageError.targetSystemId == 8
        assert self.ramStorageError.targetId == 43
        assert self.ramStorageError.targetClassUuid == "new-target-uuid"
        assert self.ramStorageError.targetClassName == "NewTarget"
        assert self.ramStorageError.targetClassId == 11
        assert self.ramStorageError.targetClassCode == 257
        assert self.ramStorageError.description == "updated"

        assert self.ramStorageError.update({"unknownKey": 1}) == False
        assert self.ramStorageError.update("not_a_dict") == False
        assert self.ramStorageError.update({"readOnly": True}) == True
        assert self.ramStorageError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramStorageError.to_dict()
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
        assert data["checksum"] == self.ramStorageError.checksum
        assert "checksum" not in self.ramStorageError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamStorageError(readOnly=False)
        assert target.from_dict(self.ramStorageError.to_dict()) == True
        assert target == self.ramStorageError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramStorageError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramStorageError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramStorageError)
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
        assert self.ramStorageError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramStorageError.uuid == "restored-uuid"
        assert self.ramStorageError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramStorageError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramStorageError.checksum
        assert self.ramStorageError.restore_identity({}) == False
        assert self.ramStorageError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramStorageError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramStorageError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramStorageError.clone()
            assert clone.uuid != self.ramStorageError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramStorageError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamStorageError = self.build_ramStorageError(readOnly=True)
        assert lockedRamStorageError.unlock() == True
        assert lockedRamStorageError.instanceVersion == 2
        assert lockedRamStorageError.unlock() == False
        assert lockedRamStorageError.instanceVersion == 2
