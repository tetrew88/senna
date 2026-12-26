"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedResetRamTimeToLive import *

class Test_failedResetRamTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetRamTimeToLive

            attribute:
                failedResetRamTimeToLive: class to test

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

    def build_failedResetRamTimeToLive(self, readOnly: bool = False):
        return FailedResetRamTimeToLive(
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
            eventType="failedResetRamTimeToLive",
            event="failed reset ram time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetRamTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetRamTimeToLive",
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
            self.failedResetRamTimeToLive = self.build_failedResetRamTimeToLive()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedResetRamTimeToLive, FailedResetRamTimeToLive)
        assert isinstance(self.failedResetRamTimeToLive, RamLifeCycleError)
        assert isinstance(self.failedResetRamTimeToLive, RamError)
        assert isinstance(self.failedResetRamTimeToLive, RamEvent)
        assert isinstance(self.failedResetRamTimeToLive, FailedResetSystemStockageTimeToLive)
        assert isinstance(self.failedResetRamTimeToLive, SystemStockageLifeCycleError)
        assert isinstance(self.failedResetRamTimeToLive, SystemStockageError)
        assert isinstance(self.failedResetRamTimeToLive, SystemStockageEvent)
        assert isinstance(self.failedResetRamTimeToLive, FailedResetFolderTimeToLive)
        assert isinstance(self.failedResetRamTimeToLive, FolderLifeCycleError)
        assert isinstance(self.failedResetRamTimeToLive, FolderError)
        assert isinstance(self.failedResetRamTimeToLive, FolderEvent)
        assert isinstance(self.failedResetRamTimeToLive, FailedResetSystemComponentTimeToLive)
        assert isinstance(self.failedResetRamTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedResetRamTimeToLive, SystemComponentError)
        assert isinstance(self.failedResetRamTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedResetRamTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetRamTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetRamTimeToLive, ClassError)
        assert isinstance(self.failedResetRamTimeToLive, ClassEvent)
        assert isinstance(self.failedResetRamTimeToLive, Error)
        assert isinstance(self.failedResetRamTimeToLive, Event)
        assert isinstance(self.failedResetRamTimeToLive, MainClass)
        assert isinstance(self.failedResetRamTimeToLive, Exception)

        assert self.failedResetRamTimeToLive.id == 1
        assert self.failedResetRamTimeToLive.targetFolderPath == "data/disk"
        assert self.failedResetRamTimeToLive.targetFolderName == "disk"
        assert self.failedResetRamTimeToLive.targetFolderSize == 100
        assert self.failedResetRamTimeToLive.targetFolderFileCount == 12
        assert self.failedResetRamTimeToLive.targetStockageTotalMemory == 1000
        assert self.failedResetRamTimeToLive.targetStockageAvailableMemory == 750
        assert self.failedResetRamTimeToLive.targetStockageUsagePercentage == 25.0
        assert self.failedResetRamTimeToLive.targetComponentName == "test component"
        assert self.failedResetRamTimeToLive.targetComponentType == "graphicCard"
        assert self.failedResetRamTimeToLive.targetSystemId == 7
        assert self.failedResetRamTimeToLive.targetId == 42
        assert self.failedResetRamTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedResetRamTimeToLive.targetClassName == "TestTarget"
        assert self.failedResetRamTimeToLive.targetClassId == 10
        assert self.failedResetRamTimeToLive.targetClassCode == 256
        assert self.failedResetRamTimeToLive.eventType == "failedResetRamTimeToLive"
        assert self.failedResetRamTimeToLive.event == "failed reset ram time to live"
        assert self.failedResetRamTimeToLive.classType == "FailedResetRamTimeToLive"
        assert self.failedResetRamTimeToLive.className == "FailedResetRamTimeToLive"
        assert self.failedResetRamTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedResetRamTimeToLive = FailedResetRamTimeToLive()
        assert defaultFailedResetRamTimeToLive.id == 0
        assert defaultFailedResetRamTimeToLive.readOnly == True
        assert defaultFailedResetRamTimeToLive.targetFolderPath == ""
        assert defaultFailedResetRamTimeToLive.targetFolderName == ""
        assert defaultFailedResetRamTimeToLive.targetFolderSize == -1
        assert defaultFailedResetRamTimeToLive.targetFolderFileCount == -1
        assert defaultFailedResetRamTimeToLive.targetStockageTotalMemory == -1
        assert defaultFailedResetRamTimeToLive.targetStockageAvailableMemory == -1
        assert defaultFailedResetRamTimeToLive.targetStockageUsagePercentage == -1.0
        assert defaultFailedResetRamTimeToLive.targetComponentName == ""
        assert defaultFailedResetRamTimeToLive.targetComponentType == ""
        assert defaultFailedResetRamTimeToLive.targetSystemId == 0
        assert defaultFailedResetRamTimeToLive.targetId == 0
        assert defaultFailedResetRamTimeToLive.targetClassUuid == ""
        assert defaultFailedResetRamTimeToLive.targetClassName == ""
        assert defaultFailedResetRamTimeToLive.targetClassId == 0
        assert defaultFailedResetRamTimeToLive.targetClassCode == 0
        assert defaultFailedResetRamTimeToLive.eventType == "ramLifeCycleError"
        assert defaultFailedResetRamTimeToLive.event == "failed reset ram time to live"
        assert defaultFailedResetRamTimeToLive.eventCode == 500
        assert defaultFailedResetRamTimeToLive.eventLevel == 2
        assert defaultFailedResetRamTimeToLive.classType == "FailedResetRamTimeToLive"
        assert defaultFailedResetRamTimeToLive.className == "FailedResetRamTimeToLive"
        assert defaultFailedResetRamTimeToLive.isConform == True

        with self.assertRaises(FailedResetRamTimeToLive):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(RamLifeCycleError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(RamError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(RamEvent):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(FailedResetSystemStockageTimeToLive):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(SystemStockageError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(FailedResetFolderTimeToLive):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(FolderError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(FolderEvent):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(FailedResetSystemComponentTimeToLive):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedResetRamTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedResetRamTimeToLive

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
                FailedResetRamTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedResetRamTimeToLive.to_dict()
        createdFailedResetRamTimeToLive = FailedResetRamTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedResetRamTimeToLive, FailedResetRamTimeToLive)
        assert createdFailedResetRamTimeToLive == self.failedResetRamTimeToLive
        assert createdFailedResetRamTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedResetRamTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetRamTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedResetRamTimeToLive = FailedResetRamTimeToLive.__init_from_json__(self.failedResetRamTimeToLive.to_json())
        assert isinstance(createdFailedResetRamTimeToLive, FailedResetRamTimeToLive)
        assert createdFailedResetRamTimeToLive == self.failedResetRamTimeToLive

        with self.assertRaises(TypeError):
            FailedResetRamTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetRamTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedResetRamTimeToLive = FailedResetRamTimeToLive.__init_from_bytes__(self.failedResetRamTimeToLive.to_bytes())
        assert isinstance(createdFailedResetRamTimeToLive, FailedResetRamTimeToLive)
        assert createdFailedResetRamTimeToLive == self.failedResetRamTimeToLive

        with self.assertRaises(TypeError):
            FailedResetRamTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetRamTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedResetRamTimeToLive, attributeName, newValue)
            assert getattr(self.failedResetRamTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetRamTimeToLive, attributeName, badValue)
            assert getattr(self.failedResetRamTimeToLive, attributeName) == newValue

            self.failedResetRamTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedResetRamTimeToLive, attributeName, newValue)
            self.failedResetRamTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedResetRamTimeToLive.check_attributes_conformity() == True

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
            value = getattr(self.failedResetRamTimeToLive, attributeName)
            setattr(self.failedResetRamTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedResetRamTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedResetRamTimeToLive.check_attributes_conformity() == False
            assert self.failedResetRamTimeToLive.isConform == False
            assert str(self.failedResetRamTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedResetRamTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedResetRamTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedResetRamTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedResetRamTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetRamTimeToLive.targetId == 55
        assert self.failedResetRamTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetRamTimeToLive.targetClassName == source.className
        assert self.failedResetRamTimeToLive.targetClassId == 12
        assert self.failedResetRamTimeToLive.targetClassCode == 0x120
        assert self.failedResetRamTimeToLive.targetComponentName == source.componentName
        assert self.failedResetRamTimeToLive.targetComponentType == source.componentType
        assert self.failedResetRamTimeToLive.targetSystemId == source.systemId
        assert self.failedResetRamTimeToLive.targetFolderPath == ""
        assert self.failedResetRamTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedResetRamTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedResetRamTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedResetRamTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedResetRamTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetRamTimeToLive.set_target_from_instance(source) == False

        self.failedResetRamTimeToLive.lock()
        assert self.failedResetRamTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedResetRamTimeToLive.set_target_from_component(source) == True
        assert self.failedResetRamTimeToLive.targetId == 55
        assert self.failedResetRamTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetRamTimeToLive.targetClassName == source.className
        assert self.failedResetRamTimeToLive.targetClassId == 12
        assert self.failedResetRamTimeToLive.targetClassCode == 0x120
        assert self.failedResetRamTimeToLive.targetComponentName == source.componentName
        assert self.failedResetRamTimeToLive.targetComponentType == source.componentType
        assert self.failedResetRamTimeToLive.targetSystemId == source.systemId
        assert self.failedResetRamTimeToLive.targetFolderPath == ""
        assert self.failedResetRamTimeToLive.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedResetRamTimeToLive.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedResetRamTimeToLive.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedResetRamTimeToLive.set_target_from_component(badSource) == False
        assert self.failedResetRamTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetRamTimeToLive.set_target_from_component(source) == False

        self.failedResetRamTimeToLive.lock()
        assert self.failedResetRamTimeToLive.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedResetRamTimeToLive.update({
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
        assert self.failedResetRamTimeToLive.targetFolderPath == "data/new"
        assert self.failedResetRamTimeToLive.targetFolderName == "new"
        assert self.failedResetRamTimeToLive.targetFolderSize == 200
        assert self.failedResetRamTimeToLive.targetFolderFileCount == 13
        assert self.failedResetRamTimeToLive.targetStockageTotalMemory == 2000
        assert self.failedResetRamTimeToLive.targetStockageAvailableMemory == 100
        assert self.failedResetRamTimeToLive.targetStockageUsagePercentage == 95.5
        assert self.failedResetRamTimeToLive.targetComponentName == "new component"
        assert self.failedResetRamTimeToLive.targetComponentType == "soundCard"
        assert self.failedResetRamTimeToLive.targetSystemId == 8
        assert self.failedResetRamTimeToLive.targetId == 43
        assert self.failedResetRamTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedResetRamTimeToLive.targetClassName == "NewTarget"
        assert self.failedResetRamTimeToLive.targetClassId == 11
        assert self.failedResetRamTimeToLive.targetClassCode == 257
        assert self.failedResetRamTimeToLive.description == "updated"

        assert self.failedResetRamTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedResetRamTimeToLive.update("not_a_dict") == False
        assert self.failedResetRamTimeToLive.update({"readOnly": True}) == True
        assert self.failedResetRamTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedResetRamTimeToLive.to_dict()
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
        assert data["checksum"] == self.failedResetRamTimeToLive.checksum
        assert "checksum" not in self.failedResetRamTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedResetRamTimeToLive(readOnly=False)
        assert target.from_dict(self.failedResetRamTimeToLive.to_dict()) == True
        assert target == self.failedResetRamTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedResetRamTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedResetRamTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedResetRamTimeToLive)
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
        assert self.failedResetRamTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedResetRamTimeToLive.uuid == "restored-uuid"
        assert self.failedResetRamTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedResetRamTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedResetRamTimeToLive.checksum
        assert self.failedResetRamTimeToLive.restore_identity({}) == False
        assert self.failedResetRamTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedResetRamTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedResetRamTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedResetRamTimeToLive.clone()
            assert clone.uuid != self.failedResetRamTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedResetRamTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedResetRamTimeToLive = self.build_failedResetRamTimeToLive(readOnly=True)
        assert lockedFailedResetRamTimeToLive.unlock() == True
        assert lockedFailedResetRamTimeToLive.instanceVersion == 2
        assert lockedFailedResetRamTimeToLive.unlock() == False
        assert lockedFailedResetRamTimeToLive.instanceVersion == 2
