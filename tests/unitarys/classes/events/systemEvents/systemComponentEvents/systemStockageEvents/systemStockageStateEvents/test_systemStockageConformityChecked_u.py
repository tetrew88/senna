"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageConformityChecked import *

class Test_systemStockageConformityChecked_u(unittest.TestCase):
    """
        testing class of the SystemStockageConformityChecked

            attribute:
                systemStockageConformityChecked: class to test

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

    def build_systemStockageConformityChecked(self, readOnly: bool = False):
        return SystemStockageConformityChecked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="systemStockageConformityChecked",
            event="system stockage conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageConformityChecked",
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
            self.systemStockageConformityChecked = self.build_systemStockageConformityChecked()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockageConformityChecked, SystemStockageConformityChecked)
        assert isinstance(self.systemStockageConformityChecked, SystemStockageStateChanged)
        assert isinstance(self.systemStockageConformityChecked, SystemStockageStateEvent)
        assert isinstance(self.systemStockageConformityChecked, SystemStockageEvent)
        assert isinstance(self.systemStockageConformityChecked, FolderConformityChecked)
        assert isinstance(self.systemStockageConformityChecked, FolderStateChanged)
        assert isinstance(self.systemStockageConformityChecked, FolderStateEvent)
        assert isinstance(self.systemStockageConformityChecked, FolderEvent)
        assert isinstance(self.systemStockageConformityChecked, SystemComponentConformityChecked)
        assert isinstance(self.systemStockageConformityChecked, SystemComponentStateChanged)
        assert isinstance(self.systemStockageConformityChecked, SystemComponentStateEvent)
        assert isinstance(self.systemStockageConformityChecked, SystemComponentEvent)
        assert isinstance(self.systemStockageConformityChecked, ClassStateEvent)
        assert isinstance(self.systemStockageConformityChecked, ClassEvent)
        assert isinstance(self.systemStockageConformityChecked, Event)
        assert isinstance(self.systemStockageConformityChecked, MainClass)
        assert isinstance(self.systemStockageConformityChecked, Exception)

        assert self.systemStockageConformityChecked.id == 1
        assert self.systemStockageConformityChecked.stateName == "readOnly"
        assert self.systemStockageConformityChecked.oldState == "False"
        assert self.systemStockageConformityChecked.newState == "True"
        assert self.systemStockageConformityChecked.targetFolderPath == "data/disk"
        assert self.systemStockageConformityChecked.targetFolderName == "disk"
        assert self.systemStockageConformityChecked.targetFolderSize == 100
        assert self.systemStockageConformityChecked.targetFolderFileCount == 12
        assert self.systemStockageConformityChecked.targetStockageTotalMemory == 1000
        assert self.systemStockageConformityChecked.targetStockageAvailableMemory == 750
        assert self.systemStockageConformityChecked.targetStockageUsagePercentage == 25.0
        assert self.systemStockageConformityChecked.targetComponentName == "test component"
        assert self.systemStockageConformityChecked.targetComponentType == "graphicCard"
        assert self.systemStockageConformityChecked.targetSystemId == 7
        assert self.systemStockageConformityChecked.targetId == 42
        assert self.systemStockageConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockageConformityChecked.targetClassName == "TestTarget"
        assert self.systemStockageConformityChecked.targetClassId == 10
        assert self.systemStockageConformityChecked.targetClassCode == 256
        assert self.systemStockageConformityChecked.eventType == "systemStockageConformityChecked"
        assert self.systemStockageConformityChecked.event == "system stockage conformity checked"
        assert self.systemStockageConformityChecked.classType == "SystemStockageConformityChecked"
        assert self.systemStockageConformityChecked.className == "SystemStockageConformityChecked"
        assert self.systemStockageConformityChecked.isConform == True

    def test_creation(self):
        defaultSystemStockageConformityChecked = SystemStockageConformityChecked()
        assert defaultSystemStockageConformityChecked.id == 0
        assert defaultSystemStockageConformityChecked.readOnly == True
        assert defaultSystemStockageConformityChecked.stateName == "isConform"
        assert defaultSystemStockageConformityChecked.oldState == "False"
        assert defaultSystemStockageConformityChecked.newState == "True"
        assert defaultSystemStockageConformityChecked.targetFolderPath == ""
        assert defaultSystemStockageConformityChecked.targetFolderName == ""
        assert defaultSystemStockageConformityChecked.targetFolderSize == -1
        assert defaultSystemStockageConformityChecked.targetFolderFileCount == -1
        assert defaultSystemStockageConformityChecked.targetStockageTotalMemory == -1
        assert defaultSystemStockageConformityChecked.targetStockageAvailableMemory == -1
        assert defaultSystemStockageConformityChecked.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockageConformityChecked.targetComponentName == ""
        assert defaultSystemStockageConformityChecked.targetComponentType == ""
        assert defaultSystemStockageConformityChecked.targetSystemId == 0
        assert defaultSystemStockageConformityChecked.targetId == 0
        assert defaultSystemStockageConformityChecked.targetClassUuid == ""
        assert defaultSystemStockageConformityChecked.targetClassName == ""
        assert defaultSystemStockageConformityChecked.targetClassId == 0
        assert defaultSystemStockageConformityChecked.targetClassCode == 0
        assert defaultSystemStockageConformityChecked.eventType == "systemStockageStateEvent"
        assert defaultSystemStockageConformityChecked.event == "system stockage conformity checked"
        assert defaultSystemStockageConformityChecked.eventCode == 0
        assert defaultSystemStockageConformityChecked.eventLevel == 0
        assert defaultSystemStockageConformityChecked.classType == "SystemStockageConformityChecked"
        assert defaultSystemStockageConformityChecked.className == "SystemStockageConformityChecked"
        assert defaultSystemStockageConformityChecked.isConform == True

        with self.assertRaises(SystemStockageConformityChecked):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(FolderConformityChecked):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(FolderStateChanged):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(FolderStateEvent):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(SystemComponentConformityChecked):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockageConformityChecked
        with self.assertRaises(Event):
            raise defaultSystemStockageConformityChecked

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                SystemStockageConformityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockageConformityChecked.to_dict()
        createdSystemStockageConformityChecked = SystemStockageConformityChecked.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockageConformityChecked, SystemStockageConformityChecked)
        assert createdSystemStockageConformityChecked == self.systemStockageConformityChecked
        assert createdSystemStockageConformityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockageConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockageConformityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockageConformityChecked = SystemStockageConformityChecked.__init_from_json__(self.systemStockageConformityChecked.to_json())
        assert isinstance(createdSystemStockageConformityChecked, SystemStockageConformityChecked)
        assert createdSystemStockageConformityChecked == self.systemStockageConformityChecked

        with self.assertRaises(TypeError):
            SystemStockageConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockageConformityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockageConformityChecked = SystemStockageConformityChecked.__init_from_bytes__(self.systemStockageConformityChecked.to_bytes())
        assert isinstance(createdSystemStockageConformityChecked, SystemStockageConformityChecked)
        assert createdSystemStockageConformityChecked == self.systemStockageConformityChecked

        with self.assertRaises(TypeError):
            SystemStockageConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockageConformityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.systemStockageConformityChecked, attributeName, newValue)
            assert getattr(self.systemStockageConformityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockageConformityChecked, attributeName, badValue)
            assert getattr(self.systemStockageConformityChecked, attributeName) == newValue

            self.systemStockageConformityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageConformityChecked, attributeName, newValue)
            self.systemStockageConformityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockageConformityChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.systemStockageConformityChecked, attributeName)
            setattr(self.systemStockageConformityChecked, f"_{attributeName}", badValue)
            assert getattr(self.systemStockageConformityChecked, f"check_{attributeName}_conformity")() == False
            assert self.systemStockageConformityChecked.check_attributes_conformity() == False
            assert self.systemStockageConformityChecked.isConform == False
            assert str(self.systemStockageConformityChecked) == NOT_CONFORM_TEXT

            setattr(self.systemStockageConformityChecked, f"_{attributeName}", value)
            assert getattr(self.systemStockageConformityChecked, f"check_{attributeName}_conformity")() == True
            assert self.systemStockageConformityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockageConformityChecked.set_target_from_instance(source) == True
        assert self.systemStockageConformityChecked.targetId == 55
        assert self.systemStockageConformityChecked.targetClassUuid == source.uuid
        assert self.systemStockageConformityChecked.targetClassName == source.className
        assert self.systemStockageConformityChecked.targetClassId == 12
        assert self.systemStockageConformityChecked.targetClassCode == 0x120
        assert self.systemStockageConformityChecked.targetComponentName == source.componentName
        assert self.systemStockageConformityChecked.targetComponentType == source.componentType
        assert self.systemStockageConformityChecked.targetSystemId == source.systemId
        assert self.systemStockageConformityChecked.targetFolderPath == source.folderPath
        assert self.systemStockageConformityChecked.targetFolderName == source.folderName
        assert self.systemStockageConformityChecked.targetFolderSize == source.folderSize
        assert self.systemStockageConformityChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageConformityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageConformityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageConformityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageConformityChecked.set_target_from_instance(badSource) == False
        assert self.systemStockageConformityChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageConformityChecked.set_target_from_instance(source) == False

        self.systemStockageConformityChecked.lock()
        assert self.systemStockageConformityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockageConformityChecked.set_target_from_component(source) == True
        assert self.systemStockageConformityChecked.targetId == 55
        assert self.systemStockageConformityChecked.targetClassUuid == source.uuid
        assert self.systemStockageConformityChecked.targetClassName == source.className
        assert self.systemStockageConformityChecked.targetClassId == 12
        assert self.systemStockageConformityChecked.targetClassCode == 0x120
        assert self.systemStockageConformityChecked.targetComponentName == source.componentName
        assert self.systemStockageConformityChecked.targetComponentType == source.componentType
        assert self.systemStockageConformityChecked.targetSystemId == source.systemId
        assert self.systemStockageConformityChecked.targetFolderPath == source.folderPath
        assert self.systemStockageConformityChecked.targetFolderName == source.folderName
        assert self.systemStockageConformityChecked.targetFolderSize == source.folderSize
        assert self.systemStockageConformityChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageConformityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageConformityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageConformityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageConformityChecked.set_target_from_component(badSource) == False
        assert self.systemStockageConformityChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageConformityChecked.set_target_from_component(source) == False

        self.systemStockageConformityChecked.lock()
        assert self.systemStockageConformityChecked.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockageConformityChecked.set_target_from_folder(source) == True
        assert self.systemStockageConformityChecked.targetId == 55
        assert self.systemStockageConformityChecked.targetClassUuid == source.uuid
        assert self.systemStockageConformityChecked.targetClassName == source.className
        assert self.systemStockageConformityChecked.targetClassId == 12
        assert self.systemStockageConformityChecked.targetClassCode == 0x120
        assert self.systemStockageConformityChecked.targetComponentName == source.componentName
        assert self.systemStockageConformityChecked.targetComponentType == source.componentType
        assert self.systemStockageConformityChecked.targetSystemId == source.systemId
        assert self.systemStockageConformityChecked.targetFolderPath == source.folderPath
        assert self.systemStockageConformityChecked.targetFolderName == source.folderName
        assert self.systemStockageConformityChecked.targetFolderSize == source.folderSize
        assert self.systemStockageConformityChecked.targetFolderFileCount == source.folderFileCount
        assert self.systemStockageConformityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockageConformityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockageConformityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockageConformityChecked.set_target_from_folder(badSource) == False
        assert self.systemStockageConformityChecked.targetId == 55

        source._componentName = 123
        assert self.systemStockageConformityChecked.set_target_from_folder(source) == False

        self.systemStockageConformityChecked.lock()
        assert self.systemStockageConformityChecked.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockageConformityChecked.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.systemStockageConformityChecked.stateName == "isActive"
        assert self.systemStockageConformityChecked.oldState == "old"
        assert self.systemStockageConformityChecked.newState == "new"
        assert self.systemStockageConformityChecked.targetFolderPath == "data/new"
        assert self.systemStockageConformityChecked.targetFolderName == "new"
        assert self.systemStockageConformityChecked.targetFolderSize == 200
        assert self.systemStockageConformityChecked.targetFolderFileCount == 13
        assert self.systemStockageConformityChecked.targetStockageTotalMemory == 2000
        assert self.systemStockageConformityChecked.targetStockageAvailableMemory == 100
        assert self.systemStockageConformityChecked.targetStockageUsagePercentage == 95.5
        assert self.systemStockageConformityChecked.targetComponentName == "new component"
        assert self.systemStockageConformityChecked.targetComponentType == "soundCard"
        assert self.systemStockageConformityChecked.targetSystemId == 8
        assert self.systemStockageConformityChecked.targetId == 43
        assert self.systemStockageConformityChecked.targetClassUuid == "new-target-uuid"
        assert self.systemStockageConformityChecked.targetClassName == "NewTarget"
        assert self.systemStockageConformityChecked.targetClassId == 11
        assert self.systemStockageConformityChecked.targetClassCode == 257
        assert self.systemStockageConformityChecked.description == "updated"

        assert self.systemStockageConformityChecked.update({"unknownKey": 1}) == False
        assert self.systemStockageConformityChecked.update("not_a_dict") == False
        assert self.systemStockageConformityChecked.update({"readOnly": True}) == True
        assert self.systemStockageConformityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockageConformityChecked.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.systemStockageConformityChecked.checksum
        assert "checksum" not in self.systemStockageConformityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockageConformityChecked(readOnly=False)
        assert target.from_dict(self.systemStockageConformityChecked.to_dict()) == True
        assert target == self.systemStockageConformityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockageConformityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockageConformityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockageConformityChecked)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.systemStockageConformityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockageConformityChecked.uuid == "restored-uuid"
        assert self.systemStockageConformityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockageConformityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockageConformityChecked.checksum
        assert self.systemStockageConformityChecked.restore_identity({}) == False
        assert self.systemStockageConformityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockageConformityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockageConformityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockageConformityChecked.clone()
            assert clone.uuid != self.systemStockageConformityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockageConformityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockageConformityChecked = self.build_systemStockageConformityChecked(readOnly=True)
        assert lockedSystemStockageConformityChecked.unlock() == True
        assert lockedSystemStockageConformityChecked.instanceVersion == 2
        assert lockedSystemStockageConformityChecked.unlock() == False
        assert lockedSystemStockageConformityChecked.instanceVersion == 2
