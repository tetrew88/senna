"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramReadOnlyError import *

class Test_ramReadOnlyError_u(unittest.TestCase):
    """
        testing class of the RamReadOnlyError

            attribute:
                ramReadOnlyError: class to test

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

    def build_ramReadOnlyError(self, readOnly: bool = False):
        return RamReadOnlyError(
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
            eventType="ramReadOnlyError",
            event="ram read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamReadOnlyError",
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
            self.ramReadOnlyError = self.build_ramReadOnlyError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramReadOnlyError, RamReadOnlyError)
        assert isinstance(self.ramReadOnlyError, RamStateError)
        assert isinstance(self.ramReadOnlyError, RamError)
        assert isinstance(self.ramReadOnlyError, RamEvent)
        assert isinstance(self.ramReadOnlyError, SystemStockageReadOnlyError)
        assert isinstance(self.ramReadOnlyError, SystemStockageStateError)
        assert isinstance(self.ramReadOnlyError, SystemStockageError)
        assert isinstance(self.ramReadOnlyError, SystemStockageEvent)
        assert isinstance(self.ramReadOnlyError, FolderReadOnlyError)
        assert isinstance(self.ramReadOnlyError, FolderStateError)
        assert isinstance(self.ramReadOnlyError, FolderError)
        assert isinstance(self.ramReadOnlyError, FolderEvent)
        assert isinstance(self.ramReadOnlyError, SystemComponentReadOnlyError)
        assert isinstance(self.ramReadOnlyError, SystemComponentStateError)
        assert isinstance(self.ramReadOnlyError, SystemComponentError)
        assert isinstance(self.ramReadOnlyError, SystemComponentEvent)
        assert isinstance(self.ramReadOnlyError, ClassStateError)
        assert isinstance(self.ramReadOnlyError, ClassStateEvent)
        assert isinstance(self.ramReadOnlyError, ClassError)
        assert isinstance(self.ramReadOnlyError, ClassEvent)
        assert isinstance(self.ramReadOnlyError, Error)
        assert isinstance(self.ramReadOnlyError, Event)
        assert isinstance(self.ramReadOnlyError, MainClass)
        assert isinstance(self.ramReadOnlyError, Exception)

        assert self.ramReadOnlyError.id == 1
        assert self.ramReadOnlyError.stateName == "readOnly"
        assert self.ramReadOnlyError.oldState == "False"
        assert self.ramReadOnlyError.newState == "True"
        assert self.ramReadOnlyError.targetFolderPath == "data/disk"
        assert self.ramReadOnlyError.targetFolderName == "disk"
        assert self.ramReadOnlyError.targetFolderSize == 100
        assert self.ramReadOnlyError.targetFolderFileCount == 12
        assert self.ramReadOnlyError.targetStockageTotalMemory == 1000
        assert self.ramReadOnlyError.targetStockageAvailableMemory == 750
        assert self.ramReadOnlyError.targetStockageUsagePercentage == 25.0
        assert self.ramReadOnlyError.targetComponentName == "test component"
        assert self.ramReadOnlyError.targetComponentType == "graphicCard"
        assert self.ramReadOnlyError.targetSystemId == 7
        assert self.ramReadOnlyError.targetId == 42
        assert self.ramReadOnlyError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramReadOnlyError.targetClassName == "TestTarget"
        assert self.ramReadOnlyError.targetClassId == 10
        assert self.ramReadOnlyError.targetClassCode == 256
        assert self.ramReadOnlyError.eventType == "ramReadOnlyError"
        assert self.ramReadOnlyError.event == "ram read only error"
        assert self.ramReadOnlyError.classType == "RamReadOnlyError"
        assert self.ramReadOnlyError.className == "RamReadOnlyError"
        assert self.ramReadOnlyError.isConform == True

    def test_creation(self):
        defaultRamReadOnlyError = RamReadOnlyError()
        assert defaultRamReadOnlyError.id == 0
        assert defaultRamReadOnlyError.readOnly == True
        assert defaultRamReadOnlyError.stateName == "readOnly"
        assert defaultRamReadOnlyError.oldState == "True"
        assert defaultRamReadOnlyError.newState == "False"
        assert defaultRamReadOnlyError.targetFolderPath == ""
        assert defaultRamReadOnlyError.targetFolderName == ""
        assert defaultRamReadOnlyError.targetFolderSize == -1
        assert defaultRamReadOnlyError.targetFolderFileCount == -1
        assert defaultRamReadOnlyError.targetStockageTotalMemory == -1
        assert defaultRamReadOnlyError.targetStockageAvailableMemory == -1
        assert defaultRamReadOnlyError.targetStockageUsagePercentage == -1.0
        assert defaultRamReadOnlyError.targetComponentName == ""
        assert defaultRamReadOnlyError.targetComponentType == ""
        assert defaultRamReadOnlyError.targetSystemId == 0
        assert defaultRamReadOnlyError.targetId == 0
        assert defaultRamReadOnlyError.targetClassUuid == ""
        assert defaultRamReadOnlyError.targetClassName == ""
        assert defaultRamReadOnlyError.targetClassId == 0
        assert defaultRamReadOnlyError.targetClassCode == 0
        assert defaultRamReadOnlyError.eventType == "ramStateError"
        assert defaultRamReadOnlyError.event == "ram read only error"
        assert defaultRamReadOnlyError.eventCode == 403
        assert defaultRamReadOnlyError.eventLevel == 2
        assert defaultRamReadOnlyError.classType == "RamReadOnlyError"
        assert defaultRamReadOnlyError.className == "RamReadOnlyError"
        assert defaultRamReadOnlyError.isConform == True

        with self.assertRaises(RamReadOnlyError):
            raise defaultRamReadOnlyError
        with self.assertRaises(RamStateError):
            raise defaultRamReadOnlyError
        with self.assertRaises(RamError):
            raise defaultRamReadOnlyError
        with self.assertRaises(RamEvent):
            raise defaultRamReadOnlyError
        with self.assertRaises(SystemStockageReadOnlyError):
            raise defaultRamReadOnlyError
        with self.assertRaises(SystemStockageStateError):
            raise defaultRamReadOnlyError
        with self.assertRaises(SystemStockageError):
            raise defaultRamReadOnlyError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamReadOnlyError
        with self.assertRaises(FolderReadOnlyError):
            raise defaultRamReadOnlyError
        with self.assertRaises(FolderStateError):
            raise defaultRamReadOnlyError
        with self.assertRaises(FolderError):
            raise defaultRamReadOnlyError
        with self.assertRaises(FolderEvent):
            raise defaultRamReadOnlyError
        with self.assertRaises(SystemComponentReadOnlyError):
            raise defaultRamReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise defaultRamReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise defaultRamReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamReadOnlyError
        with self.assertRaises(ClassStateError):
            raise defaultRamReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise defaultRamReadOnlyError
        with self.assertRaises(ClassError):
            raise defaultRamReadOnlyError
        with self.assertRaises(ClassEvent):
            raise defaultRamReadOnlyError
        with self.assertRaises(Error):
            raise defaultRamReadOnlyError
        with self.assertRaises(Event):
            raise defaultRamReadOnlyError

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
                RamReadOnlyError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramReadOnlyError.to_dict()
        createdRamReadOnlyError = RamReadOnlyError.__init_from_dict__(validDict)
        assert isinstance(createdRamReadOnlyError, RamReadOnlyError)
        assert createdRamReadOnlyError == self.ramReadOnlyError
        assert createdRamReadOnlyError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamReadOnlyError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamReadOnlyError = RamReadOnlyError.__init_from_json__(self.ramReadOnlyError.to_json())
        assert isinstance(createdRamReadOnlyError, RamReadOnlyError)
        assert createdRamReadOnlyError == self.ramReadOnlyError

        with self.assertRaises(TypeError):
            RamReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamReadOnlyError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamReadOnlyError = RamReadOnlyError.__init_from_bytes__(self.ramReadOnlyError.to_bytes())
        assert isinstance(createdRamReadOnlyError, RamReadOnlyError)
        assert createdRamReadOnlyError == self.ramReadOnlyError

        with self.assertRaises(TypeError):
            RamReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamReadOnlyError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramReadOnlyError, attributeName, newValue)
            assert getattr(self.ramReadOnlyError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramReadOnlyError, attributeName, badValue)
            assert getattr(self.ramReadOnlyError, attributeName) == newValue

            self.ramReadOnlyError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramReadOnlyError, attributeName, newValue)
            self.ramReadOnlyError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramReadOnlyError.check_attributes_conformity() == True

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
            value = getattr(self.ramReadOnlyError, attributeName)
            setattr(self.ramReadOnlyError, f"_{attributeName}", badValue)
            assert getattr(self.ramReadOnlyError, f"check_{attributeName}_conformity")() == False
            assert self.ramReadOnlyError.check_attributes_conformity() == False
            assert self.ramReadOnlyError.isConform == False
            assert str(self.ramReadOnlyError) == NOT_CONFORM_TEXT

            setattr(self.ramReadOnlyError, f"_{attributeName}", value)
            assert getattr(self.ramReadOnlyError, f"check_{attributeName}_conformity")() == True
            assert self.ramReadOnlyError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramReadOnlyError.set_target_from_instance(source) == True
        assert self.ramReadOnlyError.targetId == 55
        assert self.ramReadOnlyError.targetClassUuid == source.uuid
        assert self.ramReadOnlyError.targetClassName == source.className
        assert self.ramReadOnlyError.targetClassId == 12
        assert self.ramReadOnlyError.targetClassCode == 0x120
        assert self.ramReadOnlyError.targetComponentName == source.componentName
        assert self.ramReadOnlyError.targetComponentType == source.componentType
        assert self.ramReadOnlyError.targetSystemId == source.systemId
        assert self.ramReadOnlyError.targetFolderPath == ""
        assert self.ramReadOnlyError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramReadOnlyError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramReadOnlyError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramReadOnlyError.set_target_from_instance(badSource) == False
        assert self.ramReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.ramReadOnlyError.set_target_from_instance(source) == False

        self.ramReadOnlyError.lock()
        assert self.ramReadOnlyError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramReadOnlyError.set_target_from_component(source) == True
        assert self.ramReadOnlyError.targetId == 55
        assert self.ramReadOnlyError.targetClassUuid == source.uuid
        assert self.ramReadOnlyError.targetClassName == source.className
        assert self.ramReadOnlyError.targetClassId == 12
        assert self.ramReadOnlyError.targetClassCode == 0x120
        assert self.ramReadOnlyError.targetComponentName == source.componentName
        assert self.ramReadOnlyError.targetComponentType == source.componentType
        assert self.ramReadOnlyError.targetSystemId == source.systemId
        assert self.ramReadOnlyError.targetFolderPath == ""
        assert self.ramReadOnlyError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramReadOnlyError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramReadOnlyError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramReadOnlyError.set_target_from_component(badSource) == False
        assert self.ramReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.ramReadOnlyError.set_target_from_component(source) == False

        self.ramReadOnlyError.lock()
        assert self.ramReadOnlyError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramReadOnlyError.update({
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
        assert self.ramReadOnlyError.stateName == "isActive"
        assert self.ramReadOnlyError.oldState == "old"
        assert self.ramReadOnlyError.newState == "new"
        assert self.ramReadOnlyError.targetFolderPath == "data/new"
        assert self.ramReadOnlyError.targetFolderName == "new"
        assert self.ramReadOnlyError.targetFolderSize == 200
        assert self.ramReadOnlyError.targetFolderFileCount == 13
        assert self.ramReadOnlyError.targetStockageTotalMemory == 2000
        assert self.ramReadOnlyError.targetStockageAvailableMemory == 100
        assert self.ramReadOnlyError.targetStockageUsagePercentage == 95.5
        assert self.ramReadOnlyError.targetComponentName == "new component"
        assert self.ramReadOnlyError.targetComponentType == "soundCard"
        assert self.ramReadOnlyError.targetSystemId == 8
        assert self.ramReadOnlyError.targetId == 43
        assert self.ramReadOnlyError.targetClassUuid == "new-target-uuid"
        assert self.ramReadOnlyError.targetClassName == "NewTarget"
        assert self.ramReadOnlyError.targetClassId == 11
        assert self.ramReadOnlyError.targetClassCode == 257
        assert self.ramReadOnlyError.description == "updated"

        assert self.ramReadOnlyError.update({"unknownKey": 1}) == False
        assert self.ramReadOnlyError.update("not_a_dict") == False
        assert self.ramReadOnlyError.update({"readOnly": True}) == True
        assert self.ramReadOnlyError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramReadOnlyError.to_dict()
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
        assert data["checksum"] == self.ramReadOnlyError.checksum
        assert "checksum" not in self.ramReadOnlyError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamReadOnlyError(readOnly=False)
        assert target.from_dict(self.ramReadOnlyError.to_dict()) == True
        assert target == self.ramReadOnlyError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramReadOnlyError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramReadOnlyError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramReadOnlyError)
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
        assert self.ramReadOnlyError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramReadOnlyError.uuid == "restored-uuid"
        assert self.ramReadOnlyError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramReadOnlyError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramReadOnlyError.checksum
        assert self.ramReadOnlyError.restore_identity({}) == False
        assert self.ramReadOnlyError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramReadOnlyError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramReadOnlyError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramReadOnlyError.clone()
            assert clone.uuid != self.ramReadOnlyError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramReadOnlyError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamReadOnlyError = self.build_ramReadOnlyError(readOnly=True)
        assert lockedRamReadOnlyError.unlock() == True
        assert lockedRamReadOnlyError.instanceVersion == 2
        assert lockedRamReadOnlyError.unlock() == False
        assert lockedRamReadOnlyError.instanceVersion == 2
