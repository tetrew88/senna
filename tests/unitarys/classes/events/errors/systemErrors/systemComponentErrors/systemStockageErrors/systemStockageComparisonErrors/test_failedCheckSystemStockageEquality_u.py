"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageEquality import *

class Test_failedCheckSystemStockageEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemStockageEquality

            attribute:
                failedCheckSystemStockageEquality: class to test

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

    def build_failedCheckSystemStockageEquality(self, readOnly: bool = False):
        return FailedCheckSystemStockageEquality(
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
            eventType="failedCheckSystemStockageEquality",
            event="failed check system stockage equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemStockageEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemStockageEquality",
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
            self.failedCheckSystemStockageEquality = self.build_failedCheckSystemStockageEquality()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemStockageEquality, FailedCheckSystemStockageEquality)
        assert isinstance(self.failedCheckSystemStockageEquality, SystemStockageComparisonError)
        assert isinstance(self.failedCheckSystemStockageEquality, SystemStockageError)
        assert isinstance(self.failedCheckSystemStockageEquality, SystemStockageEvent)
        assert isinstance(self.failedCheckSystemStockageEquality, FailedCheckFolderEquality)
        assert isinstance(self.failedCheckSystemStockageEquality, FolderComparisonError)
        assert isinstance(self.failedCheckSystemStockageEquality, FolderError)
        assert isinstance(self.failedCheckSystemStockageEquality, FolderEvent)
        assert isinstance(self.failedCheckSystemStockageEquality, FailedCheckSystemComponentEquality)
        assert isinstance(self.failedCheckSystemStockageEquality, SystemComponentComparisonError)
        assert isinstance(self.failedCheckSystemStockageEquality, SystemComponentError)
        assert isinstance(self.failedCheckSystemStockageEquality, SystemComponentEvent)
        assert isinstance(self.failedCheckSystemStockageEquality, ClassComparisonError)
        assert isinstance(self.failedCheckSystemStockageEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckSystemStockageEquality, ClassError)
        assert isinstance(self.failedCheckSystemStockageEquality, ClassEvent)
        assert isinstance(self.failedCheckSystemStockageEquality, Error)
        assert isinstance(self.failedCheckSystemStockageEquality, Event)
        assert isinstance(self.failedCheckSystemStockageEquality, MainClass)
        assert isinstance(self.failedCheckSystemStockageEquality, Exception)

        assert self.failedCheckSystemStockageEquality.id == 1
        assert self.failedCheckSystemStockageEquality.comparedId == 50
        assert self.failedCheckSystemStockageEquality.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckSystemStockageEquality.comparedClassName == "TestCompared"
        assert self.failedCheckSystemStockageEquality.comparedClassId == 14
        assert self.failedCheckSystemStockageEquality.comparedClassCode == 320
        assert self.failedCheckSystemStockageEquality.targetFolderPath == "data/disk"
        assert self.failedCheckSystemStockageEquality.targetFolderName == "disk"
        assert self.failedCheckSystemStockageEquality.targetFolderSize == 100
        assert self.failedCheckSystemStockageEquality.targetFolderFileCount == 12
        assert self.failedCheckSystemStockageEquality.targetStockageTotalMemory == 1000
        assert self.failedCheckSystemStockageEquality.targetStockageAvailableMemory == 750
        assert self.failedCheckSystemStockageEquality.targetStockageUsagePercentage == 25.0
        assert self.failedCheckSystemStockageEquality.targetComponentName == "test component"
        assert self.failedCheckSystemStockageEquality.targetComponentType == "graphicCard"
        assert self.failedCheckSystemStockageEquality.targetSystemId == 7
        assert self.failedCheckSystemStockageEquality.targetId == 42
        assert self.failedCheckSystemStockageEquality.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemStockageEquality.targetClassName == "TestTarget"
        assert self.failedCheckSystemStockageEquality.targetClassId == 10
        assert self.failedCheckSystemStockageEquality.targetClassCode == 256
        assert self.failedCheckSystemStockageEquality.eventType == "failedCheckSystemStockageEquality"
        assert self.failedCheckSystemStockageEquality.event == "failed check system stockage equality"
        assert self.failedCheckSystemStockageEquality.classType == "FailedCheckSystemStockageEquality"
        assert self.failedCheckSystemStockageEquality.className == "FailedCheckSystemStockageEquality"
        assert self.failedCheckSystemStockageEquality.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemStockageEquality = FailedCheckSystemStockageEquality()
        assert defaultFailedCheckSystemStockageEquality.id == 0
        assert defaultFailedCheckSystemStockageEquality.readOnly == True
        assert defaultFailedCheckSystemStockageEquality.comparedId == 0
        assert defaultFailedCheckSystemStockageEquality.comparedClassUuid == ""
        assert defaultFailedCheckSystemStockageEquality.comparedClassName == ""
        assert defaultFailedCheckSystemStockageEquality.comparedClassId == 0
        assert defaultFailedCheckSystemStockageEquality.comparedClassCode == 0
        assert defaultFailedCheckSystemStockageEquality.targetFolderPath == ""
        assert defaultFailedCheckSystemStockageEquality.targetFolderName == ""
        assert defaultFailedCheckSystemStockageEquality.targetFolderSize == -1
        assert defaultFailedCheckSystemStockageEquality.targetFolderFileCount == -1
        assert defaultFailedCheckSystemStockageEquality.targetStockageTotalMemory == -1
        assert defaultFailedCheckSystemStockageEquality.targetStockageAvailableMemory == -1
        assert defaultFailedCheckSystemStockageEquality.targetStockageUsagePercentage == -1.0
        assert defaultFailedCheckSystemStockageEquality.targetComponentName == ""
        assert defaultFailedCheckSystemStockageEquality.targetComponentType == ""
        assert defaultFailedCheckSystemStockageEquality.targetSystemId == 0
        assert defaultFailedCheckSystemStockageEquality.targetId == 0
        assert defaultFailedCheckSystemStockageEquality.targetClassUuid == ""
        assert defaultFailedCheckSystemStockageEquality.targetClassName == ""
        assert defaultFailedCheckSystemStockageEquality.targetClassId == 0
        assert defaultFailedCheckSystemStockageEquality.targetClassCode == 0
        assert defaultFailedCheckSystemStockageEquality.eventType == "systemStockageComparisonError"
        assert defaultFailedCheckSystemStockageEquality.event == "failed check system stockage equality"
        assert defaultFailedCheckSystemStockageEquality.eventCode == 500
        assert defaultFailedCheckSystemStockageEquality.eventLevel == 2
        assert defaultFailedCheckSystemStockageEquality.classType == "FailedCheckSystemStockageEquality"
        assert defaultFailedCheckSystemStockageEquality.className == "FailedCheckSystemStockageEquality"
        assert defaultFailedCheckSystemStockageEquality.isConform == True

        with self.assertRaises(FailedCheckSystemStockageEquality):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(SystemStockageComparisonError):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(FailedCheckFolderEquality):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(FolderComparisonError):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(FolderError):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(FolderEvent):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(FailedCheckSystemComponentEquality):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemStockageEquality
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemStockageEquality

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
                FailedCheckSystemStockageEquality(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemStockageEquality.to_dict()
        createdFailedCheckSystemStockageEquality = FailedCheckSystemStockageEquality.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemStockageEquality, FailedCheckSystemStockageEquality)
        assert createdFailedCheckSystemStockageEquality == self.failedCheckSystemStockageEquality
        assert createdFailedCheckSystemStockageEquality.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageEquality.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemStockageEquality = FailedCheckSystemStockageEquality.__init_from_json__(self.failedCheckSystemStockageEquality.to_json())
        assert isinstance(createdFailedCheckSystemStockageEquality, FailedCheckSystemStockageEquality)
        assert createdFailedCheckSystemStockageEquality == self.failedCheckSystemStockageEquality

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageEquality.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemStockageEquality = FailedCheckSystemStockageEquality.__init_from_bytes__(self.failedCheckSystemStockageEquality.to_bytes())
        assert isinstance(createdFailedCheckSystemStockageEquality, FailedCheckSystemStockageEquality)
        assert createdFailedCheckSystemStockageEquality == self.failedCheckSystemStockageEquality

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageEquality.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckSystemStockageEquality, attributeName, newValue)
            assert getattr(self.failedCheckSystemStockageEquality, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemStockageEquality, attributeName, badValue)
            assert getattr(self.failedCheckSystemStockageEquality, attributeName) == newValue

            self.failedCheckSystemStockageEquality.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemStockageEquality, attributeName, newValue)
            self.failedCheckSystemStockageEquality.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemStockageEquality.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckSystemStockageEquality, attributeName)
            setattr(self.failedCheckSystemStockageEquality, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemStockageEquality, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemStockageEquality.check_attributes_conformity() == False
            assert self.failedCheckSystemStockageEquality.isConform == False
            assert str(self.failedCheckSystemStockageEquality) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemStockageEquality, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemStockageEquality, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemStockageEquality.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageEquality.set_target_from_instance(source) == True
        assert self.failedCheckSystemStockageEquality.targetId == 55
        assert self.failedCheckSystemStockageEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageEquality.targetClassName == source.className
        assert self.failedCheckSystemStockageEquality.targetClassId == 12
        assert self.failedCheckSystemStockageEquality.targetClassCode == 0x120
        assert self.failedCheckSystemStockageEquality.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageEquality.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageEquality.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageEquality.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageEquality.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageEquality.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageEquality.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageEquality.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageEquality.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageEquality.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageEquality.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemStockageEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageEquality.set_target_from_instance(source) == False

        self.failedCheckSystemStockageEquality.lock()
        assert self.failedCheckSystemStockageEquality.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageEquality.set_target_from_component(source) == True
        assert self.failedCheckSystemStockageEquality.targetId == 55
        assert self.failedCheckSystemStockageEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageEquality.targetClassName == source.className
        assert self.failedCheckSystemStockageEquality.targetClassId == 12
        assert self.failedCheckSystemStockageEquality.targetClassCode == 0x120
        assert self.failedCheckSystemStockageEquality.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageEquality.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageEquality.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageEquality.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageEquality.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageEquality.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageEquality.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageEquality.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageEquality.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageEquality.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageEquality.set_target_from_component(badSource) == False
        assert self.failedCheckSystemStockageEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageEquality.set_target_from_component(source) == False

        self.failedCheckSystemStockageEquality.lock()
        assert self.failedCheckSystemStockageEquality.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageEquality.set_target_from_folder(source) == True
        assert self.failedCheckSystemStockageEquality.targetId == 55
        assert self.failedCheckSystemStockageEquality.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageEquality.targetClassName == source.className
        assert self.failedCheckSystemStockageEquality.targetClassId == 12
        assert self.failedCheckSystemStockageEquality.targetClassCode == 0x120
        assert self.failedCheckSystemStockageEquality.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageEquality.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageEquality.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageEquality.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageEquality.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageEquality.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageEquality.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageEquality.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageEquality.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageEquality.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageEquality.set_target_from_folder(badSource) == False
        assert self.failedCheckSystemStockageEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageEquality.set_target_from_folder(source) == False

        self.failedCheckSystemStockageEquality.lock()
        assert self.failedCheckSystemStockageEquality.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemStockageEquality.update({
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
        assert self.failedCheckSystemStockageEquality.comparedId == 51
        assert self.failedCheckSystemStockageEquality.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckSystemStockageEquality.comparedClassName == "NewCompared"
        assert self.failedCheckSystemStockageEquality.comparedClassId == 15
        assert self.failedCheckSystemStockageEquality.comparedClassCode == 321
        assert self.failedCheckSystemStockageEquality.targetFolderPath == "data/new"
        assert self.failedCheckSystemStockageEquality.targetFolderName == "new"
        assert self.failedCheckSystemStockageEquality.targetFolderSize == 200
        assert self.failedCheckSystemStockageEquality.targetFolderFileCount == 13
        assert self.failedCheckSystemStockageEquality.targetStockageTotalMemory == 2000
        assert self.failedCheckSystemStockageEquality.targetStockageAvailableMemory == 100
        assert self.failedCheckSystemStockageEquality.targetStockageUsagePercentage == 95.5
        assert self.failedCheckSystemStockageEquality.targetComponentName == "new component"
        assert self.failedCheckSystemStockageEquality.targetComponentType == "soundCard"
        assert self.failedCheckSystemStockageEquality.targetSystemId == 8
        assert self.failedCheckSystemStockageEquality.targetId == 43
        assert self.failedCheckSystemStockageEquality.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemStockageEquality.targetClassName == "NewTarget"
        assert self.failedCheckSystemStockageEquality.targetClassId == 11
        assert self.failedCheckSystemStockageEquality.targetClassCode == 257
        assert self.failedCheckSystemStockageEquality.description == "updated"

        assert self.failedCheckSystemStockageEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemStockageEquality.update("not_a_dict") == False
        assert self.failedCheckSystemStockageEquality.update({"readOnly": True}) == True
        assert self.failedCheckSystemStockageEquality.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemStockageEquality.to_dict()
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
        assert data["checksum"] == self.failedCheckSystemStockageEquality.checksum
        assert "checksum" not in self.failedCheckSystemStockageEquality.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemStockageEquality(readOnly=False)
        assert target.from_dict(self.failedCheckSystemStockageEquality.to_dict()) == True
        assert target == self.failedCheckSystemStockageEquality

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemStockageEquality.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemStockageEquality.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemStockageEquality)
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
        assert self.failedCheckSystemStockageEquality.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemStockageEquality.uuid == "restored-uuid"
        assert self.failedCheckSystemStockageEquality.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemStockageEquality.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemStockageEquality.checksum
        assert self.failedCheckSystemStockageEquality.restore_identity({}) == False
        assert self.failedCheckSystemStockageEquality.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemStockageEquality.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemStockageEquality.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemStockageEquality.clone()
            assert clone.uuid != self.failedCheckSystemStockageEquality.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemStockageEquality.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemStockageEquality = self.build_failedCheckSystemStockageEquality(readOnly=True)
        assert lockedFailedCheckSystemStockageEquality.unlock() == True
        assert lockedFailedCheckSystemStockageEquality.instanceVersion == 2
        assert lockedFailedCheckSystemStockageEquality.unlock() == False
        assert lockedFailedCheckSystemStockageEquality.instanceVersion == 2
