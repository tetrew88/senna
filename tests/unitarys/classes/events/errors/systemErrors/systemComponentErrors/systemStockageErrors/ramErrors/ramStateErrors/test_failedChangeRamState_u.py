"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamState import *

class Test_failedChangeRamState_u(unittest.TestCase):
    """
        testing class of the FailedChangeRamState

            attribute:
                failedChangeRamState: class to test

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
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedChangeRamState(self, readOnly: bool = False):
        return FailedChangeRamState(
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
            eventType="failedChangeRamState",
            event="failed change ram state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeRamState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeRamState",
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
            self.failedChangeRamState = self.build_failedChangeRamState()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeRamState, FailedChangeRamState)
        assert isinstance(self.failedChangeRamState, RamStateError)
        assert isinstance(self.failedChangeRamState, RamError)
        assert isinstance(self.failedChangeRamState, RamEvent)
        assert isinstance(self.failedChangeRamState, FailedChangeSystemStockageState)
        assert isinstance(self.failedChangeRamState, SystemStockageStateError)
        assert isinstance(self.failedChangeRamState, SystemStockageError)
        assert isinstance(self.failedChangeRamState, SystemStockageEvent)
        assert isinstance(self.failedChangeRamState, FailedChangeFolderState)
        assert isinstance(self.failedChangeRamState, FolderStateError)
        assert isinstance(self.failedChangeRamState, FolderError)
        assert isinstance(self.failedChangeRamState, FolderEvent)
        assert isinstance(self.failedChangeRamState, FailedChangeSystemComponentState)
        assert isinstance(self.failedChangeRamState, SystemComponentStateError)
        assert isinstance(self.failedChangeRamState, SystemComponentError)
        assert isinstance(self.failedChangeRamState, SystemComponentEvent)
        assert isinstance(self.failedChangeRamState, ClassStateError)
        assert isinstance(self.failedChangeRamState, ClassStateEvent)
        assert isinstance(self.failedChangeRamState, ClassError)
        assert isinstance(self.failedChangeRamState, ClassEvent)
        assert isinstance(self.failedChangeRamState, Error)
        assert isinstance(self.failedChangeRamState, Event)
        assert isinstance(self.failedChangeRamState, MainClass)
        assert isinstance(self.failedChangeRamState, Exception)

        assert self.failedChangeRamState.id == 1
        assert self.failedChangeRamState.stateName == "readOnly"
        assert self.failedChangeRamState.oldState == "False"
        assert self.failedChangeRamState.newState == "True"
        assert self.failedChangeRamState.targetFolderPath == "data/disk"
        assert self.failedChangeRamState.targetFolderName == "disk"
        assert self.failedChangeRamState.targetFolderSize == 100
        assert self.failedChangeRamState.targetFolderFileCount == 12
        assert self.failedChangeRamState.targetStockageTotalMemory == 1000
        assert self.failedChangeRamState.targetStockageAvailableMemory == 750
        assert self.failedChangeRamState.targetStockageUsagePercentage == 25.0
        assert self.failedChangeRamState.targetComponentName == "test component"
        assert self.failedChangeRamState.targetComponentType == "graphicCard"
        assert self.failedChangeRamState.targetSystemId == 7
        assert self.failedChangeRamState.targetId == 42
        assert self.failedChangeRamState.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeRamState.targetClassName == "TestTarget"
        assert self.failedChangeRamState.targetClassId == 10
        assert self.failedChangeRamState.targetClassCode == 256
        assert self.failedChangeRamState.eventType == "failedChangeRamState"
        assert self.failedChangeRamState.event == "failed change ram state"
        assert self.failedChangeRamState.classType == "FailedChangeRamState"
        assert self.failedChangeRamState.className == "FailedChangeRamState"
        assert self.failedChangeRamState.isConform == True

    def test_creation(self):
        defaultFailedChangeRamState = FailedChangeRamState()
        assert defaultFailedChangeRamState.id == 0
        assert defaultFailedChangeRamState.readOnly == True
        assert defaultFailedChangeRamState.stateName == ""
        assert defaultFailedChangeRamState.oldState == ""
        assert defaultFailedChangeRamState.newState == ""
        assert defaultFailedChangeRamState.targetFolderPath == ""
        assert defaultFailedChangeRamState.targetFolderName == ""
        assert defaultFailedChangeRamState.targetFolderSize == -1
        assert defaultFailedChangeRamState.targetFolderFileCount == -1
        assert defaultFailedChangeRamState.targetStockageTotalMemory == -1
        assert defaultFailedChangeRamState.targetStockageAvailableMemory == -1
        assert defaultFailedChangeRamState.targetStockageUsagePercentage == -1.0
        assert defaultFailedChangeRamState.targetComponentName == ""
        assert defaultFailedChangeRamState.targetComponentType == ""
        assert defaultFailedChangeRamState.targetSystemId == 0
        assert defaultFailedChangeRamState.targetId == 0
        assert defaultFailedChangeRamState.targetClassUuid == ""
        assert defaultFailedChangeRamState.targetClassName == ""
        assert defaultFailedChangeRamState.targetClassId == 0
        assert defaultFailedChangeRamState.targetClassCode == 0
        assert defaultFailedChangeRamState.eventType == "ramStateError"
        assert defaultFailedChangeRamState.event == "failed change ram state"
        assert defaultFailedChangeRamState.eventCode == 500
        assert defaultFailedChangeRamState.eventLevel == 2
        assert defaultFailedChangeRamState.classType == "FailedChangeRamState"
        assert defaultFailedChangeRamState.className == "FailedChangeRamState"
        assert defaultFailedChangeRamState.isConform == True

        with self.assertRaises(FailedChangeRamState):
            raise defaultFailedChangeRamState
        with self.assertRaises(RamStateError):
            raise defaultFailedChangeRamState
        with self.assertRaises(RamError):
            raise defaultFailedChangeRamState
        with self.assertRaises(RamEvent):
            raise defaultFailedChangeRamState
        with self.assertRaises(FailedChangeSystemStockageState):
            raise defaultFailedChangeRamState
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedChangeRamState
        with self.assertRaises(SystemStockageError):
            raise defaultFailedChangeRamState
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedChangeRamState
        with self.assertRaises(FailedChangeFolderState):
            raise defaultFailedChangeRamState
        with self.assertRaises(FolderStateError):
            raise defaultFailedChangeRamState
        with self.assertRaises(FolderError):
            raise defaultFailedChangeRamState
        with self.assertRaises(FolderEvent):
            raise defaultFailedChangeRamState
        with self.assertRaises(FailedChangeSystemComponentState):
            raise defaultFailedChangeRamState
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeRamState
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeRamState
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeRamState
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeRamState
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeRamState
        with self.assertRaises(ClassError):
            raise defaultFailedChangeRamState
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeRamState
        with self.assertRaises(Error):
            raise defaultFailedChangeRamState
        with self.assertRaises(Event):
            raise defaultFailedChangeRamState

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
                FailedChangeRamState(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeRamState.to_dict()
        createdFailedChangeRamState = FailedChangeRamState.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeRamState, FailedChangeRamState)
        assert createdFailedChangeRamState == self.failedChangeRamState
        assert createdFailedChangeRamState.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeRamState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeRamState.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeRamState = FailedChangeRamState.__init_from_json__(self.failedChangeRamState.to_json())
        assert isinstance(createdFailedChangeRamState, FailedChangeRamState)
        assert createdFailedChangeRamState == self.failedChangeRamState

        with self.assertRaises(TypeError):
            FailedChangeRamState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeRamState.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeRamState = FailedChangeRamState.__init_from_bytes__(self.failedChangeRamState.to_bytes())
        assert isinstance(createdFailedChangeRamState, FailedChangeRamState)
        assert createdFailedChangeRamState == self.failedChangeRamState

        with self.assertRaises(TypeError):
            FailedChangeRamState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeRamState.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedChangeRamState, attributeName, newValue)
            assert getattr(self.failedChangeRamState, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeRamState, attributeName, badValue)
            assert getattr(self.failedChangeRamState, attributeName) == newValue

            self.failedChangeRamState.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeRamState, attributeName, newValue)
            self.failedChangeRamState.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeRamState.check_attributes_conformity() == True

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
            value = getattr(self.failedChangeRamState, attributeName)
            setattr(self.failedChangeRamState, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeRamState, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeRamState.check_attributes_conformity() == False
            assert self.failedChangeRamState.isConform == False
            assert str(self.failedChangeRamState) == NOT_CONFORM_TEXT

            setattr(self.failedChangeRamState, f"_{attributeName}", value)
            assert getattr(self.failedChangeRamState, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeRamState.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeRamState.set_target_from_instance(source) == True
        assert self.failedChangeRamState.targetId == 55
        assert self.failedChangeRamState.targetClassUuid == source.uuid
        assert self.failedChangeRamState.targetClassName == source.className
        assert self.failedChangeRamState.targetClassId == 12
        assert self.failedChangeRamState.targetClassCode == 0x120
        assert self.failedChangeRamState.targetComponentName == source.componentName
        assert self.failedChangeRamState.targetComponentType == source.componentType
        assert self.failedChangeRamState.targetSystemId == source.systemId
        assert self.failedChangeRamState.targetFolderPath == ""
        assert self.failedChangeRamState.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeRamState.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeRamState.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedChangeRamState.set_target_from_instance(badSource) == False
        assert self.failedChangeRamState.targetId == 55

        source._componentName = 123
        assert self.failedChangeRamState.set_target_from_instance(source) == False

        self.failedChangeRamState.lock()
        assert self.failedChangeRamState.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeRamState.set_target_from_component(source) == True
        assert self.failedChangeRamState.targetId == 55
        assert self.failedChangeRamState.targetClassUuid == source.uuid
        assert self.failedChangeRamState.targetClassName == source.className
        assert self.failedChangeRamState.targetClassId == 12
        assert self.failedChangeRamState.targetClassCode == 0x120
        assert self.failedChangeRamState.targetComponentName == source.componentName
        assert self.failedChangeRamState.targetComponentType == source.componentType
        assert self.failedChangeRamState.targetSystemId == source.systemId
        assert self.failedChangeRamState.targetFolderPath == ""
        assert self.failedChangeRamState.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeRamState.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeRamState.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedChangeRamState.set_target_from_component(badSource) == False
        assert self.failedChangeRamState.targetId == 55

        source._componentName = 123
        assert self.failedChangeRamState.set_target_from_component(source) == False

        self.failedChangeRamState.lock()
        assert self.failedChangeRamState.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeRamState.update({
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
        assert self.failedChangeRamState.stateName == "isActive"
        assert self.failedChangeRamState.oldState == "old"
        assert self.failedChangeRamState.newState == "new"
        assert self.failedChangeRamState.targetFolderPath == "data/new"
        assert self.failedChangeRamState.targetFolderName == "new"
        assert self.failedChangeRamState.targetFolderSize == 200
        assert self.failedChangeRamState.targetFolderFileCount == 13
        assert self.failedChangeRamState.targetStockageTotalMemory == 2000
        assert self.failedChangeRamState.targetStockageAvailableMemory == 100
        assert self.failedChangeRamState.targetStockageUsagePercentage == 95.5
        assert self.failedChangeRamState.targetComponentName == "new component"
        assert self.failedChangeRamState.targetComponentType == "soundCard"
        assert self.failedChangeRamState.targetSystemId == 8
        assert self.failedChangeRamState.targetId == 43
        assert self.failedChangeRamState.targetClassUuid == "new-target-uuid"
        assert self.failedChangeRamState.targetClassName == "NewTarget"
        assert self.failedChangeRamState.targetClassId == 11
        assert self.failedChangeRamState.targetClassCode == 257
        assert self.failedChangeRamState.description == "updated"

        assert self.failedChangeRamState.update({"unknownKey": 1}) == False
        assert self.failedChangeRamState.update("not_a_dict") == False
        assert self.failedChangeRamState.update({"readOnly": True}) == True
        assert self.failedChangeRamState.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeRamState.to_dict()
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
        assert data["checksum"] == self.failedChangeRamState.checksum
        assert "checksum" not in self.failedChangeRamState.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeRamState(readOnly=False)
        assert target.from_dict(self.failedChangeRamState.to_dict()) == True
        assert target == self.failedChangeRamState

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeRamState.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeRamState.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeRamState)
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
        assert self.failedChangeRamState.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeRamState.uuid == "restored-uuid"
        assert self.failedChangeRamState.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeRamState.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeRamState.checksum
        assert self.failedChangeRamState.restore_identity({}) == False
        assert self.failedChangeRamState.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeRamState.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeRamState.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeRamState.clone()
            assert clone.uuid != self.failedChangeRamState.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeRamState.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeRamState = self.build_failedChangeRamState(readOnly=True)
        assert lockedFailedChangeRamState.unlock() == True
        assert lockedFailedChangeRamState.instanceVersion == 2
        assert lockedFailedChangeRamState.unlock() == False
        assert lockedFailedChangeRamState.instanceVersion == 2
