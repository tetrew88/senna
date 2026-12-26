"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramExpiredError import *

class Test_ramExpiredError_u(unittest.TestCase):
    """
        testing class of the RamExpiredError

            attribute:
                ramExpiredError: class to test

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

    def build_ramExpiredError(self, readOnly: bool = False):
        return RamExpiredError(
            id=1,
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
            eventType="ramExpiredError",
            event="ram expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamExpiredError",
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
            self.ramExpiredError = self.build_ramExpiredError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramExpiredError, RamExpiredError)
        assert isinstance(self.ramExpiredError, RamLifeCycleError)
        assert isinstance(self.ramExpiredError, RamError)
        assert isinstance(self.ramExpiredError, RamEvent)
        assert isinstance(self.ramExpiredError, SystemStockageExpiredError)
        assert isinstance(self.ramExpiredError, SystemStockageLifeCycleError)
        assert isinstance(self.ramExpiredError, SystemStockageError)
        assert isinstance(self.ramExpiredError, SystemStockageEvent)
        assert isinstance(self.ramExpiredError, FolderExpiredError)
        assert isinstance(self.ramExpiredError, FolderLifeCycleError)
        assert isinstance(self.ramExpiredError, FolderError)
        assert isinstance(self.ramExpiredError, FolderEvent)
        assert isinstance(self.ramExpiredError, SystemComponentExpiredError)
        assert isinstance(self.ramExpiredError, SystemComponentLifeCycleError)
        assert isinstance(self.ramExpiredError, SystemComponentError)
        assert isinstance(self.ramExpiredError, SystemComponentEvent)
        assert isinstance(self.ramExpiredError, ClassLifeCycleError)
        assert isinstance(self.ramExpiredError, ClassLifeCycleEvent)
        assert isinstance(self.ramExpiredError, ClassError)
        assert isinstance(self.ramExpiredError, ClassEvent)
        assert isinstance(self.ramExpiredError, Error)
        assert isinstance(self.ramExpiredError, Event)
        assert isinstance(self.ramExpiredError, MainClass)
        assert isinstance(self.ramExpiredError, Exception)

        assert self.ramExpiredError.id == 1
        assert self.ramExpiredError.targetFolderPath == "data/disk"
        assert self.ramExpiredError.targetFolderName == "disk"
        assert self.ramExpiredError.targetFolderSize == 100
        assert self.ramExpiredError.targetFolderFileCount == 12
        assert self.ramExpiredError.targetStockageTotalMemory == 1000
        assert self.ramExpiredError.targetStockageAvailableMemory == 750
        assert self.ramExpiredError.targetStockageUsagePercentage == 25.0
        assert self.ramExpiredError.targetComponentName == "test component"
        assert self.ramExpiredError.targetComponentType == "graphicCard"
        assert self.ramExpiredError.targetSystemId == 7
        assert self.ramExpiredError.targetId == 42
        assert self.ramExpiredError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramExpiredError.targetClassName == "TestTarget"
        assert self.ramExpiredError.targetClassId == 10
        assert self.ramExpiredError.targetClassCode == 256
        assert self.ramExpiredError.eventType == "ramExpiredError"
        assert self.ramExpiredError.event == "ram expired error"
        assert self.ramExpiredError.classType == "RamExpiredError"
        assert self.ramExpiredError.className == "RamExpiredError"
        assert self.ramExpiredError.isConform == True

    def test_creation(self):
        defaultRamExpiredError = RamExpiredError()
        assert defaultRamExpiredError.id == 0
        assert defaultRamExpiredError.readOnly == True
        assert defaultRamExpiredError.targetFolderPath == ""
        assert defaultRamExpiredError.targetFolderName == ""
        assert defaultRamExpiredError.targetFolderSize == -1
        assert defaultRamExpiredError.targetFolderFileCount == -1
        assert defaultRamExpiredError.targetStockageTotalMemory == -1
        assert defaultRamExpiredError.targetStockageAvailableMemory == -1
        assert defaultRamExpiredError.targetStockageUsagePercentage == -1.0
        assert defaultRamExpiredError.targetComponentName == ""
        assert defaultRamExpiredError.targetComponentType == ""
        assert defaultRamExpiredError.targetSystemId == 0
        assert defaultRamExpiredError.targetId == 0
        assert defaultRamExpiredError.targetClassUuid == ""
        assert defaultRamExpiredError.targetClassName == ""
        assert defaultRamExpiredError.targetClassId == 0
        assert defaultRamExpiredError.targetClassCode == 0
        assert defaultRamExpiredError.eventType == "ramLifeCycleError"
        assert defaultRamExpiredError.event == "ram expired error"
        assert defaultRamExpiredError.eventCode == 410
        assert defaultRamExpiredError.eventLevel == 2
        assert defaultRamExpiredError.classType == "RamExpiredError"
        assert defaultRamExpiredError.className == "RamExpiredError"
        assert defaultRamExpiredError.isConform == True

        with self.assertRaises(RamExpiredError):
            raise defaultRamExpiredError
        with self.assertRaises(RamLifeCycleError):
            raise defaultRamExpiredError
        with self.assertRaises(RamError):
            raise defaultRamExpiredError
        with self.assertRaises(RamEvent):
            raise defaultRamExpiredError
        with self.assertRaises(SystemStockageExpiredError):
            raise defaultRamExpiredError
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultRamExpiredError
        with self.assertRaises(SystemStockageError):
            raise defaultRamExpiredError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamExpiredError
        with self.assertRaises(FolderExpiredError):
            raise defaultRamExpiredError
        with self.assertRaises(FolderLifeCycleError):
            raise defaultRamExpiredError
        with self.assertRaises(FolderError):
            raise defaultRamExpiredError
        with self.assertRaises(FolderEvent):
            raise defaultRamExpiredError
        with self.assertRaises(SystemComponentExpiredError):
            raise defaultRamExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultRamExpiredError
        with self.assertRaises(SystemComponentError):
            raise defaultRamExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultRamExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamExpiredError
        with self.assertRaises(ClassError):
            raise defaultRamExpiredError
        with self.assertRaises(ClassEvent):
            raise defaultRamExpiredError
        with self.assertRaises(Error):
            raise defaultRamExpiredError
        with self.assertRaises(Event):
            raise defaultRamExpiredError

        for attributeName, badValue in [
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
                RamExpiredError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramExpiredError.to_dict()
        createdRamExpiredError = RamExpiredError.__init_from_dict__(validDict)
        assert isinstance(createdRamExpiredError, RamExpiredError)
        assert createdRamExpiredError == self.ramExpiredError
        assert createdRamExpiredError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamExpiredError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamExpiredError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamExpiredError = RamExpiredError.__init_from_json__(self.ramExpiredError.to_json())
        assert isinstance(createdRamExpiredError, RamExpiredError)
        assert createdRamExpiredError == self.ramExpiredError

        with self.assertRaises(TypeError):
            RamExpiredError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamExpiredError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamExpiredError = RamExpiredError.__init_from_bytes__(self.ramExpiredError.to_bytes())
        assert isinstance(createdRamExpiredError, RamExpiredError)
        assert createdRamExpiredError == self.ramExpiredError

        with self.assertRaises(TypeError):
            RamExpiredError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamExpiredError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.ramExpiredError, attributeName, newValue)
            assert getattr(self.ramExpiredError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramExpiredError, attributeName, badValue)
            assert getattr(self.ramExpiredError, attributeName) == newValue

            self.ramExpiredError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramExpiredError, attributeName, newValue)
            self.ramExpiredError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramExpiredError.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.ramExpiredError, attributeName)
            setattr(self.ramExpiredError, f"_{attributeName}", badValue)
            assert getattr(self.ramExpiredError, f"check_{attributeName}_conformity")() == False
            assert self.ramExpiredError.check_attributes_conformity() == False
            assert self.ramExpiredError.isConform == False
            assert str(self.ramExpiredError) == NOT_CONFORM_TEXT

            setattr(self.ramExpiredError, f"_{attributeName}", value)
            assert getattr(self.ramExpiredError, f"check_{attributeName}_conformity")() == True
            assert self.ramExpiredError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramExpiredError.set_target_from_instance(source) == True
        assert self.ramExpiredError.targetId == 55
        assert self.ramExpiredError.targetClassUuid == source.uuid
        assert self.ramExpiredError.targetClassName == source.className
        assert self.ramExpiredError.targetClassId == 12
        assert self.ramExpiredError.targetClassCode == 0x120
        assert self.ramExpiredError.targetComponentName == source.componentName
        assert self.ramExpiredError.targetComponentType == source.componentType
        assert self.ramExpiredError.targetSystemId == source.systemId
        assert self.ramExpiredError.targetFolderPath == ""
        assert self.ramExpiredError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramExpiredError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramExpiredError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramExpiredError.set_target_from_instance(badSource) == False
        assert self.ramExpiredError.targetId == 55

        source._componentName = 123
        assert self.ramExpiredError.set_target_from_instance(source) == False

        self.ramExpiredError.lock()
        assert self.ramExpiredError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramExpiredError.set_target_from_component(source) == True
        assert self.ramExpiredError.targetId == 55
        assert self.ramExpiredError.targetClassUuid == source.uuid
        assert self.ramExpiredError.targetClassName == source.className
        assert self.ramExpiredError.targetClassId == 12
        assert self.ramExpiredError.targetClassCode == 0x120
        assert self.ramExpiredError.targetComponentName == source.componentName
        assert self.ramExpiredError.targetComponentType == source.componentType
        assert self.ramExpiredError.targetSystemId == source.systemId
        assert self.ramExpiredError.targetFolderPath == ""
        assert self.ramExpiredError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramExpiredError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramExpiredError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramExpiredError.set_target_from_component(badSource) == False
        assert self.ramExpiredError.targetId == 55

        source._componentName = 123
        assert self.ramExpiredError.set_target_from_component(source) == False

        self.ramExpiredError.lock()
        assert self.ramExpiredError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramExpiredError.update({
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
        assert self.ramExpiredError.targetFolderPath == "data/new"
        assert self.ramExpiredError.targetFolderName == "new"
        assert self.ramExpiredError.targetFolderSize == 200
        assert self.ramExpiredError.targetFolderFileCount == 13
        assert self.ramExpiredError.targetStockageTotalMemory == 2000
        assert self.ramExpiredError.targetStockageAvailableMemory == 100
        assert self.ramExpiredError.targetStockageUsagePercentage == 95.5
        assert self.ramExpiredError.targetComponentName == "new component"
        assert self.ramExpiredError.targetComponentType == "soundCard"
        assert self.ramExpiredError.targetSystemId == 8
        assert self.ramExpiredError.targetId == 43
        assert self.ramExpiredError.targetClassUuid == "new-target-uuid"
        assert self.ramExpiredError.targetClassName == "NewTarget"
        assert self.ramExpiredError.targetClassId == 11
        assert self.ramExpiredError.targetClassCode == 257
        assert self.ramExpiredError.description == "updated"

        assert self.ramExpiredError.update({"unknownKey": 1}) == False
        assert self.ramExpiredError.update("not_a_dict") == False
        assert self.ramExpiredError.update({"readOnly": True}) == True
        assert self.ramExpiredError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramExpiredError.to_dict()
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
        assert data["checksum"] == self.ramExpiredError.checksum
        assert "checksum" not in self.ramExpiredError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamExpiredError(readOnly=False)
        assert target.from_dict(self.ramExpiredError.to_dict()) == True
        assert target == self.ramExpiredError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramExpiredError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramExpiredError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramExpiredError)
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
        assert self.ramExpiredError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramExpiredError.uuid == "restored-uuid"
        assert self.ramExpiredError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramExpiredError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramExpiredError.checksum
        assert self.ramExpiredError.restore_identity({}) == False
        assert self.ramExpiredError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramExpiredError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramExpiredError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramExpiredError.clone()
            assert clone.uuid != self.ramExpiredError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramExpiredError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamExpiredError = self.build_ramExpiredError(readOnly=True)
        assert lockedRamExpiredError.unlock() == True
        assert lockedRamExpiredError.instanceVersion == 2
        assert lockedRamExpiredError.unlock() == False
        assert lockedRamExpiredError.instanceVersion == 2
