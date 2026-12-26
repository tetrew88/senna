"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageDiffChecked import *

class Test_systemStockageDiffChecked_u(unittest.TestCase):
    """
        testing class of the SystemStockageDiffChecked

            attribute:
                systemStockageDiffChecked: class to test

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
                compare_instances
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemStockageDiffChecked(self, readOnly: bool = False):
        return SystemStockageDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
            isEqual=False,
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
            eventType="systemStockageDiffChecked",
            event="system stockage diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageDiffChecked",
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
            self.systemStockageDiffChecked = self.build_systemStockageDiffChecked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageDiffChecked, SystemStockageDiffChecked)
        assert isinstance(self.systemStockageDiffChecked, SystemStockageComparisonEvent)
        assert isinstance(self.systemStockageDiffChecked, SystemStockageEvent)
        assert isinstance(self.systemStockageDiffChecked, FolderDiffChecked)
        assert isinstance(self.systemStockageDiffChecked, FolderComparisonEvent)
        assert isinstance(self.systemStockageDiffChecked, FolderEvent)
        assert isinstance(self.systemStockageDiffChecked, SystemComponentDiffChecked)
        assert isinstance(self.systemStockageDiffChecked, SystemComponentComparisonEvent)
        assert isinstance(self.systemStockageDiffChecked, SystemComponentEvent)
        assert isinstance(self.systemStockageDiffChecked, ClassComparisonEvent)
        assert isinstance(self.systemStockageDiffChecked, ClassEvent)
        assert isinstance(self.systemStockageDiffChecked, Event)
        assert isinstance(self.systemStockageDiffChecked, MainClass)
        assert isinstance(self.systemStockageDiffChecked, Exception)

        assert self.systemStockageDiffChecked.id == 1
        assert self.systemStockageDiffChecked.differences == {"description": {"old": "a", "new": "b"}}
        assert self.systemStockageDiffChecked.isEqual == False
        assert self.systemStockageDiffChecked.comparedId == 50
        assert self.systemStockageDiffChecked.comparedClassUuid == "test-compared-uuid"
        assert self.systemStockageDiffChecked.comparedClassName == "TestCompared"
        assert self.systemStockageDiffChecked.comparedClassId == 14
        assert self.systemStockageDiffChecked.comparedClassCode == 320
        assert self.systemStockageDiffChecked.targetFolderPath == "data/disk"
        assert self.systemStockageDiffChecked.targetFolderName == "disk"
        assert self.systemStockageDiffChecked.targetFolderSize == 100
        assert self.systemStockageDiffChecked.targetFolderFileCount == 12
        assert self.systemStockageDiffChecked.targetStockageTotalMemory == 1000
        assert self.systemStockageDiffChecked.targetStockageAvailableMemory == 750
        assert self.systemStockageDiffChecked.targetStockageUsagePercentage == 25.0
        assert self.systemStockageDiffChecked.targetComponentName == "test component"
        assert self.systemStockageDiffChecked.targetComponentType == "graphicCard"
        assert self.systemStockageDiffChecked.targetSystemId == 7
        assert self.systemStockageDiffChecked.targetId == 42
        assert self.systemStockageDiffChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageDiffChecked.targetClassName == "TestTarget"
        assert self.systemStockageDiffChecked.targetClassId == 10
        assert self.systemStockageDiffChecked.targetClassCode == 256
        assert self.systemStockageDiffChecked.eventType == "systemStockageDiffChecked"
        assert self.systemStockageDiffChecked.event == "system stockage diff checked"
        assert self.systemStockageDiffChecked.classType == "SystemStockageDiffChecked"
        assert self.systemStockageDiffChecked.className == "SystemStockageDiffChecked"
        assert self.systemStockageDiffChecked.isConform == True

    def test_creation(self):
        defaultSystemStockageDiffChecked = SystemStockageDiffChecked()
        assert defaultSystemStockageDiffChecked.id == 0
        assert defaultSystemStockageDiffChecked.readOnly == True
        assert defaultSystemStockageDiffChecked.differences == {}
        assert defaultSystemStockageDiffChecked.isEqual == True
        assert defaultSystemStockageDiffChecked.comparedId == 0
        assert defaultSystemStockageDiffChecked.comparedClassUuid == ""
        assert defaultSystemStockageDiffChecked.comparedClassName == ""
        assert defaultSystemStockageDiffChecked.comparedClassId == 0
        assert defaultSystemStockageDiffChecked.comparedClassCode == 0
        assert defaultSystemStockageDiffChecked.targetFolderPath == ""
        assert defaultSystemStockageDiffChecked.targetFolderName == ""
        assert defaultSystemStockageDiffChecked.targetFolderSize == -1
        assert defaultSystemStockageDiffChecked.targetFolderFileCount == -1
        assert defaultSystemStockageDiffChecked.targetStockageTotalMemory == -1
        assert defaultSystemStockageDiffChecked.targetStockageAvailableMemory == -1
        assert defaultSystemStockageDiffChecked.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageDiffChecked.targetComponentName == ""
        assert defaultSystemStockageDiffChecked.targetComponentType == ""
        assert defaultSystemStockageDiffChecked.targetSystemId == 0
        assert defaultSystemStockageDiffChecked.targetId == 0
        assert defaultSystemStockageDiffChecked.targetClassUuid == ""
        assert defaultSystemStockageDiffChecked.targetClassName == ""
        assert defaultSystemStockageDiffChecked.targetClassId == 0
        assert defaultSystemStockageDiffChecked.targetClassCode == 0
        assert defaultSystemStockageDiffChecked.eventType == "systemStockageComparisonEvent"
        assert defaultSystemStockageDiffChecked.event == "system stockage diff checked"
        assert defaultSystemStockageDiffChecked.eventCode == 0
        assert defaultSystemStockageDiffChecked.eventLevel == 0
        assert defaultSystemStockageDiffChecked.classType == "SystemStockageDiffChecked"
        assert defaultSystemStockageDiffChecked.className == "SystemStockageDiffChecked"
        assert defaultSystemStockageDiffChecked.isConform == True

        with self.assertRaises(SystemStockageDiffChecked):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(SystemStockageComparisonEvent):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(FolderDiffChecked):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(FolderComparisonEvent):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(SystemComponentDiffChecked):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageDiffChecked
        with self.assertRaises(Event):
            raise defaultSystemStockageDiffChecked

        for attributeName, badValue in [
            ("differences", "bad_dict"),
            ("isEqual", "bad_bool"),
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
                SystemStockageDiffChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageDiffChecked.to_dict()
        createdSystemStockageDiffChecked = SystemStockageDiffChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageDiffChecked, SystemStockageDiffChecked)
        assert createdSystemStockageDiffChecked == self.systemStockageDiffChecked
        assert createdSystemStockageDiffChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageDiffChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageDiffChecked = SystemStockageDiffChecked.__init_from_json__(self.systemStockageDiffChecked.to_json())
        assert isinstance(createdSystemStockageDiffChecked, SystemStockageDiffChecked)
        assert createdSystemStockageDiffChecked == self.systemStockageDiffChecked

        with self.assertRaises(TypeError):
            SystemStockageDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageDiffChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageDiffChecked = SystemStockageDiffChecked.__init_from_bytes__(self.systemStockageDiffChecked.to_bytes())
        assert isinstance(createdSystemStockageDiffChecked, SystemStockageDiffChecked)
        assert createdSystemStockageDiffChecked == self.systemStockageDiffChecked

        with self.assertRaises(TypeError):
            SystemStockageDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageDiffChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("differences", {"tags": {"old": ["a"], "new": ["b"]}}, "bad_dict"),
            ("isEqual", True, "bad_bool"),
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
            setattr(self.systemStockageDiffChecked, attributeName, newValue)
            assert getattr(self.systemStockageDiffChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageDiffChecked, attributeName, badValue)
            assert getattr(self.systemStockageDiffChecked, attributeName) == newValue

            self.systemStockageDiffChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageDiffChecked, attributeName, newValue)
            self.systemStockageDiffChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageDiffChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("differences", "bad_dict"),
            ("isEqual", "bad_bool"),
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
            value = getattr(self.systemStockageDiffChecked, attributeName)
            setattr(self.systemStockageDiffChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageDiffChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageDiffChecked.check_attributes_conformity() == False
            assert self.systemStockageDiffChecked.isConform == False
            assert str(self.systemStockageDiffChecked) == NOT_CONFORM_TEXT

            setattr(self.systemStockageDiffChecked, f"_{attributeName}", value)
            assert getattr(self.systemStockageDiffChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageDiffChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageDiffChecked.set_target_from_instance(source) == True
        assert self.systemStockageDiffChecked.targetId == 55
        assert self.systemStockageDiffChecked.targetClassUuid == source.uuid
        assert self.systemStockageDiffChecked.targetClassName == source.className
        assert self.systemStockageDiffChecked.targetClassId == 12
        assert self.systemStockageDiffChecked.targetClassCode == 0x120
        assert self.systemStockageDiffChecked.targetComponentName == source.componentName
        assert self.systemStockageDiffChecked.targetComponentType == source.componentType
        assert self.systemStockageDiffChecked.targetSystemId == source.systemId
        assert self.systemStockageDiffChecked.targetFolderPath == source.folderPath
        assert self.systemStockageDiffChecked.targetFolderName == source.folderName
        assert self.systemStockageDiffChecked.targetFolderSize == source.folderSize
        assert self.systemStockageDiffChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDiffChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDiffChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDiffChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDiffChecked.set_target_from_instance(badSource) == False
        assert self.systemStockageDiffChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageDiffChecked.set_target_from_instance(source) == False

        self.systemStockageDiffChecked.lock()
        assert self.systemStockageDiffChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageDiffChecked.set_target_from_component(source) == True
        assert self.systemStockageDiffChecked.targetId == 55
        assert self.systemStockageDiffChecked.targetClassUuid == source.uuid
        assert self.systemStockageDiffChecked.targetClassName == source.className
        assert self.systemStockageDiffChecked.targetClassId == 12
        assert self.systemStockageDiffChecked.targetClassCode == 0x120
        assert self.systemStockageDiffChecked.targetComponentName == source.componentName
        assert self.systemStockageDiffChecked.targetComponentType == source.componentType
        assert self.systemStockageDiffChecked.targetSystemId == source.systemId
        assert self.systemStockageDiffChecked.targetFolderPath == source.folderPath
        assert self.systemStockageDiffChecked.targetFolderName == source.folderName
        assert self.systemStockageDiffChecked.targetFolderSize == source.folderSize
        assert self.systemStockageDiffChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDiffChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDiffChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDiffChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDiffChecked.set_target_from_component(badSource) == False
        assert self.systemStockageDiffChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageDiffChecked.set_target_from_component(source) == False

        self.systemStockageDiffChecked.lock()
        assert self.systemStockageDiffChecked.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageDiffChecked.set_target_from_folder(source) == True
        assert self.systemStockageDiffChecked.targetId == 55
        assert self.systemStockageDiffChecked.targetClassUuid == source.uuid
        assert self.systemStockageDiffChecked.targetClassName == source.className
        assert self.systemStockageDiffChecked.targetClassId == 12
        assert self.systemStockageDiffChecked.targetClassCode == 0x120
        assert self.systemStockageDiffChecked.targetComponentName == source.componentName
        assert self.systemStockageDiffChecked.targetComponentType == source.componentType
        assert self.systemStockageDiffChecked.targetSystemId == source.systemId
        assert self.systemStockageDiffChecked.targetFolderPath == source.folderPath
        assert self.systemStockageDiffChecked.targetFolderName == source.folderName
        assert self.systemStockageDiffChecked.targetFolderSize == source.folderSize
        assert self.systemStockageDiffChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageDiffChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageDiffChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageDiffChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageDiffChecked.set_target_from_folder(badSource) == False
        assert self.systemStockageDiffChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageDiffChecked.set_target_from_folder(source) == False

        self.systemStockageDiffChecked.lock()
        assert self.systemStockageDiffChecked.set_target_from_folder(self.build_source()) == False

    """compare methods tests"""
    def test_compare_instances(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.systemStockageDiffChecked.compare_instances(source, same) == True
        assert self.systemStockageDiffChecked.isEqual == True
        assert self.systemStockageDiffChecked.differences == {}
        assert self.systemStockageDiffChecked.targetClassUuid == source.uuid
        assert self.systemStockageDiffChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.systemStockageDiffChecked.compare_instances(source, other) == True
        assert self.systemStockageDiffChecked.isEqual == False
        assert self.systemStockageDiffChecked.comparedClassUuid == other.uuid
        assert self.systemStockageDiffChecked.differences["componentName"] == {"old": source.componentName, "new": "other name"}

        assert self.systemStockageDiffChecked.compare_instances(source, Folder()) == False
        assert self.systemStockageDiffChecked.compare_instances(Folder(), source) == False

        other._componentName = 123
        assert self.systemStockageDiffChecked.compare_instances(source, other) == False
        assert self.systemStockageDiffChecked.compare_instances(other, source) == False

        self.systemStockageDiffChecked.lock()
        assert self.systemStockageDiffChecked.compare_instances(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageDiffChecked.update({
            "differences": {"tags": {"old": ["a"], "new": ["b"]}},
            "isEqual": True,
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
        assert self.systemStockageDiffChecked.differences == {"tags": {"old": ["a"], "new": ["b"]}}
        assert self.systemStockageDiffChecked.isEqual == True
        assert self.systemStockageDiffChecked.comparedId == 51
        assert self.systemStockageDiffChecked.comparedClassUuid == "new-compared-uuid"
        assert self.systemStockageDiffChecked.comparedClassName == "NewCompared"
        assert self.systemStockageDiffChecked.comparedClassId == 15
        assert self.systemStockageDiffChecked.comparedClassCode == 321
        assert self.systemStockageDiffChecked.targetFolderPath == "data/new"
        assert self.systemStockageDiffChecked.targetFolderName == "new"
        assert self.systemStockageDiffChecked.targetFolderSize == 200
        assert self.systemStockageDiffChecked.targetFolderFileCount == 13
        assert self.systemStockageDiffChecked.targetStockageTotalMemory == 2000
        assert self.systemStockageDiffChecked.targetStockageAvailableMemory == 100
        assert self.systemStockageDiffChecked.targetStockageUsagePercentage == 95.5
        assert self.systemStockageDiffChecked.targetComponentName == "new component"
        assert self.systemStockageDiffChecked.targetComponentType == "soundCard"
        assert self.systemStockageDiffChecked.targetSystemId == 8
        assert self.systemStockageDiffChecked.targetId == 43
        assert self.systemStockageDiffChecked.targetClassUuid == "new-target-uuid"
        assert self.systemStockageDiffChecked.targetClassName == "NewTarget"
        assert self.systemStockageDiffChecked.targetClassId == 11
        assert self.systemStockageDiffChecked.targetClassCode == 257
        assert self.systemStockageDiffChecked.description == "updated"

        assert self.systemStockageDiffChecked.update({"unknownKey": 1}) == False
        assert self.systemStockageDiffChecked.update("not_a_dict") == False
        assert self.systemStockageDiffChecked.update({"readOnly": True}) == True
        assert self.systemStockageDiffChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageDiffChecked.to_dict()
        assert data["differences"] == {"description": {"old": "a", "new": "b"}}
        assert data["isEqual"] == False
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
        assert data["checksum"] == self.systemStockageDiffChecked.checksum
        assert "checksum" not in self.systemStockageDiffChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageDiffChecked(readOnly=False)
        assert target.from_dict(self.systemStockageDiffChecked.to_dict()) == True
        assert target == self.systemStockageDiffChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageDiffChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageDiffChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageDiffChecked)
        assert "isEqual: False" in text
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
        assert self.systemStockageDiffChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageDiffChecked.uuid == "restored-uuid"
        assert self.systemStockageDiffChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageDiffChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageDiffChecked.checksum
        assert self.systemStockageDiffChecked.restore_identity({}) == False
        assert self.systemStockageDiffChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageDiffChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageDiffChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageDiffChecked.clone()
            assert clone.uuid != self.systemStockageDiffChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageDiffChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageDiffChecked = self.build_systemStockageDiffChecked(readOnly=True)
        assert lockedSystemStockageDiffChecked.unlock() == True
        assert lockedSystemStockageDiffChecked.instanceVersion == 2
        assert lockedSystemStockageDiffChecked.unlock() == False
        assert lockedSystemStockageDiffChecked.instanceVersion == 2
