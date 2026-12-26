"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramActiveError import *

class Test_ramActiveError_u(unittest.TestCase):
    """
        testing class of the RamActiveError

            attribute:
                ramActiveError: class to test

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

    def build_ramActiveError(self, readOnly: bool = False):
        return RamActiveError(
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
            eventType="ramActiveError",
            event="ram active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamActiveError",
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
            self.ramActiveError = self.build_ramActiveError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramActiveError, RamActiveError)
        assert isinstance(self.ramActiveError, RamStateError)
        assert isinstance(self.ramActiveError, RamError)
        assert isinstance(self.ramActiveError, RamEvent)
        assert isinstance(self.ramActiveError, SystemStockageActiveError)
        assert isinstance(self.ramActiveError, SystemStockageStateError)
        assert isinstance(self.ramActiveError, SystemStockageError)
        assert isinstance(self.ramActiveError, SystemStockageEvent)
        assert isinstance(self.ramActiveError, FolderActiveError)
        assert isinstance(self.ramActiveError, FolderStateError)
        assert isinstance(self.ramActiveError, FolderError)
        assert isinstance(self.ramActiveError, FolderEvent)
        assert isinstance(self.ramActiveError, SystemComponentActiveError)
        assert isinstance(self.ramActiveError, SystemComponentStateError)
        assert isinstance(self.ramActiveError, SystemComponentError)
        assert isinstance(self.ramActiveError, SystemComponentEvent)
        assert isinstance(self.ramActiveError, ClassStateError)
        assert isinstance(self.ramActiveError, ClassStateEvent)
        assert isinstance(self.ramActiveError, ClassError)
        assert isinstance(self.ramActiveError, ClassEvent)
        assert isinstance(self.ramActiveError, Error)
        assert isinstance(self.ramActiveError, Event)
        assert isinstance(self.ramActiveError, MainClass)
        assert isinstance(self.ramActiveError, Exception)

        assert self.ramActiveError.id == 1
        assert self.ramActiveError.stateName == "readOnly"
        assert self.ramActiveError.oldState == "False"
        assert self.ramActiveError.newState == "True"
        assert self.ramActiveError.targetFolderPath == "data/disk"
        assert self.ramActiveError.targetFolderName == "disk"
        assert self.ramActiveError.targetFolderSize == 100
        assert self.ramActiveError.targetFolderFileCount == 12
        assert self.ramActiveError.targetStockageTotalMemory == 1000
        assert self.ramActiveError.targetStockageAvailableMemory == 750
        assert self.ramActiveError.targetStockageUsagePercentage == 25.0
        assert self.ramActiveError.targetComponentName == "test component"
        assert self.ramActiveError.targetComponentType == "graphicCard"
        assert self.ramActiveError.targetSystemId == 7
        assert self.ramActiveError.targetId == 42
        assert self.ramActiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramActiveError.targetClassName == "TestTarget"
        assert self.ramActiveError.targetClassId == 10
        assert self.ramActiveError.targetClassCode == 256
        assert self.ramActiveError.eventType == "ramActiveError"
        assert self.ramActiveError.event == "ram active error"
        assert self.ramActiveError.classType == "RamActiveError"
        assert self.ramActiveError.className == "RamActiveError"
        assert self.ramActiveError.isConform == True

    def test_creation(self):
        defaultRamActiveError = RamActiveError()
        assert defaultRamActiveError.id == 0
        assert defaultRamActiveError.readOnly == True
        assert defaultRamActiveError.stateName == "isActive"
        assert defaultRamActiveError.oldState == "True"
        assert defaultRamActiveError.newState == "False"
        assert defaultRamActiveError.targetFolderPath == ""
        assert defaultRamActiveError.targetFolderName == ""
        assert defaultRamActiveError.targetFolderSize == -1
        assert defaultRamActiveError.targetFolderFileCount == -1
        assert defaultRamActiveError.targetStockageTotalMemory == -1
        assert defaultRamActiveError.targetStockageAvailableMemory == -1
        assert defaultRamActiveError.targetStockageUsagePercentage == -1.0
        assert defaultRamActiveError.targetComponentName == ""
        assert defaultRamActiveError.targetComponentType == ""
        assert defaultRamActiveError.targetSystemId == 0
        assert defaultRamActiveError.targetId == 0
        assert defaultRamActiveError.targetClassUuid == ""
        assert defaultRamActiveError.targetClassName == ""
        assert defaultRamActiveError.targetClassId == 0
        assert defaultRamActiveError.targetClassCode == 0
        assert defaultRamActiveError.eventType == "ramStateError"
        assert defaultRamActiveError.event == "ram active error"
        assert defaultRamActiveError.eventCode == 409
        assert defaultRamActiveError.eventLevel == 2
        assert defaultRamActiveError.classType == "RamActiveError"
        assert defaultRamActiveError.className == "RamActiveError"
        assert defaultRamActiveError.isConform == True

        with self.assertRaises(RamActiveError):
            raise defaultRamActiveError
        with self.assertRaises(RamStateError):
            raise defaultRamActiveError
        with self.assertRaises(RamError):
            raise defaultRamActiveError
        with self.assertRaises(RamEvent):
            raise defaultRamActiveError
        with self.assertRaises(SystemStockageActiveError):
            raise defaultRamActiveError
        with self.assertRaises(SystemStockageStateError):
            raise defaultRamActiveError
        with self.assertRaises(SystemStockageError):
            raise defaultRamActiveError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamActiveError
        with self.assertRaises(FolderActiveError):
            raise defaultRamActiveError
        with self.assertRaises(FolderStateError):
            raise defaultRamActiveError
        with self.assertRaises(FolderError):
            raise defaultRamActiveError
        with self.assertRaises(FolderEvent):
            raise defaultRamActiveError
        with self.assertRaises(SystemComponentActiveError):
            raise defaultRamActiveError
        with self.assertRaises(SystemComponentStateError):
            raise defaultRamActiveError
        with self.assertRaises(SystemComponentError):
            raise defaultRamActiveError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamActiveError
        with self.assertRaises(ClassStateError):
            raise defaultRamActiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultRamActiveError
        with self.assertRaises(ClassError):
            raise defaultRamActiveError
        with self.assertRaises(ClassEvent):
            raise defaultRamActiveError
        with self.assertRaises(Error):
            raise defaultRamActiveError
        with self.assertRaises(Event):
            raise defaultRamActiveError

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
                RamActiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramActiveError.to_dict()
        createdRamActiveError = RamActiveError.__init_from_dict__(validDict)
        assert isinstance(createdRamActiveError, RamActiveError)
        assert createdRamActiveError == self.ramActiveError
        assert createdRamActiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamActiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamActiveError = RamActiveError.__init_from_json__(self.ramActiveError.to_json())
        assert isinstance(createdRamActiveError, RamActiveError)
        assert createdRamActiveError == self.ramActiveError

        with self.assertRaises(TypeError):
            RamActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamActiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamActiveError = RamActiveError.__init_from_bytes__(self.ramActiveError.to_bytes())
        assert isinstance(createdRamActiveError, RamActiveError)
        assert createdRamActiveError == self.ramActiveError

        with self.assertRaises(TypeError):
            RamActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamActiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramActiveError, attributeName, newValue)
            assert getattr(self.ramActiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramActiveError, attributeName, badValue)
            assert getattr(self.ramActiveError, attributeName) == newValue

            self.ramActiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramActiveError, attributeName, newValue)
            self.ramActiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramActiveError.check_attributes_conformity() == True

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
            value = getattr(self.ramActiveError, attributeName)
            setattr(self.ramActiveError, f"_{attributeName}", badValue)
            assert getattr(self.ramActiveError, f"check_{attributeName}_conformity")() == False
            assert self.ramActiveError.check_attributes_conformity() == False
            assert self.ramActiveError.isConform == False
            assert str(self.ramActiveError) == NOT_CONFORM_TEXT

            setattr(self.ramActiveError, f"_{attributeName}", value)
            assert getattr(self.ramActiveError, f"check_{attributeName}_conformity")() == True
            assert self.ramActiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramActiveError.set_target_from_instance(source) == True
        assert self.ramActiveError.targetId == 55
        assert self.ramActiveError.targetClassUuid == source.uuid
        assert self.ramActiveError.targetClassName == source.className
        assert self.ramActiveError.targetClassId == 12
        assert self.ramActiveError.targetClassCode == 0x120
        assert self.ramActiveError.targetComponentName == source.componentName
        assert self.ramActiveError.targetComponentType == source.componentType
        assert self.ramActiveError.targetSystemId == source.systemId
        assert self.ramActiveError.targetFolderPath == ""
        assert self.ramActiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramActiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramActiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramActiveError.set_target_from_instance(badSource) == False
        assert self.ramActiveError.targetId == 55

        source._componentName = 123
        assert self.ramActiveError.set_target_from_instance(source) == False

        self.ramActiveError.lock()
        assert self.ramActiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramActiveError.set_target_from_component(source) == True
        assert self.ramActiveError.targetId == 55
        assert self.ramActiveError.targetClassUuid == source.uuid
        assert self.ramActiveError.targetClassName == source.className
        assert self.ramActiveError.targetClassId == 12
        assert self.ramActiveError.targetClassCode == 0x120
        assert self.ramActiveError.targetComponentName == source.componentName
        assert self.ramActiveError.targetComponentType == source.componentType
        assert self.ramActiveError.targetSystemId == source.systemId
        assert self.ramActiveError.targetFolderPath == ""
        assert self.ramActiveError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramActiveError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramActiveError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramActiveError.set_target_from_component(badSource) == False
        assert self.ramActiveError.targetId == 55

        source._componentName = 123
        assert self.ramActiveError.set_target_from_component(source) == False

        self.ramActiveError.lock()
        assert self.ramActiveError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramActiveError.update({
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
        assert self.ramActiveError.stateName == "isActive"
        assert self.ramActiveError.oldState == "old"
        assert self.ramActiveError.newState == "new"
        assert self.ramActiveError.targetFolderPath == "data/new"
        assert self.ramActiveError.targetFolderName == "new"
        assert self.ramActiveError.targetFolderSize == 200
        assert self.ramActiveError.targetFolderFileCount == 13
        assert self.ramActiveError.targetStockageTotalMemory == 2000
        assert self.ramActiveError.targetStockageAvailableMemory == 100
        assert self.ramActiveError.targetStockageUsagePercentage == 95.5
        assert self.ramActiveError.targetComponentName == "new component"
        assert self.ramActiveError.targetComponentType == "soundCard"
        assert self.ramActiveError.targetSystemId == 8
        assert self.ramActiveError.targetId == 43
        assert self.ramActiveError.targetClassUuid == "new-target-uuid"
        assert self.ramActiveError.targetClassName == "NewTarget"
        assert self.ramActiveError.targetClassId == 11
        assert self.ramActiveError.targetClassCode == 257
        assert self.ramActiveError.description == "updated"

        assert self.ramActiveError.update({"unknownKey": 1}) == False
        assert self.ramActiveError.update("not_a_dict") == False
        assert self.ramActiveError.update({"readOnly": True}) == True
        assert self.ramActiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramActiveError.to_dict()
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
        assert data["checksum"] == self.ramActiveError.checksum
        assert "checksum" not in self.ramActiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamActiveError(readOnly=False)
        assert target.from_dict(self.ramActiveError.to_dict()) == True
        assert target == self.ramActiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramActiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramActiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramActiveError)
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
        assert self.ramActiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramActiveError.uuid == "restored-uuid"
        assert self.ramActiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramActiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramActiveError.checksum
        assert self.ramActiveError.restore_identity({}) == False
        assert self.ramActiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramActiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramActiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramActiveError.clone()
            assert clone.uuid != self.ramActiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramActiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamActiveError = self.build_ramActiveError(readOnly=True)
        assert lockedRamActiveError.unlock() == True
        assert lockedRamActiveError.instanceVersion == 2
        assert lockedRamActiveError.unlock() == False
        assert lockedRamActiveError.instanceVersion == 2
