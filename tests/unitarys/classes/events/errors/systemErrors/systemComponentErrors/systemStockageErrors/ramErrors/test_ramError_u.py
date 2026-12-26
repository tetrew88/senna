"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramError import *

class Test_ramError_u(unittest.TestCase):
    """
        testing class of the RamError

            attribute:
                ramError: class to test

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

    def build_ramError(self, readOnly: bool = False):
        return RamError(
            id=1,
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
            eventType="ramError",
            event="ram error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamError",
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
            self.ramError = self.build_ramError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramError, RamError)
        assert isinstance(self.ramError, SystemStockageError)
        assert isinstance(self.ramError, FolderError)
        assert isinstance(self.ramError, SystemComponentError)
        assert isinstance(self.ramError, ClassError)
        assert isinstance(self.ramError, Error)
        assert isinstance(self.ramError, RamEvent)
        assert isinstance(self.ramError, SystemStockageEvent)
        assert isinstance(self.ramError, FolderEvent)
        assert isinstance(self.ramError, SystemComponentEvent)
        assert isinstance(self.ramError, ClassEvent)
        assert isinstance(self.ramError, Event)
        assert isinstance(self.ramError, MainClass)
        assert isinstance(self.ramError, Exception)

        assert self.ramError.id == 1
        assert self.ramError.targetFolderPath == "data/disk"
        assert self.ramError.targetFolderName == "disk"
        assert self.ramError.targetFolderSize == 100
        assert self.ramError.targetFolderFileCount == 12
        assert self.ramError.targetStockageTotalMemory == 1000
        assert self.ramError.targetStockageAvailableMemory == 750
        assert self.ramError.targetStockageUsagePercentage == 25.0
        assert self.ramError.targetComponentName == "test component"
        assert self.ramError.targetComponentType == "graphicCard"
        assert self.ramError.targetSystemId == 7
        assert self.ramError.targetId == 42
        assert self.ramError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramError.targetClassName == "TestTarget"
        assert self.ramError.targetClassId == 10
        assert self.ramError.targetClassCode == 256
        assert self.ramError.eventType == "ramError"
        assert self.ramError.event == "ram error"
        assert self.ramError.classType == "RamError"
        assert self.ramError.className == "RamError"
        assert self.ramError.isConform == True

    def test_creation(self):
        defaultRamError = RamError()
        assert defaultRamError.id == 0
        assert defaultRamError.readOnly == True
        assert defaultRamError.targetFolderPath == ""
        assert defaultRamError.targetFolderName == ""
        assert defaultRamError.targetFolderSize == -1
        assert defaultRamError.targetFolderFileCount == -1
        assert defaultRamError.targetStockageTotalMemory == -1
        assert defaultRamError.targetStockageAvailableMemory == -1
        assert defaultRamError.targetStockageUsagePercentage == -1.0
        assert defaultRamError.targetComponentName == ""
        assert defaultRamError.targetComponentType == ""
        assert defaultRamError.targetSystemId == 0
        assert defaultRamError.targetId == 0
        assert defaultRamError.targetClassUuid == ""
        assert defaultRamError.targetClassName == ""
        assert defaultRamError.targetClassId == 0
        assert defaultRamError.targetClassCode == 0
        assert defaultRamError.eventType == "ramError"
        assert defaultRamError.event == "ram error"
        assert defaultRamError.eventCode == 0
        assert defaultRamError.eventLevel == 0
        assert defaultRamError.classType == "RamError"
        assert defaultRamError.className == "RamError"
        assert defaultRamError.isConform == True

        with self.assertRaises(RamError):
            raise defaultRamError
        with self.assertRaises(SystemStockageError):
            raise defaultRamError
        with self.assertRaises(FolderError):
            raise defaultRamError
        with self.assertRaises(SystemComponentError):
            raise defaultRamError
        with self.assertRaises(ClassError):
            raise defaultRamError
        with self.assertRaises(Error):
            raise defaultRamError
        with self.assertRaises(RamEvent):
            raise defaultRamError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamError
        with self.assertRaises(FolderEvent):
            raise defaultRamError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamError
        with self.assertRaises(ClassEvent):
            raise defaultRamError
        with self.assertRaises(Event):
            raise defaultRamError

        for attributeName, badValue in [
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
                RamError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramError.to_dict()
        createdRamError = RamError.__init_from_dict__(validDict)
        assert isinstance(createdRamError, RamError)
        assert createdRamError == self.ramError
        assert createdRamError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamError = RamError.__init_from_json__(self.ramError.to_json())
        assert isinstance(createdRamError, RamError)
        assert createdRamError == self.ramError

        with self.assertRaises(TypeError):
            RamError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamError = RamError.__init_from_bytes__(self.ramError.to_bytes())
        assert isinstance(createdRamError, RamError)
        assert createdRamError == self.ramError

        with self.assertRaises(TypeError):
            RamError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.ramError, attributeName, newValue)
            assert getattr(self.ramError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramError, attributeName, badValue)
            assert getattr(self.ramError, attributeName) == newValue

            self.ramError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramError, attributeName, newValue)
            self.ramError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramError.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.ramError, attributeName)
            setattr(self.ramError, f"_{attributeName}", badValue)
            assert getattr(self.ramError, f"check_{attributeName}_conformity")() == False
            assert self.ramError.check_attributes_conformity() == False
            assert self.ramError.isConform == False
            assert str(self.ramError) == NOT_CONFORM_TEXT

            setattr(self.ramError, f"_{attributeName}", value)
            assert getattr(self.ramError, f"check_{attributeName}_conformity")() == True
            assert self.ramError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramError.set_target_from_instance(source) == True
        assert self.ramError.targetId == 55
        assert self.ramError.targetClassUuid == source.uuid
        assert self.ramError.targetClassName == source.className
        assert self.ramError.targetClassId == 12
        assert self.ramError.targetClassCode == 0x120
        assert self.ramError.targetComponentName == source.componentName
        assert self.ramError.targetComponentType == source.componentType
        assert self.ramError.targetSystemId == source.systemId
        assert self.ramError.targetFolderPath == ""
        assert self.ramError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramError.set_target_from_instance(badSource) == False
        assert self.ramError.targetId == 55

        source._componentName = 123
        assert self.ramError.set_target_from_instance(source) == False

        self.ramError.lock()
        assert self.ramError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramError.set_target_from_component(source) == True
        assert self.ramError.targetId == 55
        assert self.ramError.targetClassUuid == source.uuid
        assert self.ramError.targetClassName == source.className
        assert self.ramError.targetClassId == 12
        assert self.ramError.targetClassCode == 0x120
        assert self.ramError.targetComponentName == source.componentName
        assert self.ramError.targetComponentType == source.componentType
        assert self.ramError.targetSystemId == source.systemId
        assert self.ramError.targetFolderPath == ""
        assert self.ramError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramError.set_target_from_component(badSource) == False
        assert self.ramError.targetId == 55

        source._componentName = 123
        assert self.ramError.set_target_from_component(source) == False

        self.ramError.lock()
        assert self.ramError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramError.update({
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
        assert self.ramError.targetFolderPath == "data/new"
        assert self.ramError.targetFolderName == "new"
        assert self.ramError.targetFolderSize == 200
        assert self.ramError.targetFolderFileCount == 13
        assert self.ramError.targetStockageTotalMemory == 2000
        assert self.ramError.targetStockageAvailableMemory == 100
        assert self.ramError.targetStockageUsagePercentage == 95.5
        assert self.ramError.targetComponentName == "new component"
        assert self.ramError.targetComponentType == "soundCard"
        assert self.ramError.targetSystemId == 8
        assert self.ramError.targetId == 43
        assert self.ramError.targetClassUuid == "new-target-uuid"
        assert self.ramError.targetClassName == "NewTarget"
        assert self.ramError.targetClassId == 11
        assert self.ramError.targetClassCode == 257
        assert self.ramError.description == "updated"

        assert self.ramError.update({"unknownKey": 1}) == False
        assert self.ramError.update("not_a_dict") == False
        assert self.ramError.update({"readOnly": True}) == True
        assert self.ramError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramError.to_dict()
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
        assert data["checksum"] == self.ramError.checksum
        assert "checksum" not in self.ramError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamError(readOnly=False)
        assert target.from_dict(self.ramError.to_dict()) == True
        assert target == self.ramError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramError)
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
        assert self.ramError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramError.uuid == "restored-uuid"
        assert self.ramError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramError.checksum
        assert self.ramError.restore_identity({}) == False
        assert self.ramError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramError.clone()
            assert clone.uuid != self.ramError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamError = self.build_ramError(readOnly=True)
        assert lockedRamError.unlock() == True
        assert lockedRamError.instanceVersion == 2
        assert lockedRamError.unlock() == False
        assert lockedRamError.instanceVersion == 2
