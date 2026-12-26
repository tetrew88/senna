"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.incompatibleSystemStockageComparison import *

class Test_incompatibleSystemStockageComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleSystemStockageComparison

            attribute:
                incompatibleSystemStockageComparison: class to test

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

    def build_incompatibleSystemStockageComparison(self, readOnly: bool = False):
        return IncompatibleSystemStockageComparison(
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
            eventType="incompatibleSystemStockageComparison",
            event="incompatible system stockage comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleSystemStockageComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleSystemStockageComparison",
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
            self.incompatibleSystemStockageComparison = self.build_incompatibleSystemStockageComparison()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.incompatibleSystemStockageComparison, IncompatibleSystemStockageComparison)
        assert isinstance(self.incompatibleSystemStockageComparison, SystemStockageComparisonError)
        assert isinstance(self.incompatibleSystemStockageComparison, SystemStockageError)
        assert isinstance(self.incompatibleSystemStockageComparison, SystemStockageEvent)
        assert isinstance(self.incompatibleSystemStockageComparison, IncompatibleFolderComparison)
        assert isinstance(self.incompatibleSystemStockageComparison, FolderComparisonError)
        assert isinstance(self.incompatibleSystemStockageComparison, FolderError)
        assert isinstance(self.incompatibleSystemStockageComparison, FolderEvent)
        assert isinstance(self.incompatibleSystemStockageComparison, IncompatibleSystemComponentComparison)
        assert isinstance(self.incompatibleSystemStockageComparison, SystemComponentComparisonError)
        assert isinstance(self.incompatibleSystemStockageComparison, SystemComponentError)
        assert isinstance(self.incompatibleSystemStockageComparison, SystemComponentEvent)
        assert isinstance(self.incompatibleSystemStockageComparison, ClassComparisonError)
        assert isinstance(self.incompatibleSystemStockageComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleSystemStockageComparison, ClassError)
        assert isinstance(self.incompatibleSystemStockageComparison, ClassEvent)
        assert isinstance(self.incompatibleSystemStockageComparison, Error)
        assert isinstance(self.incompatibleSystemStockageComparison, Event)
        assert isinstance(self.incompatibleSystemStockageComparison, MainClass)
        assert isinstance(self.incompatibleSystemStockageComparison, Exception)

        assert self.incompatibleSystemStockageComparison.id == 1
        assert self.incompatibleSystemStockageComparison.comparedId == 50
        assert self.incompatibleSystemStockageComparison.comparedClassUuid == "test-compared-uuid"
        assert self.incompatibleSystemStockageComparison.comparedClassName == "TestCompared"
        assert self.incompatibleSystemStockageComparison.comparedClassId == 14
        assert self.incompatibleSystemStockageComparison.comparedClassCode == 320
        assert self.incompatibleSystemStockageComparison.targetFolderPath == "data/disk"
        assert self.incompatibleSystemStockageComparison.targetFolderName == "disk"
        assert self.incompatibleSystemStockageComparison.targetFolderSize == 100
        assert self.incompatibleSystemStockageComparison.targetFolderFileCount == 12
        assert self.incompatibleSystemStockageComparison.targetStockageTotalMemory == 1000
        assert self.incompatibleSystemStockageComparison.targetStockageAvailableMemory == 750
        assert self.incompatibleSystemStockageComparison.targetStockageUsagePercentage == 25.0
        assert self.incompatibleSystemStockageComparison.targetComponentName == "test component"
        assert self.incompatibleSystemStockageComparison.targetComponentType == "graphicCard"
        assert self.incompatibleSystemStockageComparison.targetSystemId == 7
        assert self.incompatibleSystemStockageComparison.targetId == 42
        assert self.incompatibleSystemStockageComparison.targetClassUuid == "test-target-uuid-1234"
        assert self.incompatibleSystemStockageComparison.targetClassName == "TestTarget"
        assert self.incompatibleSystemStockageComparison.targetClassId == 10
        assert self.incompatibleSystemStockageComparison.targetClassCode == 256
        assert self.incompatibleSystemStockageComparison.eventType == "incompatibleSystemStockageComparison"
        assert self.incompatibleSystemStockageComparison.event == "incompatible system stockage comparison"
        assert self.incompatibleSystemStockageComparison.classType == "IncompatibleSystemStockageComparison"
        assert self.incompatibleSystemStockageComparison.className == "IncompatibleSystemStockageComparison"
        assert self.incompatibleSystemStockageComparison.isConform == True

    def test_creation(self):
        defaultIncompatibleSystemStockageComparison = IncompatibleSystemStockageComparison()
        assert defaultIncompatibleSystemStockageComparison.id == 0
        assert defaultIncompatibleSystemStockageComparison.readOnly == True
        assert defaultIncompatibleSystemStockageComparison.comparedId == 0
        assert defaultIncompatibleSystemStockageComparison.comparedClassUuid == ""
        assert defaultIncompatibleSystemStockageComparison.comparedClassName == ""
        assert defaultIncompatibleSystemStockageComparison.comparedClassId == 0
        assert defaultIncompatibleSystemStockageComparison.comparedClassCode == 0
        assert defaultIncompatibleSystemStockageComparison.targetFolderPath == ""
        assert defaultIncompatibleSystemStockageComparison.targetFolderName == ""
        assert defaultIncompatibleSystemStockageComparison.targetFolderSize == -1
        assert defaultIncompatibleSystemStockageComparison.targetFolderFileCount == -1
        assert defaultIncompatibleSystemStockageComparison.targetStockageTotalMemory == -1
        assert defaultIncompatibleSystemStockageComparison.targetStockageAvailableMemory == -1
        assert defaultIncompatibleSystemStockageComparison.targetStockageUsagePercentage == -1.0
        assert defaultIncompatibleSystemStockageComparison.targetComponentName == ""
        assert defaultIncompatibleSystemStockageComparison.targetComponentType == ""
        assert defaultIncompatibleSystemStockageComparison.targetSystemId == 0
        assert defaultIncompatibleSystemStockageComparison.targetId == 0
        assert defaultIncompatibleSystemStockageComparison.targetClassUuid == ""
        assert defaultIncompatibleSystemStockageComparison.targetClassName == ""
        assert defaultIncompatibleSystemStockageComparison.targetClassId == 0
        assert defaultIncompatibleSystemStockageComparison.targetClassCode == 0
        assert defaultIncompatibleSystemStockageComparison.eventType == "systemStockageComparisonError"
        assert defaultIncompatibleSystemStockageComparison.event == "incompatible system stockage comparison"
        assert defaultIncompatibleSystemStockageComparison.eventCode == 422
        assert defaultIncompatibleSystemStockageComparison.eventLevel == 2
        assert defaultIncompatibleSystemStockageComparison.classType == "IncompatibleSystemStockageComparison"
        assert defaultIncompatibleSystemStockageComparison.className == "IncompatibleSystemStockageComparison"
        assert defaultIncompatibleSystemStockageComparison.isConform == True

        with self.assertRaises(IncompatibleSystemStockageComparison):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(SystemStockageComparisonError):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(SystemStockageError):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(SystemStockageEvent):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(IncompatibleFolderComparison):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(FolderComparisonError):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(FolderError):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(FolderEvent):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(SystemComponentError):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(SystemComponentEvent):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(ClassComparisonError):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(ClassComparisonEvent):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(ClassError):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(ClassEvent):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(Error):
            raise defaultIncompatibleSystemStockageComparison
        with self.assertRaises(Event):
            raise defaultIncompatibleSystemStockageComparison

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
                IncompatibleSystemStockageComparison(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.incompatibleSystemStockageComparison.to_dict()
        createdIncompatibleSystemStockageComparison = IncompatibleSystemStockageComparison.__init_from_dict__(validDict)
        assert isinstance(createdIncompatibleSystemStockageComparison, IncompatibleSystemStockageComparison)
        assert createdIncompatibleSystemStockageComparison == self.incompatibleSystemStockageComparison
        assert createdIncompatibleSystemStockageComparison.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            IncompatibleSystemStockageComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemStockageComparison.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdIncompatibleSystemStockageComparison = IncompatibleSystemStockageComparison.__init_from_json__(self.incompatibleSystemStockageComparison.to_json())
        assert isinstance(createdIncompatibleSystemStockageComparison, IncompatibleSystemStockageComparison)
        assert createdIncompatibleSystemStockageComparison == self.incompatibleSystemStockageComparison

        with self.assertRaises(TypeError):
            IncompatibleSystemStockageComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemStockageComparison.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdIncompatibleSystemStockageComparison = IncompatibleSystemStockageComparison.__init_from_bytes__(self.incompatibleSystemStockageComparison.to_bytes())
        assert isinstance(createdIncompatibleSystemStockageComparison, IncompatibleSystemStockageComparison)
        assert createdIncompatibleSystemStockageComparison == self.incompatibleSystemStockageComparison

        with self.assertRaises(TypeError):
            IncompatibleSystemStockageComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleSystemStockageComparison.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.incompatibleSystemStockageComparison, attributeName, newValue)
            assert getattr(self.incompatibleSystemStockageComparison, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleSystemStockageComparison, attributeName, badValue)
            assert getattr(self.incompatibleSystemStockageComparison, attributeName) == newValue

            self.incompatibleSystemStockageComparison.lock()
            with self.assertRaises(PermissionError):
                setattr(self.incompatibleSystemStockageComparison, attributeName, newValue)
            self.incompatibleSystemStockageComparison.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.incompatibleSystemStockageComparison.check_attributes_conformity() == True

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
            value = getattr(self.incompatibleSystemStockageComparison, attributeName)
            setattr(self.incompatibleSystemStockageComparison, f"_{attributeName}", badValue)
            assert getattr(self.incompatibleSystemStockageComparison, f"check_{attributeName}_conformity")() == False
            assert self.incompatibleSystemStockageComparison.check_attributes_conformity() == False
            assert self.incompatibleSystemStockageComparison.isConform == False
            assert str(self.incompatibleSystemStockageComparison) == NOT_CONFORM_TEXT

            setattr(self.incompatibleSystemStockageComparison, f"_{attributeName}", value)
            assert getattr(self.incompatibleSystemStockageComparison, f"check_{attributeName}_conformity")() == True
            assert self.incompatibleSystemStockageComparison.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.incompatibleSystemStockageComparison.set_target_from_instance(source) == True
        assert self.incompatibleSystemStockageComparison.targetId == 55
        assert self.incompatibleSystemStockageComparison.targetClassUuid == source.uuid
        assert self.incompatibleSystemStockageComparison.targetClassName == source.className
        assert self.incompatibleSystemStockageComparison.targetClassId == 12
        assert self.incompatibleSystemStockageComparison.targetClassCode == 0x120
        assert self.incompatibleSystemStockageComparison.targetComponentName == source.componentName
        assert self.incompatibleSystemStockageComparison.targetComponentType == source.componentType
        assert self.incompatibleSystemStockageComparison.targetSystemId == source.systemId
        assert self.incompatibleSystemStockageComparison.targetFolderPath == source.folderPath
        assert self.incompatibleSystemStockageComparison.targetFolderName == source.folderName
        assert self.incompatibleSystemStockageComparison.targetFolderSize == source.folderSize
        assert self.incompatibleSystemStockageComparison.targetFolderFileCount == source.folderFileCount
        assert self.incompatibleSystemStockageComparison.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.incompatibleSystemStockageComparison.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.incompatibleSystemStockageComparison.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.incompatibleSystemStockageComparison.set_target_from_instance(badSource) == False
        assert self.incompatibleSystemStockageComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleSystemStockageComparison.set_target_from_instance(source) == False

        self.incompatibleSystemStockageComparison.lock()
        assert self.incompatibleSystemStockageComparison.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.incompatibleSystemStockageComparison.set_target_from_component(source) == True
        assert self.incompatibleSystemStockageComparison.targetId == 55
        assert self.incompatibleSystemStockageComparison.targetClassUuid == source.uuid
        assert self.incompatibleSystemStockageComparison.targetClassName == source.className
        assert self.incompatibleSystemStockageComparison.targetClassId == 12
        assert self.incompatibleSystemStockageComparison.targetClassCode == 0x120
        assert self.incompatibleSystemStockageComparison.targetComponentName == source.componentName
        assert self.incompatibleSystemStockageComparison.targetComponentType == source.componentType
        assert self.incompatibleSystemStockageComparison.targetSystemId == source.systemId
        assert self.incompatibleSystemStockageComparison.targetFolderPath == source.folderPath
        assert self.incompatibleSystemStockageComparison.targetFolderName == source.folderName
        assert self.incompatibleSystemStockageComparison.targetFolderSize == source.folderSize
        assert self.incompatibleSystemStockageComparison.targetFolderFileCount == source.folderFileCount
        assert self.incompatibleSystemStockageComparison.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.incompatibleSystemStockageComparison.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.incompatibleSystemStockageComparison.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.incompatibleSystemStockageComparison.set_target_from_component(badSource) == False
        assert self.incompatibleSystemStockageComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleSystemStockageComparison.set_target_from_component(source) == False

        self.incompatibleSystemStockageComparison.lock()
        assert self.incompatibleSystemStockageComparison.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.incompatibleSystemStockageComparison.set_target_from_folder(source) == True
        assert self.incompatibleSystemStockageComparison.targetId == 55
        assert self.incompatibleSystemStockageComparison.targetClassUuid == source.uuid
        assert self.incompatibleSystemStockageComparison.targetClassName == source.className
        assert self.incompatibleSystemStockageComparison.targetClassId == 12
        assert self.incompatibleSystemStockageComparison.targetClassCode == 0x120
        assert self.incompatibleSystemStockageComparison.targetComponentName == source.componentName
        assert self.incompatibleSystemStockageComparison.targetComponentType == source.componentType
        assert self.incompatibleSystemStockageComparison.targetSystemId == source.systemId
        assert self.incompatibleSystemStockageComparison.targetFolderPath == source.folderPath
        assert self.incompatibleSystemStockageComparison.targetFolderName == source.folderName
        assert self.incompatibleSystemStockageComparison.targetFolderSize == source.folderSize
        assert self.incompatibleSystemStockageComparison.targetFolderFileCount == source.folderFileCount
        assert self.incompatibleSystemStockageComparison.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.incompatibleSystemStockageComparison.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.incompatibleSystemStockageComparison.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.incompatibleSystemStockageComparison.set_target_from_folder(badSource) == False
        assert self.incompatibleSystemStockageComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleSystemStockageComparison.set_target_from_folder(source) == False

        self.incompatibleSystemStockageComparison.lock()
        assert self.incompatibleSystemStockageComparison.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.incompatibleSystemStockageComparison.update({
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
        assert self.incompatibleSystemStockageComparison.comparedId == 51
        assert self.incompatibleSystemStockageComparison.comparedClassUuid == "new-compared-uuid"
        assert self.incompatibleSystemStockageComparison.comparedClassName == "NewCompared"
        assert self.incompatibleSystemStockageComparison.comparedClassId == 15
        assert self.incompatibleSystemStockageComparison.comparedClassCode == 321
        assert self.incompatibleSystemStockageComparison.targetFolderPath == "data/new"
        assert self.incompatibleSystemStockageComparison.targetFolderName == "new"
        assert self.incompatibleSystemStockageComparison.targetFolderSize == 200
        assert self.incompatibleSystemStockageComparison.targetFolderFileCount == 13
        assert self.incompatibleSystemStockageComparison.targetStockageTotalMemory == 2000
        assert self.incompatibleSystemStockageComparison.targetStockageAvailableMemory == 100
        assert self.incompatibleSystemStockageComparison.targetStockageUsagePercentage == 95.5
        assert self.incompatibleSystemStockageComparison.targetComponentName == "new component"
        assert self.incompatibleSystemStockageComparison.targetComponentType == "soundCard"
        assert self.incompatibleSystemStockageComparison.targetSystemId == 8
        assert self.incompatibleSystemStockageComparison.targetId == 43
        assert self.incompatibleSystemStockageComparison.targetClassUuid == "new-target-uuid"
        assert self.incompatibleSystemStockageComparison.targetClassName == "NewTarget"
        assert self.incompatibleSystemStockageComparison.targetClassId == 11
        assert self.incompatibleSystemStockageComparison.targetClassCode == 257
        assert self.incompatibleSystemStockageComparison.description == "updated"

        assert self.incompatibleSystemStockageComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleSystemStockageComparison.update("not_a_dict") == False
        assert self.incompatibleSystemStockageComparison.update({"readOnly": True}) == True
        assert self.incompatibleSystemStockageComparison.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.incompatibleSystemStockageComparison.to_dict()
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
        assert data["checksum"] == self.incompatibleSystemStockageComparison.checksum
        assert "checksum" not in self.incompatibleSystemStockageComparison.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = IncompatibleSystemStockageComparison(readOnly=False)
        assert target.from_dict(self.incompatibleSystemStockageComparison.to_dict()) == True
        assert target == self.incompatibleSystemStockageComparison

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.incompatibleSystemStockageComparison.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.incompatibleSystemStockageComparison.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.incompatibleSystemStockageComparison)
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
        assert self.incompatibleSystemStockageComparison.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.incompatibleSystemStockageComparison.uuid == "restored-uuid"
        assert self.incompatibleSystemStockageComparison.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.incompatibleSystemStockageComparison.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.incompatibleSystemStockageComparison.checksum
        assert self.incompatibleSystemStockageComparison.restore_identity({}) == False
        assert self.incompatibleSystemStockageComparison.checksum == checksum

        with self.assertRaises(TypeError):
            self.incompatibleSystemStockageComparison.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.incompatibleSystemStockageComparison.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.incompatibleSystemStockageComparison.clone()
            assert clone.uuid != self.incompatibleSystemStockageComparison.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.incompatibleSystemStockageComparison.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedIncompatibleSystemStockageComparison = self.build_incompatibleSystemStockageComparison(readOnly=True)
        assert lockedIncompatibleSystemStockageComparison.unlock() == True
        assert lockedIncompatibleSystemStockageComparison.instanceVersion == 2
        assert lockedIncompatibleSystemStockageComparison.unlock() == False
        assert lockedIncompatibleSystemStockageComparison.instanceVersion == 2
