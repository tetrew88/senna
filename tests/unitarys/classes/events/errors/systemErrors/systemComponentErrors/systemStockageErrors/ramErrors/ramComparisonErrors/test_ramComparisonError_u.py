"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.ramComparisonError import *

class Test_ramComparisonError_u(unittest.TestCase):
    """
        testing class of the RamComparisonError

            attribute:
                ramComparisonError: class to test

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

    def build_ramComparisonError(self, readOnly: bool = False):
        return RamComparisonError(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="ramComparisonError",
            event="ram comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamComparisonError",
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
            self.ramComparisonError = self.build_ramComparisonError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramComparisonError, RamComparisonError)
        assert isinstance(self.ramComparisonError, RamError)
        assert isinstance(self.ramComparisonError, RamEvent)
        assert isinstance(self.ramComparisonError, SystemStockageComparisonError)
        assert isinstance(self.ramComparisonError, SystemStockageError)
        assert isinstance(self.ramComparisonError, SystemStockageEvent)
        assert isinstance(self.ramComparisonError, FolderComparisonError)
        assert isinstance(self.ramComparisonError, FolderError)
        assert isinstance(self.ramComparisonError, FolderEvent)
        assert isinstance(self.ramComparisonError, SystemComponentComparisonError)
        assert isinstance(self.ramComparisonError, SystemComponentError)
        assert isinstance(self.ramComparisonError, SystemComponentEvent)
        assert isinstance(self.ramComparisonError, ClassComparisonError)
        assert isinstance(self.ramComparisonError, ClassComparisonEvent)
        assert isinstance(self.ramComparisonError, ClassError)
        assert isinstance(self.ramComparisonError, ClassEvent)
        assert isinstance(self.ramComparisonError, Error)
        assert isinstance(self.ramComparisonError, Event)
        assert isinstance(self.ramComparisonError, MainClass)
        assert isinstance(self.ramComparisonError, Exception)

        assert self.ramComparisonError.id == 1
        assert self.ramComparisonError.comparedId == 50
        assert self.ramComparisonError.comparedClassUuid == "test-compared-uuid"
        assert self.ramComparisonError.comparedClassName == "TestCompared"
        assert self.ramComparisonError.comparedClassId == 14
        assert self.ramComparisonError.comparedClassCode == 320
        assert self.ramComparisonError.targetFolderPath == "data/disk"
        assert self.ramComparisonError.targetFolderName == "disk"
        assert self.ramComparisonError.targetFolderSize == 100
        assert self.ramComparisonError.targetFolderFileCount == 12
        assert self.ramComparisonError.targetStockageTotalMemory == 1000
        assert self.ramComparisonError.targetStockageAvailableMemory == 750
        assert self.ramComparisonError.targetStockageUsagePercentage == 25.0
        assert self.ramComparisonError.targetComponentName == "test component"
        assert self.ramComparisonError.targetComponentType == "graphicCard"
        assert self.ramComparisonError.targetSystemId == 7
        assert self.ramComparisonError.targetId == 42
        assert self.ramComparisonError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramComparisonError.targetClassName == "TestTarget"
        assert self.ramComparisonError.targetClassId == 10
        assert self.ramComparisonError.targetClassCode == 256
        assert self.ramComparisonError.eventType == "ramComparisonError"
        assert self.ramComparisonError.event == "ram comparison error"
        assert self.ramComparisonError.classType == "RamComparisonError"
        assert self.ramComparisonError.className == "RamComparisonError"
        assert self.ramComparisonError.isConform == True

    def test_creation(self):
        defaultRamComparisonError = RamComparisonError()
        assert defaultRamComparisonError.id == 0
        assert defaultRamComparisonError.readOnly == True
        assert defaultRamComparisonError.comparedId == 0
        assert defaultRamComparisonError.comparedClassUuid == ""
        assert defaultRamComparisonError.comparedClassName == ""
        assert defaultRamComparisonError.comparedClassId == 0
        assert defaultRamComparisonError.comparedClassCode == 0
        assert defaultRamComparisonError.targetFolderPath == ""
        assert defaultRamComparisonError.targetFolderName == ""
        assert defaultRamComparisonError.targetFolderSize == -1
        assert defaultRamComparisonError.targetFolderFileCount == -1
        assert defaultRamComparisonError.targetStockageTotalMemory == -1
        assert defaultRamComparisonError.targetStockageAvailableMemory == -1
        assert defaultRamComparisonError.targetStockageUsagePercentage == -1.0
        assert defaultRamComparisonError.targetComponentName == ""
        assert defaultRamComparisonError.targetComponentType == ""
        assert defaultRamComparisonError.targetSystemId == 0
        assert defaultRamComparisonError.targetId == 0
        assert defaultRamComparisonError.targetClassUuid == ""
        assert defaultRamComparisonError.targetClassName == ""
        assert defaultRamComparisonError.targetClassId == 0
        assert defaultRamComparisonError.targetClassCode == 0
        assert defaultRamComparisonError.eventType == "ramComparisonError"
        assert defaultRamComparisonError.event == "ram comparison error"
        assert defaultRamComparisonError.eventCode == 500
        assert defaultRamComparisonError.eventLevel == 2
        assert defaultRamComparisonError.classType == "RamComparisonError"
        assert defaultRamComparisonError.className == "RamComparisonError"
        assert defaultRamComparisonError.isConform == True

        with self.assertRaises(RamComparisonError):
            raise defaultRamComparisonError
        with self.assertRaises(RamError):
            raise defaultRamComparisonError
        with self.assertRaises(RamEvent):
            raise defaultRamComparisonError
        with self.assertRaises(SystemStockageComparisonError):
            raise defaultRamComparisonError
        with self.assertRaises(SystemStockageError):
            raise defaultRamComparisonError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamComparisonError
        with self.assertRaises(FolderComparisonError):
            raise defaultRamComparisonError
        with self.assertRaises(FolderError):
            raise defaultRamComparisonError
        with self.assertRaises(FolderEvent):
            raise defaultRamComparisonError
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultRamComparisonError
        with self.assertRaises(SystemComponentError):
            raise defaultRamComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamComparisonError
        with self.assertRaises(ClassComparisonError):
            raise defaultRamComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise defaultRamComparisonError
        with self.assertRaises(ClassError):
            raise defaultRamComparisonError
        with self.assertRaises(ClassEvent):
            raise defaultRamComparisonError
        with self.assertRaises(Error):
            raise defaultRamComparisonError
        with self.assertRaises(Event):
            raise defaultRamComparisonError

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                RamComparisonError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramComparisonError.to_dict()
        createdRamComparisonError = RamComparisonError.__init_from_dict__(validDict)
        assert isinstance(createdRamComparisonError, RamComparisonError)
        assert createdRamComparisonError == self.ramComparisonError
        assert createdRamComparisonError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamComparisonError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamComparisonError = RamComparisonError.__init_from_json__(self.ramComparisonError.to_json())
        assert isinstance(createdRamComparisonError, RamComparisonError)
        assert createdRamComparisonError == self.ramComparisonError

        with self.assertRaises(TypeError):
            RamComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamComparisonError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamComparisonError = RamComparisonError.__init_from_bytes__(self.ramComparisonError.to_bytes())
        assert isinstance(createdRamComparisonError, RamComparisonError)
        assert createdRamComparisonError == self.ramComparisonError

        with self.assertRaises(TypeError):
            RamComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamComparisonError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.ramComparisonError, attributeName, newValue)
            assert getattr(self.ramComparisonError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramComparisonError, attributeName, badValue)
            assert getattr(self.ramComparisonError, attributeName) == newValue

            self.ramComparisonError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramComparisonError, attributeName, newValue)
            self.ramComparisonError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramComparisonError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.ramComparisonError, attributeName)
            setattr(self.ramComparisonError, f"_{attributeName}", badValue)
            assert getattr(self.ramComparisonError, f"check_{attributeName}_conformity")() == False
            assert self.ramComparisonError.check_attributes_conformity() == False
            assert self.ramComparisonError.isConform == False
            assert str(self.ramComparisonError) == NOT_CONFORM_TEXT

            setattr(self.ramComparisonError, f"_{attributeName}", value)
            assert getattr(self.ramComparisonError, f"check_{attributeName}_conformity")() == True
            assert self.ramComparisonError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramComparisonError.set_target_from_instance(source) == True
        assert self.ramComparisonError.targetId == 55
        assert self.ramComparisonError.targetClassUuid == source.uuid
        assert self.ramComparisonError.targetClassName == source.className
        assert self.ramComparisonError.targetClassId == 12
        assert self.ramComparisonError.targetClassCode == 0x120
        assert self.ramComparisonError.targetComponentName == source.componentName
        assert self.ramComparisonError.targetComponentType == source.componentType
        assert self.ramComparisonError.targetSystemId == source.systemId
        assert self.ramComparisonError.targetFolderPath == ""
        assert self.ramComparisonError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramComparisonError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramComparisonError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramComparisonError.set_target_from_instance(badSource) == False
        assert self.ramComparisonError.targetId == 55

        source._componentName = 123
        assert self.ramComparisonError.set_target_from_instance(source) == False

        self.ramComparisonError.lock()
        assert self.ramComparisonError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramComparisonError.set_target_from_component(source) == True
        assert self.ramComparisonError.targetId == 55
        assert self.ramComparisonError.targetClassUuid == source.uuid
        assert self.ramComparisonError.targetClassName == source.className
        assert self.ramComparisonError.targetClassId == 12
        assert self.ramComparisonError.targetClassCode == 0x120
        assert self.ramComparisonError.targetComponentName == source.componentName
        assert self.ramComparisonError.targetComponentType == source.componentType
        assert self.ramComparisonError.targetSystemId == source.systemId
        assert self.ramComparisonError.targetFolderPath == ""
        assert self.ramComparisonError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramComparisonError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramComparisonError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramComparisonError.set_target_from_component(badSource) == False
        assert self.ramComparisonError.targetId == 55

        source._componentName = 123
        assert self.ramComparisonError.set_target_from_component(source) == False

        self.ramComparisonError.lock()
        assert self.ramComparisonError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramComparisonError.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.ramComparisonError.comparedId == 51
        assert self.ramComparisonError.comparedClassUuid == "new-compared-uuid"
        assert self.ramComparisonError.comparedClassName == "NewCompared"
        assert self.ramComparisonError.comparedClassId == 15
        assert self.ramComparisonError.comparedClassCode == 321
        assert self.ramComparisonError.targetFolderPath == "data/new"
        assert self.ramComparisonError.targetFolderName == "new"
        assert self.ramComparisonError.targetFolderSize == 200
        assert self.ramComparisonError.targetFolderFileCount == 13
        assert self.ramComparisonError.targetStockageTotalMemory == 2000
        assert self.ramComparisonError.targetStockageAvailableMemory == 100
        assert self.ramComparisonError.targetStockageUsagePercentage == 95.5
        assert self.ramComparisonError.targetComponentName == "new component"
        assert self.ramComparisonError.targetComponentType == "soundCard"
        assert self.ramComparisonError.targetSystemId == 8
        assert self.ramComparisonError.targetId == 43
        assert self.ramComparisonError.targetClassUuid == "new-target-uuid"
        assert self.ramComparisonError.targetClassName == "NewTarget"
        assert self.ramComparisonError.targetClassId == 11
        assert self.ramComparisonError.targetClassCode == 257
        assert self.ramComparisonError.description == "updated"

        assert self.ramComparisonError.update({"unknownKey": 1}) == False
        assert self.ramComparisonError.update("not_a_dict") == False
        assert self.ramComparisonError.update({"readOnly": True}) == True
        assert self.ramComparisonError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramComparisonError.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.ramComparisonError.checksum
        assert "checksum" not in self.ramComparisonError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamComparisonError(readOnly=False)
        assert target.from_dict(self.ramComparisonError.to_dict()) == True
        assert target == self.ramComparisonError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramComparisonError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramComparisonError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramComparisonError)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.ramComparisonError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramComparisonError.uuid == "restored-uuid"
        assert self.ramComparisonError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramComparisonError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramComparisonError.checksum
        assert self.ramComparisonError.restore_identity({}) == False
        assert self.ramComparisonError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramComparisonError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramComparisonError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramComparisonError.clone()
            assert clone.uuid != self.ramComparisonError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramComparisonError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamComparisonError = self.build_ramComparisonError(readOnly=True)
        assert lockedRamComparisonError.unlock() == True
        assert lockedRamComparisonError.instanceVersion == 2
        assert lockedRamComparisonError.unlock() == False
        assert lockedRamComparisonError.instanceVersion == 2
