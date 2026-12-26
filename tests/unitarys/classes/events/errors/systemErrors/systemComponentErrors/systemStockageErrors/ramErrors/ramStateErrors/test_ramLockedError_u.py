"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramLockedError import *

class Test_ramLockedError_u(unittest.TestCase):
    """
        testing class of the RamLockedError

            attribute:
                ramLockedError: class to test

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

    def build_ramLockedError(self, readOnly: bool = False):
        return RamLockedError(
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
            eventType="ramLockedError",
            event="ram locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamLockedError",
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
            self.ramLockedError = self.build_ramLockedError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramLockedError, RamLockedError)
        assert isinstance(self.ramLockedError, RamStateError)
        assert isinstance(self.ramLockedError, RamError)
        assert isinstance(self.ramLockedError, RamEvent)
        assert isinstance(self.ramLockedError, SystemStockageLockedError)
        assert isinstance(self.ramLockedError, SystemStockageStateError)
        assert isinstance(self.ramLockedError, SystemStockageError)
        assert isinstance(self.ramLockedError, SystemStockageEvent)
        assert isinstance(self.ramLockedError, FolderLockedError)
        assert isinstance(self.ramLockedError, FolderStateError)
        assert isinstance(self.ramLockedError, FolderError)
        assert isinstance(self.ramLockedError, FolderEvent)
        assert isinstance(self.ramLockedError, SystemComponentLockedError)
        assert isinstance(self.ramLockedError, SystemComponentStateError)
        assert isinstance(self.ramLockedError, SystemComponentError)
        assert isinstance(self.ramLockedError, SystemComponentEvent)
        assert isinstance(self.ramLockedError, ClassStateError)
        assert isinstance(self.ramLockedError, ClassStateEvent)
        assert isinstance(self.ramLockedError, ClassError)
        assert isinstance(self.ramLockedError, ClassEvent)
        assert isinstance(self.ramLockedError, Error)
        assert isinstance(self.ramLockedError, Event)
        assert isinstance(self.ramLockedError, MainClass)
        assert isinstance(self.ramLockedError, Exception)

        assert self.ramLockedError.id == 1
        assert self.ramLockedError.stateName == "readOnly"
        assert self.ramLockedError.oldState == "False"
        assert self.ramLockedError.newState == "True"
        assert self.ramLockedError.targetFolderPath == "data/disk"
        assert self.ramLockedError.targetFolderName == "disk"
        assert self.ramLockedError.targetFolderSize == 100
        assert self.ramLockedError.targetFolderFileCount == 12
        assert self.ramLockedError.targetStockageTotalMemory == 1000
        assert self.ramLockedError.targetStockageAvailableMemory == 750
        assert self.ramLockedError.targetStockageUsagePercentage == 25.0
        assert self.ramLockedError.targetComponentName == "test component"
        assert self.ramLockedError.targetComponentType == "graphicCard"
        assert self.ramLockedError.targetSystemId == 7
        assert self.ramLockedError.targetId == 42
        assert self.ramLockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramLockedError.targetClassName == "TestTarget"
        assert self.ramLockedError.targetClassId == 10
        assert self.ramLockedError.targetClassCode == 256
        assert self.ramLockedError.eventType == "ramLockedError"
        assert self.ramLockedError.event == "ram locked error"
        assert self.ramLockedError.classType == "RamLockedError"
        assert self.ramLockedError.className == "RamLockedError"
        assert self.ramLockedError.isConform == True

    def test_creation(self):
        defaultRamLockedError = RamLockedError()
        assert defaultRamLockedError.id == 0
        assert defaultRamLockedError.readOnly == True
        assert defaultRamLockedError.stateName == "readOnly"
        assert defaultRamLockedError.oldState == "True"
        assert defaultRamLockedError.newState == "False"
        assert defaultRamLockedError.targetFolderPath == ""
        assert defaultRamLockedError.targetFolderName == ""
        assert defaultRamLockedError.targetFolderSize == -1
        assert defaultRamLockedError.targetFolderFileCount == -1
        assert defaultRamLockedError.targetStockageTotalMemory == -1
        assert defaultRamLockedError.targetStockageAvailableMemory == -1
        assert defaultRamLockedError.targetStockageUsagePercentage == -1.0
        assert defaultRamLockedError.targetComponentName == ""
        assert defaultRamLockedError.targetComponentType == ""
        assert defaultRamLockedError.targetSystemId == 0
        assert defaultRamLockedError.targetId == 0
        assert defaultRamLockedError.targetClassUuid == ""
        assert defaultRamLockedError.targetClassName == ""
        assert defaultRamLockedError.targetClassId == 0
        assert defaultRamLockedError.targetClassCode == 0
        assert defaultRamLockedError.eventType == "ramStateError"
        assert defaultRamLockedError.event == "ram locked error"
        assert defaultRamLockedError.eventCode == 423
        assert defaultRamLockedError.eventLevel == 2
        assert defaultRamLockedError.classType == "RamLockedError"
        assert defaultRamLockedError.className == "RamLockedError"
        assert defaultRamLockedError.isConform == True

        with self.assertRaises(RamLockedError):
            raise defaultRamLockedError
        with self.assertRaises(RamStateError):
            raise defaultRamLockedError
        with self.assertRaises(RamError):
            raise defaultRamLockedError
        with self.assertRaises(RamEvent):
            raise defaultRamLockedError
        with self.assertRaises(SystemStockageLockedError):
            raise defaultRamLockedError
        with self.assertRaises(SystemStockageStateError):
            raise defaultRamLockedError
        with self.assertRaises(SystemStockageError):
            raise defaultRamLockedError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamLockedError
        with self.assertRaises(FolderLockedError):
            raise defaultRamLockedError
        with self.assertRaises(FolderStateError):
            raise defaultRamLockedError
        with self.assertRaises(FolderError):
            raise defaultRamLockedError
        with self.assertRaises(FolderEvent):
            raise defaultRamLockedError
        with self.assertRaises(SystemComponentLockedError):
            raise defaultRamLockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultRamLockedError
        with self.assertRaises(SystemComponentError):
            raise defaultRamLockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamLockedError
        with self.assertRaises(ClassStateError):
            raise defaultRamLockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultRamLockedError
        with self.assertRaises(ClassError):
            raise defaultRamLockedError
        with self.assertRaises(ClassEvent):
            raise defaultRamLockedError
        with self.assertRaises(Error):
            raise defaultRamLockedError
        with self.assertRaises(Event):
            raise defaultRamLockedError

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
                RamLockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramLockedError.to_dict()
        createdRamLockedError = RamLockedError.__init_from_dict__(validDict)
        assert isinstance(createdRamLockedError, RamLockedError)
        assert createdRamLockedError == self.ramLockedError
        assert createdRamLockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamLockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamLockedError = RamLockedError.__init_from_json__(self.ramLockedError.to_json())
        assert isinstance(createdRamLockedError, RamLockedError)
        assert createdRamLockedError == self.ramLockedError

        with self.assertRaises(TypeError):
            RamLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamLockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamLockedError = RamLockedError.__init_from_bytes__(self.ramLockedError.to_bytes())
        assert isinstance(createdRamLockedError, RamLockedError)
        assert createdRamLockedError == self.ramLockedError

        with self.assertRaises(TypeError):
            RamLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamLockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramLockedError, attributeName, newValue)
            assert getattr(self.ramLockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramLockedError, attributeName, badValue)
            assert getattr(self.ramLockedError, attributeName) == newValue

            self.ramLockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramLockedError, attributeName, newValue)
            self.ramLockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramLockedError.check_attributes_conformity() == True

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
            value = getattr(self.ramLockedError, attributeName)
            setattr(self.ramLockedError, f"_{attributeName}", badValue)
            assert getattr(self.ramLockedError, f"check_{attributeName}_conformity")() == False
            assert self.ramLockedError.check_attributes_conformity() == False
            assert self.ramLockedError.isConform == False
            assert str(self.ramLockedError) == NOT_CONFORM_TEXT

            setattr(self.ramLockedError, f"_{attributeName}", value)
            assert getattr(self.ramLockedError, f"check_{attributeName}_conformity")() == True
            assert self.ramLockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramLockedError.set_target_from_instance(source) == True
        assert self.ramLockedError.targetId == 55
        assert self.ramLockedError.targetClassUuid == source.uuid
        assert self.ramLockedError.targetClassName == source.className
        assert self.ramLockedError.targetClassId == 12
        assert self.ramLockedError.targetClassCode == 0x120
        assert self.ramLockedError.targetComponentName == source.componentName
        assert self.ramLockedError.targetComponentType == source.componentType
        assert self.ramLockedError.targetSystemId == source.systemId
        assert self.ramLockedError.targetFolderPath == ""
        assert self.ramLockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramLockedError.set_target_from_instance(badSource) == False
        assert self.ramLockedError.targetId == 55

        source._componentName = 123
        assert self.ramLockedError.set_target_from_instance(source) == False

        self.ramLockedError.lock()
        assert self.ramLockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramLockedError.set_target_from_component(source) == True
        assert self.ramLockedError.targetId == 55
        assert self.ramLockedError.targetClassUuid == source.uuid
        assert self.ramLockedError.targetClassName == source.className
        assert self.ramLockedError.targetClassId == 12
        assert self.ramLockedError.targetClassCode == 0x120
        assert self.ramLockedError.targetComponentName == source.componentName
        assert self.ramLockedError.targetComponentType == source.componentType
        assert self.ramLockedError.targetSystemId == source.systemId
        assert self.ramLockedError.targetFolderPath == ""
        assert self.ramLockedError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLockedError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLockedError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramLockedError.set_target_from_component(badSource) == False
        assert self.ramLockedError.targetId == 55

        source._componentName = 123
        assert self.ramLockedError.set_target_from_component(source) == False

        self.ramLockedError.lock()
        assert self.ramLockedError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramLockedError.update({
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
        assert self.ramLockedError.stateName == "isActive"
        assert self.ramLockedError.oldState == "old"
        assert self.ramLockedError.newState == "new"
        assert self.ramLockedError.targetFolderPath == "data/new"
        assert self.ramLockedError.targetFolderName == "new"
        assert self.ramLockedError.targetFolderSize == 200
        assert self.ramLockedError.targetFolderFileCount == 13
        assert self.ramLockedError.targetStockageTotalMemory == 2000
        assert self.ramLockedError.targetStockageAvailableMemory == 100
        assert self.ramLockedError.targetStockageUsagePercentage == 95.5
        assert self.ramLockedError.targetComponentName == "new component"
        assert self.ramLockedError.targetComponentType == "soundCard"
        assert self.ramLockedError.targetSystemId == 8
        assert self.ramLockedError.targetId == 43
        assert self.ramLockedError.targetClassUuid == "new-target-uuid"
        assert self.ramLockedError.targetClassName == "NewTarget"
        assert self.ramLockedError.targetClassId == 11
        assert self.ramLockedError.targetClassCode == 257
        assert self.ramLockedError.description == "updated"

        assert self.ramLockedError.update({"unknownKey": 1}) == False
        assert self.ramLockedError.update("not_a_dict") == False
        assert self.ramLockedError.update({"readOnly": True}) == True
        assert self.ramLockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramLockedError.to_dict()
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
        assert data["checksum"] == self.ramLockedError.checksum
        assert "checksum" not in self.ramLockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamLockedError(readOnly=False)
        assert target.from_dict(self.ramLockedError.to_dict()) == True
        assert target == self.ramLockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramLockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramLockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramLockedError)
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
        assert self.ramLockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramLockedError.uuid == "restored-uuid"
        assert self.ramLockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramLockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramLockedError.checksum
        assert self.ramLockedError.restore_identity({}) == False
        assert self.ramLockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramLockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramLockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramLockedError.clone()
            assert clone.uuid != self.ramLockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramLockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamLockedError = self.build_ramLockedError(readOnly=True)
        assert lockedRamLockedError.unlock() == True
        assert lockedRamLockedError.instanceVersion == 2
        assert lockedRamLockedError.unlock() == False
        assert lockedRamLockedError.instanceVersion == 2
