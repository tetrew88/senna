"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedCheckSystemStockageConformity import *

class Test_failedCheckSystemStockageConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemStockageConformity

            attribute:
                failedCheckSystemStockageConformity: class to test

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

    def build_failedCheckSystemStockageConformity(self, readOnly: bool = False):
        return FailedCheckSystemStockageConformity(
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
            eventType="failedCheckSystemStockageConformity",
            event="failed check system stockage conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemStockageConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemStockageConformity",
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
            self.failedCheckSystemStockageConformity = self.build_failedCheckSystemStockageConformity()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemStockageConformity, FailedCheckSystemStockageConformity)
        assert isinstance(self.failedCheckSystemStockageConformity, SystemStockageStateError)
        assert isinstance(self.failedCheckSystemStockageConformity, SystemStockageError)
        assert isinstance(self.failedCheckSystemStockageConformity, SystemStockageEvent)
        assert isinstance(self.failedCheckSystemStockageConformity, FailedCheckFolderConformity)
        assert isinstance(self.failedCheckSystemStockageConformity, FolderStateError)
        assert isinstance(self.failedCheckSystemStockageConformity, FolderError)
        assert isinstance(self.failedCheckSystemStockageConformity, FolderEvent)
        assert isinstance(self.failedCheckSystemStockageConformity, FailedCheckSystemComponentConformity)
        assert isinstance(self.failedCheckSystemStockageConformity, SystemComponentStateError)
        assert isinstance(self.failedCheckSystemStockageConformity, SystemComponentError)
        assert isinstance(self.failedCheckSystemStockageConformity, SystemComponentEvent)
        assert isinstance(self.failedCheckSystemStockageConformity, ClassStateError)
        assert isinstance(self.failedCheckSystemStockageConformity, ClassStateEvent)
        assert isinstance(self.failedCheckSystemStockageConformity, ClassError)
        assert isinstance(self.failedCheckSystemStockageConformity, ClassEvent)
        assert isinstance(self.failedCheckSystemStockageConformity, Error)
        assert isinstance(self.failedCheckSystemStockageConformity, Event)
        assert isinstance(self.failedCheckSystemStockageConformity, MainClass)
        assert isinstance(self.failedCheckSystemStockageConformity, Exception)

        assert self.failedCheckSystemStockageConformity.id == 1
        assert self.failedCheckSystemStockageConformity.stateName == "readOnly"
        assert self.failedCheckSystemStockageConformity.oldState == "False"
        assert self.failedCheckSystemStockageConformity.newState == "True"
        assert self.failedCheckSystemStockageConformity.targetFolderPath == "data/disk"
        assert self.failedCheckSystemStockageConformity.targetFolderName == "disk"
        assert self.failedCheckSystemStockageConformity.targetFolderSize == 100
        assert self.failedCheckSystemStockageConformity.targetFolderFileCount == 12
        assert self.failedCheckSystemStockageConformity.targetStockageTotalMemory == 1000
        assert self.failedCheckSystemStockageConformity.targetStockageAvailableMemory == 750
        assert self.failedCheckSystemStockageConformity.targetStockageUsagePercentage == 25.0
        assert self.failedCheckSystemStockageConformity.targetComponentName == "test component"
        assert self.failedCheckSystemStockageConformity.targetComponentType == "graphicCard"
        assert self.failedCheckSystemStockageConformity.targetSystemId == 7
        assert self.failedCheckSystemStockageConformity.targetId == 42
        assert self.failedCheckSystemStockageConformity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemStockageConformity.targetClassName == "TestTarget"
        assert self.failedCheckSystemStockageConformity.targetClassId == 10
        assert self.failedCheckSystemStockageConformity.targetClassCode == 256
        assert self.failedCheckSystemStockageConformity.eventType == "failedCheckSystemStockageConformity"
        assert self.failedCheckSystemStockageConformity.event == "failed check system stockage conformity"
        assert self.failedCheckSystemStockageConformity.classType == "FailedCheckSystemStockageConformity"
        assert self.failedCheckSystemStockageConformity.className == "FailedCheckSystemStockageConformity"
        assert self.failedCheckSystemStockageConformity.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemStockageConformity = FailedCheckSystemStockageConformity()
        assert defaultFailedCheckSystemStockageConformity.id == 0
        assert defaultFailedCheckSystemStockageConformity.readOnly == True
        assert defaultFailedCheckSystemStockageConformity.stateName == "isConform"
        assert defaultFailedCheckSystemStockageConformity.oldState == "False"
        assert defaultFailedCheckSystemStockageConformity.newState == "True"
        assert defaultFailedCheckSystemStockageConformity.targetFolderPath == ""
        assert defaultFailedCheckSystemStockageConformity.targetFolderName == ""
        assert defaultFailedCheckSystemStockageConformity.targetFolderSize == -1
        assert defaultFailedCheckSystemStockageConformity.targetFolderFileCount == -1
        assert defaultFailedCheckSystemStockageConformity.targetStockageTotalMemory == -1
        assert defaultFailedCheckSystemStockageConformity.targetStockageAvailableMemory == -1
        assert defaultFailedCheckSystemStockageConformity.targetStockageUsagePercentage == -1.0
        assert defaultFailedCheckSystemStockageConformity.targetComponentName == ""
        assert defaultFailedCheckSystemStockageConformity.targetComponentType == ""
        assert defaultFailedCheckSystemStockageConformity.targetSystemId == 0
        assert defaultFailedCheckSystemStockageConformity.targetId == 0
        assert defaultFailedCheckSystemStockageConformity.targetClassUuid == ""
        assert defaultFailedCheckSystemStockageConformity.targetClassName == ""
        assert defaultFailedCheckSystemStockageConformity.targetClassId == 0
        assert defaultFailedCheckSystemStockageConformity.targetClassCode == 0
        assert defaultFailedCheckSystemStockageConformity.eventType == "systemStockageStateError"
        assert defaultFailedCheckSystemStockageConformity.event == "failed check system stockage conformity"
        assert defaultFailedCheckSystemStockageConformity.eventCode == 500
        assert defaultFailedCheckSystemStockageConformity.eventLevel == 2
        assert defaultFailedCheckSystemStockageConformity.classType == "FailedCheckSystemStockageConformity"
        assert defaultFailedCheckSystemStockageConformity.className == "FailedCheckSystemStockageConformity"
        assert defaultFailedCheckSystemStockageConformity.isConform == True

        with self.assertRaises(FailedCheckSystemStockageConformity):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(FailedCheckFolderConformity):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(FolderStateError):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(FolderError):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(FolderEvent):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(ClassStateError):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemStockageConformity
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemStockageConformity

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
                FailedCheckSystemStockageConformity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemStockageConformity.to_dict()
        createdFailedCheckSystemStockageConformity = FailedCheckSystemStockageConformity.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemStockageConformity, FailedCheckSystemStockageConformity)
        assert createdFailedCheckSystemStockageConformity == self.failedCheckSystemStockageConformity
        assert createdFailedCheckSystemStockageConformity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageConformity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemStockageConformity = FailedCheckSystemStockageConformity.__init_from_json__(self.failedCheckSystemStockageConformity.to_json())
        assert isinstance(createdFailedCheckSystemStockageConformity, FailedCheckSystemStockageConformity)
        assert createdFailedCheckSystemStockageConformity == self.failedCheckSystemStockageConformity

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageConformity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemStockageConformity = FailedCheckSystemStockageConformity.__init_from_bytes__(self.failedCheckSystemStockageConformity.to_bytes())
        assert isinstance(createdFailedCheckSystemStockageConformity, FailedCheckSystemStockageConformity)
        assert createdFailedCheckSystemStockageConformity == self.failedCheckSystemStockageConformity

        with self.assertRaises(TypeError):
            FailedCheckSystemStockageConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemStockageConformity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckSystemStockageConformity, attributeName, newValue)
            assert getattr(self.failedCheckSystemStockageConformity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemStockageConformity, attributeName, badValue)
            assert getattr(self.failedCheckSystemStockageConformity, attributeName) == newValue

            self.failedCheckSystemStockageConformity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemStockageConformity, attributeName, newValue)
            self.failedCheckSystemStockageConformity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemStockageConformity.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckSystemStockageConformity, attributeName)
            setattr(self.failedCheckSystemStockageConformity, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemStockageConformity, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemStockageConformity.check_attributes_conformity() == False
            assert self.failedCheckSystemStockageConformity.isConform == False
            assert str(self.failedCheckSystemStockageConformity) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemStockageConformity, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemStockageConformity, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemStockageConformity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageConformity.set_target_from_instance(source) == True
        assert self.failedCheckSystemStockageConformity.targetId == 55
        assert self.failedCheckSystemStockageConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageConformity.targetClassName == source.className
        assert self.failedCheckSystemStockageConformity.targetClassId == 12
        assert self.failedCheckSystemStockageConformity.targetClassCode == 0x120
        assert self.failedCheckSystemStockageConformity.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageConformity.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageConformity.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageConformity.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageConformity.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageConformity.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageConformity.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageConformity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageConformity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageConformity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageConformity.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemStockageConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageConformity.set_target_from_instance(source) == False

        self.failedCheckSystemStockageConformity.lock()
        assert self.failedCheckSystemStockageConformity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageConformity.set_target_from_component(source) == True
        assert self.failedCheckSystemStockageConformity.targetId == 55
        assert self.failedCheckSystemStockageConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageConformity.targetClassName == source.className
        assert self.failedCheckSystemStockageConformity.targetClassId == 12
        assert self.failedCheckSystemStockageConformity.targetClassCode == 0x120
        assert self.failedCheckSystemStockageConformity.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageConformity.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageConformity.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageConformity.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageConformity.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageConformity.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageConformity.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageConformity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageConformity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageConformity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageConformity.set_target_from_component(badSource) == False
        assert self.failedCheckSystemStockageConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageConformity.set_target_from_component(source) == False

        self.failedCheckSystemStockageConformity.lock()
        assert self.failedCheckSystemStockageConformity.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedCheckSystemStockageConformity.set_target_from_folder(source) == True
        assert self.failedCheckSystemStockageConformity.targetId == 55
        assert self.failedCheckSystemStockageConformity.targetClassUuid == source.uuid
        assert self.failedCheckSystemStockageConformity.targetClassName == source.className
        assert self.failedCheckSystemStockageConformity.targetClassId == 12
        assert self.failedCheckSystemStockageConformity.targetClassCode == 0x120
        assert self.failedCheckSystemStockageConformity.targetComponentName == source.componentName
        assert self.failedCheckSystemStockageConformity.targetComponentType == source.componentType
        assert self.failedCheckSystemStockageConformity.targetSystemId == source.systemId
        assert self.failedCheckSystemStockageConformity.targetFolderPath == source.folderPath
        assert self.failedCheckSystemStockageConformity.targetFolderName == source.folderName
        assert self.failedCheckSystemStockageConformity.targetFolderSize == source.folderSize
        assert self.failedCheckSystemStockageConformity.targetFolderFileCount == source.folderFileCount
        assert self.failedCheckSystemStockageConformity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckSystemStockageConformity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckSystemStockageConformity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedCheckSystemStockageConformity.set_target_from_folder(badSource) == False
        assert self.failedCheckSystemStockageConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemStockageConformity.set_target_from_folder(source) == False

        self.failedCheckSystemStockageConformity.lock()
        assert self.failedCheckSystemStockageConformity.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemStockageConformity.update({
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
        assert self.failedCheckSystemStockageConformity.stateName == "isActive"
        assert self.failedCheckSystemStockageConformity.oldState == "old"
        assert self.failedCheckSystemStockageConformity.newState == "new"
        assert self.failedCheckSystemStockageConformity.targetFolderPath == "data/new"
        assert self.failedCheckSystemStockageConformity.targetFolderName == "new"
        assert self.failedCheckSystemStockageConformity.targetFolderSize == 200
        assert self.failedCheckSystemStockageConformity.targetFolderFileCount == 13
        assert self.failedCheckSystemStockageConformity.targetStockageTotalMemory == 2000
        assert self.failedCheckSystemStockageConformity.targetStockageAvailableMemory == 100
        assert self.failedCheckSystemStockageConformity.targetStockageUsagePercentage == 95.5
        assert self.failedCheckSystemStockageConformity.targetComponentName == "new component"
        assert self.failedCheckSystemStockageConformity.targetComponentType == "soundCard"
        assert self.failedCheckSystemStockageConformity.targetSystemId == 8
        assert self.failedCheckSystemStockageConformity.targetId == 43
        assert self.failedCheckSystemStockageConformity.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemStockageConformity.targetClassName == "NewTarget"
        assert self.failedCheckSystemStockageConformity.targetClassId == 11
        assert self.failedCheckSystemStockageConformity.targetClassCode == 257
        assert self.failedCheckSystemStockageConformity.description == "updated"

        assert self.failedCheckSystemStockageConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemStockageConformity.update("not_a_dict") == False
        assert self.failedCheckSystemStockageConformity.update({"readOnly": True}) == True
        assert self.failedCheckSystemStockageConformity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemStockageConformity.to_dict()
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
        assert data["checksum"] == self.failedCheckSystemStockageConformity.checksum
        assert "checksum" not in self.failedCheckSystemStockageConformity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemStockageConformity(readOnly=False)
        assert target.from_dict(self.failedCheckSystemStockageConformity.to_dict()) == True
        assert target == self.failedCheckSystemStockageConformity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemStockageConformity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemStockageConformity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemStockageConformity)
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
        assert self.failedCheckSystemStockageConformity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemStockageConformity.uuid == "restored-uuid"
        assert self.failedCheckSystemStockageConformity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemStockageConformity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemStockageConformity.checksum
        assert self.failedCheckSystemStockageConformity.restore_identity({}) == False
        assert self.failedCheckSystemStockageConformity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemStockageConformity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemStockageConformity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemStockageConformity.clone()
            assert clone.uuid != self.failedCheckSystemStockageConformity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemStockageConformity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemStockageConformity = self.build_failedCheckSystemStockageConformity(readOnly=True)
        assert lockedFailedCheckSystemStockageConformity.unlock() == True
        assert lockedFailedCheckSystemStockageConformity.instanceVersion == 2
        assert lockedFailedCheckSystemStockageConformity.unlock() == False
        assert lockedFailedCheckSystemStockageConformity.instanceVersion == 2
