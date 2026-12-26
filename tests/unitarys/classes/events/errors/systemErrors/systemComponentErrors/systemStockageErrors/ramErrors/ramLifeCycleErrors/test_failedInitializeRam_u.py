"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedInitializeRam import *

class Test_failedInitializeRam_u(unittest.TestCase):
    """
        testing class of the FailedInitializeRam

            attribute:
                failedInitializeRam: class to test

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

    def build_failedInitializeRam(self, readOnly: bool = False):
        return FailedInitializeRam(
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
            eventType="failedInitializeRam",
            event="failed initialize ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeRam",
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
            self.failedInitializeRam = self.build_failedInitializeRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInitializeRam, FailedInitializeRam)
        assert isinstance(self.failedInitializeRam, RamLifeCycleError)
        assert isinstance(self.failedInitializeRam, RamError)
        assert isinstance(self.failedInitializeRam, RamEvent)
        assert isinstance(self.failedInitializeRam, FailedInitializeSystemStockage)
        assert isinstance(self.failedInitializeRam, SystemStockageLifeCycleError)
        assert isinstance(self.failedInitializeRam, SystemStockageError)
        assert isinstance(self.failedInitializeRam, SystemStockageEvent)
        assert isinstance(self.failedInitializeRam, FailedInitializeFolder)
        assert isinstance(self.failedInitializeRam, FolderLifeCycleError)
        assert isinstance(self.failedInitializeRam, FolderError)
        assert isinstance(self.failedInitializeRam, FolderEvent)
        assert isinstance(self.failedInitializeRam, FailedInitializeSystemComponent)
        assert isinstance(self.failedInitializeRam, SystemComponentLifeCycleError)
        assert isinstance(self.failedInitializeRam, SystemComponentError)
        assert isinstance(self.failedInitializeRam, SystemComponentEvent)
        assert isinstance(self.failedInitializeRam, ClassLifeCycleError)
        assert isinstance(self.failedInitializeRam, ClassLifeCycleEvent)
        assert isinstance(self.failedInitializeRam, ClassError)
        assert isinstance(self.failedInitializeRam, ClassEvent)
        assert isinstance(self.failedInitializeRam, Error)
        assert isinstance(self.failedInitializeRam, Event)
        assert isinstance(self.failedInitializeRam, MainClass)
        assert isinstance(self.failedInitializeRam, Exception)

        assert self.failedInitializeRam.id == 1
        assert self.failedInitializeRam.targetFolderPath == "data/disk"
        assert self.failedInitializeRam.targetFolderName == "disk"
        assert self.failedInitializeRam.targetFolderSize == 100
        assert self.failedInitializeRam.targetFolderFileCount == 12
        assert self.failedInitializeRam.targetStockageTotalMemory == 1000
        assert self.failedInitializeRam.targetStockageAvailableMemory == 750
        assert self.failedInitializeRam.targetStockageUsagePercentage == 25.0
        assert self.failedInitializeRam.targetComponentName == "test component"
        assert self.failedInitializeRam.targetComponentType == "graphicCard"
        assert self.failedInitializeRam.targetSystemId == 7
        assert self.failedInitializeRam.targetId == 42
        assert self.failedInitializeRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInitializeRam.targetClassName == "TestTarget"
        assert self.failedInitializeRam.targetClassId == 10
        assert self.failedInitializeRam.targetClassCode == 256
        assert self.failedInitializeRam.eventType == "failedInitializeRam"
        assert self.failedInitializeRam.event == "failed initialize ram"
        assert self.failedInitializeRam.classType == "FailedInitializeRam"
        assert self.failedInitializeRam.className == "FailedInitializeRam"
        assert self.failedInitializeRam.isConform == True

    def test_creation(self):
        defaultFailedInitializeRam = FailedInitializeRam()
        assert defaultFailedInitializeRam.id == 0
        assert defaultFailedInitializeRam.readOnly == True
        assert defaultFailedInitializeRam.targetFolderPath == ""
        assert defaultFailedInitializeRam.targetFolderName == ""
        assert defaultFailedInitializeRam.targetFolderSize == -1
        assert defaultFailedInitializeRam.targetFolderFileCount == -1
        assert defaultFailedInitializeRam.targetStockageTotalMemory == -1
        assert defaultFailedInitializeRam.targetStockageAvailableMemory == -1
        assert defaultFailedInitializeRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedInitializeRam.targetComponentName == ""
        assert defaultFailedInitializeRam.targetComponentType == ""
        assert defaultFailedInitializeRam.targetSystemId == 0
        assert defaultFailedInitializeRam.targetId == 0
        assert defaultFailedInitializeRam.targetClassUuid == ""
        assert defaultFailedInitializeRam.targetClassName == ""
        assert defaultFailedInitializeRam.targetClassId == 0
        assert defaultFailedInitializeRam.targetClassCode == 0
        assert defaultFailedInitializeRam.eventType == "ramLifeCycleError"
        assert defaultFailedInitializeRam.event == "failed initialize ram"
        assert defaultFailedInitializeRam.eventCode == 500
        assert defaultFailedInitializeRam.eventLevel == 2
        assert defaultFailedInitializeRam.classType == "FailedInitializeRam"
        assert defaultFailedInitializeRam.className == "FailedInitializeRam"
        assert defaultFailedInitializeRam.isConform == True

        with self.assertRaises(FailedInitializeRam):
            raise defaultFailedInitializeRam
        with self.assertRaises(RamLifeCycleError):
            raise defaultFailedInitializeRam
        with self.assertRaises(RamError):
            raise defaultFailedInitializeRam
        with self.assertRaises(RamEvent):
            raise defaultFailedInitializeRam
        with self.assertRaises(FailedInitializeSystemStockage):
            raise defaultFailedInitializeRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedInitializeRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedInitializeRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedInitializeRam
        with self.assertRaises(FailedInitializeFolder):
            raise defaultFailedInitializeRam
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedInitializeRam
        with self.assertRaises(FolderError):
            raise defaultFailedInitializeRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedInitializeRam
        with self.assertRaises(FailedInitializeSystemComponent):
            raise defaultFailedInitializeRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedInitializeRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInitializeRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInitializeRam
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedInitializeRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedInitializeRam
        with self.assertRaises(ClassError):
            raise defaultFailedInitializeRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedInitializeRam
        with self.assertRaises(Error):
            raise defaultFailedInitializeRam
        with self.assertRaises(Event):
            raise defaultFailedInitializeRam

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
                FailedInitializeRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInitializeRam.to_dict()
        createdFailedInitializeRam = FailedInitializeRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedInitializeRam, FailedInitializeRam)
        assert createdFailedInitializeRam == self.failedInitializeRam
        assert createdFailedInitializeRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInitializeRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInitializeRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInitializeRam = FailedInitializeRam.__init_from_json__(self.failedInitializeRam.to_json())
        assert isinstance(createdFailedInitializeRam, FailedInitializeRam)
        assert createdFailedInitializeRam == self.failedInitializeRam

        with self.assertRaises(TypeError):
            FailedInitializeRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInitializeRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInitializeRam = FailedInitializeRam.__init_from_bytes__(self.failedInitializeRam.to_bytes())
        assert isinstance(createdFailedInitializeRam, FailedInitializeRam)
        assert createdFailedInitializeRam == self.failedInitializeRam

        with self.assertRaises(TypeError):
            FailedInitializeRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInitializeRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInitializeRam, attributeName, newValue)
            assert getattr(self.failedInitializeRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInitializeRam, attributeName, badValue)
            assert getattr(self.failedInitializeRam, attributeName) == newValue

            self.failedInitializeRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInitializeRam, attributeName, newValue)
            self.failedInitializeRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInitializeRam.check_attributes_conformity() == True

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
            value = getattr(self.failedInitializeRam, attributeName)
            setattr(self.failedInitializeRam, f"_{attributeName}", badValue)
            assert getattr(self.failedInitializeRam, f"check_{attributeName}_conformity")() == False
            assert self.failedInitializeRam.check_attributes_conformity() == False
            assert self.failedInitializeRam.isConform == False
            assert str(self.failedInitializeRam) == NOT_CONFORM_TEXT

            setattr(self.failedInitializeRam, f"_{attributeName}", value)
            assert getattr(self.failedInitializeRam, f"check_{attributeName}_conformity")() == True
            assert self.failedInitializeRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInitializeRam.set_target_from_instance(source) == True
        assert self.failedInitializeRam.targetId == 55
        assert self.failedInitializeRam.targetClassUuid == source.uuid
        assert self.failedInitializeRam.targetClassName == source.className
        assert self.failedInitializeRam.targetClassId == 12
        assert self.failedInitializeRam.targetClassCode == 0x120
        assert self.failedInitializeRam.targetComponentName == source.componentName
        assert self.failedInitializeRam.targetComponentType == source.componentType
        assert self.failedInitializeRam.targetSystemId == source.systemId
        assert self.failedInitializeRam.targetFolderPath == ""
        assert self.failedInitializeRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInitializeRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInitializeRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedInitializeRam.set_target_from_instance(badSource) == False
        assert self.failedInitializeRam.targetId == 55

        source._componentName = 123
        assert self.failedInitializeRam.set_target_from_instance(source) == False

        self.failedInitializeRam.lock()
        assert self.failedInitializeRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInitializeRam.set_target_from_component(source) == True
        assert self.failedInitializeRam.targetId == 55
        assert self.failedInitializeRam.targetClassUuid == source.uuid
        assert self.failedInitializeRam.targetClassName == source.className
        assert self.failedInitializeRam.targetClassId == 12
        assert self.failedInitializeRam.targetClassCode == 0x120
        assert self.failedInitializeRam.targetComponentName == source.componentName
        assert self.failedInitializeRam.targetComponentType == source.componentType
        assert self.failedInitializeRam.targetSystemId == source.systemId
        assert self.failedInitializeRam.targetFolderPath == ""
        assert self.failedInitializeRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInitializeRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInitializeRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedInitializeRam.set_target_from_component(badSource) == False
        assert self.failedInitializeRam.targetId == 55

        source._componentName = 123
        assert self.failedInitializeRam.set_target_from_component(source) == False

        self.failedInitializeRam.lock()
        assert self.failedInitializeRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInitializeRam.update({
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
        assert self.failedInitializeRam.targetFolderPath == "data/new"
        assert self.failedInitializeRam.targetFolderName == "new"
        assert self.failedInitializeRam.targetFolderSize == 200
        assert self.failedInitializeRam.targetFolderFileCount == 13
        assert self.failedInitializeRam.targetStockageTotalMemory == 2000
        assert self.failedInitializeRam.targetStockageAvailableMemory == 100
        assert self.failedInitializeRam.targetStockageUsagePercentage == 95.5
        assert self.failedInitializeRam.targetComponentName == "new component"
        assert self.failedInitializeRam.targetComponentType == "soundCard"
        assert self.failedInitializeRam.targetSystemId == 8
        assert self.failedInitializeRam.targetId == 43
        assert self.failedInitializeRam.targetClassUuid == "new-target-uuid"
        assert self.failedInitializeRam.targetClassName == "NewTarget"
        assert self.failedInitializeRam.targetClassId == 11
        assert self.failedInitializeRam.targetClassCode == 257
        assert self.failedInitializeRam.description == "updated"

        assert self.failedInitializeRam.update({"unknownKey": 1}) == False
        assert self.failedInitializeRam.update("not_a_dict") == False
        assert self.failedInitializeRam.update({"readOnly": True}) == True
        assert self.failedInitializeRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInitializeRam.to_dict()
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
        assert data["checksum"] == self.failedInitializeRam.checksum
        assert "checksum" not in self.failedInitializeRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInitializeRam(readOnly=False)
        assert target.from_dict(self.failedInitializeRam.to_dict()) == True
        assert target == self.failedInitializeRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInitializeRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInitializeRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInitializeRam)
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
        assert self.failedInitializeRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInitializeRam.uuid == "restored-uuid"
        assert self.failedInitializeRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInitializeRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInitializeRam.checksum
        assert self.failedInitializeRam.restore_identity({}) == False
        assert self.failedInitializeRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInitializeRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInitializeRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInitializeRam.clone()
            assert clone.uuid != self.failedInitializeRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInitializeRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInitializeRam = self.build_failedInitializeRam(readOnly=True)
        assert lockedFailedInitializeRam.unlock() == True
        assert lockedFailedInitializeRam.instanceVersion == 2
        assert lockedFailedInitializeRam.unlock() == False
        assert lockedFailedInitializeRam.instanceVersion == 2
