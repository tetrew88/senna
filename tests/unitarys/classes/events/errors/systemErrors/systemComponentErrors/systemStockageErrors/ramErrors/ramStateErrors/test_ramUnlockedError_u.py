"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramUnlockedError import *

class Test_ramUnlockedError_u(unittest.TestCase):
    """
        testing class of the RamUnlockedError

            attribute:
                ramUnlockedError: class to test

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

    def build_ramUnlockedError(self, readOnly: bool = False):
        return RamUnlockedError(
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
            eventType="ramUnlockedError",
            event="ram unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamUnlockedError",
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
            self.ramUnlockedError = self.build_ramUnlockedError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramUnlockedError, RamUnlockedError)
        assert isinstance(self.ramUnlockedError, RamStateError)
        assert isinstance(self.ramUnlockedError, RamError)
        assert isinstance(self.ramUnlockedError, RamEvent)
        assert isinstance(self.ramUnlockedError, SystemStockageUnlockedError)
        assert isinstance(self.ramUnlockedError, SystemStockageStateError)
        assert isinstance(self.ramUnlockedError, SystemStockageError)
        assert isinstance(self.ramUnlockedError, SystemStockageEvent)
        assert isinstance(self.ramUnlockedError, FolderUnlockedError)
        assert isinstance(self.ramUnlockedError, FolderStateError)
        assert isinstance(self.ramUnlockedError, FolderError)
        assert isinstance(self.ramUnlockedError, FolderEvent)
        assert isinstance(self.ramUnlockedError, SystemComponentUnlockedError)
        assert isinstance(self.ramUnlockedError, SystemComponentStateError)
        assert isinstance(self.ramUnlockedError, SystemComponentError)
        assert isinstance(self.ramUnlockedError, SystemComponentEvent)
        assert isinstance(self.ramUnlockedError, ClassStateError)
        assert isinstance(self.ramUnlockedError, ClassStateEvent)
        assert isinstance(self.ramUnlockedError, ClassError)
        assert isinstance(self.ramUnlockedError, ClassEvent)
        assert isinstance(self.ramUnlockedError, Error)
        assert isinstance(self.ramUnlockedError, Event)
        assert isinstance(self.ramUnlockedError, MainClass)
        assert isinstance(self.ramUnlockedError, Exception)

        assert self.ramUnlockedError.id == 1
        assert self.ramUnlockedError.stateName == "readOnly"
        assert self.ramUnlockedError.oldState == "False"
        assert self.ramUnlockedError.newState == "True"
        assert self.ramUnlockedError.targetFolderPath == "data/disk"
        assert self.ramUnlockedError.targetFolderName == "disk"
        assert self.ramUnlockedError.targetFolderSize == 100
        assert self.ramUnlockedError.targetFolderFileCount == 12
        assert self.ramUnlockedError.targetStockageTotalMemory == 1000
        assert self.ramUnlockedError.targetStockageAvailableMemory == 750
        assert self.ramUnlockedError.targetStockageUsagePercentage == 25.0
        assert self.ramUnlockedError.targetComponentName == "test component"
        assert self.ramUnlockedError.targetComponentType == "graphicCard"
        assert self.ramUnlockedError.targetSystemId == 7
        assert self.ramUnlockedError.targetId == 42
        assert self.ramUnlockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramUnlockedError.targetClassName == "TestTarget"
        assert self.ramUnlockedError.targetClassId == 10
        assert self.ramUnlockedError.targetClassCode == 256
        assert self.ramUnlockedError.eventType == "ramUnlockedError"
        assert self.ramUnlockedError.event == "ram unlocked error"
        assert self.ramUnlockedError.classType == "RamUnlockedError"
        assert self.ramUnlockedError.className == "RamUnlockedError"
        assert self.ramUnlockedError.isConform == True

    def test_creation(self):
        defaultRamUnlockedError = RamUnlockedError()
        assert defaultRamUnlockedError.id == 0
        assert defaultRamUnlockedError.readOnly == True
        assert defaultRamUnlockedError.stateName == "readOnly"
        assert defaultRamUnlockedError.oldState == "False"
        assert defaultRamUnlockedError.newState == "True"
        assert defaultRamUnlockedError.targetFolderPath == ""
        assert defaultRamUnlockedError.targetFolderName == ""
        assert defaultRamUnlockedError.targetFolderSize == -1
        assert defaultRamUnlockedError.targetFolderFileCount == -1
        assert defaultRamUnlockedError.targetStockageTotalMemory == -1
        assert defaultRamUnlockedError.targetStockageAvailableMemory == -1
        assert defaultRamUnlockedError.targetStockageUsagePercentage == -1.0
        assert defaultRamUnlockedError.targetComponentName == ""
        assert defaultRamUnlockedError.targetComponentType == ""
        assert defaultRamUnlockedError.targetSystemId == 0
        assert defaultRamUnlockedError.targetId == 0
        assert defaultRamUnlockedError.targetClassUuid == ""
        assert defaultRamUnlockedError.targetClassName == ""
        assert defaultRamUnlockedError.targetClassId == 0
        assert defaultRamUnlockedError.targetClassCode == 0
        assert defaultRamUnlockedError.eventType == "ramStateError"
        assert defaultRamUnlockedError.event == "ram unlocked error"
        assert defaultRamUnlockedError.eventCode == 409
        assert defaultRamUnlockedError.eventLevel == 2
        assert defaultRamUnlockedError.classType == "RamUnlockedError"
        assert defaultRamUnlockedError.className == "RamUnlockedError"
        assert defaultRamUnlockedError.isConform == True

        with self.assertRaises(RamUnlockedError):
            raise defaultRamUnlockedError
        with self.assertRaises(RamStateError):
            raise defaultRamUnlockedError
        with self.assertRaises(RamError):
            raise defaultRamUnlockedError
        with self.assertRaises(RamEvent):
            raise defaultRamUnlockedError
        with self.assertRaises(SystemStockageUnlockedError):
            raise defaultRamUnlockedError
        with self.assertRaises(SystemStockageStateError):
            raise defaultRamUnlockedError
        with self.assertRaises(SystemStockageError):
            raise defaultRamUnlockedError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamUnlockedError
        with self.assertRaises(FolderUnlockedError):
            raise defaultRamUnlockedError
        with self.assertRaises(FolderStateError):
            raise defaultRamUnlockedError
        with self.assertRaises(FolderError):
            raise defaultRamUnlockedError
        with self.assertRaises(FolderEvent):
            raise defaultRamUnlockedError
        with self.assertRaises(SystemComponentUnlockedError):
            raise defaultRamUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultRamUnlockedError
        with self.assertRaises(SystemComponentError):
            raise defaultRamUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamUnlockedError
        with self.assertRaises(ClassStateError):
            raise defaultRamUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultRamUnlockedError
        with self.assertRaises(ClassError):
            raise defaultRamUnlockedError
        with self.assertRaises(ClassEvent):
            raise defaultRamUnlockedError
        with self.assertRaises(Error):
            raise defaultRamUnlockedError
        with self.assertRaises(Event):
            raise defaultRamUnlockedError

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
                RamUnlockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramUnlockedError.to_dict()
        createdRamUnlockedError = RamUnlockedError.__init_from_dict__(validDict)
        assert isinstance(createdRamUnlockedError, RamUnlockedError)
        assert createdRamUnlockedError == self.ramUnlockedError
        assert createdRamUnlockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamUnlockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamUnlockedError = RamUnlockedError.__init_from_json__(self.ramUnlockedError.to_json())
        assert isinstance(createdRamUnlockedError, RamUnlockedError)
        assert createdRamUnlockedError == self.ramUnlockedError

        with self.assertRaises(TypeError):
            RamUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamUnlockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamUnlockedError = RamUnlockedError.__init_from_bytes__(self.ramUnlockedError.to_bytes())
        assert isinstance(createdRamUnlockedError, RamUnlockedError)
        assert createdRamUnlockedError == self.ramUnlockedError

        with self.assertRaises(TypeError):
            RamUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamUnlockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramUnlockedError, attributeName, newValue)
            assert getattr(self.ramUnlockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramUnlockedError, attributeName, badValue)
            assert getattr(self.ramUnlockedError, attributeName) == newValue

            self.ramUnlockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramUnlockedError, attributeName, newValue)
            self.ramUnlockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramUnlockedError.check_attributes_conformity() == True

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
            value = getattr(self.ramUnlockedError, attributeName)
            setattr(self.ramUnlockedError, f"_{attributeName}", badValue)
            assert getattr(self.ramUnlockedError, f"check_{attributeName}_conformity")() == False
            assert self.ramUnlockedError.check_attributes_conformity() == False
            assert self.ramUnlockedError.isConform == False
            assert str(self.ramUnlockedError) == NOT_CONFORM_TEXT

            setattr(self.ramUnlockedError, f"_{attributeName}", value)
            assert getattr(self.ramUnlockedError, f"check_{attributeName}_conformity")() == True
            assert self.ramUnlockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramUnlockedError.set_target_from_instance(source) == True
        assert self.ramUnlockedError.targetId == 55
        assert self.ramUnlockedError.targetClassUuid == source.uuid
        assert self.ramUnlockedError.targetClassName == source.className
        assert self.ramUnlockedError.targetClassId == 12
        assert self.ramUnlockedError.targetClassCode == 0x120
        assert self.ramUnlockedError.targetComponentName == source.componentName
        assert self.ramUnlockedError.targetComponentType == source.componentType
        assert self.ramUnlockedError.targetSystemId == source.systemId
        assert self.ramUnlockedError.targetFolderPath == ""
        assert self.ramUnlockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUnlockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUnlockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramUnlockedError.set_target_from_instance(badSource) == False
        assert self.ramUnlockedError.targetId == 55

        source._componentName = 123
        assert self.ramUnlockedError.set_target_from_instance(source) == False

        self.ramUnlockedError.lock()
        assert self.ramUnlockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramUnlockedError.set_target_from_component(source) == True
        assert self.ramUnlockedError.targetId == 55
        assert self.ramUnlockedError.targetClassUuid == source.uuid
        assert self.ramUnlockedError.targetClassName == source.className
        assert self.ramUnlockedError.targetClassId == 12
        assert self.ramUnlockedError.targetClassCode == 0x120
        assert self.ramUnlockedError.targetComponentName == source.componentName
        assert self.ramUnlockedError.targetComponentType == source.componentType
        assert self.ramUnlockedError.targetSystemId == source.systemId
        assert self.ramUnlockedError.targetFolderPath == ""
        assert self.ramUnlockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUnlockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUnlockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramUnlockedError.set_target_from_component(badSource) == False
        assert self.ramUnlockedError.targetId == 55

        source._componentName = 123
        assert self.ramUnlockedError.set_target_from_component(source) == False

        self.ramUnlockedError.lock()
        assert self.ramUnlockedError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramUnlockedError.update({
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
        assert self.ramUnlockedError.stateName == "isActive"
        assert self.ramUnlockedError.oldState == "old"
        assert self.ramUnlockedError.newState == "new"
        assert self.ramUnlockedError.targetFolderPath == "data/new"
        assert self.ramUnlockedError.targetFolderName == "new"
        assert self.ramUnlockedError.targetFolderSize == 200
        assert self.ramUnlockedError.targetFolderFileCount == 13
        assert self.ramUnlockedError.targetStockageTotalMemory == 2000
        assert self.ramUnlockedError.targetStockageAvailableMemory == 100
        assert self.ramUnlockedError.targetStockageUsagePercentage == 95.5
        assert self.ramUnlockedError.targetComponentName == "new component"
        assert self.ramUnlockedError.targetComponentType == "soundCard"
        assert self.ramUnlockedError.targetSystemId == 8
        assert self.ramUnlockedError.targetId == 43
        assert self.ramUnlockedError.targetClassUuid == "new-target-uuid"
        assert self.ramUnlockedError.targetClassName == "NewTarget"
        assert self.ramUnlockedError.targetClassId == 11
        assert self.ramUnlockedError.targetClassCode == 257
        assert self.ramUnlockedError.description == "updated"

        assert self.ramUnlockedError.update({"unknownKey": 1}) == False
        assert self.ramUnlockedError.update("not_a_dict") == False
        assert self.ramUnlockedError.update({"readOnly": True}) == True
        assert self.ramUnlockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramUnlockedError.to_dict()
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
        assert data["checksum"] == self.ramUnlockedError.checksum
        assert "checksum" not in self.ramUnlockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamUnlockedError(readOnly=False)
        assert target.from_dict(self.ramUnlockedError.to_dict()) == True
        assert target == self.ramUnlockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramUnlockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramUnlockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramUnlockedError)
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
        assert self.ramUnlockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramUnlockedError.uuid == "restored-uuid"
        assert self.ramUnlockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramUnlockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramUnlockedError.checksum
        assert self.ramUnlockedError.restore_identity({}) == False
        assert self.ramUnlockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramUnlockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramUnlockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramUnlockedError.clone()
            assert clone.uuid != self.ramUnlockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramUnlockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamUnlockedError = self.build_ramUnlockedError(readOnly=True)
        assert lockedRamUnlockedError.unlock() == True
        assert lockedRamUnlockedError.instanceVersion == 2
        assert lockedRamUnlockedError.unlock() == False
        assert lockedRamUnlockedError.instanceVersion == 2
