"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedCheckRamChecksum import *

class Test_failedCheckRamChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckRamChecksum

            attribute:
                failedCheckRamChecksum: class to test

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

    def build_failedCheckRamChecksum(self, readOnly: bool = False):
        return FailedCheckRamChecksum(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="failedCheckRamChecksum",
            event="failed check ram checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckRamChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckRamChecksum",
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
            self.failedCheckRamChecksum = self.build_failedCheckRamChecksum()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckRamChecksum, FailedCheckRamChecksum)
        assert isinstance(self.failedCheckRamChecksum, RamAccessError)
        assert isinstance(self.failedCheckRamChecksum, RamError)
        assert isinstance(self.failedCheckRamChecksum, RamEvent)
        assert isinstance(self.failedCheckRamChecksum, FailedCheckSystemStockageChecksum)
        assert isinstance(self.failedCheckRamChecksum, SystemStockageAccessError)
        assert isinstance(self.failedCheckRamChecksum, SystemStockageError)
        assert isinstance(self.failedCheckRamChecksum, SystemStockageEvent)
        assert isinstance(self.failedCheckRamChecksum, FailedCheckFolderChecksum)
        assert isinstance(self.failedCheckRamChecksum, FolderAccessError)
        assert isinstance(self.failedCheckRamChecksum, FolderError)
        assert isinstance(self.failedCheckRamChecksum, FolderEvent)
        assert isinstance(self.failedCheckRamChecksum, FailedCheckSystemComponentChecksum)
        assert isinstance(self.failedCheckRamChecksum, SystemComponentAccessError)
        assert isinstance(self.failedCheckRamChecksum, SystemComponentError)
        assert isinstance(self.failedCheckRamChecksum, SystemComponentEvent)
        assert isinstance(self.failedCheckRamChecksum, ClassAccessError)
        assert isinstance(self.failedCheckRamChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckRamChecksum, ClassError)
        assert isinstance(self.failedCheckRamChecksum, ClassEvent)
        assert isinstance(self.failedCheckRamChecksum, Error)
        assert isinstance(self.failedCheckRamChecksum, Event)
        assert isinstance(self.failedCheckRamChecksum, MainClass)
        assert isinstance(self.failedCheckRamChecksum, Exception)

        assert self.failedCheckRamChecksum.id == 1
        assert self.failedCheckRamChecksum.accessorName == "test user"
        assert self.failedCheckRamChecksum.accessType == "read"
        assert self.failedCheckRamChecksum.targetFolderPath == "data/disk"
        assert self.failedCheckRamChecksum.targetFolderName == "disk"
        assert self.failedCheckRamChecksum.targetFolderSize == 100
        assert self.failedCheckRamChecksum.targetFolderFileCount == 12
        assert self.failedCheckRamChecksum.targetStockageTotalMemory == 1000
        assert self.failedCheckRamChecksum.targetStockageAvailableMemory == 750
        assert self.failedCheckRamChecksum.targetStockageUsagePercentage == 25.0
        assert self.failedCheckRamChecksum.targetComponentName == "test component"
        assert self.failedCheckRamChecksum.targetComponentType == "graphicCard"
        assert self.failedCheckRamChecksum.targetSystemId == 7
        assert self.failedCheckRamChecksum.targetId == 42
        assert self.failedCheckRamChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckRamChecksum.targetClassName == "TestTarget"
        assert self.failedCheckRamChecksum.targetClassId == 10
        assert self.failedCheckRamChecksum.targetClassCode == 256
        assert self.failedCheckRamChecksum.eventType == "failedCheckRamChecksum"
        assert self.failedCheckRamChecksum.event == "failed check ram checksum"
        assert self.failedCheckRamChecksum.classType == "FailedCheckRamChecksum"
        assert self.failedCheckRamChecksum.className == "FailedCheckRamChecksum"
        assert self.failedCheckRamChecksum.isConform == True

    def test_creation(self):
        defaultFailedCheckRamChecksum = FailedCheckRamChecksum()
        assert defaultFailedCheckRamChecksum.id == 0
        assert defaultFailedCheckRamChecksum.readOnly == True
        assert defaultFailedCheckRamChecksum.accessorName == ""
        assert defaultFailedCheckRamChecksum.accessType == "verify"
        assert defaultFailedCheckRamChecksum.targetFolderPath == ""
        assert defaultFailedCheckRamChecksum.targetFolderName == ""
        assert defaultFailedCheckRamChecksum.targetFolderSize == -1
        assert defaultFailedCheckRamChecksum.targetFolderFileCount == -1
        assert defaultFailedCheckRamChecksum.targetStockageTotalMemory == -1
        assert defaultFailedCheckRamChecksum.targetStockageAvailableMemory == -1
        assert defaultFailedCheckRamChecksum.targetStockageUsagePercentage == -1.0
        assert defaultFailedCheckRamChecksum.targetComponentName == ""
        assert defaultFailedCheckRamChecksum.targetComponentType == ""
        assert defaultFailedCheckRamChecksum.targetSystemId == 0
        assert defaultFailedCheckRamChecksum.targetId == 0
        assert defaultFailedCheckRamChecksum.targetClassUuid == ""
        assert defaultFailedCheckRamChecksum.targetClassName == ""
        assert defaultFailedCheckRamChecksum.targetClassId == 0
        assert defaultFailedCheckRamChecksum.targetClassCode == 0
        assert defaultFailedCheckRamChecksum.eventType == "ramAccessError"
        assert defaultFailedCheckRamChecksum.event == "failed check ram checksum"
        assert defaultFailedCheckRamChecksum.eventCode == 500
        assert defaultFailedCheckRamChecksum.eventLevel == 2
        assert defaultFailedCheckRamChecksum.classType == "FailedCheckRamChecksum"
        assert defaultFailedCheckRamChecksum.className == "FailedCheckRamChecksum"
        assert defaultFailedCheckRamChecksum.isConform == True

        with self.assertRaises(FailedCheckRamChecksum):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(RamAccessError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(RamError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(RamEvent):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(FailedCheckSystemStockageChecksum):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(SystemStockageAccessError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(FailedCheckFolderChecksum):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(FolderAccessError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(FolderError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(FolderEvent):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(FailedCheckSystemComponentChecksum):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(ClassError):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(Error):
            raise defaultFailedCheckRamChecksum
        with self.assertRaises(Event):
            raise defaultFailedCheckRamChecksum

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                FailedCheckRamChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckRamChecksum.to_dict()
        createdFailedCheckRamChecksum = FailedCheckRamChecksum.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckRamChecksum, FailedCheckRamChecksum)
        assert createdFailedCheckRamChecksum == self.failedCheckRamChecksum
        assert createdFailedCheckRamChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckRamChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckRamChecksum = FailedCheckRamChecksum.__init_from_json__(self.failedCheckRamChecksum.to_json())
        assert isinstance(createdFailedCheckRamChecksum, FailedCheckRamChecksum)
        assert createdFailedCheckRamChecksum == self.failedCheckRamChecksum

        with self.assertRaises(TypeError):
            FailedCheckRamChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckRamChecksum = FailedCheckRamChecksum.__init_from_bytes__(self.failedCheckRamChecksum.to_bytes())
        assert isinstance(createdFailedCheckRamChecksum, FailedCheckRamChecksum)
        assert createdFailedCheckRamChecksum == self.failedCheckRamChecksum

        with self.assertRaises(TypeError):
            FailedCheckRamChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.failedCheckRamChecksum, attributeName, newValue)
            assert getattr(self.failedCheckRamChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckRamChecksum, attributeName, badValue)
            assert getattr(self.failedCheckRamChecksum, attributeName) == newValue

            self.failedCheckRamChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckRamChecksum, attributeName, newValue)
            self.failedCheckRamChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckRamChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.failedCheckRamChecksum, attributeName)
            setattr(self.failedCheckRamChecksum, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckRamChecksum, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckRamChecksum.check_attributes_conformity() == False
            assert self.failedCheckRamChecksum.isConform == False
            assert str(self.failedCheckRamChecksum) == NOT_CONFORM_TEXT

            setattr(self.failedCheckRamChecksum, f"_{attributeName}", value)
            assert getattr(self.failedCheckRamChecksum, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckRamChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckRamChecksum.set_target_from_instance(source) == True
        assert self.failedCheckRamChecksum.targetId == 55
        assert self.failedCheckRamChecksum.targetClassUuid == source.uuid
        assert self.failedCheckRamChecksum.targetClassName == source.className
        assert self.failedCheckRamChecksum.targetClassId == 12
        assert self.failedCheckRamChecksum.targetClassCode == 0x120
        assert self.failedCheckRamChecksum.targetComponentName == source.componentName
        assert self.failedCheckRamChecksum.targetComponentType == source.componentType
        assert self.failedCheckRamChecksum.targetSystemId == source.systemId
        assert self.failedCheckRamChecksum.targetFolderPath == ""
        assert self.failedCheckRamChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCheckRamChecksum.set_target_from_instance(badSource) == False
        assert self.failedCheckRamChecksum.targetId == 55

        source._componentName = 123
        assert self.failedCheckRamChecksum.set_target_from_instance(source) == False

        self.failedCheckRamChecksum.lock()
        assert self.failedCheckRamChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckRamChecksum.set_target_from_component(source) == True
        assert self.failedCheckRamChecksum.targetId == 55
        assert self.failedCheckRamChecksum.targetClassUuid == source.uuid
        assert self.failedCheckRamChecksum.targetClassName == source.className
        assert self.failedCheckRamChecksum.targetClassId == 12
        assert self.failedCheckRamChecksum.targetClassCode == 0x120
        assert self.failedCheckRamChecksum.targetComponentName == source.componentName
        assert self.failedCheckRamChecksum.targetComponentType == source.componentType
        assert self.failedCheckRamChecksum.targetSystemId == source.systemId
        assert self.failedCheckRamChecksum.targetFolderPath == ""
        assert self.failedCheckRamChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCheckRamChecksum.set_target_from_component(badSource) == False
        assert self.failedCheckRamChecksum.targetId == 55

        source._componentName = 123
        assert self.failedCheckRamChecksum.set_target_from_component(source) == False

        self.failedCheckRamChecksum.lock()
        assert self.failedCheckRamChecksum.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckRamChecksum.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.failedCheckRamChecksum.accessorName == "new user"
        assert self.failedCheckRamChecksum.accessType == "write"
        assert self.failedCheckRamChecksum.targetFolderPath == "data/new"
        assert self.failedCheckRamChecksum.targetFolderName == "new"
        assert self.failedCheckRamChecksum.targetFolderSize == 200
        assert self.failedCheckRamChecksum.targetFolderFileCount == 13
        assert self.failedCheckRamChecksum.targetStockageTotalMemory == 2000
        assert self.failedCheckRamChecksum.targetStockageAvailableMemory == 100
        assert self.failedCheckRamChecksum.targetStockageUsagePercentage == 95.5
        assert self.failedCheckRamChecksum.targetComponentName == "new component"
        assert self.failedCheckRamChecksum.targetComponentType == "soundCard"
        assert self.failedCheckRamChecksum.targetSystemId == 8
        assert self.failedCheckRamChecksum.targetId == 43
        assert self.failedCheckRamChecksum.targetClassUuid == "new-target-uuid"
        assert self.failedCheckRamChecksum.targetClassName == "NewTarget"
        assert self.failedCheckRamChecksum.targetClassId == 11
        assert self.failedCheckRamChecksum.targetClassCode == 257
        assert self.failedCheckRamChecksum.description == "updated"

        assert self.failedCheckRamChecksum.update({"unknownKey": 1}) == False
        assert self.failedCheckRamChecksum.update("not_a_dict") == False
        assert self.failedCheckRamChecksum.update({"readOnly": True}) == True
        assert self.failedCheckRamChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckRamChecksum.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.failedCheckRamChecksum.checksum
        assert "checksum" not in self.failedCheckRamChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckRamChecksum(readOnly=False)
        assert target.from_dict(self.failedCheckRamChecksum.to_dict()) == True
        assert target == self.failedCheckRamChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckRamChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckRamChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckRamChecksum)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.failedCheckRamChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckRamChecksum.uuid == "restored-uuid"
        assert self.failedCheckRamChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckRamChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckRamChecksum.checksum
        assert self.failedCheckRamChecksum.restore_identity({}) == False
        assert self.failedCheckRamChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckRamChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckRamChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckRamChecksum.clone()
            assert clone.uuid != self.failedCheckRamChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckRamChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckRamChecksum = self.build_failedCheckRamChecksum(readOnly=True)
        assert lockedFailedCheckRamChecksum.unlock() == True
        assert lockedFailedCheckRamChecksum.instanceVersion == 2
        assert lockedFailedCheckRamChecksum.unlock() == False
        assert lockedFailedCheckRamChecksum.instanceVersion == 2
