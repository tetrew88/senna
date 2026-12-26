"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedRefreshRam import *

class Test_failedRefreshRam_u(unittest.TestCase):
    """
        testing class of the FailedRefreshRam

            attribute:
                failedRefreshRam: class to test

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

    def build_failedRefreshRam(self, readOnly: bool = False):
        return FailedRefreshRam(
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
            eventType="failedRefreshRam",
            event="failed refresh ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshRam",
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
            self.failedRefreshRam = self.build_failedRefreshRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRefreshRam, FailedRefreshRam)
        assert isinstance(self.failedRefreshRam, RamLifeCycleError)
        assert isinstance(self.failedRefreshRam, RamError)
        assert isinstance(self.failedRefreshRam, RamEvent)
        assert isinstance(self.failedRefreshRam, FailedRefreshSystemStockage)
        assert isinstance(self.failedRefreshRam, SystemStockageLifeCycleError)
        assert isinstance(self.failedRefreshRam, SystemStockageError)
        assert isinstance(self.failedRefreshRam, SystemStockageEvent)
        assert isinstance(self.failedRefreshRam, FolderLifeCycleError)
        assert isinstance(self.failedRefreshRam, FolderError)
        assert isinstance(self.failedRefreshRam, FolderEvent)
        assert isinstance(self.failedRefreshRam, FailedRefreshSystemComponent)
        assert isinstance(self.failedRefreshRam, SystemComponentLifeCycleError)
        assert isinstance(self.failedRefreshRam, SystemComponentError)
        assert isinstance(self.failedRefreshRam, SystemComponentEvent)
        assert isinstance(self.failedRefreshRam, ClassLifeCycleError)
        assert isinstance(self.failedRefreshRam, ClassLifeCycleEvent)
        assert isinstance(self.failedRefreshRam, ClassError)
        assert isinstance(self.failedRefreshRam, ClassEvent)
        assert isinstance(self.failedRefreshRam, Error)
        assert isinstance(self.failedRefreshRam, Event)
        assert isinstance(self.failedRefreshRam, MainClass)
        assert isinstance(self.failedRefreshRam, Exception)

        assert self.failedRefreshRam.id == 1
        assert self.failedRefreshRam.targetFolderPath == "data/disk"
        assert self.failedRefreshRam.targetFolderName == "disk"
        assert self.failedRefreshRam.targetFolderSize == 100
        assert self.failedRefreshRam.targetFolderFileCount == 12
        assert self.failedRefreshRam.targetStockageTotalMemory == 1000
        assert self.failedRefreshRam.targetStockageAvailableMemory == 750
        assert self.failedRefreshRam.targetStockageUsagePercentage == 25.0
        assert self.failedRefreshRam.targetComponentName == "test component"
        assert self.failedRefreshRam.targetComponentType == "graphicCard"
        assert self.failedRefreshRam.targetSystemId == 7
        assert self.failedRefreshRam.targetId == 42
        assert self.failedRefreshRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRefreshRam.targetClassName == "TestTarget"
        assert self.failedRefreshRam.targetClassId == 10
        assert self.failedRefreshRam.targetClassCode == 256
        assert self.failedRefreshRam.eventType == "failedRefreshRam"
        assert self.failedRefreshRam.event == "failed refresh ram"
        assert self.failedRefreshRam.classType == "FailedRefreshRam"
        assert self.failedRefreshRam.className == "FailedRefreshRam"
        assert self.failedRefreshRam.isConform == True

    def test_creation(self):
        defaultFailedRefreshRam = FailedRefreshRam()
        assert defaultFailedRefreshRam.id == 0
        assert defaultFailedRefreshRam.readOnly == True
        assert defaultFailedRefreshRam.targetFolderPath == ""
        assert defaultFailedRefreshRam.targetFolderName == ""
        assert defaultFailedRefreshRam.targetFolderSize == -1
        assert defaultFailedRefreshRam.targetFolderFileCount == -1
        assert defaultFailedRefreshRam.targetStockageTotalMemory == -1
        assert defaultFailedRefreshRam.targetStockageAvailableMemory == -1
        assert defaultFailedRefreshRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedRefreshRam.targetComponentName == ""
        assert defaultFailedRefreshRam.targetComponentType == ""
        assert defaultFailedRefreshRam.targetSystemId == 0
        assert defaultFailedRefreshRam.targetId == 0
        assert defaultFailedRefreshRam.targetClassUuid == ""
        assert defaultFailedRefreshRam.targetClassName == ""
        assert defaultFailedRefreshRam.targetClassId == 0
        assert defaultFailedRefreshRam.targetClassCode == 0
        assert defaultFailedRefreshRam.eventType == "ramLifeCycleError"
        assert defaultFailedRefreshRam.event == "failed refresh ram"
        assert defaultFailedRefreshRam.eventCode == 500
        assert defaultFailedRefreshRam.eventLevel == 2
        assert defaultFailedRefreshRam.classType == "FailedRefreshRam"
        assert defaultFailedRefreshRam.className == "FailedRefreshRam"
        assert defaultFailedRefreshRam.isConform == True

        with self.assertRaises(FailedRefreshRam):
            raise defaultFailedRefreshRam
        with self.assertRaises(RamLifeCycleError):
            raise defaultFailedRefreshRam
        with self.assertRaises(RamError):
            raise defaultFailedRefreshRam
        with self.assertRaises(RamEvent):
            raise defaultFailedRefreshRam
        with self.assertRaises(FailedRefreshSystemStockage):
            raise defaultFailedRefreshRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedRefreshRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedRefreshRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedRefreshRam
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedRefreshRam
        with self.assertRaises(FolderError):
            raise defaultFailedRefreshRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedRefreshRam
        with self.assertRaises(FailedRefreshSystemComponent):
            raise defaultFailedRefreshRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedRefreshRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRefreshRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRefreshRam
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedRefreshRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedRefreshRam
        with self.assertRaises(ClassError):
            raise defaultFailedRefreshRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedRefreshRam
        with self.assertRaises(Error):
            raise defaultFailedRefreshRam
        with self.assertRaises(Event):
            raise defaultFailedRefreshRam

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
                FailedRefreshRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRefreshRam.to_dict()
        createdFailedRefreshRam = FailedRefreshRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedRefreshRam, FailedRefreshRam)
        assert createdFailedRefreshRam == self.failedRefreshRam
        assert createdFailedRefreshRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRefreshRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRefreshRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRefreshRam = FailedRefreshRam.__init_from_json__(self.failedRefreshRam.to_json())
        assert isinstance(createdFailedRefreshRam, FailedRefreshRam)
        assert createdFailedRefreshRam == self.failedRefreshRam

        with self.assertRaises(TypeError):
            FailedRefreshRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRefreshRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRefreshRam = FailedRefreshRam.__init_from_bytes__(self.failedRefreshRam.to_bytes())
        assert isinstance(createdFailedRefreshRam, FailedRefreshRam)
        assert createdFailedRefreshRam == self.failedRefreshRam

        with self.assertRaises(TypeError):
            FailedRefreshRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRefreshRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRefreshRam, attributeName, newValue)
            assert getattr(self.failedRefreshRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRefreshRam, attributeName, badValue)
            assert getattr(self.failedRefreshRam, attributeName) == newValue

            self.failedRefreshRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRefreshRam, attributeName, newValue)
            self.failedRefreshRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRefreshRam.check_attributes_conformity() == True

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
            value = getattr(self.failedRefreshRam, attributeName)
            setattr(self.failedRefreshRam, f"_{attributeName}", badValue)
            assert getattr(self.failedRefreshRam, f"check_{attributeName}_conformity")() == False
            assert self.failedRefreshRam.check_attributes_conformity() == False
            assert self.failedRefreshRam.isConform == False
            assert str(self.failedRefreshRam) == NOT_CONFORM_TEXT

            setattr(self.failedRefreshRam, f"_{attributeName}", value)
            assert getattr(self.failedRefreshRam, f"check_{attributeName}_conformity")() == True
            assert self.failedRefreshRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRefreshRam.set_target_from_instance(source) == True
        assert self.failedRefreshRam.targetId == 55
        assert self.failedRefreshRam.targetClassUuid == source.uuid
        assert self.failedRefreshRam.targetClassName == source.className
        assert self.failedRefreshRam.targetClassId == 12
        assert self.failedRefreshRam.targetClassCode == 0x120
        assert self.failedRefreshRam.targetComponentName == source.componentName
        assert self.failedRefreshRam.targetComponentType == source.componentType
        assert self.failedRefreshRam.targetSystemId == source.systemId
        assert self.failedRefreshRam.targetFolderPath == ""
        assert self.failedRefreshRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRefreshRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRefreshRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedRefreshRam.set_target_from_instance(badSource) == False
        assert self.failedRefreshRam.targetId == 55

        source._componentName = 123
        assert self.failedRefreshRam.set_target_from_instance(source) == False

        self.failedRefreshRam.lock()
        assert self.failedRefreshRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRefreshRam.set_target_from_component(source) == True
        assert self.failedRefreshRam.targetId == 55
        assert self.failedRefreshRam.targetClassUuid == source.uuid
        assert self.failedRefreshRam.targetClassName == source.className
        assert self.failedRefreshRam.targetClassId == 12
        assert self.failedRefreshRam.targetClassCode == 0x120
        assert self.failedRefreshRam.targetComponentName == source.componentName
        assert self.failedRefreshRam.targetComponentType == source.componentType
        assert self.failedRefreshRam.targetSystemId == source.systemId
        assert self.failedRefreshRam.targetFolderPath == ""
        assert self.failedRefreshRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRefreshRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRefreshRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedRefreshRam.set_target_from_component(badSource) == False
        assert self.failedRefreshRam.targetId == 55

        source._componentName = 123
        assert self.failedRefreshRam.set_target_from_component(source) == False

        self.failedRefreshRam.lock()
        assert self.failedRefreshRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRefreshRam.update({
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
        assert self.failedRefreshRam.targetFolderPath == "data/new"
        assert self.failedRefreshRam.targetFolderName == "new"
        assert self.failedRefreshRam.targetFolderSize == 200
        assert self.failedRefreshRam.targetFolderFileCount == 13
        assert self.failedRefreshRam.targetStockageTotalMemory == 2000
        assert self.failedRefreshRam.targetStockageAvailableMemory == 100
        assert self.failedRefreshRam.targetStockageUsagePercentage == 95.5
        assert self.failedRefreshRam.targetComponentName == "new component"
        assert self.failedRefreshRam.targetComponentType == "soundCard"
        assert self.failedRefreshRam.targetSystemId == 8
        assert self.failedRefreshRam.targetId == 43
        assert self.failedRefreshRam.targetClassUuid == "new-target-uuid"
        assert self.failedRefreshRam.targetClassName == "NewTarget"
        assert self.failedRefreshRam.targetClassId == 11
        assert self.failedRefreshRam.targetClassCode == 257
        assert self.failedRefreshRam.description == "updated"

        assert self.failedRefreshRam.update({"unknownKey": 1}) == False
        assert self.failedRefreshRam.update("not_a_dict") == False
        assert self.failedRefreshRam.update({"readOnly": True}) == True
        assert self.failedRefreshRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRefreshRam.to_dict()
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
        assert data["checksum"] == self.failedRefreshRam.checksum
        assert "checksum" not in self.failedRefreshRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRefreshRam(readOnly=False)
        assert target.from_dict(self.failedRefreshRam.to_dict()) == True
        assert target == self.failedRefreshRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRefreshRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRefreshRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRefreshRam)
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
        assert self.failedRefreshRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRefreshRam.uuid == "restored-uuid"
        assert self.failedRefreshRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRefreshRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRefreshRam.checksum
        assert self.failedRefreshRam.restore_identity({}) == False
        assert self.failedRefreshRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRefreshRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRefreshRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRefreshRam.clone()
            assert clone.uuid != self.failedRefreshRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRefreshRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRefreshRam = self.build_failedRefreshRam(readOnly=True)
        assert lockedFailedRefreshRam.unlock() == True
        assert lockedFailedRefreshRam.instanceVersion == 2
        assert lockedFailedRefreshRam.unlock() == False
        assert lockedFailedRefreshRam.instanceVersion == 2
