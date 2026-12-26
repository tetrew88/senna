"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessError import *

class Test_ramAccessError_u(unittest.TestCase):
    """
        testing class of the RamAccessError

            attribute:
                ramAccessError: class to test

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

    def build_ramAccessError(self, readOnly: bool = False):
        return RamAccessError(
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
            eventType="ramAccessError",
            event="ram access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAccessError",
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
            self.ramAccessError = self.build_ramAccessError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramAccessError, RamAccessError)
        assert isinstance(self.ramAccessError, RamError)
        assert isinstance(self.ramAccessError, RamEvent)
        assert isinstance(self.ramAccessError, SystemStockageAccessError)
        assert isinstance(self.ramAccessError, SystemStockageError)
        assert isinstance(self.ramAccessError, SystemStockageEvent)
        assert isinstance(self.ramAccessError, FolderAccessError)
        assert isinstance(self.ramAccessError, FolderError)
        assert isinstance(self.ramAccessError, FolderEvent)
        assert isinstance(self.ramAccessError, SystemComponentAccessError)
        assert isinstance(self.ramAccessError, SystemComponentError)
        assert isinstance(self.ramAccessError, SystemComponentEvent)
        assert isinstance(self.ramAccessError, ClassAccessError)
        assert isinstance(self.ramAccessError, ClassAccessEvent)
        assert isinstance(self.ramAccessError, ClassError)
        assert isinstance(self.ramAccessError, ClassEvent)
        assert isinstance(self.ramAccessError, Error)
        assert isinstance(self.ramAccessError, Event)
        assert isinstance(self.ramAccessError, MainClass)
        assert isinstance(self.ramAccessError, Exception)

        assert self.ramAccessError.id == 1
        assert self.ramAccessError.accessorName == "test user"
        assert self.ramAccessError.accessType == "read"
        assert self.ramAccessError.targetFolderPath == "data/disk"
        assert self.ramAccessError.targetFolderName == "disk"
        assert self.ramAccessError.targetFolderSize == 100
        assert self.ramAccessError.targetFolderFileCount == 12
        assert self.ramAccessError.targetStockageTotalMemory == 1000
        assert self.ramAccessError.targetStockageAvailableMemory == 750
        assert self.ramAccessError.targetStockageUsagePercentage == 25.0
        assert self.ramAccessError.targetComponentName == "test component"
        assert self.ramAccessError.targetComponentType == "graphicCard"
        assert self.ramAccessError.targetSystemId == 7
        assert self.ramAccessError.targetId == 42
        assert self.ramAccessError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramAccessError.targetClassName == "TestTarget"
        assert self.ramAccessError.targetClassId == 10
        assert self.ramAccessError.targetClassCode == 256
        assert self.ramAccessError.eventType == "ramAccessError"
        assert self.ramAccessError.event == "ram access error"
        assert self.ramAccessError.classType == "RamAccessError"
        assert self.ramAccessError.className == "RamAccessError"
        assert self.ramAccessError.isConform == True

    def test_creation(self):
        defaultRamAccessError = RamAccessError()
        assert defaultRamAccessError.id == 0
        assert defaultRamAccessError.readOnly == True
        assert defaultRamAccessError.accessorName == ""
        assert defaultRamAccessError.accessType == "read"
        assert defaultRamAccessError.targetFolderPath == ""
        assert defaultRamAccessError.targetFolderName == ""
        assert defaultRamAccessError.targetFolderSize == -1
        assert defaultRamAccessError.targetFolderFileCount == -1
        assert defaultRamAccessError.targetStockageTotalMemory == -1
        assert defaultRamAccessError.targetStockageAvailableMemory == -1
        assert defaultRamAccessError.targetStockageUsagePercentage == -1.0
        assert defaultRamAccessError.targetComponentName == ""
        assert defaultRamAccessError.targetComponentType == ""
        assert defaultRamAccessError.targetSystemId == 0
        assert defaultRamAccessError.targetId == 0
        assert defaultRamAccessError.targetClassUuid == ""
        assert defaultRamAccessError.targetClassName == ""
        assert defaultRamAccessError.targetClassId == 0
        assert defaultRamAccessError.targetClassCode == 0
        assert defaultRamAccessError.eventType == "ramAccessError"
        assert defaultRamAccessError.event == "ram access error"
        assert defaultRamAccessError.eventCode == 403
        assert defaultRamAccessError.eventLevel == 2
        assert defaultRamAccessError.classType == "RamAccessError"
        assert defaultRamAccessError.className == "RamAccessError"
        assert defaultRamAccessError.isConform == True

        with self.assertRaises(RamAccessError):
            raise defaultRamAccessError
        with self.assertRaises(RamError):
            raise defaultRamAccessError
        with self.assertRaises(RamEvent):
            raise defaultRamAccessError
        with self.assertRaises(SystemStockageAccessError):
            raise defaultRamAccessError
        with self.assertRaises(SystemStockageError):
            raise defaultRamAccessError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamAccessError
        with self.assertRaises(FolderAccessError):
            raise defaultRamAccessError
        with self.assertRaises(FolderError):
            raise defaultRamAccessError
        with self.assertRaises(FolderEvent):
            raise defaultRamAccessError
        with self.assertRaises(SystemComponentAccessError):
            raise defaultRamAccessError
        with self.assertRaises(SystemComponentError):
            raise defaultRamAccessError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamAccessError
        with self.assertRaises(ClassAccessError):
            raise defaultRamAccessError
        with self.assertRaises(ClassAccessEvent):
            raise defaultRamAccessError
        with self.assertRaises(ClassError):
            raise defaultRamAccessError
        with self.assertRaises(ClassEvent):
            raise defaultRamAccessError
        with self.assertRaises(Error):
            raise defaultRamAccessError
        with self.assertRaises(Event):
            raise defaultRamAccessError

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
                RamAccessError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramAccessError.to_dict()
        createdRamAccessError = RamAccessError.__init_from_dict__(validDict)
        assert isinstance(createdRamAccessError, RamAccessError)
        assert createdRamAccessError == self.ramAccessError
        assert createdRamAccessError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamAccessError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamAccessError = RamAccessError.__init_from_json__(self.ramAccessError.to_json())
        assert isinstance(createdRamAccessError, RamAccessError)
        assert createdRamAccessError == self.ramAccessError

        with self.assertRaises(TypeError):
            RamAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamAccessError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamAccessError = RamAccessError.__init_from_bytes__(self.ramAccessError.to_bytes())
        assert isinstance(createdRamAccessError, RamAccessError)
        assert createdRamAccessError == self.ramAccessError

        with self.assertRaises(TypeError):
            RamAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamAccessError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramAccessError, attributeName, newValue)
            assert getattr(self.ramAccessError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramAccessError, attributeName, badValue)
            assert getattr(self.ramAccessError, attributeName) == newValue

            self.ramAccessError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramAccessError, attributeName, newValue)
            self.ramAccessError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramAccessError.check_attributes_conformity() == True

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
            value = getattr(self.ramAccessError, attributeName)
            setattr(self.ramAccessError, f"_{attributeName}", badValue)
            assert getattr(self.ramAccessError, f"check_{attributeName}_conformity")() == False
            assert self.ramAccessError.check_attributes_conformity() == False
            assert self.ramAccessError.isConform == False
            assert str(self.ramAccessError) == NOT_CONFORM_TEXT

            setattr(self.ramAccessError, f"_{attributeName}", value)
            assert getattr(self.ramAccessError, f"check_{attributeName}_conformity")() == True
            assert self.ramAccessError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramAccessError.set_target_from_instance(source) == True
        assert self.ramAccessError.targetId == 55
        assert self.ramAccessError.targetClassUuid == source.uuid
        assert self.ramAccessError.targetClassName == source.className
        assert self.ramAccessError.targetClassId == 12
        assert self.ramAccessError.targetClassCode == 0x120
        assert self.ramAccessError.targetComponentName == source.componentName
        assert self.ramAccessError.targetComponentType == source.componentType
        assert self.ramAccessError.targetSystemId == source.systemId
        assert self.ramAccessError.targetFolderPath == ""
        assert self.ramAccessError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAccessError.set_target_from_instance(badSource) == False
        assert self.ramAccessError.targetId == 55

        source._componentName = 123
        assert self.ramAccessError.set_target_from_instance(source) == False

        self.ramAccessError.lock()
        assert self.ramAccessError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramAccessError.set_target_from_component(source) == True
        assert self.ramAccessError.targetId == 55
        assert self.ramAccessError.targetClassUuid == source.uuid
        assert self.ramAccessError.targetClassName == source.className
        assert self.ramAccessError.targetClassId == 12
        assert self.ramAccessError.targetClassCode == 0x120
        assert self.ramAccessError.targetComponentName == source.componentName
        assert self.ramAccessError.targetComponentType == source.componentType
        assert self.ramAccessError.targetSystemId == source.systemId
        assert self.ramAccessError.targetFolderPath == ""
        assert self.ramAccessError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAccessError.set_target_from_component(badSource) == False
        assert self.ramAccessError.targetId == 55

        source._componentName = 123
        assert self.ramAccessError.set_target_from_component(source) == False

        self.ramAccessError.lock()
        assert self.ramAccessError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramAccessError.update({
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
        assert self.ramAccessError.accessorName == "new user"
        assert self.ramAccessError.accessType == "write"
        assert self.ramAccessError.targetFolderPath == "data/new"
        assert self.ramAccessError.targetFolderName == "new"
        assert self.ramAccessError.targetFolderSize == 200
        assert self.ramAccessError.targetFolderFileCount == 13
        assert self.ramAccessError.targetStockageTotalMemory == 2000
        assert self.ramAccessError.targetStockageAvailableMemory == 100
        assert self.ramAccessError.targetStockageUsagePercentage == 95.5
        assert self.ramAccessError.targetComponentName == "new component"
        assert self.ramAccessError.targetComponentType == "soundCard"
        assert self.ramAccessError.targetSystemId == 8
        assert self.ramAccessError.targetId == 43
        assert self.ramAccessError.targetClassUuid == "new-target-uuid"
        assert self.ramAccessError.targetClassName == "NewTarget"
        assert self.ramAccessError.targetClassId == 11
        assert self.ramAccessError.targetClassCode == 257
        assert self.ramAccessError.description == "updated"

        assert self.ramAccessError.update({"unknownKey": 1}) == False
        assert self.ramAccessError.update("not_a_dict") == False
        assert self.ramAccessError.update({"readOnly": True}) == True
        assert self.ramAccessError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramAccessError.to_dict()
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
        assert data["checksum"] == self.ramAccessError.checksum
        assert "checksum" not in self.ramAccessError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamAccessError(readOnly=False)
        assert target.from_dict(self.ramAccessError.to_dict()) == True
        assert target == self.ramAccessError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramAccessError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramAccessError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramAccessError)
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
        assert self.ramAccessError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramAccessError.uuid == "restored-uuid"
        assert self.ramAccessError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramAccessError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramAccessError.checksum
        assert self.ramAccessError.restore_identity({}) == False
        assert self.ramAccessError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramAccessError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramAccessError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramAccessError.clone()
            assert clone.uuid != self.ramAccessError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramAccessError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamAccessError = self.build_ramAccessError(readOnly=True)
        assert lockedRamAccessError.unlock() == True
        assert lockedRamAccessError.instanceVersion == 2
        assert lockedRamAccessError.unlock() == False
        assert lockedRamAccessError.instanceVersion == 2
