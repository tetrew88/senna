"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockagePriority import *

class Test_failedChangeSystemStockagePriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeSystemStockagePriority

            attribute:
                failedChangeSystemStockagePriority: class to test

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

    def build_failedChangeSystemStockagePriority(self, readOnly: bool = False):
        return FailedChangeSystemStockagePriority(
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
            eventType="failedChangeSystemStockagePriority",
            event="failed change system stockage priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemStockagePriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemStockagePriority",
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
            self.failedChangeSystemStockagePriority = self.build_failedChangeSystemStockagePriority()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeSystemStockagePriority, FailedChangeSystemStockagePriority)
        assert isinstance(self.failedChangeSystemStockagePriority, SystemStockageStateError)
        assert isinstance(self.failedChangeSystemStockagePriority, SystemStockageError)
        assert isinstance(self.failedChangeSystemStockagePriority, SystemStockageEvent)
        assert isinstance(self.failedChangeSystemStockagePriority, FailedChangeFolderPriority)
        assert isinstance(self.failedChangeSystemStockagePriority, FolderStateError)
        assert isinstance(self.failedChangeSystemStockagePriority, FolderError)
        assert isinstance(self.failedChangeSystemStockagePriority, FolderEvent)
        assert isinstance(self.failedChangeSystemStockagePriority, FailedChangeSystemComponentPriority)
        assert isinstance(self.failedChangeSystemStockagePriority, SystemComponentStateError)
        assert isinstance(self.failedChangeSystemStockagePriority, SystemComponentError)
        assert isinstance(self.failedChangeSystemStockagePriority, SystemComponentEvent)
        assert isinstance(self.failedChangeSystemStockagePriority, ClassStateError)
        assert isinstance(self.failedChangeSystemStockagePriority, ClassStateEvent)
        assert isinstance(self.failedChangeSystemStockagePriority, ClassError)
        assert isinstance(self.failedChangeSystemStockagePriority, ClassEvent)
        assert isinstance(self.failedChangeSystemStockagePriority, Error)
        assert isinstance(self.failedChangeSystemStockagePriority, Event)
        assert isinstance(self.failedChangeSystemStockagePriority, MainClass)
        assert isinstance(self.failedChangeSystemStockagePriority, Exception)

        assert self.failedChangeSystemStockagePriority.id == 1
        assert self.failedChangeSystemStockagePriority.stateName == "readOnly"
        assert self.failedChangeSystemStockagePriority.oldState == "False"
        assert self.failedChangeSystemStockagePriority.newState == "True"
        assert self.failedChangeSystemStockagePriority.targetFolderPath == "data/disk"
        assert self.failedChangeSystemStockagePriority.targetFolderName == "disk"
        assert self.failedChangeSystemStockagePriority.targetFolderSize == 100
        assert self.failedChangeSystemStockagePriority.targetFolderFileCount == 12
        assert self.failedChangeSystemStockagePriority.targetStockageTotalMemory == 1000
        assert self.failedChangeSystemStockagePriority.targetStockageAvailableMemory == 750
        assert self.failedChangeSystemStockagePriority.targetStockageUsagePercentage == 25.0
        assert self.failedChangeSystemStockagePriority.targetComponentName == "test component"
        assert self.failedChangeSystemStockagePriority.targetComponentType == "graphicCard"
        assert self.failedChangeSystemStockagePriority.targetSystemId == 7
        assert self.failedChangeSystemStockagePriority.targetId == 42
        assert self.failedChangeSystemStockagePriority.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeSystemStockagePriority.targetClassName == "TestTarget"
        assert self.failedChangeSystemStockagePriority.targetClassId == 10
        assert self.failedChangeSystemStockagePriority.targetClassCode == 256
        assert self.failedChangeSystemStockagePriority.eventType == "failedChangeSystemStockagePriority"
        assert self.failedChangeSystemStockagePriority.event == "failed change system stockage priority"
        assert self.failedChangeSystemStockagePriority.classType == "FailedChangeSystemStockagePriority"
        assert self.failedChangeSystemStockagePriority.className == "FailedChangeSystemStockagePriority"
        assert self.failedChangeSystemStockagePriority.isConform == True

    def test_creation(self):
        defaultFailedChangeSystemStockagePriority = FailedChangeSystemStockagePriority()
        assert defaultFailedChangeSystemStockagePriority.id == 0
        assert defaultFailedChangeSystemStockagePriority.readOnly == True
        assert defaultFailedChangeSystemStockagePriority.stateName == "priority"
        assert defaultFailedChangeSystemStockagePriority.oldState == "0"
        assert defaultFailedChangeSystemStockagePriority.newState == "1"
        assert defaultFailedChangeSystemStockagePriority.targetFolderPath == ""
        assert defaultFailedChangeSystemStockagePriority.targetFolderName == ""
        assert defaultFailedChangeSystemStockagePriority.targetFolderSize == -1
        assert defaultFailedChangeSystemStockagePriority.targetFolderFileCount == -1
        assert defaultFailedChangeSystemStockagePriority.targetStockageTotalMemory == -1
        assert defaultFailedChangeSystemStockagePriority.targetStockageAvailableMemory == -1
        assert defaultFailedChangeSystemStockagePriority.targetStockageUsagePercentage == -1.0
        assert defaultFailedChangeSystemStockagePriority.targetComponentName == ""
        assert defaultFailedChangeSystemStockagePriority.targetComponentType == ""
        assert defaultFailedChangeSystemStockagePriority.targetSystemId == 0
        assert defaultFailedChangeSystemStockagePriority.targetId == 0
        assert defaultFailedChangeSystemStockagePriority.targetClassUuid == ""
        assert defaultFailedChangeSystemStockagePriority.targetClassName == ""
        assert defaultFailedChangeSystemStockagePriority.targetClassId == 0
        assert defaultFailedChangeSystemStockagePriority.targetClassCode == 0
        assert defaultFailedChangeSystemStockagePriority.eventType == "systemStockageStateError"
        assert defaultFailedChangeSystemStockagePriority.event == "failed change system stockage priority"
        assert defaultFailedChangeSystemStockagePriority.eventCode == 500
        assert defaultFailedChangeSystemStockagePriority.eventLevel == 2
        assert defaultFailedChangeSystemStockagePriority.classType == "FailedChangeSystemStockagePriority"
        assert defaultFailedChangeSystemStockagePriority.className == "FailedChangeSystemStockagePriority"
        assert defaultFailedChangeSystemStockagePriority.isConform == True

        with self.assertRaises(FailedChangeSystemStockagePriority):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(SystemStockageError):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(FailedChangeFolderPriority):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(FolderStateError):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(FolderError):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(FolderEvent):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(FailedChangeSystemComponentPriority):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(ClassError):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(Error):
            raise defaultFailedChangeSystemStockagePriority
        with self.assertRaises(Event):
            raise defaultFailedChangeSystemStockagePriority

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
                FailedChangeSystemStockagePriority(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeSystemStockagePriority.to_dict()
        createdFailedChangeSystemStockagePriority = FailedChangeSystemStockagePriority.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeSystemStockagePriority, FailedChangeSystemStockagePriority)
        assert createdFailedChangeSystemStockagePriority == self.failedChangeSystemStockagePriority
        assert createdFailedChangeSystemStockagePriority.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeSystemStockagePriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemStockagePriority.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeSystemStockagePriority = FailedChangeSystemStockagePriority.__init_from_json__(self.failedChangeSystemStockagePriority.to_json())
        assert isinstance(createdFailedChangeSystemStockagePriority, FailedChangeSystemStockagePriority)
        assert createdFailedChangeSystemStockagePriority == self.failedChangeSystemStockagePriority

        with self.assertRaises(TypeError):
            FailedChangeSystemStockagePriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemStockagePriority.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeSystemStockagePriority = FailedChangeSystemStockagePriority.__init_from_bytes__(self.failedChangeSystemStockagePriority.to_bytes())
        assert isinstance(createdFailedChangeSystemStockagePriority, FailedChangeSystemStockagePriority)
        assert createdFailedChangeSystemStockagePriority == self.failedChangeSystemStockagePriority

        with self.assertRaises(TypeError):
            FailedChangeSystemStockagePriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemStockagePriority.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedChangeSystemStockagePriority, attributeName, newValue)
            assert getattr(self.failedChangeSystemStockagePriority, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeSystemStockagePriority, attributeName, badValue)
            assert getattr(self.failedChangeSystemStockagePriority, attributeName) == newValue

            self.failedChangeSystemStockagePriority.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeSystemStockagePriority, attributeName, newValue)
            self.failedChangeSystemStockagePriority.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeSystemStockagePriority.check_attributes_conformity() == True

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
            value = getattr(self.failedChangeSystemStockagePriority, attributeName)
            setattr(self.failedChangeSystemStockagePriority, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeSystemStockagePriority, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeSystemStockagePriority.check_attributes_conformity() == False
            assert self.failedChangeSystemStockagePriority.isConform == False
            assert str(self.failedChangeSystemStockagePriority) == NOT_CONFORM_TEXT

            setattr(self.failedChangeSystemStockagePriority, f"_{attributeName}", value)
            assert getattr(self.failedChangeSystemStockagePriority, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeSystemStockagePriority.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeSystemStockagePriority.set_target_from_instance(source) == True
        assert self.failedChangeSystemStockagePriority.targetId == 55
        assert self.failedChangeSystemStockagePriority.targetClassUuid == source.uuid
        assert self.failedChangeSystemStockagePriority.targetClassName == source.className
        assert self.failedChangeSystemStockagePriority.targetClassId == 12
        assert self.failedChangeSystemStockagePriority.targetClassCode == 0x120
        assert self.failedChangeSystemStockagePriority.targetComponentName == source.componentName
        assert self.failedChangeSystemStockagePriority.targetComponentType == source.componentType
        assert self.failedChangeSystemStockagePriority.targetSystemId == source.systemId
        assert self.failedChangeSystemStockagePriority.targetFolderPath == source.folderPath
        assert self.failedChangeSystemStockagePriority.targetFolderName == source.folderName
        assert self.failedChangeSystemStockagePriority.targetFolderSize == source.folderSize
        assert self.failedChangeSystemStockagePriority.targetFolderFileCount == source.folderFileCount
        assert self.failedChangeSystemStockagePriority.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeSystemStockagePriority.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeSystemStockagePriority.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedChangeSystemStockagePriority.set_target_from_instance(badSource) == False
        assert self.failedChangeSystemStockagePriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeSystemStockagePriority.set_target_from_instance(source) == False

        self.failedChangeSystemStockagePriority.lock()
        assert self.failedChangeSystemStockagePriority.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeSystemStockagePriority.set_target_from_component(source) == True
        assert self.failedChangeSystemStockagePriority.targetId == 55
        assert self.failedChangeSystemStockagePriority.targetClassUuid == source.uuid
        assert self.failedChangeSystemStockagePriority.targetClassName == source.className
        assert self.failedChangeSystemStockagePriority.targetClassId == 12
        assert self.failedChangeSystemStockagePriority.targetClassCode == 0x120
        assert self.failedChangeSystemStockagePriority.targetComponentName == source.componentName
        assert self.failedChangeSystemStockagePriority.targetComponentType == source.componentType
        assert self.failedChangeSystemStockagePriority.targetSystemId == source.systemId
        assert self.failedChangeSystemStockagePriority.targetFolderPath == source.folderPath
        assert self.failedChangeSystemStockagePriority.targetFolderName == source.folderName
        assert self.failedChangeSystemStockagePriority.targetFolderSize == source.folderSize
        assert self.failedChangeSystemStockagePriority.targetFolderFileCount == source.folderFileCount
        assert self.failedChangeSystemStockagePriority.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeSystemStockagePriority.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeSystemStockagePriority.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedChangeSystemStockagePriority.set_target_from_component(badSource) == False
        assert self.failedChangeSystemStockagePriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeSystemStockagePriority.set_target_from_component(source) == False

        self.failedChangeSystemStockagePriority.lock()
        assert self.failedChangeSystemStockagePriority.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedChangeSystemStockagePriority.set_target_from_folder(source) == True
        assert self.failedChangeSystemStockagePriority.targetId == 55
        assert self.failedChangeSystemStockagePriority.targetClassUuid == source.uuid
        assert self.failedChangeSystemStockagePriority.targetClassName == source.className
        assert self.failedChangeSystemStockagePriority.targetClassId == 12
        assert self.failedChangeSystemStockagePriority.targetClassCode == 0x120
        assert self.failedChangeSystemStockagePriority.targetComponentName == source.componentName
        assert self.failedChangeSystemStockagePriority.targetComponentType == source.componentType
        assert self.failedChangeSystemStockagePriority.targetSystemId == source.systemId
        assert self.failedChangeSystemStockagePriority.targetFolderPath == source.folderPath
        assert self.failedChangeSystemStockagePriority.targetFolderName == source.folderName
        assert self.failedChangeSystemStockagePriority.targetFolderSize == source.folderSize
        assert self.failedChangeSystemStockagePriority.targetFolderFileCount == source.folderFileCount
        assert self.failedChangeSystemStockagePriority.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeSystemStockagePriority.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeSystemStockagePriority.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedChangeSystemStockagePriority.set_target_from_folder(badSource) == False
        assert self.failedChangeSystemStockagePriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeSystemStockagePriority.set_target_from_folder(source) == False

        self.failedChangeSystemStockagePriority.lock()
        assert self.failedChangeSystemStockagePriority.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeSystemStockagePriority.update({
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
        assert self.failedChangeSystemStockagePriority.stateName == "isActive"
        assert self.failedChangeSystemStockagePriority.oldState == "old"
        assert self.failedChangeSystemStockagePriority.newState == "new"
        assert self.failedChangeSystemStockagePriority.targetFolderPath == "data/new"
        assert self.failedChangeSystemStockagePriority.targetFolderName == "new"
        assert self.failedChangeSystemStockagePriority.targetFolderSize == 200
        assert self.failedChangeSystemStockagePriority.targetFolderFileCount == 13
        assert self.failedChangeSystemStockagePriority.targetStockageTotalMemory == 2000
        assert self.failedChangeSystemStockagePriority.targetStockageAvailableMemory == 100
        assert self.failedChangeSystemStockagePriority.targetStockageUsagePercentage == 95.5
        assert self.failedChangeSystemStockagePriority.targetComponentName == "new component"
        assert self.failedChangeSystemStockagePriority.targetComponentType == "soundCard"
        assert self.failedChangeSystemStockagePriority.targetSystemId == 8
        assert self.failedChangeSystemStockagePriority.targetId == 43
        assert self.failedChangeSystemStockagePriority.targetClassUuid == "new-target-uuid"
        assert self.failedChangeSystemStockagePriority.targetClassName == "NewTarget"
        assert self.failedChangeSystemStockagePriority.targetClassId == 11
        assert self.failedChangeSystemStockagePriority.targetClassCode == 257
        assert self.failedChangeSystemStockagePriority.description == "updated"

        assert self.failedChangeSystemStockagePriority.update({"unknownKey": 1}) == False
        assert self.failedChangeSystemStockagePriority.update("not_a_dict") == False
        assert self.failedChangeSystemStockagePriority.update({"readOnly": True}) == True
        assert self.failedChangeSystemStockagePriority.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeSystemStockagePriority.to_dict()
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
        assert data["checksum"] == self.failedChangeSystemStockagePriority.checksum
        assert "checksum" not in self.failedChangeSystemStockagePriority.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeSystemStockagePriority(readOnly=False)
        assert target.from_dict(self.failedChangeSystemStockagePriority.to_dict()) == True
        assert target == self.failedChangeSystemStockagePriority

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeSystemStockagePriority.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeSystemStockagePriority.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeSystemStockagePriority)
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
        assert self.failedChangeSystemStockagePriority.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeSystemStockagePriority.uuid == "restored-uuid"
        assert self.failedChangeSystemStockagePriority.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeSystemStockagePriority.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeSystemStockagePriority.checksum
        assert self.failedChangeSystemStockagePriority.restore_identity({}) == False
        assert self.failedChangeSystemStockagePriority.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeSystemStockagePriority.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeSystemStockagePriority.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeSystemStockagePriority.clone()
            assert clone.uuid != self.failedChangeSystemStockagePriority.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeSystemStockagePriority.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeSystemStockagePriority = self.build_failedChangeSystemStockagePriority(readOnly=True)
        assert lockedFailedChangeSystemStockagePriority.unlock() == True
        assert lockedFailedChangeSystemStockagePriority.instanceVersion == 2
        assert lockedFailedChangeSystemStockagePriority.unlock() == False
        assert lockedFailedChangeSystemStockagePriority.instanceVersion == 2
