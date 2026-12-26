"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageComparisonEvents.systemStockageEqualityChecked import *

class Test_systemStockageEqualityChecked_u(unittest.TestCase):
    """
        testing class of the SystemStockageEqualityChecked

            attribute:
                systemStockageEqualityChecked: class to test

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
                check_equality
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemStockageEqualityChecked(self, readOnly: bool = False):
        return SystemStockageEqualityChecked(
            id=1,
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
            eventType="systemStockageEqualityChecked",
            event="system stockage equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageEqualityChecked",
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
            self.systemStockageEqualityChecked = self.build_systemStockageEqualityChecked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageEqualityChecked, SystemStockageEqualityChecked)
        assert isinstance(self.systemStockageEqualityChecked, SystemStockageComparisonEvent)
        assert isinstance(self.systemStockageEqualityChecked, SystemStockageEvent)
        assert isinstance(self.systemStockageEqualityChecked, FolderEqualityChecked)
        assert isinstance(self.systemStockageEqualityChecked, FolderComparisonEvent)
        assert isinstance(self.systemStockageEqualityChecked, FolderEvent)
        assert isinstance(self.systemStockageEqualityChecked, SystemComponentEqualityChecked)
        assert isinstance(self.systemStockageEqualityChecked, SystemComponentComparisonEvent)
        assert isinstance(self.systemStockageEqualityChecked, SystemComponentEvent)
        assert isinstance(self.systemStockageEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.systemStockageEqualityChecked, ClassEvent)
        assert isinstance(self.systemStockageEqualityChecked, Event)
        assert isinstance(self.systemStockageEqualityChecked, MainClass)
        assert isinstance(self.systemStockageEqualityChecked, Exception)

        assert self.systemStockageEqualityChecked.id == 1
        assert self.systemStockageEqualityChecked.isEqual == False
        assert self.systemStockageEqualityChecked.comparedId == 50
        assert self.systemStockageEqualityChecked.comparedClassUuid == "test-compared-uuid"
        assert self.systemStockageEqualityChecked.comparedClassName == "TestCompared"
        assert self.systemStockageEqualityChecked.comparedClassId == 14
        assert self.systemStockageEqualityChecked.comparedClassCode == 320
        assert self.systemStockageEqualityChecked.targetFolderPath == "data/disk"
        assert self.systemStockageEqualityChecked.targetFolderName == "disk"
        assert self.systemStockageEqualityChecked.targetFolderSize == 100
        assert self.systemStockageEqualityChecked.targetFolderFileCount == 12
        assert self.systemStockageEqualityChecked.targetStockageTotalMemory == 1000
        assert self.systemStockageEqualityChecked.targetStockageAvailableMemory == 750
        assert self.systemStockageEqualityChecked.targetStockageUsagePercentage == 25.0
        assert self.systemStockageEqualityChecked.targetComponentName == "test component"
        assert self.systemStockageEqualityChecked.targetComponentType == "graphicCard"
        assert self.systemStockageEqualityChecked.targetSystemId == 7
        assert self.systemStockageEqualityChecked.targetId == 42
        assert self.systemStockageEqualityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageEqualityChecked.targetClassName == "TestTarget"
        assert self.systemStockageEqualityChecked.targetClassId == 10
        assert self.systemStockageEqualityChecked.targetClassCode == 256
        assert self.systemStockageEqualityChecked.eventType == "systemStockageEqualityChecked"
        assert self.systemStockageEqualityChecked.event == "system stockage equality checked"
        assert self.systemStockageEqualityChecked.classType == "SystemStockageEqualityChecked"
        assert self.systemStockageEqualityChecked.className == "SystemStockageEqualityChecked"
        assert self.systemStockageEqualityChecked.isConform == True

    def test_creation(self):
        defaultSystemStockageEqualityChecked = SystemStockageEqualityChecked()
        assert defaultSystemStockageEqualityChecked.id == 0
        assert defaultSystemStockageEqualityChecked.readOnly == True
        assert defaultSystemStockageEqualityChecked.isEqual == True
        assert defaultSystemStockageEqualityChecked.comparedId == 0
        assert defaultSystemStockageEqualityChecked.comparedClassUuid == ""
        assert defaultSystemStockageEqualityChecked.comparedClassName == ""
        assert defaultSystemStockageEqualityChecked.comparedClassId == 0
        assert defaultSystemStockageEqualityChecked.comparedClassCode == 0
        assert defaultSystemStockageEqualityChecked.targetFolderPath == ""
        assert defaultSystemStockageEqualityChecked.targetFolderName == ""
        assert defaultSystemStockageEqualityChecked.targetFolderSize == -1
        assert defaultSystemStockageEqualityChecked.targetFolderFileCount == -1
        assert defaultSystemStockageEqualityChecked.targetStockageTotalMemory == -1
        assert defaultSystemStockageEqualityChecked.targetStockageAvailableMemory == -1
        assert defaultSystemStockageEqualityChecked.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageEqualityChecked.targetComponentName == ""
        assert defaultSystemStockageEqualityChecked.targetComponentType == ""
        assert defaultSystemStockageEqualityChecked.targetSystemId == 0
        assert defaultSystemStockageEqualityChecked.targetId == 0
        assert defaultSystemStockageEqualityChecked.targetClassUuid == ""
        assert defaultSystemStockageEqualityChecked.targetClassName == ""
        assert defaultSystemStockageEqualityChecked.targetClassId == 0
        assert defaultSystemStockageEqualityChecked.targetClassCode == 0
        assert defaultSystemStockageEqualityChecked.eventType == "systemStockageComparisonEvent"
        assert defaultSystemStockageEqualityChecked.event == "system stockage equality checked"
        assert defaultSystemStockageEqualityChecked.eventCode == 0
        assert defaultSystemStockageEqualityChecked.eventLevel == 0
        assert defaultSystemStockageEqualityChecked.classType == "SystemStockageEqualityChecked"
        assert defaultSystemStockageEqualityChecked.className == "SystemStockageEqualityChecked"
        assert defaultSystemStockageEqualityChecked.isConform == True

        with self.assertRaises(SystemStockageEqualityChecked):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(SystemStockageComparisonEvent):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(FolderEqualityChecked):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(FolderComparisonEvent):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(SystemComponentEqualityChecked):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageEqualityChecked
        with self.assertRaises(Event):
            raise defaultSystemStockageEqualityChecked

        for attributeName, badValue in [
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
                SystemStockageEqualityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageEqualityChecked.to_dict()
        createdSystemStockageEqualityChecked = SystemStockageEqualityChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageEqualityChecked, SystemStockageEqualityChecked)
        assert createdSystemStockageEqualityChecked == self.systemStockageEqualityChecked
        assert createdSystemStockageEqualityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageEqualityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageEqualityChecked = SystemStockageEqualityChecked.__init_from_json__(self.systemStockageEqualityChecked.to_json())
        assert isinstance(createdSystemStockageEqualityChecked, SystemStockageEqualityChecked)
        assert createdSystemStockageEqualityChecked == self.systemStockageEqualityChecked

        with self.assertRaises(TypeError):
            SystemStockageEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageEqualityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageEqualityChecked = SystemStockageEqualityChecked.__init_from_bytes__(self.systemStockageEqualityChecked.to_bytes())
        assert isinstance(createdSystemStockageEqualityChecked, SystemStockageEqualityChecked)
        assert createdSystemStockageEqualityChecked == self.systemStockageEqualityChecked

        with self.assertRaises(TypeError):
            SystemStockageEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageEqualityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.systemStockageEqualityChecked, attributeName, newValue)
            assert getattr(self.systemStockageEqualityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageEqualityChecked, attributeName, badValue)
            assert getattr(self.systemStockageEqualityChecked, attributeName) == newValue

            self.systemStockageEqualityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageEqualityChecked, attributeName, newValue)
            self.systemStockageEqualityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageEqualityChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.systemStockageEqualityChecked, attributeName)
            setattr(self.systemStockageEqualityChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageEqualityChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageEqualityChecked.check_attributes_conformity() == False
            assert self.systemStockageEqualityChecked.isConform == False
            assert str(self.systemStockageEqualityChecked) == NOT_CONFORM_TEXT

            setattr(self.systemStockageEqualityChecked, f"_{attributeName}", value)
            assert getattr(self.systemStockageEqualityChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageEqualityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageEqualityChecked.set_target_from_instance(source) == True
        assert self.systemStockageEqualityChecked.targetId == 55
        assert self.systemStockageEqualityChecked.targetClassUuid == source.uuid
        assert self.systemStockageEqualityChecked.targetClassName == source.className
        assert self.systemStockageEqualityChecked.targetClassId == 12
        assert self.systemStockageEqualityChecked.targetClassCode == 0x120
        assert self.systemStockageEqualityChecked.targetComponentName == source.componentName
        assert self.systemStockageEqualityChecked.targetComponentType == source.componentType
        assert self.systemStockageEqualityChecked.targetSystemId == source.systemId
        assert self.systemStockageEqualityChecked.targetFolderPath == source.folderPath
        assert self.systemStockageEqualityChecked.targetFolderName == source.folderName
        assert self.systemStockageEqualityChecked.targetFolderSize == source.folderSize
        assert self.systemStockageEqualityChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageEqualityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageEqualityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageEqualityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageEqualityChecked.set_target_from_instance(badSource) == False
        assert self.systemStockageEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageEqualityChecked.set_target_from_instance(source) == False

        self.systemStockageEqualityChecked.lock()
        assert self.systemStockageEqualityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageEqualityChecked.set_target_from_component(source) == True
        assert self.systemStockageEqualityChecked.targetId == 55
        assert self.systemStockageEqualityChecked.targetClassUuid == source.uuid
        assert self.systemStockageEqualityChecked.targetClassName == source.className
        assert self.systemStockageEqualityChecked.targetClassId == 12
        assert self.systemStockageEqualityChecked.targetClassCode == 0x120
        assert self.systemStockageEqualityChecked.targetComponentName == source.componentName
        assert self.systemStockageEqualityChecked.targetComponentType == source.componentType
        assert self.systemStockageEqualityChecked.targetSystemId == source.systemId
        assert self.systemStockageEqualityChecked.targetFolderPath == source.folderPath
        assert self.systemStockageEqualityChecked.targetFolderName == source.folderName
        assert self.systemStockageEqualityChecked.targetFolderSize == source.folderSize
        assert self.systemStockageEqualityChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageEqualityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageEqualityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageEqualityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageEqualityChecked.set_target_from_component(badSource) == False
        assert self.systemStockageEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageEqualityChecked.set_target_from_component(source) == False

        self.systemStockageEqualityChecked.lock()
        assert self.systemStockageEqualityChecked.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageEqualityChecked.set_target_from_folder(source) == True
        assert self.systemStockageEqualityChecked.targetId == 55
        assert self.systemStockageEqualityChecked.targetClassUuid == source.uuid
        assert self.systemStockageEqualityChecked.targetClassName == source.className
        assert self.systemStockageEqualityChecked.targetClassId == 12
        assert self.systemStockageEqualityChecked.targetClassCode == 0x120
        assert self.systemStockageEqualityChecked.targetComponentName == source.componentName
        assert self.systemStockageEqualityChecked.targetComponentType == source.componentType
        assert self.systemStockageEqualityChecked.targetSystemId == source.systemId
        assert self.systemStockageEqualityChecked.targetFolderPath == source.folderPath
        assert self.systemStockageEqualityChecked.targetFolderName == source.folderName
        assert self.systemStockageEqualityChecked.targetFolderSize == source.folderSize
        assert self.systemStockageEqualityChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageEqualityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageEqualityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageEqualityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageEqualityChecked.set_target_from_folder(badSource) == False
        assert self.systemStockageEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageEqualityChecked.set_target_from_folder(source) == False

        self.systemStockageEqualityChecked.lock()
        assert self.systemStockageEqualityChecked.set_target_from_folder(self.build_source()) == False

    """compare methods tests"""
    def test_check_equality(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.systemStockageEqualityChecked.check_equality(source, same) == True
        assert self.systemStockageEqualityChecked.isEqual == True
        assert self.systemStockageEqualityChecked.targetClassUuid == source.uuid
        assert self.systemStockageEqualityChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.systemStockageEqualityChecked.check_equality(source, other) == True
        assert self.systemStockageEqualityChecked.isEqual == False
        assert self.systemStockageEqualityChecked.comparedClassUuid == other.uuid

        assert self.systemStockageEqualityChecked.check_equality(source, Folder()) == False
        assert self.systemStockageEqualityChecked.check_equality(Folder(), source) == False

        other._componentName = 123
        assert self.systemStockageEqualityChecked.check_equality(source, other) == False
        assert self.systemStockageEqualityChecked.check_equality(other, source) == False

        self.systemStockageEqualityChecked.lock()
        assert self.systemStockageEqualityChecked.check_equality(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageEqualityChecked.update({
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
        assert self.systemStockageEqualityChecked.isEqual == True
        assert self.systemStockageEqualityChecked.comparedId == 51
        assert self.systemStockageEqualityChecked.comparedClassUuid == "new-compared-uuid"
        assert self.systemStockageEqualityChecked.comparedClassName == "NewCompared"
        assert self.systemStockageEqualityChecked.comparedClassId == 15
        assert self.systemStockageEqualityChecked.comparedClassCode == 321
        assert self.systemStockageEqualityChecked.targetFolderPath == "data/new"
        assert self.systemStockageEqualityChecked.targetFolderName == "new"
        assert self.systemStockageEqualityChecked.targetFolderSize == 200
        assert self.systemStockageEqualityChecked.targetFolderFileCount == 13
        assert self.systemStockageEqualityChecked.targetStockageTotalMemory == 2000
        assert self.systemStockageEqualityChecked.targetStockageAvailableMemory == 100
        assert self.systemStockageEqualityChecked.targetStockageUsagePercentage == 95.5
        assert self.systemStockageEqualityChecked.targetComponentName == "new component"
        assert self.systemStockageEqualityChecked.targetComponentType == "soundCard"
        assert self.systemStockageEqualityChecked.targetSystemId == 8
        assert self.systemStockageEqualityChecked.targetId == 43
        assert self.systemStockageEqualityChecked.targetClassUuid == "new-target-uuid"
        assert self.systemStockageEqualityChecked.targetClassName == "NewTarget"
        assert self.systemStockageEqualityChecked.targetClassId == 11
        assert self.systemStockageEqualityChecked.targetClassCode == 257
        assert self.systemStockageEqualityChecked.description == "updated"

        assert self.systemStockageEqualityChecked.update({"unknownKey": 1}) == False
        assert self.systemStockageEqualityChecked.update("not_a_dict") == False
        assert self.systemStockageEqualityChecked.update({"readOnly": True}) == True
        assert self.systemStockageEqualityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageEqualityChecked.to_dict()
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
        assert data["checksum"] == self.systemStockageEqualityChecked.checksum
        assert "checksum" not in self.systemStockageEqualityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageEqualityChecked(readOnly=False)
        assert target.from_dict(self.systemStockageEqualityChecked.to_dict()) == True
        assert target == self.systemStockageEqualityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageEqualityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageEqualityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageEqualityChecked)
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
        assert self.systemStockageEqualityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageEqualityChecked.uuid == "restored-uuid"
        assert self.systemStockageEqualityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageEqualityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageEqualityChecked.checksum
        assert self.systemStockageEqualityChecked.restore_identity({}) == False
        assert self.systemStockageEqualityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageEqualityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageEqualityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageEqualityChecked.clone()
            assert clone.uuid != self.systemStockageEqualityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageEqualityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageEqualityChecked = self.build_systemStockageEqualityChecked(readOnly=True)
        assert lockedSystemStockageEqualityChecked.unlock() == True
        assert lockedSystemStockageEqualityChecked.instanceVersion == 2
        assert lockedSystemStockageEqualityChecked.unlock() == False
        assert lockedSystemStockageEqualityChecked.instanceVersion == 2
