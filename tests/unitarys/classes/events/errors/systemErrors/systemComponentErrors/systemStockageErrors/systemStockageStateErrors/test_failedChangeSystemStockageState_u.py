"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockageState import *

class Test_failedChangeSystemStockageState_u(unittest.TestCase):
    """
        testing class of the FailedChangeSystemStockageState

            attribute:
                failedChangeSystemStockageState: class to test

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

    def build_failedChangeSystemStockageState(self, readOnly: bool = False):
        return FailedChangeSystemStockageState(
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
            eventType="failedChangeSystemStockageState",
            event="failed change system stockage state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemStockageState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemStockageState",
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
            self.failedChangeSystemStockageState = self.build_failedChangeSystemStockageState()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeSystemStockageState, FailedChangeSystemStockageState)
        assert isinstance(self.failedChangeSystemStockageState, SystemStockageStateError)
        assert isinstance(self.failedChangeSystemStockageState, SystemStockageError)
        assert isinstance(self.failedChangeSystemStockageState, SystemStockageEvent)
        assert isinstance(self.failedChangeSystemStockageState, FailedChangeFolderState)
        assert isinstance(self.failedChangeSystemStockageState, FolderStateError)
        assert isinstance(self.failedChangeSystemStockageState, FolderError)
        assert isinstance(self.failedChangeSystemStockageState, FolderEvent)
        assert isinstance(self.failedChangeSystemStockageState, FailedChangeSystemComponentState)
        assert isinstance(self.failedChangeSystemStockageState, SystemComponentStateError)
        assert isinstance(self.failedChangeSystemStockageState, SystemComponentError)
        assert isinstance(self.failedChangeSystemStockageState, SystemComponentEvent)
        assert isinstance(self.failedChangeSystemStockageState, ClassStateError)
        assert isinstance(self.failedChangeSystemStockageState, ClassStateEvent)
        assert isinstance(self.failedChangeSystemStockageState, ClassError)
        assert isinstance(self.failedChangeSystemStockageState, ClassEvent)
        assert isinstance(self.failedChangeSystemStockageState, Error)
        assert isinstance(self.failedChangeSystemStockageState, Event)
        assert isinstance(self.failedChangeSystemStockageState, MainClass)
        assert isinstance(self.failedChangeSystemStockageState, Exception)

        assert self.failedChangeSystemStockageState.id == 1
        assert self.failedChangeSystemStockageState.stateName == "readOnly"
        assert self.failedChangeSystemStockageState.oldState == "False"
        assert self.failedChangeSystemStockageState.newState == "True"
        assert self.failedChangeSystemStockageState.targetFolderPath == "data/disk"
        assert self.failedChangeSystemStockageState.targetFolderName == "disk"
        assert self.failedChangeSystemStockageState.targetFolderSize == 100
        assert self.failedChangeSystemStockageState.targetFolderFileCount == 12
        assert self.failedChangeSystemStockageState.targetStockageTotalMemory == 1000
        assert self.failedChangeSystemStockageState.targetStockageAvailableMemory == 750
        assert self.failedChangeSystemStockageState.targetStockageUsagePercentage == 25.0
        assert self.failedChangeSystemStockageState.targetComponentName == "test component"
        assert self.failedChangeSystemStockageState.targetComponentType == "graphicCard"
        assert self.failedChangeSystemStockageState.targetSystemId == 7
        assert self.failedChangeSystemStockageState.targetId == 42
        assert self.failedChangeSystemStockageState.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeSystemStockageState.targetClassName == "TestTarget"
        assert self.failedChangeSystemStockageState.targetClassId == 10
        assert self.failedChangeSystemStockageState.targetClassCode == 256
        assert self.failedChangeSystemStockageState.eventType == "failedChangeSystemStockageState"
        assert self.failedChangeSystemStockageState.event == "failed change system stockage state"
        assert self.failedChangeSystemStockageState.classType == "FailedChangeSystemStockageState"
        assert self.failedChangeSystemStockageState.className == "FailedChangeSystemStockageState"
        assert self.failedChangeSystemStockageState.isConform == True

    def test_creation(self):
        defaultFailedChangeSystemStockageState = FailedChangeSystemStockageState()
        assert defaultFailedChangeSystemStockageState.id == 0
        assert defaultFailedChangeSystemStockageState.readOnly == True
        assert defaultFailedChangeSystemStockageState.stateName == ""
        assert defaultFailedChangeSystemStockageState.oldState == ""
        assert defaultFailedChangeSystemStockageState.newState == ""
        assert defaultFailedChangeSystemStockageState.targetFolderPath == ""
        assert defaultFailedChangeSystemStockageState.targetFolderName == ""
        assert defaultFailedChangeSystemStockageState.targetFolderSize == -1
        assert defaultFailedChangeSystemStockageState.targetFolderFileCount == -1
        assert defaultFailedChangeSystemStockageState.targetStockageTotalMemory == -1
        assert defaultFailedChangeSystemStockageState.targetStockageAvailableMemory == -1
        assert defaultFailedChangeSystemStockageState.targetStockageUsagePercentage == -1.0
        assert defaultFailedChangeSystemStockageState.targetComponentName == ""
        assert defaultFailedChangeSystemStockageState.targetComponentType == ""
        assert defaultFailedChangeSystemStockageState.targetSystemId == 0
        assert defaultFailedChangeSystemStockageState.targetId == 0
        assert defaultFailedChangeSystemStockageState.targetClassUuid == ""
        assert defaultFailedChangeSystemStockageState.targetClassName == ""
        assert defaultFailedChangeSystemStockageState.targetClassId == 0
        assert defaultFailedChangeSystemStockageState.targetClassCode == 0
        assert defaultFailedChangeSystemStockageState.eventType == "systemStockageStateError"
        assert defaultFailedChangeSystemStockageState.event == "failed change system stockage state"
        assert defaultFailedChangeSystemStockageState.eventCode == 500
        assert defaultFailedChangeSystemStockageState.eventLevel == 2
        assert defaultFailedChangeSystemStockageState.classType == "FailedChangeSystemStockageState"
        assert defaultFailedChangeSystemStockageState.className == "FailedChangeSystemStockageState"
        assert defaultFailedChangeSystemStockageState.isConform == True

        with self.assertRaises(FailedChangeSystemStockageState):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(SystemStockageError):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(FailedChangeFolderState):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(FolderStateError):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(FolderError):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(FolderEvent):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(FailedChangeSystemComponentState):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(ClassError):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(Error):
            raise defaultFailedChangeSystemStockageState
        with self.assertRaises(Event):
            raise defaultFailedChangeSystemStockageState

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
                FailedChangeSystemStockageState(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeSystemStockageState.to_dict()
        createdFailedChangeSystemStockageState = FailedChangeSystemStockageState.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeSystemStockageState, FailedChangeSystemStockageState)
        assert createdFailedChangeSystemStockageState == self.failedChangeSystemStockageState
        assert createdFailedChangeSystemStockageState.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeSystemStockageState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemStockageState.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeSystemStockageState = FailedChangeSystemStockageState.__init_from_json__(self.failedChangeSystemStockageState.to_json())
        assert isinstance(createdFailedChangeSystemStockageState, FailedChangeSystemStockageState)
        assert createdFailedChangeSystemStockageState == self.failedChangeSystemStockageState

        with self.assertRaises(TypeError):
            FailedChangeSystemStockageState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemStockageState.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeSystemStockageState = FailedChangeSystemStockageState.__init_from_bytes__(self.failedChangeSystemStockageState.to_bytes())
        assert isinstance(createdFailedChangeSystemStockageState, FailedChangeSystemStockageState)
        assert createdFailedChangeSystemStockageState == self.failedChangeSystemStockageState

        with self.assertRaises(TypeError):
            FailedChangeSystemStockageState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemStockageState.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedChangeSystemStockageState, attributeName, newValue)
            assert getattr(self.failedChangeSystemStockageState, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeSystemStockageState, attributeName, badValue)
            assert getattr(self.failedChangeSystemStockageState, attributeName) == newValue

            self.failedChangeSystemStockageState.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeSystemStockageState, attributeName, newValue)
            self.failedChangeSystemStockageState.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeSystemStockageState.check_attributes_conformity() == True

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
            value = getattr(self.failedChangeSystemStockageState, attributeName)
            setattr(self.failedChangeSystemStockageState, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeSystemStockageState, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeSystemStockageState.check_attributes_conformity() == False
            assert self.failedChangeSystemStockageState.isConform == False
            assert str(self.failedChangeSystemStockageState) == NOT_CONFORM_TEXT

            setattr(self.failedChangeSystemStockageState, f"_{attributeName}", value)
            assert getattr(self.failedChangeSystemStockageState, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeSystemStockageState.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeSystemStockageState.set_target_from_instance(source) == True
        assert self.failedChangeSystemStockageState.targetId == 55
        assert self.failedChangeSystemStockageState.targetClassUuid == source.uuid
        assert self.failedChangeSystemStockageState.targetClassName == source.className
        assert self.failedChangeSystemStockageState.targetClassId == 12
        assert self.failedChangeSystemStockageState.targetClassCode == 0x120
        assert self.failedChangeSystemStockageState.targetComponentName == source.componentName
        assert self.failedChangeSystemStockageState.targetComponentType == source.componentType
        assert self.failedChangeSystemStockageState.targetSystemId == source.systemId
        assert self.failedChangeSystemStockageState.targetFolderPath == source.folderPath
        assert self.failedChangeSystemStockageState.targetFolderName == source.folderName
        assert self.failedChangeSystemStockageState.targetFolderSize == source.folderSize
        assert self.failedChangeSystemStockageState.targetFolderFileCount == source.folderFileCount
        assert self.failedChangeSystemStockageState.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeSystemStockageState.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeSystemStockageState.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedChangeSystemStockageState.set_target_from_instance(badSource) == False
        assert self.failedChangeSystemStockageState.targetId == 55

        source._componentName = 123
        assert self.failedChangeSystemStockageState.set_target_from_instance(source) == False

        self.failedChangeSystemStockageState.lock()
        assert self.failedChangeSystemStockageState.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeSystemStockageState.set_target_from_component(source) == True
        assert self.failedChangeSystemStockageState.targetId == 55
        assert self.failedChangeSystemStockageState.targetClassUuid == source.uuid
        assert self.failedChangeSystemStockageState.targetClassName == source.className
        assert self.failedChangeSystemStockageState.targetClassId == 12
        assert self.failedChangeSystemStockageState.targetClassCode == 0x120
        assert self.failedChangeSystemStockageState.targetComponentName == source.componentName
        assert self.failedChangeSystemStockageState.targetComponentType == source.componentType
        assert self.failedChangeSystemStockageState.targetSystemId == source.systemId
        assert self.failedChangeSystemStockageState.targetFolderPath == source.folderPath
        assert self.failedChangeSystemStockageState.targetFolderName == source.folderName
        assert self.failedChangeSystemStockageState.targetFolderSize == source.folderSize
        assert self.failedChangeSystemStockageState.targetFolderFileCount == source.folderFileCount
        assert self.failedChangeSystemStockageState.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeSystemStockageState.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeSystemStockageState.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedChangeSystemStockageState.set_target_from_component(badSource) == False
        assert self.failedChangeSystemStockageState.targetId == 55

        source._componentName = 123
        assert self.failedChangeSystemStockageState.set_target_from_component(source) == False

        self.failedChangeSystemStockageState.lock()
        assert self.failedChangeSystemStockageState.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedChangeSystemStockageState.set_target_from_folder(source) == True
        assert self.failedChangeSystemStockageState.targetId == 55
        assert self.failedChangeSystemStockageState.targetClassUuid == source.uuid
        assert self.failedChangeSystemStockageState.targetClassName == source.className
        assert self.failedChangeSystemStockageState.targetClassId == 12
        assert self.failedChangeSystemStockageState.targetClassCode == 0x120
        assert self.failedChangeSystemStockageState.targetComponentName == source.componentName
        assert self.failedChangeSystemStockageState.targetComponentType == source.componentType
        assert self.failedChangeSystemStockageState.targetSystemId == source.systemId
        assert self.failedChangeSystemStockageState.targetFolderPath == source.folderPath
        assert self.failedChangeSystemStockageState.targetFolderName == source.folderName
        assert self.failedChangeSystemStockageState.targetFolderSize == source.folderSize
        assert self.failedChangeSystemStockageState.targetFolderFileCount == source.folderFileCount
        assert self.failedChangeSystemStockageState.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeSystemStockageState.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeSystemStockageState.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedChangeSystemStockageState.set_target_from_folder(badSource) == False
        assert self.failedChangeSystemStockageState.targetId == 55

        source._componentName = 123
        assert self.failedChangeSystemStockageState.set_target_from_folder(source) == False

        self.failedChangeSystemStockageState.lock()
        assert self.failedChangeSystemStockageState.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeSystemStockageState.update({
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
        assert self.failedChangeSystemStockageState.stateName == "isActive"
        assert self.failedChangeSystemStockageState.oldState == "old"
        assert self.failedChangeSystemStockageState.newState == "new"
        assert self.failedChangeSystemStockageState.targetFolderPath == "data/new"
        assert self.failedChangeSystemStockageState.targetFolderName == "new"
        assert self.failedChangeSystemStockageState.targetFolderSize == 200
        assert self.failedChangeSystemStockageState.targetFolderFileCount == 13
        assert self.failedChangeSystemStockageState.targetStockageTotalMemory == 2000
        assert self.failedChangeSystemStockageState.targetStockageAvailableMemory == 100
        assert self.failedChangeSystemStockageState.targetStockageUsagePercentage == 95.5
        assert self.failedChangeSystemStockageState.targetComponentName == "new component"
        assert self.failedChangeSystemStockageState.targetComponentType == "soundCard"
        assert self.failedChangeSystemStockageState.targetSystemId == 8
        assert self.failedChangeSystemStockageState.targetId == 43
        assert self.failedChangeSystemStockageState.targetClassUuid == "new-target-uuid"
        assert self.failedChangeSystemStockageState.targetClassName == "NewTarget"
        assert self.failedChangeSystemStockageState.targetClassId == 11
        assert self.failedChangeSystemStockageState.targetClassCode == 257
        assert self.failedChangeSystemStockageState.description == "updated"

        assert self.failedChangeSystemStockageState.update({"unknownKey": 1}) == False
        assert self.failedChangeSystemStockageState.update("not_a_dict") == False
        assert self.failedChangeSystemStockageState.update({"readOnly": True}) == True
        assert self.failedChangeSystemStockageState.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeSystemStockageState.to_dict()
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
        assert data["checksum"] == self.failedChangeSystemStockageState.checksum
        assert "checksum" not in self.failedChangeSystemStockageState.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeSystemStockageState(readOnly=False)
        assert target.from_dict(self.failedChangeSystemStockageState.to_dict()) == True
        assert target == self.failedChangeSystemStockageState

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeSystemStockageState.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeSystemStockageState.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeSystemStockageState)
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
        assert self.failedChangeSystemStockageState.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeSystemStockageState.uuid == "restored-uuid"
        assert self.failedChangeSystemStockageState.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeSystemStockageState.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeSystemStockageState.checksum
        assert self.failedChangeSystemStockageState.restore_identity({}) == False
        assert self.failedChangeSystemStockageState.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeSystemStockageState.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeSystemStockageState.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeSystemStockageState.clone()
            assert clone.uuid != self.failedChangeSystemStockageState.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeSystemStockageState.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeSystemStockageState = self.build_failedChangeSystemStockageState(readOnly=True)
        assert lockedFailedChangeSystemStockageState.unlock() == True
        assert lockedFailedChangeSystemStockageState.instanceVersion == 2
        assert lockedFailedChangeSystemStockageState.unlock() == False
        assert lockedFailedChangeSystemStockageState.instanceVersion == 2
