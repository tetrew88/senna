"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramFullError import *

class Test_ramFullError_u(unittest.TestCase):
    """
        testing class of the RamFullError

            attribute:
                ramFullError: class to test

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

    def build_ramFullError(self, readOnly: bool = False):
        return RamFullError(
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
            eventType="ramFullError",
            event="ram full error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamFullError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamFullError",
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
            self.ramFullError = self.build_ramFullError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramFullError, RamFullError)
        assert isinstance(self.ramFullError, RamStateError)
        assert isinstance(self.ramFullError, RamError)
        assert isinstance(self.ramFullError, RamEvent)
        assert isinstance(self.ramFullError, SystemStockageFullError)
        assert isinstance(self.ramFullError, SystemStockageStateError)
        assert isinstance(self.ramFullError, SystemStockageError)
        assert isinstance(self.ramFullError, SystemStockageEvent)
        assert isinstance(self.ramFullError, FolderStateError)
        assert isinstance(self.ramFullError, FolderError)
        assert isinstance(self.ramFullError, FolderEvent)
        assert isinstance(self.ramFullError, SystemComponentStateError)
        assert isinstance(self.ramFullError, SystemComponentError)
        assert isinstance(self.ramFullError, SystemComponentEvent)
        assert isinstance(self.ramFullError, ClassStateError)
        assert isinstance(self.ramFullError, ClassStateEvent)
        assert isinstance(self.ramFullError, ClassError)
        assert isinstance(self.ramFullError, ClassEvent)
        assert isinstance(self.ramFullError, Error)
        assert isinstance(self.ramFullError, Event)
        assert isinstance(self.ramFullError, MainClass)
        assert isinstance(self.ramFullError, Exception)

        assert self.ramFullError.id == 1
        assert self.ramFullError.stateName == "readOnly"
        assert self.ramFullError.oldState == "False"
        assert self.ramFullError.newState == "True"
        assert self.ramFullError.targetFolderPath == "data/disk"
        assert self.ramFullError.targetFolderName == "disk"
        assert self.ramFullError.targetFolderSize == 100
        assert self.ramFullError.targetFolderFileCount == 12
        assert self.ramFullError.targetStockageTotalMemory == 1000
        assert self.ramFullError.targetStockageAvailableMemory == 750
        assert self.ramFullError.targetStockageUsagePercentage == 25.0
        assert self.ramFullError.targetComponentName == "test component"
        assert self.ramFullError.targetComponentType == "graphicCard"
        assert self.ramFullError.targetSystemId == 7
        assert self.ramFullError.targetId == 42
        assert self.ramFullError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramFullError.targetClassName == "TestTarget"
        assert self.ramFullError.targetClassId == 10
        assert self.ramFullError.targetClassCode == 256
        assert self.ramFullError.eventType == "ramFullError"
        assert self.ramFullError.event == "ram full error"
        assert self.ramFullError.classType == "RamFullError"
        assert self.ramFullError.className == "RamFullError"
        assert self.ramFullError.isConform == True

    def test_creation(self):
        defaultRamFullError = RamFullError()
        assert defaultRamFullError.id == 0
        assert defaultRamFullError.readOnly == True
        assert defaultRamFullError.stateName == "stockageAvailableMemory"
        assert defaultRamFullError.oldState == ""
        assert defaultRamFullError.newState == ""
        assert defaultRamFullError.targetFolderPath == ""
        assert defaultRamFullError.targetFolderName == ""
        assert defaultRamFullError.targetFolderSize == -1
        assert defaultRamFullError.targetFolderFileCount == -1
        assert defaultRamFullError.targetStockageTotalMemory == -1
        assert defaultRamFullError.targetStockageAvailableMemory == -1
        assert defaultRamFullError.targetStockageUsagePercentage == -1.0
        assert defaultRamFullError.targetComponentName == ""
        assert defaultRamFullError.targetComponentType == ""
        assert defaultRamFullError.targetSystemId == 0
        assert defaultRamFullError.targetId == 0
        assert defaultRamFullError.targetClassUuid == ""
        assert defaultRamFullError.targetClassName == ""
        assert defaultRamFullError.targetClassId == 0
        assert defaultRamFullError.targetClassCode == 0
        assert defaultRamFullError.eventType == "ramStateError"
        assert defaultRamFullError.event == "ram full error"
        assert defaultRamFullError.eventCode == 507
        assert defaultRamFullError.eventLevel == 2
        assert defaultRamFullError.classType == "RamFullError"
        assert defaultRamFullError.className == "RamFullError"
        assert defaultRamFullError.isConform == True

        with self.assertRaises(RamFullError):
            raise defaultRamFullError
        with self.assertRaises(RamStateError):
            raise defaultRamFullError
        with self.assertRaises(RamError):
            raise defaultRamFullError
        with self.assertRaises(RamEvent):
            raise defaultRamFullError
        with self.assertRaises(SystemStockageFullError):
            raise defaultRamFullError
        with self.assertRaises(SystemStockageStateError):
            raise defaultRamFullError
        with self.assertRaises(SystemStockageError):
            raise defaultRamFullError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamFullError
        with self.assertRaises(FolderStateError):
            raise defaultRamFullError
        with self.assertRaises(FolderError):
            raise defaultRamFullError
        with self.assertRaises(FolderEvent):
            raise defaultRamFullError
        with self.assertRaises(SystemComponentStateError):
            raise defaultRamFullError
        with self.assertRaises(SystemComponentError):
            raise defaultRamFullError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamFullError
        with self.assertRaises(ClassStateError):
            raise defaultRamFullError
        with self.assertRaises(ClassStateEvent):
            raise defaultRamFullError
        with self.assertRaises(ClassError):
            raise defaultRamFullError
        with self.assertRaises(ClassEvent):
            raise defaultRamFullError
        with self.assertRaises(Error):
            raise defaultRamFullError
        with self.assertRaises(Event):
            raise defaultRamFullError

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
                RamFullError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramFullError.to_dict()
        createdRamFullError = RamFullError.__init_from_dict__(validDict)
        assert isinstance(createdRamFullError, RamFullError)
        assert createdRamFullError == self.ramFullError
        assert createdRamFullError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamFullError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamFullError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamFullError = RamFullError.__init_from_json__(self.ramFullError.to_json())
        assert isinstance(createdRamFullError, RamFullError)
        assert createdRamFullError == self.ramFullError

        with self.assertRaises(TypeError):
            RamFullError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamFullError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamFullError = RamFullError.__init_from_bytes__(self.ramFullError.to_bytes())
        assert isinstance(createdRamFullError, RamFullError)
        assert createdRamFullError == self.ramFullError

        with self.assertRaises(TypeError):
            RamFullError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamFullError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramFullError, attributeName, newValue)
            assert getattr(self.ramFullError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramFullError, attributeName, badValue)
            assert getattr(self.ramFullError, attributeName) == newValue

            self.ramFullError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramFullError, attributeName, newValue)
            self.ramFullError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramFullError.check_attributes_conformity() == True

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
            value = getattr(self.ramFullError, attributeName)
            setattr(self.ramFullError, f"_{attributeName}", badValue)
            assert getattr(self.ramFullError, f"check_{attributeName}_conformity")() == False
            assert self.ramFullError.check_attributes_conformity() == False
            assert self.ramFullError.isConform == False
            assert str(self.ramFullError) == NOT_CONFORM_TEXT

            setattr(self.ramFullError, f"_{attributeName}", value)
            assert getattr(self.ramFullError, f"check_{attributeName}_conformity")() == True
            assert self.ramFullError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramFullError.set_target_from_instance(source) == True
        assert self.ramFullError.targetId == 55
        assert self.ramFullError.targetClassUuid == source.uuid
        assert self.ramFullError.targetClassName == source.className
        assert self.ramFullError.targetClassId == 12
        assert self.ramFullError.targetClassCode == 0x120
        assert self.ramFullError.targetComponentName == source.componentName
        assert self.ramFullError.targetComponentType == source.componentType
        assert self.ramFullError.targetSystemId == source.systemId
        assert self.ramFullError.targetFolderPath == ""
        assert self.ramFullError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramFullError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramFullError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramFullError.set_target_from_instance(badSource) == False
        assert self.ramFullError.targetId == 55

        source._componentName = 123
        assert self.ramFullError.set_target_from_instance(source) == False

        self.ramFullError.lock()
        assert self.ramFullError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramFullError.set_target_from_component(source) == True
        assert self.ramFullError.targetId == 55
        assert self.ramFullError.targetClassUuid == source.uuid
        assert self.ramFullError.targetClassName == source.className
        assert self.ramFullError.targetClassId == 12
        assert self.ramFullError.targetClassCode == 0x120
        assert self.ramFullError.targetComponentName == source.componentName
        assert self.ramFullError.targetComponentType == source.componentType
        assert self.ramFullError.targetSystemId == source.systemId
        assert self.ramFullError.targetFolderPath == ""
        assert self.ramFullError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramFullError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramFullError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramFullError.set_target_from_component(badSource) == False
        assert self.ramFullError.targetId == 55

        source._componentName = 123
        assert self.ramFullError.set_target_from_component(source) == False

        self.ramFullError.lock()
        assert self.ramFullError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramFullError.update({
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
        assert self.ramFullError.stateName == "isActive"
        assert self.ramFullError.oldState == "old"
        assert self.ramFullError.newState == "new"
        assert self.ramFullError.targetFolderPath == "data/new"
        assert self.ramFullError.targetFolderName == "new"
        assert self.ramFullError.targetFolderSize == 200
        assert self.ramFullError.targetFolderFileCount == 13
        assert self.ramFullError.targetStockageTotalMemory == 2000
        assert self.ramFullError.targetStockageAvailableMemory == 100
        assert self.ramFullError.targetStockageUsagePercentage == 95.5
        assert self.ramFullError.targetComponentName == "new component"
        assert self.ramFullError.targetComponentType == "soundCard"
        assert self.ramFullError.targetSystemId == 8
        assert self.ramFullError.targetId == 43
        assert self.ramFullError.targetClassUuid == "new-target-uuid"
        assert self.ramFullError.targetClassName == "NewTarget"
        assert self.ramFullError.targetClassId == 11
        assert self.ramFullError.targetClassCode == 257
        assert self.ramFullError.description == "updated"

        assert self.ramFullError.update({"unknownKey": 1}) == False
        assert self.ramFullError.update("not_a_dict") == False
        assert self.ramFullError.update({"readOnly": True}) == True
        assert self.ramFullError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramFullError.to_dict()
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
        assert data["checksum"] == self.ramFullError.checksum
        assert "checksum" not in self.ramFullError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamFullError(readOnly=False)
        assert target.from_dict(self.ramFullError.to_dict()) == True
        assert target == self.ramFullError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramFullError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramFullError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramFullError)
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
        assert self.ramFullError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramFullError.uuid == "restored-uuid"
        assert self.ramFullError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramFullError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramFullError.checksum
        assert self.ramFullError.restore_identity({}) == False
        assert self.ramFullError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramFullError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramFullError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramFullError.clone()
            assert clone.uuid != self.ramFullError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramFullError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamFullError = self.build_ramFullError(readOnly=True)
        assert lockedRamFullError.unlock() == True
        assert lockedRamFullError.instanceVersion == 2
        assert lockedRamFullError.unlock() == False
        assert lockedRamFullError.instanceVersion == 2
