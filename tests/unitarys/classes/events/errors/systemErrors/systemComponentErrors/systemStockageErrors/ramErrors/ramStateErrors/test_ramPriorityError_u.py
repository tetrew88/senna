"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramPriorityError import *

class Test_ramPriorityError_u(unittest.TestCase):
    """
        testing class of the RamPriorityError

            attribute:
                ramPriorityError: class to test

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

    def build_ramPriorityError(self, readOnly: bool = False):
        return RamPriorityError(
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
            eventType="ramPriorityError",
            event="ram priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamPriorityError",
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
            self.ramPriorityError = self.build_ramPriorityError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramPriorityError, RamPriorityError)
        assert isinstance(self.ramPriorityError, RamStateError)
        assert isinstance(self.ramPriorityError, RamError)
        assert isinstance(self.ramPriorityError, RamEvent)
        assert isinstance(self.ramPriorityError, SystemStockagePriorityError)
        assert isinstance(self.ramPriorityError, SystemStockageStateError)
        assert isinstance(self.ramPriorityError, SystemStockageError)
        assert isinstance(self.ramPriorityError, SystemStockageEvent)
        assert isinstance(self.ramPriorityError, FolderPriorityError)
        assert isinstance(self.ramPriorityError, FolderStateError)
        assert isinstance(self.ramPriorityError, FolderError)
        assert isinstance(self.ramPriorityError, FolderEvent)
        assert isinstance(self.ramPriorityError, SystemComponentPriorityError)
        assert isinstance(self.ramPriorityError, SystemComponentStateError)
        assert isinstance(self.ramPriorityError, SystemComponentError)
        assert isinstance(self.ramPriorityError, SystemComponentEvent)
        assert isinstance(self.ramPriorityError, ClassStateError)
        assert isinstance(self.ramPriorityError, ClassStateEvent)
        assert isinstance(self.ramPriorityError, ClassError)
        assert isinstance(self.ramPriorityError, ClassEvent)
        assert isinstance(self.ramPriorityError, Error)
        assert isinstance(self.ramPriorityError, Event)
        assert isinstance(self.ramPriorityError, MainClass)
        assert isinstance(self.ramPriorityError, Exception)

        assert self.ramPriorityError.id == 1
        assert self.ramPriorityError.stateName == "readOnly"
        assert self.ramPriorityError.oldState == "False"
        assert self.ramPriorityError.newState == "True"
        assert self.ramPriorityError.targetFolderPath == "data/disk"
        assert self.ramPriorityError.targetFolderName == "disk"
        assert self.ramPriorityError.targetFolderSize == 100
        assert self.ramPriorityError.targetFolderFileCount == 12
        assert self.ramPriorityError.targetStockageTotalMemory == 1000
        assert self.ramPriorityError.targetStockageAvailableMemory == 750
        assert self.ramPriorityError.targetStockageUsagePercentage == 25.0
        assert self.ramPriorityError.targetComponentName == "test component"
        assert self.ramPriorityError.targetComponentType == "graphicCard"
        assert self.ramPriorityError.targetSystemId == 7
        assert self.ramPriorityError.targetId == 42
        assert self.ramPriorityError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramPriorityError.targetClassName == "TestTarget"
        assert self.ramPriorityError.targetClassId == 10
        assert self.ramPriorityError.targetClassCode == 256
        assert self.ramPriorityError.eventType == "ramPriorityError"
        assert self.ramPriorityError.event == "ram priority error"
        assert self.ramPriorityError.classType == "RamPriorityError"
        assert self.ramPriorityError.className == "RamPriorityError"
        assert self.ramPriorityError.isConform == True

    def test_creation(self):
        defaultRamPriorityError = RamPriorityError()
        assert defaultRamPriorityError.id == 0
        assert defaultRamPriorityError.readOnly == True
        assert defaultRamPriorityError.stateName == "priority"
        assert defaultRamPriorityError.oldState == "0"
        assert defaultRamPriorityError.newState == "3"
        assert defaultRamPriorityError.targetFolderPath == ""
        assert defaultRamPriorityError.targetFolderName == ""
        assert defaultRamPriorityError.targetFolderSize == -1
        assert defaultRamPriorityError.targetFolderFileCount == -1
        assert defaultRamPriorityError.targetStockageTotalMemory == -1
        assert defaultRamPriorityError.targetStockageAvailableMemory == -1
        assert defaultRamPriorityError.targetStockageUsagePercentage == -1.0
        assert defaultRamPriorityError.targetComponentName == ""
        assert defaultRamPriorityError.targetComponentType == ""
        assert defaultRamPriorityError.targetSystemId == 0
        assert defaultRamPriorityError.targetId == 0
        assert defaultRamPriorityError.targetClassUuid == ""
        assert defaultRamPriorityError.targetClassName == ""
        assert defaultRamPriorityError.targetClassId == 0
        assert defaultRamPriorityError.targetClassCode == 0
        assert defaultRamPriorityError.eventType == "ramStateError"
        assert defaultRamPriorityError.event == "ram priority error"
        assert defaultRamPriorityError.eventCode == 403
        assert defaultRamPriorityError.eventLevel == 2
        assert defaultRamPriorityError.classType == "RamPriorityError"
        assert defaultRamPriorityError.className == "RamPriorityError"
        assert defaultRamPriorityError.isConform == True

        with self.assertRaises(RamPriorityError):
            raise defaultRamPriorityError
        with self.assertRaises(RamStateError):
            raise defaultRamPriorityError
        with self.assertRaises(RamError):
            raise defaultRamPriorityError
        with self.assertRaises(RamEvent):
            raise defaultRamPriorityError
        with self.assertRaises(SystemStockagePriorityError):
            raise defaultRamPriorityError
        with self.assertRaises(SystemStockageStateError):
            raise defaultRamPriorityError
        with self.assertRaises(SystemStockageError):
            raise defaultRamPriorityError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamPriorityError
        with self.assertRaises(FolderPriorityError):
            raise defaultRamPriorityError
        with self.assertRaises(FolderStateError):
            raise defaultRamPriorityError
        with self.assertRaises(FolderError):
            raise defaultRamPriorityError
        with self.assertRaises(FolderEvent):
            raise defaultRamPriorityError
        with self.assertRaises(SystemComponentPriorityError):
            raise defaultRamPriorityError
        with self.assertRaises(SystemComponentStateError):
            raise defaultRamPriorityError
        with self.assertRaises(SystemComponentError):
            raise defaultRamPriorityError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamPriorityError
        with self.assertRaises(ClassStateError):
            raise defaultRamPriorityError
        with self.assertRaises(ClassStateEvent):
            raise defaultRamPriorityError
        with self.assertRaises(ClassError):
            raise defaultRamPriorityError
        with self.assertRaises(ClassEvent):
            raise defaultRamPriorityError
        with self.assertRaises(Error):
            raise defaultRamPriorityError
        with self.assertRaises(Event):
            raise defaultRamPriorityError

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
                RamPriorityError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramPriorityError.to_dict()
        createdRamPriorityError = RamPriorityError.__init_from_dict__(validDict)
        assert isinstance(createdRamPriorityError, RamPriorityError)
        assert createdRamPriorityError == self.ramPriorityError
        assert createdRamPriorityError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamPriorityError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamPriorityError = RamPriorityError.__init_from_json__(self.ramPriorityError.to_json())
        assert isinstance(createdRamPriorityError, RamPriorityError)
        assert createdRamPriorityError == self.ramPriorityError

        with self.assertRaises(TypeError):
            RamPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamPriorityError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamPriorityError = RamPriorityError.__init_from_bytes__(self.ramPriorityError.to_bytes())
        assert isinstance(createdRamPriorityError, RamPriorityError)
        assert createdRamPriorityError == self.ramPriorityError

        with self.assertRaises(TypeError):
            RamPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamPriorityError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramPriorityError, attributeName, newValue)
            assert getattr(self.ramPriorityError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramPriorityError, attributeName, badValue)
            assert getattr(self.ramPriorityError, attributeName) == newValue

            self.ramPriorityError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramPriorityError, attributeName, newValue)
            self.ramPriorityError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramPriorityError.check_attributes_conformity() == True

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
            value = getattr(self.ramPriorityError, attributeName)
            setattr(self.ramPriorityError, f"_{attributeName}", badValue)
            assert getattr(self.ramPriorityError, f"check_{attributeName}_conformity")() == False
            assert self.ramPriorityError.check_attributes_conformity() == False
            assert self.ramPriorityError.isConform == False
            assert str(self.ramPriorityError) == NOT_CONFORM_TEXT

            setattr(self.ramPriorityError, f"_{attributeName}", value)
            assert getattr(self.ramPriorityError, f"check_{attributeName}_conformity")() == True
            assert self.ramPriorityError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramPriorityError.set_target_from_instance(source) == True
        assert self.ramPriorityError.targetId == 55
        assert self.ramPriorityError.targetClassUuid == source.uuid
        assert self.ramPriorityError.targetClassName == source.className
        assert self.ramPriorityError.targetClassId == 12
        assert self.ramPriorityError.targetClassCode == 0x120
        assert self.ramPriorityError.targetComponentName == source.componentName
        assert self.ramPriorityError.targetComponentType == source.componentType
        assert self.ramPriorityError.targetSystemId == source.systemId
        assert self.ramPriorityError.targetFolderPath == ""
        assert self.ramPriorityError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramPriorityError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramPriorityError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramPriorityError.set_target_from_instance(badSource) == False
        assert self.ramPriorityError.targetId == 55

        source._componentName = 123
        assert self.ramPriorityError.set_target_from_instance(source) == False

        self.ramPriorityError.lock()
        assert self.ramPriorityError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramPriorityError.set_target_from_component(source) == True
        assert self.ramPriorityError.targetId == 55
        assert self.ramPriorityError.targetClassUuid == source.uuid
        assert self.ramPriorityError.targetClassName == source.className
        assert self.ramPriorityError.targetClassId == 12
        assert self.ramPriorityError.targetClassCode == 0x120
        assert self.ramPriorityError.targetComponentName == source.componentName
        assert self.ramPriorityError.targetComponentType == source.componentType
        assert self.ramPriorityError.targetSystemId == source.systemId
        assert self.ramPriorityError.targetFolderPath == ""
        assert self.ramPriorityError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramPriorityError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramPriorityError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramPriorityError.set_target_from_component(badSource) == False
        assert self.ramPriorityError.targetId == 55

        source._componentName = 123
        assert self.ramPriorityError.set_target_from_component(source) == False

        self.ramPriorityError.lock()
        assert self.ramPriorityError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramPriorityError.update({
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
        assert self.ramPriorityError.stateName == "isActive"
        assert self.ramPriorityError.oldState == "old"
        assert self.ramPriorityError.newState == "new"
        assert self.ramPriorityError.targetFolderPath == "data/new"
        assert self.ramPriorityError.targetFolderName == "new"
        assert self.ramPriorityError.targetFolderSize == 200
        assert self.ramPriorityError.targetFolderFileCount == 13
        assert self.ramPriorityError.targetStockageTotalMemory == 2000
        assert self.ramPriorityError.targetStockageAvailableMemory == 100
        assert self.ramPriorityError.targetStockageUsagePercentage == 95.5
        assert self.ramPriorityError.targetComponentName == "new component"
        assert self.ramPriorityError.targetComponentType == "soundCard"
        assert self.ramPriorityError.targetSystemId == 8
        assert self.ramPriorityError.targetId == 43
        assert self.ramPriorityError.targetClassUuid == "new-target-uuid"
        assert self.ramPriorityError.targetClassName == "NewTarget"
        assert self.ramPriorityError.targetClassId == 11
        assert self.ramPriorityError.targetClassCode == 257
        assert self.ramPriorityError.description == "updated"

        assert self.ramPriorityError.update({"unknownKey": 1}) == False
        assert self.ramPriorityError.update("not_a_dict") == False
        assert self.ramPriorityError.update({"readOnly": True}) == True
        assert self.ramPriorityError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramPriorityError.to_dict()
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
        assert data["checksum"] == self.ramPriorityError.checksum
        assert "checksum" not in self.ramPriorityError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamPriorityError(readOnly=False)
        assert target.from_dict(self.ramPriorityError.to_dict()) == True
        assert target == self.ramPriorityError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramPriorityError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramPriorityError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramPriorityError)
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
        assert self.ramPriorityError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramPriorityError.uuid == "restored-uuid"
        assert self.ramPriorityError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramPriorityError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramPriorityError.checksum
        assert self.ramPriorityError.restore_identity({}) == False
        assert self.ramPriorityError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramPriorityError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramPriorityError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramPriorityError.clone()
            assert clone.uuid != self.ramPriorityError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramPriorityError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamPriorityError = self.build_ramPriorityError(readOnly=True)
        assert lockedRamPriorityError.unlock() == True
        assert lockedRamPriorityError.instanceVersion == 2
        assert lockedRamPriorityError.unlock() == False
        assert lockedRamPriorityError.instanceVersion == 2
