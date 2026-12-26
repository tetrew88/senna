"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageDiff import *

class Test_failedCheckSystemStockageDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemStockageDiff

            attribute:
                failedCheckSystemStockageDiff: class to test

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
                set_target_from_folder
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedCheckSystemStockageDiff(self, readOnly: bool = False):
        return FailedCheckSystemStockageDiff(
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
            eventType="failedCheckSystemStockageDiff",
            event="failed check system stockage diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemStockageDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemStockageDiff",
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
            self.failedCheckSystemStockageDiff = self.build_failedCheckSystemStockageDiff()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemStockageDiff, FailedCheckSystemStockageDiff)
        assert isinstance(self.failedCheckSystemStockageDiff, SystemStockageComparisonError)
        assert isinstance(self.failedCheckSystemStockageDiff, SystemStockageError)
        assert isinstance(self.failedCheckSystemStockageDiff, SystemStockageEvent)
        assert isinstance(self.failedCheckSystemStockageDiff, FailedCheckFolderDiff)
        assert isinstance(self.failedCheckSystemStockageDiff, FolderComparisonError)
        assert isinstance(self.failedCheckSystemStockageDiff, FolderError)
        assert isinstance(self.failedCheckSystemStockageDiff, FolderEvent)
        assert isinstance(self.failedCheckSystemStockageDiff, FailedCheckSystemComponentDiff)
        assert isinstance(self.failedCheckSystemStockageDiff, SystemComponentComparisonError)
        assert isinstance(self.failedCheckSystemStockageDiff, SystemComponentError)
        assert isinstance(self.failedCheckSystemStockageDiff, SystemComponentEvent)
        assert isinstance(self.failedCheckSystemStockageDiff, ClassComparisonError)
        assert isinstance(self.failedCheckSystemStockageDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckSystemStockageDiff, ClassError)
        assert isinstance(self.failedCheckSystemStockageDiff, ClassEvent)
        assert isinstance(self.failedCheckSystemStockageDiff, Error)
        assert isinstance(self.failedCheckSystemStockageDiff, Event)
        assert isinstance(self.failedCheckSystemStockageDiff, MainClass)
        assert isinstance(self.failedCheckSystemStockageDiff, Exception)

        assert self.failedCheckSystemStockageDiff.id == 1
        assert self.failedCheckSystemStockageDiff.comparedId == 50
        assert self.failedCheckSystemStockageDiff.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckSystemStockageDiff.comparedClassName == "TestCompared"
        assert self.failedCheckSystemStockageDiff.comparedClassId == 14
        assert self.failedCheckSystemStockageDiff.comparedClassCode == 320
        assert self.failedCheckSystemStockageDiff.targetFolderPath == "data/disk"
        assert self.failedCheckSystemStockageDiff.targetFolderName == "disk"
        assert self.failedCheckSystemStockageDiff.targetFolderSize == 100
        assert self.failedCheckSystemStockageDiff.targetFolderFileCount == 12
        assert self.failedCheckSystemStockageDiff.targetStockageTotalMemory == 1000
        assert self.failedCheckSystemStockageDiff.targetStockageAvailableMemory == 750
        assert self.failedCheckSystemStockageDiff.targetStockageUsagePercentage == 25.0
        assert self.failedCheckSystemStockageDiff.targetComponentName == "test component"
        assert self.failedCheckSystemStockageDiff.targetComponentType == "graphicCard"
        assert self.failedCheckSystemStockageDiff.targetSystemId == 7
        assert self.failedCheckSystemStockageDiff.targetId == 42
        assert self.failedCheckSystemStockageDiff.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemStockageDiff.targetClassName == "TestTarget"
        assert self.failedCheckSystemStockageDiff.targetClassId == 10
        assert self.failedCheckSystemStockageDiff.targetClassCode == 256
        assert self.failedCheckSystemStockageDiff.eventType == "failedCheckSystemStockageDiff"
        assert self.failedCheckSystemStockageDiff.event == "failed check system stockage diff"
        assert self.failedCheckSystemStockageDiff.classType == "FailedCheckSystemStockageDiff"
        assert self.failedCheckSystemStockageDiff.className == "FailedCheckSystemStockageDiff"
        assert self.failedCheckSystemStockageDiff.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemStockageDiff = FailedCheckSystemStockageDiff()
        assert defaultFailedCheckSystemStockageDiff.id == 0
        assert defaultFailedCheckSystemStockageDiff.readOnly == True
        assert defaultFailedCheckSystemStockageDiff.comparedId == 0
        assert defaultFailedCheckSystemStockageDiff.comparedClassUuid == ""
        assert defaultFailedCheckSystemStockageDiff.comparedClassName == ""
        assert defaultFailedCheckSystemStockageDiff.comparedClassId == 0
        assert defaultFailedCheckSystemStockageDiff.comparedClassCode == 0
        assert defaultFailedCheckSystemStockageDiff.targetFolderPath == ""
        assert defaultFailedCheckSystemStockageDiff.targetFolderName == ""
        assert defaultFailedCheckSystemStockageDiff.targetFolderSize == -1
        assert defaultFailedCheckSystemStockageDiff.targetFolderFileCount == -1
        assert defaultFailedCheckSystemStockageDiff.targetStockageTotalMemory == -1
        assert defaultFailedCheckSystemStockageDiff.targetStockageAvailableMemory == -1
        assert defaultFailedCheckSystemStockageDiff.targetStockageUsagePercentage == -1.0
        assert defaultFailedCheckSystemStockageDiff.targetComponentName == ""
        assert defaultFailedCheckSystemStockageDiff.targetComponentType == ""
        assert defaultFailedCheckSystemStockageDiff.targetSystemId == 0
        assert defaultFailedCheckSystemStockageDiff.targetId == 0
        assert defaultFailedCheckSystemStockageDiff.targetClassUuid == ""
        assert defaultFailedCheckSystemStockageDiff.targetClassName == ""
        assert defaultFailedCheckSystemStockageDiff.targetClassId == 0
        assert defaultFailedCheckSystemStockageDiff.targetClassCode == 0
        assert defaultFailedCheckSystemStockageDiff.eventType == "systemStockageComparisonError"
        assert defaultFailedCheckSystemStockageDiff.event == "failed check system stockage diff"
        assert defaultFailedCheckSystemStockageDiff.eventCode == 500
        assert defaultFailedCheckSystemStockageDiff.eventLevel == 2
        assert defaultFailedCheckSystemStockageDiff.classType == "FailedCheckSystemStockageDiff"
        assert defaultFailedCheckSystemStockageDiff.className == "FailedCheckSystemStockageDiff"
        assert defaultFailedCheckSystemStockageDiff.isConform == True

        with self.assertRaises(FailedCheckSystemStockageDiff):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(SystemStockageComparisonError):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(FailedCheckFolderDiff):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(FolderComparisonError):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(FolderError):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(FolderEvent):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(FailedCheckSystemComponentDiff):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemStockageDiff
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemStockageDiff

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
                FailedCheckSystemStockageDiff(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemStockageDiff.to_dict()
        createdFailedCheckSystemStockageDiff = FailedCheckSystemStockageDiff.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemStockageDiff, FailedCheckSystemStockageDiff)
        assert createdFailedCheckSystemStockageDiff == self.failedCheckSystemStockageDiff
        assert createdFailedCheckSystemStockageDiff.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageDiff.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemStockageDiff = FailedCheckSystemStockageDiff.__init_from_json__(self.failedCheckSystemStockageDiff.to_json())
        assert isinstance(createdFailedCheckSystemStockageDiff, FailedCheckSystemStockageDiff)
        assert createdFailedCheckSystemStockageDiff == self.failedCheckSystemStockageDiff

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageDiff.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemStockageDiff = FailedCheckSystemStockageDiff.__init_from_bytes__(self.failedCheckSystemStockageDiff.to_bytes())
        assert isinstance(createdFailedCheckSystemStockageDiff, FailedCheckSystemStockageDiff)
        assert createdFailedCheckSystemStockageDiff == self.failedCheckSystemStockageDiff

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageDiff.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckSystemStockageDiff, attributeName, newValue)
            assert getattr(self.failedCheckSystemStockageDiff, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemStockageDiff, attributeName, badValue)
            assert getattr(self.failedCheckSystemStockageDiff, attributeName) == newValue

            self.failedCheckSystemStockageDiff.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemStockageDiff, attributeName, newValue)
            self.failedCheckSystemStockageDiff.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemStockageDiff.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckSystemStockageDiff, attributeName)
            setattr(self.failedCheckSystemStockageDiff, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemStockageDiff, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemStockageDiff.check_attributes_conformity() == False
            assert self.failedCheckSystemStockageDiff.isConform == False
            assert str(self.failedCheckSystemStockageDiff) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemStockageDiff, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemStockageDiff, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemStockageDiff.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageDiff.set_target_from_instance(source) == True
        assert self.failedCheckSystemStockageDiff.targetId == 55
        assert self.failedCheckSystemStockageDiff.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageDiff.targetClassName == source.className
        assert self.failedCheckSystemStockageDiff.targetClassId == 12
        assert self.failedCheckSystemStockageDiff.targetClassCode == 0x120
        assert self.failedCheckSystemStockageDiff.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageDiff.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageDiff.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageDiff.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageDiff.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageDiff.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageDiff.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageDiff.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageDiff.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageDiff.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageDiff.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemStockageDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageDiff.set_target_from_instance(source) == False

        self.failedCheckSystemStockageDiff.lock()
        assert self.failedCheckSystemStockageDiff.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageDiff.set_target_from_component(source) == True
        assert self.failedCheckSystemStockageDiff.targetId == 55
        assert self.failedCheckSystemStockageDiff.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageDiff.targetClassName == source.className
        assert self.failedCheckSystemStockageDiff.targetClassId == 12
        assert self.failedCheckSystemStockageDiff.targetClassCode == 0x120
        assert self.failedCheckSystemStockageDiff.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageDiff.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageDiff.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageDiff.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageDiff.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageDiff.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageDiff.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageDiff.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageDiff.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageDiff.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageDiff.set_target_from_component(badSource) == False
        assert self.failedCheckSystemStockageDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageDiff.set_target_from_component(source) == False

        self.failedCheckSystemStockageDiff.lock()
        assert self.failedCheckSystemStockageDiff.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageDiff.set_target_from_folder(source) == True
        assert self.failedCheckSystemStockageDiff.targetId == 55
        assert self.failedCheckSystemStockageDiff.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageDiff.targetClassName == source.className
        assert self.failedCheckSystemStockageDiff.targetClassId == 12
        assert self.failedCheckSystemStockageDiff.targetClassCode == 0x120
        assert self.failedCheckSystemStockageDiff.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageDiff.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageDiff.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageDiff.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageDiff.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageDiff.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageDiff.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageDiff.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageDiff.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageDiff.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageDiff.set_target_from_folder(badSource) == False
        assert self.failedCheckSystemStockageDiff.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageDiff.set_target_from_folder(source) == False

        self.failedCheckSystemStockageDiff.lock()
        assert self.failedCheckSystemStockageDiff.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemStockageDiff.update({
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
        assert self.failedCheckSystemStockageDiff.comparedId == 51
        assert self.failedCheckSystemStockageDiff.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckSystemStockageDiff.comparedClassName == "NewCompared"
        assert self.failedCheckSystemStockageDiff.comparedClassId == 15
        assert self.failedCheckSystemStockageDiff.comparedClassCode == 321
        assert self.failedCheckSystemStockageDiff.targetFolderPath == "data/new"
        assert self.failedCheckSystemStockageDiff.targetFolderName == "new"
        assert self.failedCheckSystemStockageDiff.targetFolderSize == 200
        assert self.failedCheckSystemStockageDiff.targetFolderFileCount == 13
        assert self.failedCheckSystemStockageDiff.targetStockageTotalMemory == 2000
        assert self.failedCheckSystemStockageDiff.targetStockageAvailableMemory == 100
        assert self.failedCheckSystemStockageDiff.targetStockageUsagePercentage == 95.5
        assert self.failedCheckSystemStockageDiff.targetComponentName == "new component"
        assert self.failedCheckSystemStockageDiff.targetComponentType == "soundCard"
        assert self.failedCheckSystemStockageDiff.targetSystemId == 8
        assert self.failedCheckSystemStockageDiff.targetId == 43
        assert self.failedCheckSystemStockageDiff.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemStockageDiff.targetClassName == "NewTarget"
        assert self.failedCheckSystemStockageDiff.targetClassId == 11
        assert self.failedCheckSystemStockageDiff.targetClassCode == 257
        assert self.failedCheckSystemStockageDiff.description == "updated"

        assert self.failedCheckSystemStockageDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemStockageDiff.update("not_a_dict") == False
        assert self.failedCheckSystemStockageDiff.update({"readOnly": True}) == True
        assert self.failedCheckSystemStockageDiff.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemStockageDiff.to_dict()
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
        assert data["checksum"] == self.failedCheckSystemStockageDiff.checksum
        assert "checksum" not in self.failedCheckSystemStockageDiff.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemStockageDiff(readOnly=False)
        assert target.from_dict(self.failedCheckSystemStockageDiff.to_dict()) == True
        assert target == self.failedCheckSystemStockageDiff

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemStockageDiff.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemStockageDiff.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemStockageDiff)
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
        assert self.failedCheckSystemStockageDiff.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemStockageDiff.uuid == "restored-uuid"
        assert self.failedCheckSystemStockageDiff.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemStockageDiff.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemStockageDiff.checksum
        assert self.failedCheckSystemStockageDiff.restore_identity({}) == False
        assert self.failedCheckSystemStockageDiff.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemStockageDiff.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemStockageDiff.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemStockageDiff.clone()
            assert clone.uuid != self.failedCheckSystemStockageDiff.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemStockageDiff.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemStockageDiff = self.build_failedCheckSystemStockageDiff(readOnly=True)
        assert lockedFailedCheckSystemStockageDiff.unlock() == True
        assert lockedFailedCheckSystemStockageDiff.instanceVersion == 2
        assert lockedFailedCheckSystemStockageDiff.unlock() == False
        assert lockedFailedCheckSystemStockageDiff.instanceVersion == 2
