"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockagePriorityError import *

class Test_systemStockagePriorityError_u(unittest.TestCase):
    """
        testing class of the SystemStockagePriorityError

            attribute:
                systemStockagePriorityError: class to test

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

    def build_systemStockagePriorityError(self, readOnly: bool = False):
        return SystemStockagePriorityError(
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
            eventType="systemStockagePriorityError",
            event="system stockage priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockagePriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockagePriorityError",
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
            self.systemStockagePriorityError = self.build_systemStockagePriorityError()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemStockagePriorityError, SystemStockagePriorityError)
        assert isinstance(self.systemStockagePriorityError, SystemStockageStateError)
        assert isinstance(self.systemStockagePriorityError, SystemStockageError)
        assert isinstance(self.systemStockagePriorityError, SystemStockageEvent)
        assert isinstance(self.systemStockagePriorityError, FolderPriorityError)
        assert isinstance(self.systemStockagePriorityError, FolderStateError)
        assert isinstance(self.systemStockagePriorityError, FolderError)
        assert isinstance(self.systemStockagePriorityError, FolderEvent)
        assert isinstance(self.systemStockagePriorityError, SystemComponentPriorityError)
        assert isinstance(self.systemStockagePriorityError, SystemComponentStateError)
        assert isinstance(self.systemStockagePriorityError, SystemComponentError)
        assert isinstance(self.systemStockagePriorityError, SystemComponentEvent)
        assert isinstance(self.systemStockagePriorityError, ClassStateError)
        assert isinstance(self.systemStockagePriorityError, ClassStateEvent)
        assert isinstance(self.systemStockagePriorityError, ClassError)
        assert isinstance(self.systemStockagePriorityError, ClassEvent)
        assert isinstance(self.systemStockagePriorityError, Error)
        assert isinstance(self.systemStockagePriorityError, Event)
        assert isinstance(self.systemStockagePriorityError, MainClass)
        assert isinstance(self.systemStockagePriorityError, Exception)

        assert self.systemStockagePriorityError.id == 1
        assert self.systemStockagePriorityError.stateName == "readOnly"
        assert self.systemStockagePriorityError.oldState == "False"
        assert self.systemStockagePriorityError.newState == "True"
        assert self.systemStockagePriorityError.targetFolderPath == "data/disk"
        assert self.systemStockagePriorityError.targetFolderName == "disk"
        assert self.systemStockagePriorityError.targetFolderSize == 100
        assert self.systemStockagePriorityError.targetFolderFileCount == 12
        assert self.systemStockagePriorityError.targetStockageTotalMemory == 1000
        assert self.systemStockagePriorityError.targetStockageAvailableMemory == 750
        assert self.systemStockagePriorityError.targetStockageUsagePercentage == 25.0
        assert self.systemStockagePriorityError.targetComponentName == "test component"
        assert self.systemStockagePriorityError.targetComponentType == "graphicCard"
        assert self.systemStockagePriorityError.targetSystemId == 7
        assert self.systemStockagePriorityError.targetId == 42
        assert self.systemStockagePriorityError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemStockagePriorityError.targetClassName == "TestTarget"
        assert self.systemStockagePriorityError.targetClassId == 10
        assert self.systemStockagePriorityError.targetClassCode == 256
        assert self.systemStockagePriorityError.eventType == "systemStockagePriorityError"
        assert self.systemStockagePriorityError.event == "system stockage priority error"
        assert self.systemStockagePriorityError.classType == "SystemStockagePriorityError"
        assert self.systemStockagePriorityError.className == "SystemStockagePriorityError"
        assert self.systemStockagePriorityError.isConform == True

    def test_creation(self):
        defaultSystemStockagePriorityError = SystemStockagePriorityError()
        assert defaultSystemStockagePriorityError.id == 0
        assert defaultSystemStockagePriorityError.readOnly == True
        assert defaultSystemStockagePriorityError.stateName == "priority"
        assert defaultSystemStockagePriorityError.oldState == "0"
        assert defaultSystemStockagePriorityError.newState == "3"
        assert defaultSystemStockagePriorityError.targetFolderPath == ""
        assert defaultSystemStockagePriorityError.targetFolderName == ""
        assert defaultSystemStockagePriorityError.targetFolderSize == -1
        assert defaultSystemStockagePriorityError.targetFolderFileCount == -1
        assert defaultSystemStockagePriorityError.targetStockageTotalMemory == -1
        assert defaultSystemStockagePriorityError.targetStockageAvailableMemory == -1
        assert defaultSystemStockagePriorityError.targetStockageUsagePercentage == -1.0
        assert defaultSystemStockagePriorityError.targetComponentName == ""
        assert defaultSystemStockagePriorityError.targetComponentType == ""
        assert defaultSystemStockagePriorityError.targetSystemId == 0
        assert defaultSystemStockagePriorityError.targetId == 0
        assert defaultSystemStockagePriorityError.targetClassUuid == ""
        assert defaultSystemStockagePriorityError.targetClassName == ""
        assert defaultSystemStockagePriorityError.targetClassId == 0
        assert defaultSystemStockagePriorityError.targetClassCode == 0
        assert defaultSystemStockagePriorityError.eventType == "systemStockageStateError"
        assert defaultSystemStockagePriorityError.event == "system stockage priority error"
        assert defaultSystemStockagePriorityError.eventCode == 403
        assert defaultSystemStockagePriorityError.eventLevel == 2
        assert defaultSystemStockagePriorityError.classType == "SystemStockagePriorityError"
        assert defaultSystemStockagePriorityError.className == "SystemStockagePriorityError"
        assert defaultSystemStockagePriorityError.isConform == True

        with self.assertRaises(SystemStockagePriorityError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(SystemStockageStateError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(SystemStockageError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(SystemStockageEvent):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(FolderPriorityError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(FolderStateError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(FolderError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(FolderEvent):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(SystemComponentPriorityError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(SystemComponentStateError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(SystemComponentError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(ClassStateError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(ClassStateEvent):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(ClassError):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(ClassEvent):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(Error):
            raise defaultSystemStockagePriorityError
        with self.assertRaises(Event):
            raise defaultSystemStockagePriorityError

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
                SystemStockagePriorityError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemStockagePriorityError.to_dict()
        createdSystemStockagePriorityError = SystemStockagePriorityError.__init_from_dict__(validDict)
        assert isinstance(createdSystemStockagePriorityError, SystemStockagePriorityError)
        assert createdSystemStockagePriorityError == self.systemStockagePriorityError
        assert createdSystemStockagePriorityError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemStockagePriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemStockagePriorityError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemStockagePriorityError = SystemStockagePriorityError.__init_from_json__(self.systemStockagePriorityError.to_json())
        assert isinstance(createdSystemStockagePriorityError, SystemStockagePriorityError)
        assert createdSystemStockagePriorityError == self.systemStockagePriorityError

        with self.assertRaises(TypeError):
            SystemStockagePriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemStockagePriorityError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemStockagePriorityError = SystemStockagePriorityError.__init_from_bytes__(self.systemStockagePriorityError.to_bytes())
        assert isinstance(createdSystemStockagePriorityError, SystemStockagePriorityError)
        assert createdSystemStockagePriorityError == self.systemStockagePriorityError

        with self.assertRaises(TypeError):
            SystemStockagePriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemStockagePriorityError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemStockagePriorityError, attributeName, newValue)
            assert getattr(self.systemStockagePriorityError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemStockagePriorityError, attributeName, badValue)
            assert getattr(self.systemStockagePriorityError, attributeName) == newValue

            self.systemStockagePriorityError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemStockagePriorityError, attributeName, newValue)
            self.systemStockagePriorityError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemStockagePriorityError.check_attributes_conformity() == True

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
            value = getattr(self.systemStockagePriorityError, attributeName)
            setattr(self.systemStockagePriorityError, f"_{attributeName}", badValue)
            assert getattr(self.systemStockagePriorityError, f"check_{attributeName}_conformity")() == False
            assert self.systemStockagePriorityError.check_attributes_conformity() == False
            assert self.systemStockagePriorityError.isConform == False
            assert str(self.systemStockagePriorityError) == NOT_CONFORM_TEXT

            setattr(self.systemStockagePriorityError, f"_{attributeName}", value)
            assert getattr(self.systemStockagePriorityError, f"check_{attributeName}_conformity")() == True
            assert self.systemStockagePriorityError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemStockagePriorityError.set_target_from_instance(source) == True
        assert self.systemStockagePriorityError.targetId == 55
        assert self.systemStockagePriorityError.targetClassUuid == source.uuid
        assert self.systemStockagePriorityError.targetClassName == source.className
        assert self.systemStockagePriorityError.targetClassId == 12
        assert self.systemStockagePriorityError.targetClassCode == 0x120
        assert self.systemStockagePriorityError.targetComponentName == source.componentName
        assert self.systemStockagePriorityError.targetComponentType == source.componentType
        assert self.systemStockagePriorityError.targetSystemId == source.systemId
        assert self.systemStockagePriorityError.targetFolderPath == source.folderPath
        assert self.systemStockagePriorityError.targetFolderName == source.folderName
        assert self.systemStockagePriorityError.targetFolderSize == source.folderSize
        assert self.systemStockagePriorityError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockagePriorityError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockagePriorityError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockagePriorityError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockagePriorityError.set_target_from_instance(badSource) == False
        assert self.systemStockagePriorityError.targetId == 55

        source._componentName = 123
        assert self.systemStockagePriorityError.set_target_from_instance(source) == False

        self.systemStockagePriorityError.lock()
        assert self.systemStockagePriorityError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemStockagePriorityError.set_target_from_component(source) == True
        assert self.systemStockagePriorityError.targetId == 55
        assert self.systemStockagePriorityError.targetClassUuid == source.uuid
        assert self.systemStockagePriorityError.targetClassName == source.className
        assert self.systemStockagePriorityError.targetClassId == 12
        assert self.systemStockagePriorityError.targetClassCode == 0x120
        assert self.systemStockagePriorityError.targetComponentName == source.componentName
        assert self.systemStockagePriorityError.targetComponentType == source.componentType
        assert self.systemStockagePriorityError.targetSystemId == source.systemId
        assert self.systemStockagePriorityError.targetFolderPath == source.folderPath
        assert self.systemStockagePriorityError.targetFolderName == source.folderName
        assert self.systemStockagePriorityError.targetFolderSize == source.folderSize
        assert self.systemStockagePriorityError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockagePriorityError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockagePriorityError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockagePriorityError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockagePriorityError.set_target_from_component(badSource) == False
        assert self.systemStockagePriorityError.targetId == 55

        source._componentName = 123
        assert self.systemStockagePriorityError.set_target_from_component(source) == False

        self.systemStockagePriorityError.lock()
        assert self.systemStockagePriorityError.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.systemStockagePriorityError.set_target_from_folder(source) == True
        assert self.systemStockagePriorityError.targetId == 55
        assert self.systemStockagePriorityError.targetClassUuid == source.uuid
        assert self.systemStockagePriorityError.targetClassName == source.className
        assert self.systemStockagePriorityError.targetClassId == 12
        assert self.systemStockagePriorityError.targetClassCode == 0x120
        assert self.systemStockagePriorityError.targetComponentName == source.componentName
        assert self.systemStockagePriorityError.targetComponentType == source.componentType
        assert self.systemStockagePriorityError.targetSystemId == source.systemId
        assert self.systemStockagePriorityError.targetFolderPath == source.folderPath
        assert self.systemStockagePriorityError.targetFolderName == source.folderName
        assert self.systemStockagePriorityError.targetFolderSize == source.folderSize
        assert self.systemStockagePriorityError.targetFolderFileCount == source.folderFileCount
        assert self.systemStockagePriorityError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.systemStockagePriorityError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.systemStockagePriorityError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.systemStockagePriorityError.set_target_from_folder(badSource) == False
        assert self.systemStockagePriorityError.targetId == 55

        source._componentName = 123
        assert self.systemStockagePriorityError.set_target_from_folder(source) == False

        self.systemStockagePriorityError.lock()
        assert self.systemStockagePriorityError.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemStockagePriorityError.update({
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
        assert self.systemStockagePriorityError.stateName == "isActive"
        assert self.systemStockagePriorityError.oldState == "old"
        assert self.systemStockagePriorityError.newState == "new"
        assert self.systemStockagePriorityError.targetFolderPath == "data/new"
        assert self.systemStockagePriorityError.targetFolderName == "new"
        assert self.systemStockagePriorityError.targetFolderSize == 200
        assert self.systemStockagePriorityError.targetFolderFileCount == 13
        assert self.systemStockagePriorityError.targetStockageTotalMemory == 2000
        assert self.systemStockagePriorityError.targetStockageAvailableMemory == 100
        assert self.systemStockagePriorityError.targetStockageUsagePercentage == 95.5
        assert self.systemStockagePriorityError.targetComponentName == "new component"
        assert self.systemStockagePriorityError.targetComponentType == "soundCard"
        assert self.systemStockagePriorityError.targetSystemId == 8
        assert self.systemStockagePriorityError.targetId == 43
        assert self.systemStockagePriorityError.targetClassUuid == "new-target-uuid"
        assert self.systemStockagePriorityError.targetClassName == "NewTarget"
        assert self.systemStockagePriorityError.targetClassId == 11
        assert self.systemStockagePriorityError.targetClassCode == 257
        assert self.systemStockagePriorityError.description == "updated"

        assert self.systemStockagePriorityError.update({"unknownKey": 1}) == False
        assert self.systemStockagePriorityError.update("not_a_dict") == False
        assert self.systemStockagePriorityError.update({"readOnly": True}) == True
        assert self.systemStockagePriorityError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemStockagePriorityError.to_dict()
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
        assert data["checksum"] == self.systemStockagePriorityError.checksum
        assert "checksum" not in self.systemStockagePriorityError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemStockagePriorityError(readOnly=False)
        assert target.from_dict(self.systemStockagePriorityError.to_dict()) == True
        assert target == self.systemStockagePriorityError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemStockagePriorityError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemStockagePriorityError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemStockagePriorityError)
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
        assert self.systemStockagePriorityError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemStockagePriorityError.uuid == "restored-uuid"
        assert self.systemStockagePriorityError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemStockagePriorityError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemStockagePriorityError.checksum
        assert self.systemStockagePriorityError.restore_identity({}) == False
        assert self.systemStockagePriorityError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemStockagePriorityError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemStockagePriorityError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemStockagePriorityError.clone()
            assert clone.uuid != self.systemStockagePriorityError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemStockagePriorityError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemStockagePriorityError = self.build_systemStockagePriorityError(readOnly=True)
        assert lockedSystemStockagePriorityError.unlock() == True
        assert lockedSystemStockagePriorityError.instanceVersion == 2
        assert lockedSystemStockagePriorityError.unlock() == False
        assert lockedSystemStockagePriorityError.instanceVersion == 2
