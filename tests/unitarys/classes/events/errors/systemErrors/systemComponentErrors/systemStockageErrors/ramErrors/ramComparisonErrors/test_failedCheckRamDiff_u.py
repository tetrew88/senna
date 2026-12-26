"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.failedCheckRamDiff import *

class Test_failedCheckRamDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckRamDiff

            attribute:
                failedCheckRamDiff: class to test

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

    def build_failedCheckRamDiff(self, readOnly: bool = False):
        return FailedCheckRamDiff(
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
            eventType="failedCheckRamDiff",
            event="failed check ram diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckRamDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckRamDiff",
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
            self.failedCheckRamDiff = self.build_failedCheckRamDiff()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckRamDiff, FailedCheckRamDiff)
        assert isinstance(self.failedCheckRamDiff, RamComparisonError)
        assert isinstance(self.failedCheckRamDiff, RamError)
        assert isinstance(self.failedCheckRamDiff, RamEvent)
        assert isinstance(self.failedCheckRamDiff, FailedCheckSystemStockageDiff)
        assert isinstance(self.failedCheckRamDiff, SystemStockageComparisonError)
        assert isinstance(self.failedCheckRamDiff, SystemStockageError)
        assert isinstance(self.failedCheckRamDiff, SystemStockageEvent)
        assert isinstance(self.failedCheckRamDiff, FailedCheckFolderDiff)
        assert isinstance(self.failedCheckRamDiff, FolderComparisonError)
        assert isinstance(self.failedCheckRamDiff, FolderError)
        assert isinstance(self.failedCheckRamDiff, FolderEvent)
        assert isinstance(self.failedCheckRamDiff, FailedCheckSystemComponentDiff)
        assert isinstance(self.failedCheckRamDiff, SystemComponentComparisonError)
        assert isinstance(self.failedCheckRamDiff, SystemComponentError)
        assert isinstance(self.failedCheckRamDiff, SystemComponentEvent)
        assert isinstance(self.failedCheckRamDiff, ClassComparisonError)
        assert isinstance(self.failedCheckRamDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckRamDiff, ClassError)
        assert isinstance(self.failedCheckRamDiff, ClassEvent)
        assert isinstance(self.failedCheckRamDiff, Error)
        assert isinstance(self.failedCheckRamDiff, Event)
        assert isinstance(self.failedCheckRamDiff, MainClass)
        assert isinstance(self.failedCheckRamDiff, Exception)

        assert self.failedCheckRamDiff.id == 1
        assert self.failedCheckRamDiff.comparedId == 50
        assert self.failedCheckRamDiff.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckRamDiff.comparedClassName == "TestCompared"
        assert self.failedCheckRamDiff.comparedClassId == 14
        assert self.failedCheckRamDiff.comparedClassCode == 320
        assert self.failedCheckRamDiff.targetFolderPath == "data/disk"
        assert self.failedCheckRamDiff.targetFolderName == "disk"
        assert self.failedCheckRamDiff.targetFolderSize == 100
        assert self.failedCheckRamDiff.targetFolderFileCount == 12
        assert self.failedCheckRamDiff.targetStockageTotalMemory == 1000
        assert self.failedCheckRamDiff.targetStockageAvailableMemory == 750
        assert self.failedCheckRamDiff.targetStockageUsagePercentage == 25.0
        assert self.failedCheckRamDiff.targetComponentName == "test component"
        assert self.failedCheckRamDiff.targetComponentType == "graphicCard"
        assert self.failedCheckRamDiff.targetSystemId == 7
        assert self.failedCheckRamDiff.targetId == 42
        assert self.failedCheckRamDiff.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckRamDiff.targetClassName == "TestTarget"
        assert self.failedCheckRamDiff.targetClassId == 10
        assert self.failedCheckRamDiff.targetClassCode == 256
        assert self.failedCheckRamDiff.eventType == "failedCheckRamDiff"
        assert self.failedCheckRamDiff.event == "failed check ram diff"
        assert self.failedCheckRamDiff.classType == "FailedCheckRamDiff"
        assert self.failedCheckRamDiff.className == "FailedCheckRamDiff"
        assert self.failedCheckRamDiff.isConform == True

    def test_creation(self):
        defaultFailedCheckRamDiff = FailedCheckRamDiff()
        assert defaultFailedCheckRamDiff.id == 0
        assert defaultFailedCheckRamDiff.readOnly == True
        assert defaultFailedCheckRamDiff.comparedId == 0
        assert defaultFailedCheckRamDiff.comparedClassUuid == ""
        assert defaultFailedCheckRamDiff.comparedClassName == ""
        assert defaultFailedCheckRamDiff.comparedClassId == 0
        assert defaultFailedCheckRamDiff.comparedClassCode == 0
        assert defaultFailedCheckRamDiff.targetFolderPath == ""
        assert defaultFailedCheckRamDiff.targetFolderName == ""
        assert defaultFailedCheckRamDiff.targetFolderSize == -1
        assert defaultFailedCheckRamDiff.targetFolderFileCount == -1
        assert defaultFailedCheckRamDiff.targetStockageTotalMemory == -1
        assert defaultFailedCheckRamDiff.targetStockageAvailableMemory == -1
        assert defaultFailedCheckRamDiff.targetStockageUsagePercentage == -1.0
        assert defaultFailedCheckRamDiff.targetComponentName == ""
        assert defaultFailedCheckRamDiff.targetComponentType == ""
        assert defaultFailedCheckRamDiff.targetSystemId == 0
        assert defaultFailedCheckRamDiff.targetId == 0
        assert defaultFailedCheckRamDiff.targetClassUuid == ""
        assert defaultFailedCheckRamDiff.targetClassName == ""
        assert defaultFailedCheckRamDiff.targetClassId == 0
        assert defaultFailedCheckRamDiff.targetClassCode == 0
        assert defaultFailedCheckRamDiff.eventType == "ramComparisonError"
        assert defaultFailedCheckRamDiff.event == "failed check ram diff"
        assert defaultFailedCheckRamDiff.eventCode == 500
        assert defaultFailedCheckRamDiff.eventLevel == 2
        assert defaultFailedCheckRamDiff.classType == "FailedCheckRamDiff"
        assert defaultFailedCheckRamDiff.className == "FailedCheckRamDiff"
        assert defaultFailedCheckRamDiff.isConform == True

        with self.assertRaises(FailedCheckRamDiff):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(RamComparisonError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(RamError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(RamEvent):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(FailedCheckSystemStockageDiff):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(SystemStockageComparisonError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(FailedCheckFolderDiff):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(FolderComparisonError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(FolderError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(FolderEvent):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(FailedCheckSystemComponentDiff):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(ClassError):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(Error):
            raise defaultFailedCheckRamDiff
        with self.assertRaises(Event):
            raise defaultFailedCheckRamDiff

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
                FailedCheckRamDiff(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckRamDiff.to_dict()
        createdFailedCheckRamDiff = FailedCheckRamDiff.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckRamDiff, FailedCheckRamDiff)
        assert createdFailedCheckRamDiff == self.failedCheckRamDiff
        assert createdFailedCheckRamDiff.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckRamDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamDiff.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckRamDiff = FailedCheckRamDiff.__init_from_json__(self.failedCheckRamDiff.to_json())
        assert isinstance(createdFailedCheckRamDiff, FailedCheckRamDiff)
        assert createdFailedCheckRamDiff == self.failedCheckRamDiff

        with self.assertRaises(TypeError):
            FailedCheckRamDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamDiff.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckRamDiff = FailedCheckRamDiff.__init_from_bytes__(self.failedCheckRamDiff.to_bytes())
        assert isinstance(createdFailedCheckRamDiff, FailedCheckRamDiff)
        assert createdFailedCheckRamDiff == self.failedCheckRamDiff

        with self.assertRaises(TypeError):
            FailedCheckRamDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamDiff.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckRamDiff, attributeName, newValue)
            assert getattr(self.failedCheckRamDiff, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckRamDiff, attributeName, badValue)
            assert getattr(self.failedCheckRamDiff, attributeName) == newValue

            self.failedCheckRamDiff.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckRamDiff, attributeName, newValue)
            self.failedCheckRamDiff.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckRamDiff.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckRamDiff, attributeName)
            setattr(self.failedCheckRamDiff, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckRamDiff, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckRamDiff.check_attributes_conformity() == False
            assert self.failedCheckRamDiff.isConform == False
            assert str(self.failedCheckRamDiff) == NOT_CONFORM_TEXT

            setattr(self.failedCheckRamDiff, f"_{attributeName}", value)
            assert getattr(self.failedCheckRamDiff, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckRamDiff.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckRamDiff.set_target_from_instance(source) == True
        assert self.failedCheckRamDiff.targetId == 55
        assert self.failedCheckRamDiff.targetClassUuid == source.uuid
        assert self.failedCheckRamDiff.targetClassName == source.className
        assert self.failedCheckRamDiff.targetClassId == 12
        assert self.failedCheckRamDiff.targetClassCode == 0x120
        assert self.failedCheckRamDiff.targetComponentName == source.componentName
        assert self.failedCheckRamDiff.targetComponentType == source.componentType
        assert self.failedCheckRamDiff.targetSystemId == source.systemId
        assert self.failedCheckRamDiff.targetFolderPath == ""
        assert self.failedCheckRamDiff.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamDiff.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamDiff.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCheckRamDiff.set_target_from_instance(badSource) == False
        assert self.failedCheckRamDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckRamDiff.set_target_from_instance(source) == False

        self.failedCheckRamDiff.lock()
        assert self.failedCheckRamDiff.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckRamDiff.set_target_from_component(source) == True
        assert self.failedCheckRamDiff.targetId == 55
        assert self.failedCheckRamDiff.targetClassUuid == source.uuid
        assert self.failedCheckRamDiff.targetClassName == source.className
        assert self.failedCheckRamDiff.targetClassId == 12
        assert self.failedCheckRamDiff.targetClassCode == 0x120
        assert self.failedCheckRamDiff.targetComponentName == source.componentName
        assert self.failedCheckRamDiff.targetComponentType == source.componentType
        assert self.failedCheckRamDiff.targetSystemId == source.systemId
        assert self.failedCheckRamDiff.targetFolderPath == ""
        assert self.failedCheckRamDiff.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamDiff.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamDiff.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCheckRamDiff.set_target_from_component(badSource) == False
        assert self.failedCheckRamDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckRamDiff.set_target_from_component(source) == False

        self.failedCheckRamDiff.lock()
        assert self.failedCheckRamDiff.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckRamDiff.update({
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
        assert self.failedCheckRamDiff.comparedId == 51
        assert self.failedCheckRamDiff.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckRamDiff.comparedClassName == "NewCompared"
        assert self.failedCheckRamDiff.comparedClassId == 15
        assert self.failedCheckRamDiff.comparedClassCode == 321
        assert self.failedCheckRamDiff.targetFolderPath == "data/new"
        assert self.failedCheckRamDiff.targetFolderName == "new"
        assert self.failedCheckRamDiff.targetFolderSize == 200
        assert self.failedCheckRamDiff.targetFolderFileCount == 13
        assert self.failedCheckRamDiff.targetStockageTotalMemory == 2000
        assert self.failedCheckRamDiff.targetStockageAvailableMemory == 100
        assert self.failedCheckRamDiff.targetStockageUsagePercentage == 95.5
        assert self.failedCheckRamDiff.targetComponentName == "new component"
        assert self.failedCheckRamDiff.targetComponentType == "soundCard"
        assert self.failedCheckRamDiff.targetSystemId == 8
        assert self.failedCheckRamDiff.targetId == 43
        assert self.failedCheckRamDiff.targetClassUuid == "new-target-uuid"
        assert self.failedCheckRamDiff.targetClassName == "NewTarget"
        assert self.failedCheckRamDiff.targetClassId == 11
        assert self.failedCheckRamDiff.targetClassCode == 257
        assert self.failedCheckRamDiff.description == "updated"

        assert self.failedCheckRamDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckRamDiff.update("not_a_dict") == False
        assert self.failedCheckRamDiff.update({"readOnly": True}) == True
        assert self.failedCheckRamDiff.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckRamDiff.to_dict()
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
        assert data["checksum"] == self.failedCheckRamDiff.checksum
        assert "checksum" not in self.failedCheckRamDiff.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckRamDiff(readOnly=False)
        assert target.from_dict(self.failedCheckRamDiff.to_dict()) == True
        assert target == self.failedCheckRamDiff

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckRamDiff.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckRamDiff.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckRamDiff)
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
        assert self.failedCheckRamDiff.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckRamDiff.uuid == "restored-uuid"
        assert self.failedCheckRamDiff.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckRamDiff.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckRamDiff.checksum
        assert self.failedCheckRamDiff.restore_identity({}) == False
        assert self.failedCheckRamDiff.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckRamDiff.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckRamDiff.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckRamDiff.clone()
            assert clone.uuid != self.failedCheckRamDiff.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckRamDiff.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckRamDiff = self.build_failedCheckRamDiff(readOnly=True)
        assert lockedFailedCheckRamDiff.unlock() == True
        assert lockedFailedCheckRamDiff.instanceVersion == 2
        assert lockedFailedCheckRamDiff.unlock() == False
        assert lockedFailedCheckRamDiff.instanceVersion == 2
