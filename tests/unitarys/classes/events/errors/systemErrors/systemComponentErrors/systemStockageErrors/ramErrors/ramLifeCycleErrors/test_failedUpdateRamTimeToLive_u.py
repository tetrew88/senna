"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRamTimeToLive import *

class Test_failedUpdateRamTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateRamTimeToLive

            attribute:
                failedUpdateRamTimeToLive: class to test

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

    def build_failedUpdateRamTimeToLive(self, readOnly: bool = False):
        return FailedUpdateRamTimeToLive(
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
            eventType="failedUpdateRamTimeToLive",
            event="failed update ram time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamTimeToLive",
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
            self.failedUpdateRamTimeToLive = self.build_failedUpdateRamTimeToLive()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateRamTimeToLive, FailedUpdateRamTimeToLive)
        assert isinstance(self.failedUpdateRamTimeToLive, RamLifeCycleError)
        assert isinstance(self.failedUpdateRamTimeToLive, RamError)
        assert isinstance(self.failedUpdateRamTimeToLive, RamEvent)
        assert isinstance(self.failedUpdateRamTimeToLive, FailedUpdateSystemStockageTimeToLive)
        assert isinstance(self.failedUpdateRamTimeToLive, SystemStockageLifeCycleError)
        assert isinstance(self.failedUpdateRamTimeToLive, SystemStockageError)
        assert isinstance(self.failedUpdateRamTimeToLive, SystemStockageEvent)
        assert isinstance(self.failedUpdateRamTimeToLive, FailedUpdateFolderTimeToLive)
        assert isinstance(self.failedUpdateRamTimeToLive, FolderLifeCycleError)
        assert isinstance(self.failedUpdateRamTimeToLive, FolderError)
        assert isinstance(self.failedUpdateRamTimeToLive, FolderEvent)
        assert isinstance(self.failedUpdateRamTimeToLive, FailedUpdateSystemComponentTimeToLive)
        assert isinstance(self.failedUpdateRamTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateRamTimeToLive, SystemComponentError)
        assert isinstance(self.failedUpdateRamTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedUpdateRamTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateRamTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateRamTimeToLive, ClassError)
        assert isinstance(self.failedUpdateRamTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateRamTimeToLive, Error)
        assert isinstance(self.failedUpdateRamTimeToLive, Event)
        assert isinstance(self.failedUpdateRamTimeToLive, MainClass)
        assert isinstance(self.failedUpdateRamTimeToLive, Exception)

        assert self.failedUpdateRamTimeToLive.id == 1
        assert self.failedUpdateRamTimeToLive.targetFolderPath == "data/disk"
        assert self.failedUpdateRamTimeToLive.targetFolderName == "disk"
        assert self.failedUpdateRamTimeToLive.targetFolderSize == 100
        assert self.failedUpdateRamTimeToLive.targetFolderFileCount == 12
        assert self.failedUpdateRamTimeToLive.targetStockageTotalMemory == 1000
        assert self.failedUpdateRamTimeToLive.targetStockageAvailableMemory == 750
        assert self.failedUpdateRamTimeToLive.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateRamTimeToLive.targetComponentName == "test component"
        assert self.failedUpdateRamTimeToLive.targetComponentType == "graphicCard"
        assert self.failedUpdateRamTimeToLive.targetSystemId == 7
        assert self.failedUpdateRamTimeToLive.targetId == 42
        assert self.failedUpdateRamTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateRamTimeToLive.targetClassName == "TestTarget"
        assert self.failedUpdateRamTimeToLive.targetClassId == 10
        assert self.failedUpdateRamTimeToLive.targetClassCode == 256
        assert self.failedUpdateRamTimeToLive.eventType == "failedUpdateRamTimeToLive"
        assert self.failedUpdateRamTimeToLive.event == "failed update ram time to live"
        assert self.failedUpdateRamTimeToLive.classType == "FailedUpdateRamTimeToLive"
        assert self.failedUpdateRamTimeToLive.className == "FailedUpdateRamTimeToLive"
        assert self.failedUpdateRamTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedUpdateRamTimeToLive = FailedUpdateRamTimeToLive()
        assert defaultFailedUpdateRamTimeToLive.id == 0
        assert defaultFailedUpdateRamTimeToLive.readOnly == True
        assert defaultFailedUpdateRamTimeToLive.targetFolderPath == ""
        assert defaultFailedUpdateRamTimeToLive.targetFolderName == ""
        assert defaultFailedUpdateRamTimeToLive.targetFolderSize == -1
        assert defaultFailedUpdateRamTimeToLive.targetFolderFileCount == -1
        assert defaultFailedUpdateRamTimeToLive.targetStockageTotalMemory == -1
        assert defaultFailedUpdateRamTimeToLive.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateRamTimeToLive.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateRamTimeToLive.targetComponentName == ""
        assert defaultFailedUpdateRamTimeToLive.targetComponentType == ""
        assert defaultFailedUpdateRamTimeToLive.targetSystemId == 0
        assert defaultFailedUpdateRamTimeToLive.targetId == 0
        assert defaultFailedUpdateRamTimeToLive.targetClassUuid == ""
        assert defaultFailedUpdateRamTimeToLive.targetClassName == ""
        assert defaultFailedUpdateRamTimeToLive.targetClassId == 0
        assert defaultFailedUpdateRamTimeToLive.targetClassCode == 0
        assert defaultFailedUpdateRamTimeToLive.eventType == "ramLifeCycleError"
        assert defaultFailedUpdateRamTimeToLive.event == "failed update ram time to live"
        assert defaultFailedUpdateRamTimeToLive.eventCode == 500
        assert defaultFailedUpdateRamTimeToLive.eventLevel == 2
        assert defaultFailedUpdateRamTimeToLive.classType == "FailedUpdateRamTimeToLive"
        assert defaultFailedUpdateRamTimeToLive.className == "FailedUpdateRamTimeToLive"
        assert defaultFailedUpdateRamTimeToLive.isConform == True

        with self.assertRaises(FailedUpdateRamTimeToLive):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(RamLifeCycleError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(RamError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(RamEvent):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(FailedUpdateSystemStockageTimeToLive):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(FailedUpdateFolderTimeToLive):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedUpdateRamTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedUpdateRamTimeToLive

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
                FailedUpdateRamTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateRamTimeToLive.to_dict()
        createdFailedUpdateRamTimeToLive = FailedUpdateRamTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateRamTimeToLive, FailedUpdateRamTimeToLive)
        assert createdFailedUpdateRamTimeToLive == self.failedUpdateRamTimeToLive
        assert createdFailedUpdateRamTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateRamTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateRamTimeToLive = FailedUpdateRamTimeToLive.__init_from_json__(self.failedUpdateRamTimeToLive.to_json())
        assert isinstance(createdFailedUpdateRamTimeToLive, FailedUpdateRamTimeToLive)
        assert createdFailedUpdateRamTimeToLive == self.failedUpdateRamTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateRamTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateRamTimeToLive = FailedUpdateRamTimeToLive.__init_from_bytes__(self.failedUpdateRamTimeToLive.to_bytes())
        assert isinstance(createdFailedUpdateRamTimeToLive, FailedUpdateRamTimeToLive)
        assert createdFailedUpdateRamTimeToLive == self.failedUpdateRamTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateRamTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateRamTimeToLive, attributeName, newValue)
            assert getattr(self.failedUpdateRamTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateRamTimeToLive, attributeName, badValue)
            assert getattr(self.failedUpdateRamTimeToLive, attributeName) == newValue

            self.failedUpdateRamTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateRamTimeToLive, attributeName, newValue)
            self.failedUpdateRamTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateRamTimeToLive.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateRamTimeToLive, attributeName)
            setattr(self.failedUpdateRamTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateRamTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateRamTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateRamTimeToLive.isConform == False
            assert str(self.failedUpdateRamTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateRamTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedUpdateRamTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateRamTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateRamTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateRamTimeToLive.targetId == 55
        assert self.failedUpdateRamTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateRamTimeToLive.targetClassName == source.className
        assert self.failedUpdateRamTimeToLive.targetClassId == 12
        assert self.failedUpdateRamTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateRamTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateRamTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateRamTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateRamTimeToLive.targetFolderPath == ""
        assert self.failedUpdateRamTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedUpdateRamTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamTimeToLive.set_target_from_instance(source) == False

        self.failedUpdateRamTimeToLive.lock()
        assert self.failedUpdateRamTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateRamTimeToLive.set_target_from_component(source) == True
        assert self.failedUpdateRamTimeToLive.targetId == 55
        assert self.failedUpdateRamTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateRamTimeToLive.targetClassName == source.className
        assert self.failedUpdateRamTimeToLive.targetClassId == 12
        assert self.failedUpdateRamTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateRamTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateRamTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateRamTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateRamTimeToLive.targetFolderPath == ""
        assert self.failedUpdateRamTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamTimeToLive.set_target_from_component(badSource) == False
        assert self.failedUpdateRamTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamTimeToLive.set_target_from_component(source) == False

        self.failedUpdateRamTimeToLive.lock()
        assert self.failedUpdateRamTimeToLive.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateRamTimeToLive.update({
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
        assert self.failedUpdateRamTimeToLive.targetFolderPath == "data/new"
        assert self.failedUpdateRamTimeToLive.targetFolderName == "new"
        assert self.failedUpdateRamTimeToLive.targetFolderSize == 200
        assert self.failedUpdateRamTimeToLive.targetFolderFileCount == 13
        assert self.failedUpdateRamTimeToLive.targetStockageTotalMemory == 2000
        assert self.failedUpdateRamTimeToLive.targetStockageAvailableMemory == 100
        assert self.failedUpdateRamTimeToLive.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateRamTimeToLive.targetComponentName == "new component"
        assert self.failedUpdateRamTimeToLive.targetComponentType == "soundCard"
        assert self.failedUpdateRamTimeToLive.targetSystemId == 8
        assert self.failedUpdateRamTimeToLive.targetId == 43
        assert self.failedUpdateRamTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateRamTimeToLive.targetClassName == "NewTarget"
        assert self.failedUpdateRamTimeToLive.targetClassId == 11
        assert self.failedUpdateRamTimeToLive.targetClassCode == 257
        assert self.failedUpdateRamTimeToLive.description == "updated"

        assert self.failedUpdateRamTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedUpdateRamTimeToLive.update("not_a_dict") == False
        assert self.failedUpdateRamTimeToLive.update({"readOnly": True}) == True
        assert self.failedUpdateRamTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateRamTimeToLive.to_dict()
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
        assert data["checksum"] == self.failedUpdateRamTimeToLive.checksum
        assert "checksum" not in self.failedUpdateRamTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateRamTimeToLive(readOnly=False)
        assert target.from_dict(self.failedUpdateRamTimeToLive.to_dict()) == True
        assert target == self.failedUpdateRamTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateRamTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateRamTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateRamTimeToLive)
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
        assert self.failedUpdateRamTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateRamTimeToLive.uuid == "restored-uuid"
        assert self.failedUpdateRamTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateRamTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateRamTimeToLive.checksum
        assert self.failedUpdateRamTimeToLive.restore_identity({}) == False
        assert self.failedUpdateRamTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateRamTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateRamTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateRamTimeToLive.clone()
            assert clone.uuid != self.failedUpdateRamTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateRamTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateRamTimeToLive = self.build_failedUpdateRamTimeToLive(readOnly=True)
        assert lockedFailedUpdateRamTimeToLive.unlock() == True
        assert lockedFailedUpdateRamTimeToLive.instanceVersion == 2
        assert lockedFailedUpdateRamTimeToLive.unlock() == False
        assert lockedFailedUpdateRamTimeToLive.instanceVersion == 2
