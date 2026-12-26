"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramInactiveError import *

class Test_ramInactiveError_u(unittest.TestCase):
    """
        testing class of the RamInactiveError

            attribute:
                ramInactiveError: class to test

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

    def build_ramInactiveError(self, readOnly: bool = False):
        return RamInactiveError(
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
            eventType="ramInactiveError",
            event="ram inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamInactiveError",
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
            self.ramInactiveError = self.build_ramInactiveError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramInactiveError, RamInactiveError)
        assert isinstance(self.ramInactiveError, RamStateError)
        assert isinstance(self.ramInactiveError, RamError)
        assert isinstance(self.ramInactiveError, RamEvent)
        assert isinstance(self.ramInactiveError, SystemStockageInactiveError)
        assert isinstance(self.ramInactiveError, SystemStockageStateError)
        assert isinstance(self.ramInactiveError, SystemStockageError)
        assert isinstance(self.ramInactiveError, SystemStockageEvent)
        assert isinstance(self.ramInactiveError, FolderInactiveError)
        assert isinstance(self.ramInactiveError, FolderStateError)
        assert isinstance(self.ramInactiveError, FolderError)
        assert isinstance(self.ramInactiveError, FolderEvent)
        assert isinstance(self.ramInactiveError, SystemComponentInactiveError)
        assert isinstance(self.ramInactiveError, SystemComponentStateError)
        assert isinstance(self.ramInactiveError, SystemComponentError)
        assert isinstance(self.ramInactiveError, SystemComponentEvent)
        assert isinstance(self.ramInactiveError, ClassStateError)
        assert isinstance(self.ramInactiveError, ClassStateEvent)
        assert isinstance(self.ramInactiveError, ClassError)
        assert isinstance(self.ramInactiveError, ClassEvent)
        assert isinstance(self.ramInactiveError, Error)
        assert isinstance(self.ramInactiveError, Event)
        assert isinstance(self.ramInactiveError, MainClass)
        assert isinstance(self.ramInactiveError, Exception)

        assert self.ramInactiveError.id == 1
        assert self.ramInactiveError.stateName == "readOnly"
        assert self.ramInactiveError.oldState == "False"
        assert self.ramInactiveError.newState == "True"
        assert self.ramInactiveError.targetFolderPath == "data/disk"
        assert self.ramInactiveError.targetFolderName == "disk"
        assert self.ramInactiveError.targetFolderSize == 100
        assert self.ramInactiveError.targetFolderFileCount == 12
        assert self.ramInactiveError.targetStockageTotalMemory == 1000
        assert self.ramInactiveError.targetStockageAvailableMemory == 750
        assert self.ramInactiveError.targetStockageUsagePercentage == 25.0
        assert self.ramInactiveError.targetComponentName == "test component"
        assert self.ramInactiveError.targetComponentType == "graphicCard"
        assert self.ramInactiveError.targetSystemId == 7
        assert self.ramInactiveError.targetId == 42
        assert self.ramInactiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramInactiveError.targetClassName == "TestTarget"
        assert self.ramInactiveError.targetClassId == 10
        assert self.ramInactiveError.targetClassCode == 256
        assert self.ramInactiveError.eventType == "ramInactiveError"
        assert self.ramInactiveError.event == "ram inactive error"
        assert self.ramInactiveError.classType == "RamInactiveError"
        assert self.ramInactiveError.className == "RamInactiveError"
        assert self.ramInactiveError.isConform == True

    def test_creation(self):
        defaultRamInactiveError = RamInactiveError()
        assert defaultRamInactiveError.id == 0
        assert defaultRamInactiveError.readOnly == True
        assert defaultRamInactiveError.stateName == "isActive"
        assert defaultRamInactiveError.oldState == "False"
        assert defaultRamInactiveError.newState == "True"
        assert defaultRamInactiveError.targetFolderPath == ""
        assert defaultRamInactiveError.targetFolderName == ""
        assert defaultRamInactiveError.targetFolderSize == -1
        assert defaultRamInactiveError.targetFolderFileCount == -1
        assert defaultRamInactiveError.targetStockageTotalMemory == -1
        assert defaultRamInactiveError.targetStockageAvailableMemory == -1
        assert defaultRamInactiveError.targetStockageUsagePercentage == -1.0
        assert defaultRamInactiveError.targetComponentName == ""
        assert defaultRamInactiveError.targetComponentType == ""
        assert defaultRamInactiveError.targetSystemId == 0
        assert defaultRamInactiveError.targetId == 0
        assert defaultRamInactiveError.targetClassUuid == ""
        assert defaultRamInactiveError.targetClassName == ""
        assert defaultRamInactiveError.targetClassId == 0
        assert defaultRamInactiveError.targetClassCode == 0
        assert defaultRamInactiveError.eventType == "ramStateError"
        assert defaultRamInactiveError.event == "ram inactive error"
        assert defaultRamInactiveError.eventCode == 409
        assert defaultRamInactiveError.eventLevel == 2
        assert defaultRamInactiveError.classType == "RamInactiveError"
        assert defaultRamInactiveError.className == "RamInactiveError"
        assert defaultRamInactiveError.isConform == True

        with self.assertRaises(RamInactiveError):
            raise defaultRamInactiveError
        with self.assertRaises(RamStateError):
            raise defaultRamInactiveError
        with self.assertRaises(RamError):
            raise defaultRamInactiveError
        with self.assertRaises(RamEvent):
            raise defaultRamInactiveError
        with self.assertRaises(SystemStockageInactiveError):
            raise defaultRamInactiveError
        with self.assertRaises(SystemStockageStateError):
            raise defaultRamInactiveError
        with self.assertRaises(SystemStockageError):
            raise defaultRamInactiveError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamInactiveError
        with self.assertRaises(FolderInactiveError):
            raise defaultRamInactiveError
        with self.assertRaises(FolderStateError):
            raise defaultRamInactiveError
        with self.assertRaises(FolderError):
            raise defaultRamInactiveError
        with self.assertRaises(FolderEvent):
            raise defaultRamInactiveError
        with self.assertRaises(SystemComponentInactiveError):
            raise defaultRamInactiveError
        with self.assertRaises(SystemComponentStateError):
            raise defaultRamInactiveError
        with self.assertRaises(SystemComponentError):
            raise defaultRamInactiveError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamInactiveError
        with self.assertRaises(ClassStateError):
            raise defaultRamInactiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultRamInactiveError
        with self.assertRaises(ClassError):
            raise defaultRamInactiveError
        with self.assertRaises(ClassEvent):
            raise defaultRamInactiveError
        with self.assertRaises(Error):
            raise defaultRamInactiveError
        with self.assertRaises(Event):
            raise defaultRamInactiveError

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
                RamInactiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramInactiveError.to_dict()
        createdRamInactiveError = RamInactiveError.__init_from_dict__(validDict)
        assert isinstance(createdRamInactiveError, RamInactiveError)
        assert createdRamInactiveError == self.ramInactiveError
        assert createdRamInactiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamInactiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamInactiveError = RamInactiveError.__init_from_json__(self.ramInactiveError.to_json())
        assert isinstance(createdRamInactiveError, RamInactiveError)
        assert createdRamInactiveError == self.ramInactiveError

        with self.assertRaises(TypeError):
            RamInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamInactiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamInactiveError = RamInactiveError.__init_from_bytes__(self.ramInactiveError.to_bytes())
        assert isinstance(createdRamInactiveError, RamInactiveError)
        assert createdRamInactiveError == self.ramInactiveError

        with self.assertRaises(TypeError):
            RamInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamInactiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramInactiveError, attributeName, newValue)
            assert getattr(self.ramInactiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramInactiveError, attributeName, badValue)
            assert getattr(self.ramInactiveError, attributeName) == newValue

            self.ramInactiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramInactiveError, attributeName, newValue)
            self.ramInactiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramInactiveError.check_attributes_conformity() == True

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
            value = getattr(self.ramInactiveError, attributeName)
            setattr(self.ramInactiveError, f"_{attributeName}", badValue)
            assert getattr(self.ramInactiveError, f"check_{attributeName}_conformity")() == False
            assert self.ramInactiveError.check_attributes_conformity() == False
            assert self.ramInactiveError.isConform == False
            assert str(self.ramInactiveError) == NOT_CONFORM_TEXT

            setattr(self.ramInactiveError, f"_{attributeName}", value)
            assert getattr(self.ramInactiveError, f"check_{attributeName}_conformity")() == True
            assert self.ramInactiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramInactiveError.set_target_from_instance(source) == True
        assert self.ramInactiveError.targetId == 55
        assert self.ramInactiveError.targetClassUuid == source.uuid
        assert self.ramInactiveError.targetClassName == source.className
        assert self.ramInactiveError.targetClassId == 12
        assert self.ramInactiveError.targetClassCode == 0x120
        assert self.ramInactiveError.targetComponentName == source.componentName
        assert self.ramInactiveError.targetComponentType == source.componentType
        assert self.ramInactiveError.targetSystemId == source.systemId
        assert self.ramInactiveError.targetFolderPath == ""
        assert self.ramInactiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInactiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInactiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramInactiveError.set_target_from_instance(badSource) == False
        assert self.ramInactiveError.targetId == 55

        source._componentName = 123
        assert self.ramInactiveError.set_target_from_instance(source) == False

        self.ramInactiveError.lock()
        assert self.ramInactiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramInactiveError.set_target_from_component(source) == True
        assert self.ramInactiveError.targetId == 55
        assert self.ramInactiveError.targetClassUuid == source.uuid
        assert self.ramInactiveError.targetClassName == source.className
        assert self.ramInactiveError.targetClassId == 12
        assert self.ramInactiveError.targetClassCode == 0x120
        assert self.ramInactiveError.targetComponentName == source.componentName
        assert self.ramInactiveError.targetComponentType == source.componentType
        assert self.ramInactiveError.targetSystemId == source.systemId
        assert self.ramInactiveError.targetFolderPath == ""
        assert self.ramInactiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInactiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInactiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramInactiveError.set_target_from_component(badSource) == False
        assert self.ramInactiveError.targetId == 55

        source._componentName = 123
        assert self.ramInactiveError.set_target_from_component(source) == False

        self.ramInactiveError.lock()
        assert self.ramInactiveError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramInactiveError.update({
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
        assert self.ramInactiveError.stateName == "isActive"
        assert self.ramInactiveError.oldState == "old"
        assert self.ramInactiveError.newState == "new"
        assert self.ramInactiveError.targetFolderPath == "data/new"
        assert self.ramInactiveError.targetFolderName == "new"
        assert self.ramInactiveError.targetFolderSize == 200
        assert self.ramInactiveError.targetFolderFileCount == 13
        assert self.ramInactiveError.targetStockageTotalMemory == 2000
        assert self.ramInactiveError.targetStockageAvailableMemory == 100
        assert self.ramInactiveError.targetStockageUsagePercentage == 95.5
        assert self.ramInactiveError.targetComponentName == "new component"
        assert self.ramInactiveError.targetComponentType == "soundCard"
        assert self.ramInactiveError.targetSystemId == 8
        assert self.ramInactiveError.targetId == 43
        assert self.ramInactiveError.targetClassUuid == "new-target-uuid"
        assert self.ramInactiveError.targetClassName == "NewTarget"
        assert self.ramInactiveError.targetClassId == 11
        assert self.ramInactiveError.targetClassCode == 257
        assert self.ramInactiveError.description == "updated"

        assert self.ramInactiveError.update({"unknownKey": 1}) == False
        assert self.ramInactiveError.update("not_a_dict") == False
        assert self.ramInactiveError.update({"readOnly": True}) == True
        assert self.ramInactiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramInactiveError.to_dict()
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
        assert data["checksum"] == self.ramInactiveError.checksum
        assert "checksum" not in self.ramInactiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamInactiveError(readOnly=False)
        assert target.from_dict(self.ramInactiveError.to_dict()) == True
        assert target == self.ramInactiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramInactiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramInactiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramInactiveError)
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
        assert self.ramInactiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramInactiveError.uuid == "restored-uuid"
        assert self.ramInactiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramInactiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramInactiveError.checksum
        assert self.ramInactiveError.restore_identity({}) == False
        assert self.ramInactiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramInactiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramInactiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramInactiveError.clone()
            assert clone.uuid != self.ramInactiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramInactiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamInactiveError = self.build_ramInactiveError(readOnly=True)
        assert lockedRamInactiveError.unlock() == True
        assert lockedRamInactiveError.instanceVersion == 2
        assert lockedRamInactiveError.unlock() == False
        assert lockedRamInactiveError.instanceVersion == 2
