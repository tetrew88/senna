"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramStateError import *

class Test_ramStateError_u(unittest.TestCase):
    """
        testing class of the RamStateError

            attribute:
                ramStateError: class to test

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

    def build_ramStateError(self, readOnly: bool = False):
        return RamStateError(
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
            eventType="ramStateError",
            event="ram state error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamStateError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamStateError",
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
            self.ramStateError = self.build_ramStateError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramStateError, RamStateError)
        assert isinstance(self.ramStateError, RamError)
        assert isinstance(self.ramStateError, RamEvent)
        assert isinstance(self.ramStateError, SystemStockageStateError)
        assert isinstance(self.ramStateError, SystemStockageError)
        assert isinstance(self.ramStateError, SystemStockageEvent)
        assert isinstance(self.ramStateError, FolderStateError)
        assert isinstance(self.ramStateError, FolderError)
        assert isinstance(self.ramStateError, FolderEvent)
        assert isinstance(self.ramStateError, SystemComponentStateError)
        assert isinstance(self.ramStateError, SystemComponentError)
        assert isinstance(self.ramStateError, SystemComponentEvent)
        assert isinstance(self.ramStateError, ClassStateError)
        assert isinstance(self.ramStateError, ClassStateEvent)
        assert isinstance(self.ramStateError, ClassError)
        assert isinstance(self.ramStateError, ClassEvent)
        assert isinstance(self.ramStateError, Error)
        assert isinstance(self.ramStateError, Event)
        assert isinstance(self.ramStateError, MainClass)
        assert isinstance(self.ramStateError, Exception)

        assert self.ramStateError.id == 1
        assert self.ramStateError.stateName == "readOnly"
        assert self.ramStateError.oldState == "False"
        assert self.ramStateError.newState == "True"
        assert self.ramStateError.targetFolderPath == "data/disk"
        assert self.ramStateError.targetFolderName == "disk"
        assert self.ramStateError.targetFolderSize == 100
        assert self.ramStateError.targetFolderFileCount == 12
        assert self.ramStateError.targetStockageTotalMemory == 1000
        assert self.ramStateError.targetStockageAvailableMemory == 750
        assert self.ramStateError.targetStockageUsagePercentage == 25.0
        assert self.ramStateError.targetComponentName == "test component"
        assert self.ramStateError.targetComponentType == "graphicCard"
        assert self.ramStateError.targetSystemId == 7
        assert self.ramStateError.targetId == 42
        assert self.ramStateError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramStateError.targetClassName == "TestTarget"
        assert self.ramStateError.targetClassId == 10
        assert self.ramStateError.targetClassCode == 256
        assert self.ramStateError.eventType == "ramStateError"
        assert self.ramStateError.event == "ram state error"
        assert self.ramStateError.classType == "RamStateError"
        assert self.ramStateError.className == "RamStateError"
        assert self.ramStateError.isConform == True

    def test_creation(self):
        defaultRamStateError = RamStateError()
        assert defaultRamStateError.id == 0
        assert defaultRamStateError.readOnly == True
        assert defaultRamStateError.stateName == ""
        assert defaultRamStateError.oldState == ""
        assert defaultRamStateError.newState == ""
        assert defaultRamStateError.targetFolderPath == ""
        assert defaultRamStateError.targetFolderName == ""
        assert defaultRamStateError.targetFolderSize == -1
        assert defaultRamStateError.targetFolderFileCount == -1
        assert defaultRamStateError.targetStockageTotalMemory == -1
        assert defaultRamStateError.targetStockageAvailableMemory == -1
        assert defaultRamStateError.targetStockageUsagePercentage == -1.0
        assert defaultRamStateError.targetComponentName == ""
        assert defaultRamStateError.targetComponentType == ""
        assert defaultRamStateError.targetSystemId == 0
        assert defaultRamStateError.targetId == 0
        assert defaultRamStateError.targetClassUuid == ""
        assert defaultRamStateError.targetClassName == ""
        assert defaultRamStateError.targetClassId == 0
        assert defaultRamStateError.targetClassCode == 0
        assert defaultRamStateError.eventType == "ramStateError"
        assert defaultRamStateError.event == "ram state error"
        assert defaultRamStateError.eventCode == 0
        assert defaultRamStateError.eventLevel == 0
        assert defaultRamStateError.classType == "RamStateError"
        assert defaultRamStateError.className == "RamStateError"
        assert defaultRamStateError.isConform == True

        with self.assertRaises(RamStateError):
            raise defaultRamStateError
        with self.assertRaises(RamError):
            raise defaultRamStateError
        with self.assertRaises(RamEvent):
            raise defaultRamStateError
        with self.assertRaises(SystemStockageStateError):
            raise defaultRamStateError
        with self.assertRaises(SystemStockageError):
            raise defaultRamStateError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamStateError
        with self.assertRaises(FolderStateError):
            raise defaultRamStateError
        with self.assertRaises(FolderError):
            raise defaultRamStateError
        with self.assertRaises(FolderEvent):
            raise defaultRamStateError
        with self.assertRaises(SystemComponentStateError):
            raise defaultRamStateError
        with self.assertRaises(SystemComponentError):
            raise defaultRamStateError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamStateError
        with self.assertRaises(ClassStateError):
            raise defaultRamStateError
        with self.assertRaises(ClassStateEvent):
            raise defaultRamStateError
        with self.assertRaises(ClassError):
            raise defaultRamStateError
        with self.assertRaises(ClassEvent):
            raise defaultRamStateError
        with self.assertRaises(Error):
            raise defaultRamStateError
        with self.assertRaises(Event):
            raise defaultRamStateError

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
                RamStateError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramStateError.to_dict()
        createdRamStateError = RamStateError.__init_from_dict__(validDict)
        assert isinstance(createdRamStateError, RamStateError)
        assert createdRamStateError == self.ramStateError
        assert createdRamStateError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamStateError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamStateError = RamStateError.__init_from_json__(self.ramStateError.to_json())
        assert isinstance(createdRamStateError, RamStateError)
        assert createdRamStateError == self.ramStateError

        with self.assertRaises(TypeError):
            RamStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamStateError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamStateError = RamStateError.__init_from_bytes__(self.ramStateError.to_bytes())
        assert isinstance(createdRamStateError, RamStateError)
        assert createdRamStateError == self.ramStateError

        with self.assertRaises(TypeError):
            RamStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamStateError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramStateError, attributeName, newValue)
            assert getattr(self.ramStateError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramStateError, attributeName, badValue)
            assert getattr(self.ramStateError, attributeName) == newValue

            self.ramStateError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramStateError, attributeName, newValue)
            self.ramStateError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramStateError.check_attributes_conformity() == True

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
            value = getattr(self.ramStateError, attributeName)
            setattr(self.ramStateError, f"_{attributeName}", badValue)
            assert getattr(self.ramStateError, f"check_{attributeName}_conformity")() == False
            assert self.ramStateError.check_attributes_conformity() == False
            assert self.ramStateError.isConform == False
            assert str(self.ramStateError) == NOT_CONFORM_TEXT

            setattr(self.ramStateError, f"_{attributeName}", value)
            assert getattr(self.ramStateError, f"check_{attributeName}_conformity")() == True
            assert self.ramStateError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramStateError.set_target_from_instance(source) == True
        assert self.ramStateError.targetId == 55
        assert self.ramStateError.targetClassUuid == source.uuid
        assert self.ramStateError.targetClassName == source.className
        assert self.ramStateError.targetClassId == 12
        assert self.ramStateError.targetClassCode == 0x120
        assert self.ramStateError.targetComponentName == source.componentName
        assert self.ramStateError.targetComponentType == source.componentType
        assert self.ramStateError.targetSystemId == source.systemId
        assert self.ramStateError.targetFolderPath == ""
        assert self.ramStateError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStateError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStateError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStateError.set_target_from_instance(badSource) == False
        assert self.ramStateError.targetId == 55

        source._componentName = 123
        assert self.ramStateError.set_target_from_instance(source) == False

        self.ramStateError.lock()
        assert self.ramStateError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramStateError.set_target_from_component(source) == True
        assert self.ramStateError.targetId == 55
        assert self.ramStateError.targetClassUuid == source.uuid
        assert self.ramStateError.targetClassName == source.className
        assert self.ramStateError.targetClassId == 12
        assert self.ramStateError.targetClassCode == 0x120
        assert self.ramStateError.targetComponentName == source.componentName
        assert self.ramStateError.targetComponentType == source.componentType
        assert self.ramStateError.targetSystemId == source.systemId
        assert self.ramStateError.targetFolderPath == ""
        assert self.ramStateError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStateError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStateError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStateError.set_target_from_component(badSource) == False
        assert self.ramStateError.targetId == 55

        source._componentName = 123
        assert self.ramStateError.set_target_from_component(source) == False

        self.ramStateError.lock()
        assert self.ramStateError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramStateError.update({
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
        assert self.ramStateError.stateName == "isActive"
        assert self.ramStateError.oldState == "old"
        assert self.ramStateError.newState == "new"
        assert self.ramStateError.targetFolderPath == "data/new"
        assert self.ramStateError.targetFolderName == "new"
        assert self.ramStateError.targetFolderSize == 200
        assert self.ramStateError.targetFolderFileCount == 13
        assert self.ramStateError.targetStockageTotalMemory == 2000
        assert self.ramStateError.targetStockageAvailableMemory == 100
        assert self.ramStateError.targetStockageUsagePercentage == 95.5
        assert self.ramStateError.targetComponentName == "new component"
        assert self.ramStateError.targetComponentType == "soundCard"
        assert self.ramStateError.targetSystemId == 8
        assert self.ramStateError.targetId == 43
        assert self.ramStateError.targetClassUuid == "new-target-uuid"
        assert self.ramStateError.targetClassName == "NewTarget"
        assert self.ramStateError.targetClassId == 11
        assert self.ramStateError.targetClassCode == 257
        assert self.ramStateError.description == "updated"

        assert self.ramStateError.update({"unknownKey": 1}) == False
        assert self.ramStateError.update("not_a_dict") == False
        assert self.ramStateError.update({"readOnly": True}) == True
        assert self.ramStateError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramStateError.to_dict()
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
        assert data["checksum"] == self.ramStateError.checksum
        assert "checksum" not in self.ramStateError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamStateError(readOnly=False)
        assert target.from_dict(self.ramStateError.to_dict()) == True
        assert target == self.ramStateError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramStateError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramStateError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramStateError)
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
        assert self.ramStateError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramStateError.uuid == "restored-uuid"
        assert self.ramStateError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramStateError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramStateError.checksum
        assert self.ramStateError.restore_identity({}) == False
        assert self.ramStateError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramStateError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramStateError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramStateError.clone()
            assert clone.uuid != self.ramStateError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramStateError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamStateError = self.build_ramStateError(readOnly=True)
        assert lockedRamStateError.unlock() == True
        assert lockedRamStateError.instanceVersion == 2
        assert lockedRamStateError.unlock() == False
        assert lockedRamStateError.instanceVersion == 2
