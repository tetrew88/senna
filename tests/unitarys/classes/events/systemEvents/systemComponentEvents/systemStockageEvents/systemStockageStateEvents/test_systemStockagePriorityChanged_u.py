"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockagePriorityChanged import *

class Test_systemStockagePriorityChanged_u(unittest.TestCase):
    """
        testing class of the SystemStockagePriorityChanged

            attribute:
                systemStockagePriorityChanged: class to test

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

    def build_systemStockagePriorityChanged(self, readOnly: bool = False):
        return SystemStockagePriorityChanged(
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
            eventType="systemStockagePriorityChanged",
            event="system stockage priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockagePriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockagePriorityChanged",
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
            self.systemStockagePriorityChanged = self.build_systemStockagePriorityChanged()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockagePriorityChanged, SystemStockagePriorityChanged)
        assert isinstance(self.systemStockagePriorityChanged, SystemStockageStateChanged)
        assert isinstance(self.systemStockagePriorityChanged, SystemStockageStateEvent)
        assert isinstance(self.systemStockagePriorityChanged, SystemStockageEvent)
        assert isinstance(self.systemStockagePriorityChanged, FolderPriorityChanged)
        assert isinstance(self.systemStockagePriorityChanged, FolderStateChanged)
        assert isinstance(self.systemStockagePriorityChanged, FolderStateEvent)
        assert isinstance(self.systemStockagePriorityChanged, FolderEvent)
        assert isinstance(self.systemStockagePriorityChanged, SystemComponentPriorityChanged)
        assert isinstance(self.systemStockagePriorityChanged, SystemComponentStateChanged)
        assert isinstance(self.systemStockagePriorityChanged, SystemComponentStateEvent)
        assert isinstance(self.systemStockagePriorityChanged, SystemComponentEvent)
        assert isinstance(self.systemStockagePriorityChanged, ClassStateEvent)
        assert isinstance(self.systemStockagePriorityChanged, ClassEvent)
        assert isinstance(self.systemStockagePriorityChanged, Event)
        assert isinstance(self.systemStockagePriorityChanged, MainClass)
        assert isinstance(self.systemStockagePriorityChanged, Exception)

        assert self.systemStockagePriorityChanged.id == 1
        assert self.systemStockagePriorityChanged.stateName == "readOnly"
        assert self.systemStockagePriorityChanged.oldState == "False"
        assert self.systemStockagePriorityChanged.newState == "True"
        assert self.systemStockagePriorityChanged.targetFolderPath == "data/disk"
        assert self.systemStockagePriorityChanged.targetFolderName == "disk"
        assert self.systemStockagePriorityChanged.targetFolderSize == 100
        assert self.systemStockagePriorityChanged.targetFolderFileCount == 12
        assert self.systemStockagePriorityChanged.targetStockageTotalMemory == 1000
        assert self.systemStockagePriorityChanged.targetStockageAvailableMemory == 750
        assert self.systemStockagePriorityChanged.targetStockageUsagePercentage == 25.0
        assert self.systemStockagePriorityChanged.targetComponentName == "test component"
        assert self.systemStockagePriorityChanged.targetComponentType == "graphicCard"
        assert self.systemStockagePriorityChanged.targetSystemId == 7
        assert self.systemStockagePriorityChanged.targetId == 42
        assert self.systemStockagePriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockagePriorityChanged.targetClassName == "TestTarget"
        assert self.systemStockagePriorityChanged.targetClassId == 10
        assert self.systemStockagePriorityChanged.targetClassCode == 256
        assert self.systemStockagePriorityChanged.eventType == "systemStockagePriorityChanged"
        assert self.systemStockagePriorityChanged.event == "system stockage priority changed"
        assert self.systemStockagePriorityChanged.classType == "SystemStockagePriorityChanged"
        assert self.systemStockagePriorityChanged.className == "SystemStockagePriorityChanged"
        assert self.systemStockagePriorityChanged.isConform == True

    def test_creation(self):
        defaultSystemStockagePriorityChanged = SystemStockagePriorityChanged()
        assert defaultSystemStockagePriorityChanged.id == 0
        assert defaultSystemStockagePriorityChanged.readOnly == True
        assert defaultSystemStockagePriorityChanged.stateName == "priority"
        assert defaultSystemStockagePriorityChanged.oldState == "0"
        assert defaultSystemStockagePriorityChanged.newState == "1"
        assert defaultSystemStockagePriorityChanged.targetFolderPath == ""
        assert defaultSystemStockagePriorityChanged.targetFolderName == ""
        assert defaultSystemStockagePriorityChanged.targetFolderSize == -1
        assert defaultSystemStockagePriorityChanged.targetFolderFileCount == -1
        assert defaultSystemStockagePriorityChanged.targetStockageTotalMemory == -1
        assert defaultSystemStockagePriorityChanged.targetStockageAvailableMemory == -1
        assert defaultSystemStockagePriorityChanged.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockagePriorityChanged.targetComponentName == ""
        assert defaultSystemStockagePriorityChanged.targetComponentType == ""
        assert defaultSystemStockagePriorityChanged.targetSystemId == 0
        assert defaultSystemStockagePriorityChanged.targetId == 0
        assert defaultSystemStockagePriorityChanged.targetClassUuid == ""
        assert defaultSystemStockagePriorityChanged.targetClassName == ""
        assert defaultSystemStockagePriorityChanged.targetClassId == 0
        assert defaultSystemStockagePriorityChanged.targetClassCode == 0
        assert defaultSystemStockagePriorityChanged.eventType == "systemStockageStateEvent"
        assert defaultSystemStockagePriorityChanged.event == "system stockage priority changed"
        assert defaultSystemStockagePriorityChanged.eventCode == 0
        assert defaultSystemStockagePriorityChanged.eventLevel == 0
        assert defaultSystemStockagePriorityChanged.classType == "SystemStockagePriorityChanged"
        assert defaultSystemStockagePriorityChanged.className == "SystemStockagePriorityChanged"
        assert defaultSystemStockagePriorityChanged.isConform == True

        with self.assertRaises(SystemStockagePriorityChanged):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(FolderPriorityChanged):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(FolderStateChanged):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(FolderStateEvent):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(SystemComponentPriorityChanged):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockagePriorityChanged
        with self.assertRaises(Event):
            raise defaultSystemStockagePriorityChanged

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
                SystemStockagePriorityChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockagePriorityChanged.to_dict()
        createdSystemStockagePriorityChanged = SystemStockagePriorityChanged.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockagePriorityChanged, SystemStockagePriorityChanged)
        assert createdSystemStockagePriorityChanged == self.systemStockagePriorityChanged
        assert createdSystemStockagePriorityChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockagePriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockagePriorityChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockagePriorityChanged = SystemStockagePriorityChanged.__init_from_json__(self.systemStockagePriorityChanged.to_json())
        assert isinstance(createdSystemStockagePriorityChanged, SystemStockagePriorityChanged)
        assert createdSystemStockagePriorityChanged == self.systemStockagePriorityChanged

        with self.assertRaises(TypeError):
            SystemStockagePriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockagePriorityChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockagePriorityChanged = SystemStockagePriorityChanged.__init_from_bytes__(self.systemStockagePriorityChanged.to_bytes())
        assert isinstance(createdSystemStockagePriorityChanged, SystemStockagePriorityChanged)
        assert createdSystemStockagePriorityChanged == self.systemStockagePriorityChanged

        with self.assertRaises(TypeError):
            SystemStockagePriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockagePriorityChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockagePriorityChanged, attributeName, newValue)
            assert getattr(self.systemStockagePriorityChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockagePriorityChanged, attributeName, badValue)
            assert getattr(self.systemStockagePriorityChanged, attributeName) == newValue

            self.systemStockagePriorityChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockagePriorityChanged, attributeName, newValue)
            self.systemStockagePriorityChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockagePriorityChanged.check_attributes_conformity() == True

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
            value = getattr(self.systemStockagePriorityChanged, attributeName)
            setattr(self.systemStockagePriorityChanged, f"_{attributeName}", badValue)
            assert getattr(self.systemStockagePriorityChanged, f"check_{attributeName}_conformity")() == False
            assert self.systemStockagePriorityChanged.check_attributes_conformity() == False
            assert self.systemStockagePriorityChanged.isConform == False
            assert str(self.systemStockagePriorityChanged) == NOT_CONFORM_TEXT

            setattr(self.systemStockagePriorityChanged, f"_{attributeName}", value)
            assert getattr(self.systemStockagePriorityChanged, f"check_{attributeName}_conformity")() == True
            assert self.systemStockagePriorityChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockagePriorityChanged.set_target_from_instance(source) == True
        assert self.systemStockagePriorityChanged.targetId == 55
        assert self.systemStockagePriorityChanged.targetClassUuid == source.uuid
        assert self.systemStockagePriorityChanged.targetClassName == source.className
        assert self.systemStockagePriorityChanged.targetClassId == 12
        assert self.systemStockagePriorityChanged.targetClassCode == 0x120
        assert self.systemStockagePriorityChanged.targetComponentName == source.componentName
        assert self.systemStockagePriorityChanged.targetComponentType == source.componentType
        assert self.systemStockagePriorityChanged.targetSystemId == source.systemId
        assert self.systemStockagePriorityChanged.targetFolderPath == source.folderPath
        assert self.systemStockagePriorityChanged.targetFolderName == source.folderName
        assert self.systemStockagePriorityChanged.targetFolderSize == source.folderSize
        assert self.systemStockagePriorityChanged.targetFolderFileCount == source.folderFileCount
        assert self.systemStockagePriorityChanged.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockagePriorityChanged.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockagePriorityChanged.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockagePriorityChanged.set_target_from_instance(badSource) == False
        assert self.systemStockagePriorityChanged.targetId == 55

        source._componentName = 123
        assert self.systemStockagePriorityChanged.set_target_from_instance(source) == False

        self.systemStockagePriorityChanged.lock()
        assert self.systemStockagePriorityChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockagePriorityChanged.set_target_from_component(source) == True
        assert self.systemStockagePriorityChanged.targetId == 55
        assert self.systemStockagePriorityChanged.targetClassUuid == source.uuid
        assert self.systemStockagePriorityChanged.targetClassName == source.className
        assert self.systemStockagePriorityChanged.targetClassId == 12
        assert self.systemStockagePriorityChanged.targetClassCode == 0x120
        assert self.systemStockagePriorityChanged.targetComponentName == source.componentName
        assert self.systemStockagePriorityChanged.targetComponentType == source.componentType
        assert self.systemStockagePriorityChanged.targetSystemId == source.systemId
        assert self.systemStockagePriorityChanged.targetFolderPath == source.folderPath
        assert self.systemStockagePriorityChanged.targetFolderName == source.folderName
        assert self.systemStockagePriorityChanged.targetFolderSize == source.folderSize
        assert self.systemStockagePriorityChanged.targetFolderFileCount == source.folderFileCount
        assert self.systemStockagePriorityChanged.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockagePriorityChanged.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockagePriorityChanged.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockagePriorityChanged.set_target_from_component(badSource) == False
        assert self.systemStockagePriorityChanged.targetId == 55

        source._componentName = 123
        assert self.systemStockagePriorityChanged.set_target_from_component(source) == False

        self.systemStockagePriorityChanged.lock()
        assert self.systemStockagePriorityChanged.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockagePriorityChanged.set_target_from_folder(source) == True
        assert self.systemStockagePriorityChanged.targetId == 55
        assert self.systemStockagePriorityChanged.targetClassUuid == source.uuid
        assert self.systemStockagePriorityChanged.targetClassName == source.className
        assert self.systemStockagePriorityChanged.targetClassId == 12
        assert self.systemStockagePriorityChanged.targetClassCode == 0x120
        assert self.systemStockagePriorityChanged.targetComponentName == source.componentName
        assert self.systemStockagePriorityChanged.targetComponentType == source.componentType
        assert self.systemStockagePriorityChanged.targetSystemId == source.systemId
        assert self.systemStockagePriorityChanged.targetFolderPath == source.folderPath
        assert self.systemStockagePriorityChanged.targetFolderName == source.folderName
        assert self.systemStockagePriorityChanged.targetFolderSize == source.folderSize
        assert self.systemStockagePriorityChanged.targetFolderFileCount == source.folderFileCount
        assert self.systemStockagePriorityChanged.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockagePriorityChanged.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockagePriorityChanged.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockagePriorityChanged.set_target_from_folder(badSource) == False
        assert self.systemStockagePriorityChanged.targetId == 55

        source._componentName = 123
        assert self.systemStockagePriorityChanged.set_target_from_folder(source) == False

        self.systemStockagePriorityChanged.lock()
        assert self.systemStockagePriorityChanged.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockagePriorityChanged.update({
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
        assert self.systemStockagePriorityChanged.stateName == "isActive"
        assert self.systemStockagePriorityChanged.oldState == "old"
        assert self.systemStockagePriorityChanged.newState == "new"
        assert self.systemStockagePriorityChanged.targetFolderPath == "data/new"
        assert self.systemStockagePriorityChanged.targetFolderName == "new"
        assert self.systemStockagePriorityChanged.targetFolderSize == 200
        assert self.systemStockagePriorityChanged.targetFolderFileCount == 13
        assert self.systemStockagePriorityChanged.targetStockageTotalMemory == 2000
        assert self.systemStockagePriorityChanged.targetStockageAvailableMemory == 100
        assert self.systemStockagePriorityChanged.targetStockageUsagePercentage == 95.5
        assert self.systemStockagePriorityChanged.targetComponentName == "new component"
        assert self.systemStockagePriorityChanged.targetComponentType == "soundCard"
        assert self.systemStockagePriorityChanged.targetSystemId == 8
        assert self.systemStockagePriorityChanged.targetId == 43
        assert self.systemStockagePriorityChanged.targetClassUuid == "new-target-uuid"
        assert self.systemStockagePriorityChanged.targetClassName == "NewTarget"
        assert self.systemStockagePriorityChanged.targetClassId == 11
        assert self.systemStockagePriorityChanged.targetClassCode == 257
        assert self.systemStockagePriorityChanged.description == "updated"

        assert self.systemStockagePriorityChanged.update({"unknownKey": 1}) == False
        assert self.systemStockagePriorityChanged.update("not_a_dict") == False
        assert self.systemStockagePriorityChanged.update({"readOnly": True}) == True
        assert self.systemStockagePriorityChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockagePriorityChanged.to_dict()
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
        assert data["checksum"] == self.systemStockagePriorityChanged.checksum
        assert "checksum" not in self.systemStockagePriorityChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockagePriorityChanged(readOnly=False)
        assert target.from_dict(self.systemStockagePriorityChanged.to_dict()) == True
        assert target == self.systemStockagePriorityChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockagePriorityChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockagePriorityChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockagePriorityChanged)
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
        assert self.systemStockagePriorityChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockagePriorityChanged.uuid == "restored-uuid"
        assert self.systemStockagePriorityChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockagePriorityChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockagePriorityChanged.checksum
        assert self.systemStockagePriorityChanged.restore_identity({}) == False
        assert self.systemStockagePriorityChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockagePriorityChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockagePriorityChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockagePriorityChanged.clone()
            assert clone.uuid != self.systemStockagePriorityChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockagePriorityChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockagePriorityChanged = self.build_systemStockagePriorityChanged(readOnly=True)
        assert lockedSystemStockagePriorityChanged.unlock() == True
        assert lockedSystemStockagePriorityChanged.instanceVersion == 2
        assert lockedSystemStockagePriorityChanged.unlock() == False
        assert lockedSystemStockagePriorityChanged.instanceVersion == 2
