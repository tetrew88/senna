"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.invalidRamChecksum import *

class Test_invalidRamChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidRamChecksum

            attribute:
                invalidRamChecksum: class to test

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
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_invalidRamChecksum(self, readOnly: bool = False):
        return InvalidRamChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidRamChecksum",
            event="invalid ram checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidRamChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidRamChecksum",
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
            self.invalidRamChecksum = self.build_invalidRamChecksum()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.invalidRamChecksum, InvalidRamChecksum)
        assert isinstance(self.invalidRamChecksum, RamAccessError)
        assert isinstance(self.invalidRamChecksum, RamError)
        assert isinstance(self.invalidRamChecksum, RamEvent)
        assert isinstance(self.invalidRamChecksum, InvalidSystemStockageChecksum)
        assert isinstance(self.invalidRamChecksum, SystemStockageAccessError)
        assert isinstance(self.invalidRamChecksum, SystemStockageError)
        assert isinstance(self.invalidRamChecksum, SystemStockageEvent)
        assert isinstance(self.invalidRamChecksum, InvalidFolderChecksum)
        assert isinstance(self.invalidRamChecksum, FolderAccessError)
        assert isinstance(self.invalidRamChecksum, FolderError)
        assert isinstance(self.invalidRamChecksum, FolderEvent)
        assert isinstance(self.invalidRamChecksum, InvalidSystemComponentChecksum)
        assert isinstance(self.invalidRamChecksum, SystemComponentAccessError)
        assert isinstance(self.invalidRamChecksum, SystemComponentError)
        assert isinstance(self.invalidRamChecksum, SystemComponentEvent)
        assert isinstance(self.invalidRamChecksum, ClassAccessError)
        assert isinstance(self.invalidRamChecksum, ClassAccessEvent)
        assert isinstance(self.invalidRamChecksum, ClassError)
        assert isinstance(self.invalidRamChecksum, ClassEvent)
        assert isinstance(self.invalidRamChecksum, Error)
        assert isinstance(self.invalidRamChecksum, Event)
        assert isinstance(self.invalidRamChecksum, MainClass)
        assert isinstance(self.invalidRamChecksum, Exception)

        assert self.invalidRamChecksum.id == 1
        assert self.invalidRamChecksum.expectedChecksum == "aaaaaaaa"
        assert self.invalidRamChecksum.actualChecksum == "bbbbbbbb"
        assert self.invalidRamChecksum.accessorName == "test user"
        assert self.invalidRamChecksum.accessType == "read"
        assert self.invalidRamChecksum.targetFolderPath == "data/disk"
        assert self.invalidRamChecksum.targetFolderName == "disk"
        assert self.invalidRamChecksum.targetFolderSize == 100
        assert self.invalidRamChecksum.targetFolderFileCount == 12
        assert self.invalidRamChecksum.targetStockageTotalMemory == 1000
        assert self.invalidRamChecksum.targetStockageAvailableMemory == 750
        assert self.invalidRamChecksum.targetStockageUsagePercentage == 25.0
        assert self.invalidRamChecksum.targetComponentName == "test component"
        assert self.invalidRamChecksum.targetComponentType == "graphicCard"
        assert self.invalidRamChecksum.targetSystemId == 7
        assert self.invalidRamChecksum.targetId == 42
        assert self.invalidRamChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.invalidRamChecksum.targetClassName == "TestTarget"
        assert self.invalidRamChecksum.targetClassId == 10
        assert self.invalidRamChecksum.targetClassCode == 256
        assert self.invalidRamChecksum.eventType == "invalidRamChecksum"
        assert self.invalidRamChecksum.event == "invalid ram checksum"
        assert self.invalidRamChecksum.classType == "InvalidRamChecksum"
        assert self.invalidRamChecksum.className == "InvalidRamChecksum"
        assert self.invalidRamChecksum.isConform == True

    def test_creation(self):
        defaultInvalidRamChecksum = InvalidRamChecksum()
        assert defaultInvalidRamChecksum.id == 0
        assert defaultInvalidRamChecksum.readOnly == True
        assert defaultInvalidRamChecksum.expectedChecksum == ""
        assert defaultInvalidRamChecksum.actualChecksum == ""
        assert defaultInvalidRamChecksum.accessorName == ""
        assert defaultInvalidRamChecksum.accessType == "verify"
        assert defaultInvalidRamChecksum.targetFolderPath == ""
        assert defaultInvalidRamChecksum.targetFolderName == ""
        assert defaultInvalidRamChecksum.targetFolderSize == -1
        assert defaultInvalidRamChecksum.targetFolderFileCount == -1
        assert defaultInvalidRamChecksum.targetStockageTotalMemory == -1
        assert defaultInvalidRamChecksum.targetStockageAvailableMemory == -1
        assert defaultInvalidRamChecksum.targetStockageUsagePercentage == -1.0
        assert defaultInvalidRamChecksum.targetComponentName == ""
        assert defaultInvalidRamChecksum.targetComponentType == ""
        assert defaultInvalidRamChecksum.targetSystemId == 0
        assert defaultInvalidRamChecksum.targetId == 0
        assert defaultInvalidRamChecksum.targetClassUuid == ""
        assert defaultInvalidRamChecksum.targetClassName == ""
        assert defaultInvalidRamChecksum.targetClassId == 0
        assert defaultInvalidRamChecksum.targetClassCode == 0
        assert defaultInvalidRamChecksum.eventType == "ramAccessError"
        assert defaultInvalidRamChecksum.event == "invalid ram checksum"
        assert defaultInvalidRamChecksum.eventCode == 422
        assert defaultInvalidRamChecksum.eventLevel == 3
        assert defaultInvalidRamChecksum.classType == "InvalidRamChecksum"
        assert defaultInvalidRamChecksum.className == "InvalidRamChecksum"
        assert defaultInvalidRamChecksum.isConform == True

        with self.assertRaises(InvalidRamChecksum):
            raise defaultInvalidRamChecksum
        with self.assertRaises(RamAccessError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(RamError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(RamEvent):
            raise defaultInvalidRamChecksum
        with self.assertRaises(InvalidSystemStockageChecksum):
            raise defaultInvalidRamChecksum
        with self.assertRaises(SystemStockageAccessError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(SystemStockageError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(SystemStockageEvent):
            raise defaultInvalidRamChecksum
        with self.assertRaises(InvalidFolderChecksum):
            raise defaultInvalidRamChecksum
        with self.assertRaises(FolderAccessError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(FolderError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(FolderEvent):
            raise defaultInvalidRamChecksum
        with self.assertRaises(InvalidSystemComponentChecksum):
            raise defaultInvalidRamChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultInvalidRamChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultInvalidRamChecksum
        with self.assertRaises(ClassError):
            raise defaultInvalidRamChecksum
        with self.assertRaises(ClassEvent):
            raise defaultInvalidRamChecksum
        with self.assertRaises(Error):
            raise defaultInvalidRamChecksum
        with self.assertRaises(Event):
            raise defaultInvalidRamChecksum

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
                InvalidRamChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.invalidRamChecksum.to_dict()
        createdInvalidRamChecksum = InvalidRamChecksum.__init_from_dict__(validDict)
        assert isinstance(createdInvalidRamChecksum, InvalidRamChecksum)
        assert createdInvalidRamChecksum == self.invalidRamChecksum
        assert createdInvalidRamChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            InvalidRamChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidRamChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdInvalidRamChecksum = InvalidRamChecksum.__init_from_json__(self.invalidRamChecksum.to_json())
        assert isinstance(createdInvalidRamChecksum, InvalidRamChecksum)
        assert createdInvalidRamChecksum == self.invalidRamChecksum

        with self.assertRaises(TypeError):
            InvalidRamChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidRamChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdInvalidRamChecksum = InvalidRamChecksum.__init_from_bytes__(self.invalidRamChecksum.to_bytes())
        assert isinstance(createdInvalidRamChecksum, InvalidRamChecksum)
        assert createdInvalidRamChecksum == self.invalidRamChecksum

        with self.assertRaises(TypeError):
            InvalidRamChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidRamChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("expectedChecksum", "cccccccc", 123),
            ("actualChecksum", "dddddddd", 123),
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
            setattr(self.invalidRamChecksum, attributeName, newValue)
            assert getattr(self.invalidRamChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidRamChecksum, attributeName, badValue)
            assert getattr(self.invalidRamChecksum, attributeName) == newValue

            self.invalidRamChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.invalidRamChecksum, attributeName, newValue)
            self.invalidRamChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.invalidRamChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
            value = getattr(self.invalidRamChecksum, attributeName)
            setattr(self.invalidRamChecksum, f"_{attributeName}", badValue)
            assert getattr(self.invalidRamChecksum, f"check_{attributeName}_conformity")() == False
            assert self.invalidRamChecksum.check_attributes_conformity() == False
            assert self.invalidRamChecksum.isConform == False
            assert str(self.invalidRamChecksum) == NOT_CONFORM_TEXT

            setattr(self.invalidRamChecksum, f"_{attributeName}", value)
            assert getattr(self.invalidRamChecksum, f"check_{attributeName}_conformity")() == True
            assert self.invalidRamChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.invalidRamChecksum.set_target_from_instance(source) == True
        assert self.invalidRamChecksum.targetId == 55
        assert self.invalidRamChecksum.targetClassUuid == source.uuid
        assert self.invalidRamChecksum.targetClassName == source.className
        assert self.invalidRamChecksum.targetClassId == 12
        assert self.invalidRamChecksum.targetClassCode == 0x120
        assert self.invalidRamChecksum.targetComponentName == source.componentName
        assert self.invalidRamChecksum.targetComponentType == source.componentType
        assert self.invalidRamChecksum.targetSystemId == source.systemId
        assert self.invalidRamChecksum.targetFolderPath == ""
        assert self.invalidRamChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.invalidRamChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.invalidRamChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.invalidRamChecksum.set_target_from_instance(badSource) == False
        assert self.invalidRamChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidRamChecksum.set_target_from_instance(source) == False

        self.invalidRamChecksum.lock()
        assert self.invalidRamChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.invalidRamChecksum.set_target_from_component(source) == True
        assert self.invalidRamChecksum.targetId == 55
        assert self.invalidRamChecksum.targetClassUuid == source.uuid
        assert self.invalidRamChecksum.targetClassName == source.className
        assert self.invalidRamChecksum.targetClassId == 12
        assert self.invalidRamChecksum.targetClassCode == 0x120
        assert self.invalidRamChecksum.targetComponentName == source.componentName
        assert self.invalidRamChecksum.targetComponentType == source.componentType
        assert self.invalidRamChecksum.targetSystemId == source.systemId
        assert self.invalidRamChecksum.targetFolderPath == ""
        assert self.invalidRamChecksum.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.invalidRamChecksum.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.invalidRamChecksum.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.invalidRamChecksum.set_target_from_component(badSource) == False
        assert self.invalidRamChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidRamChecksum.set_target_from_component(source) == False

        self.invalidRamChecksum.lock()
        assert self.invalidRamChecksum.set_target_from_component(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.invalidRamChecksum.verify_instance_checksum(source, "bad checksum") == True
        assert self.invalidRamChecksum.expectedChecksum == "bad checksum"
        assert self.invalidRamChecksum.actualChecksum == source.checksum
        assert self.invalidRamChecksum.targetId == 55

        # good checksum: there is no error to fill
        assert self.invalidRamChecksum.verify_instance_checksum(source, source.checksum) == False
        assert self.invalidRamChecksum.verify_instance_checksum(source, 123) == False
        assert self.invalidRamChecksum.verify_instance_checksum(SystemStockage(), "bad checksum") == False

        source._componentName = 123
        assert self.invalidRamChecksum.verify_instance_checksum(source, "bad checksum") == False

        self.invalidRamChecksum.lock()
        assert self.invalidRamChecksum.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.invalidRamChecksum.update({
            "expectedChecksum": "cccccccc",
            "actualChecksum": "dddddddd",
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
        assert self.invalidRamChecksum.expectedChecksum == "cccccccc"
        assert self.invalidRamChecksum.actualChecksum == "dddddddd"
        assert self.invalidRamChecksum.accessorName == "new user"
        assert self.invalidRamChecksum.accessType == "write"
        assert self.invalidRamChecksum.targetFolderPath == "data/new"
        assert self.invalidRamChecksum.targetFolderName == "new"
        assert self.invalidRamChecksum.targetFolderSize == 200
        assert self.invalidRamChecksum.targetFolderFileCount == 13
        assert self.invalidRamChecksum.targetStockageTotalMemory == 2000
        assert self.invalidRamChecksum.targetStockageAvailableMemory == 100
        assert self.invalidRamChecksum.targetStockageUsagePercentage == 95.5
        assert self.invalidRamChecksum.targetComponentName == "new component"
        assert self.invalidRamChecksum.targetComponentType == "soundCard"
        assert self.invalidRamChecksum.targetSystemId == 8
        assert self.invalidRamChecksum.targetId == 43
        assert self.invalidRamChecksum.targetClassUuid == "new-target-uuid"
        assert self.invalidRamChecksum.targetClassName == "NewTarget"
        assert self.invalidRamChecksum.targetClassId == 11
        assert self.invalidRamChecksum.targetClassCode == 257
        assert self.invalidRamChecksum.description == "updated"

        assert self.invalidRamChecksum.update({"unknownKey": 1}) == False
        assert self.invalidRamChecksum.update("not_a_dict") == False
        assert self.invalidRamChecksum.update({"readOnly": True}) == True
        assert self.invalidRamChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.invalidRamChecksum.to_dict()
        assert data["expectedChecksum"] == "aaaaaaaa"
        assert data["actualChecksum"] == "bbbbbbbb"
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
        assert data["checksum"] == self.invalidRamChecksum.checksum
        assert "checksum" not in self.invalidRamChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = InvalidRamChecksum(readOnly=False)
        assert target.from_dict(self.invalidRamChecksum.to_dict()) == True
        assert target == self.invalidRamChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.invalidRamChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.invalidRamChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.invalidRamChecksum)
        assert "expectedChecksum: aaaaaaaa" in text
        assert "actualChecksum: bbbbbbbb" in text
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
        assert self.invalidRamChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.invalidRamChecksum.uuid == "restored-uuid"
        assert self.invalidRamChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.invalidRamChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.invalidRamChecksum.checksum
        assert self.invalidRamChecksum.restore_identity({}) == False
        assert self.invalidRamChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.invalidRamChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.invalidRamChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.invalidRamChecksum.clone()
            assert clone.uuid != self.invalidRamChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.invalidRamChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedInvalidRamChecksum = self.build_invalidRamChecksum(readOnly=True)
        assert lockedInvalidRamChecksum.unlock() == True
        assert lockedInvalidRamChecksum.instanceVersion == 2
        assert lockedInvalidRamChecksum.unlock() == False
        assert lockedInvalidRamChecksum.instanceVersion == 2
