"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCloneRam import *

class Test_failedCloneRam_u(unittest.TestCase):
    """
        testing class of the FailedCloneRam

            attribute:
                failedCloneRam: class to test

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

    def build_failedCloneRam(self, readOnly: bool = False):
        return FailedCloneRam(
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
            eventType="failedCloneRam",
            event="failed clone ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneRam",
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
            self.failedCloneRam = self.build_failedCloneRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCloneRam, FailedCloneRam)
        assert isinstance(self.failedCloneRam, RamLifeCycleError)
        assert isinstance(self.failedCloneRam, RamError)
        assert isinstance(self.failedCloneRam, RamEvent)
        assert isinstance(self.failedCloneRam, FailedCloneSystemStockage)
        assert isinstance(self.failedCloneRam, SystemStockageLifeCycleError)
        assert isinstance(self.failedCloneRam, SystemStockageError)
        assert isinstance(self.failedCloneRam, SystemStockageEvent)
        assert isinstance(self.failedCloneRam, FailedCloneFolder)
        assert isinstance(self.failedCloneRam, FolderLifeCycleError)
        assert isinstance(self.failedCloneRam, FolderError)
        assert isinstance(self.failedCloneRam, FolderEvent)
        assert isinstance(self.failedCloneRam, FailedCloneSystemComponent)
        assert isinstance(self.failedCloneRam, SystemComponentLifeCycleError)
        assert isinstance(self.failedCloneRam, SystemComponentError)
        assert isinstance(self.failedCloneRam, SystemComponentEvent)
        assert isinstance(self.failedCloneRam, ClassLifeCycleError)
        assert isinstance(self.failedCloneRam, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneRam, ClassError)
        assert isinstance(self.failedCloneRam, ClassEvent)
        assert isinstance(self.failedCloneRam, Error)
        assert isinstance(self.failedCloneRam, Event)
        assert isinstance(self.failedCloneRam, MainClass)
        assert isinstance(self.failedCloneRam, Exception)

        assert self.failedCloneRam.id == 1
        assert self.failedCloneRam.targetFolderPath == "data/disk"
        assert self.failedCloneRam.targetFolderName == "disk"
        assert self.failedCloneRam.targetFolderSize == 100
        assert self.failedCloneRam.targetFolderFileCount == 12
        assert self.failedCloneRam.targetStockageTotalMemory == 1000
        assert self.failedCloneRam.targetStockageAvailableMemory == 750
        assert self.failedCloneRam.targetStockageUsagePercentage == 25.0
        assert self.failedCloneRam.targetComponentName == "test component"
        assert self.failedCloneRam.targetComponentType == "graphicCard"
        assert self.failedCloneRam.targetSystemId == 7
        assert self.failedCloneRam.targetId == 42
        assert self.failedCloneRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCloneRam.targetClassName == "TestTarget"
        assert self.failedCloneRam.targetClassId == 10
        assert self.failedCloneRam.targetClassCode == 256
        assert self.failedCloneRam.eventType == "failedCloneRam"
        assert self.failedCloneRam.event == "failed clone ram"
        assert self.failedCloneRam.classType == "FailedCloneRam"
        assert self.failedCloneRam.className == "FailedCloneRam"
        assert self.failedCloneRam.isConform == True

    def test_creation(self):
        defaultFailedCloneRam = FailedCloneRam()
        assert defaultFailedCloneRam.id == 0
        assert defaultFailedCloneRam.readOnly == True
        assert defaultFailedCloneRam.targetFolderPath == ""
        assert defaultFailedCloneRam.targetFolderName == ""
        assert defaultFailedCloneRam.targetFolderSize == -1
        assert defaultFailedCloneRam.targetFolderFileCount == -1
        assert defaultFailedCloneRam.targetStockageTotalMemory == -1
        assert defaultFailedCloneRam.targetStockageAvailableMemory == -1
        assert defaultFailedCloneRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedCloneRam.targetComponentName == ""
        assert defaultFailedCloneRam.targetComponentType == ""
        assert defaultFailedCloneRam.targetSystemId == 0
        assert defaultFailedCloneRam.targetId == 0
        assert defaultFailedCloneRam.targetClassUuid == ""
        assert defaultFailedCloneRam.targetClassName == ""
        assert defaultFailedCloneRam.targetClassId == 0
        assert defaultFailedCloneRam.targetClassCode == 0
        assert defaultFailedCloneRam.eventType == "ramLifeCycleError"
        assert defaultFailedCloneRam.event == "failed clone ram"
        assert defaultFailedCloneRam.eventCode == 500
        assert defaultFailedCloneRam.eventLevel == 2
        assert defaultFailedCloneRam.classType == "FailedCloneRam"
        assert defaultFailedCloneRam.className == "FailedCloneRam"
        assert defaultFailedCloneRam.isConform == True

        with self.assertRaises(FailedCloneRam):
            raise defaultFailedCloneRam
        with self.assertRaises(RamLifeCycleError):
            raise defaultFailedCloneRam
        with self.assertRaises(RamError):
            raise defaultFailedCloneRam
        with self.assertRaises(RamEvent):
            raise defaultFailedCloneRam
        with self.assertRaises(FailedCloneSystemStockage):
            raise defaultFailedCloneRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedCloneRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCloneRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCloneRam
        with self.assertRaises(FailedCloneFolder):
            raise defaultFailedCloneRam
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedCloneRam
        with self.assertRaises(FolderError):
            raise defaultFailedCloneRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedCloneRam
        with self.assertRaises(FailedCloneSystemComponent):
            raise defaultFailedCloneRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCloneRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCloneRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCloneRam
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCloneRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCloneRam
        with self.assertRaises(ClassError):
            raise defaultFailedCloneRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedCloneRam
        with self.assertRaises(Error):
            raise defaultFailedCloneRam
        with self.assertRaises(Event):
            raise defaultFailedCloneRam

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
                FailedCloneRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCloneRam.to_dict()
        createdFailedCloneRam = FailedCloneRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedCloneRam, FailedCloneRam)
        assert createdFailedCloneRam == self.failedCloneRam
        assert createdFailedCloneRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCloneRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCloneRam = FailedCloneRam.__init_from_json__(self.failedCloneRam.to_json())
        assert isinstance(createdFailedCloneRam, FailedCloneRam)
        assert createdFailedCloneRam == self.failedCloneRam

        with self.assertRaises(TypeError):
            FailedCloneRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCloneRam = FailedCloneRam.__init_from_bytes__(self.failedCloneRam.to_bytes())
        assert isinstance(createdFailedCloneRam, FailedCloneRam)
        assert createdFailedCloneRam == self.failedCloneRam

        with self.assertRaises(TypeError):
            FailedCloneRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCloneRam, attributeName, newValue)
            assert getattr(self.failedCloneRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCloneRam, attributeName, badValue)
            assert getattr(self.failedCloneRam, attributeName) == newValue

            self.failedCloneRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCloneRam, attributeName, newValue)
            self.failedCloneRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCloneRam.check_attributes_conformity() == True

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
            value = getattr(self.failedCloneRam, attributeName)
            setattr(self.failedCloneRam, f"_{attributeName}", badValue)
            assert getattr(self.failedCloneRam, f"check_{attributeName}_conformity")() == False
            assert self.failedCloneRam.check_attributes_conformity() == False
            assert self.failedCloneRam.isConform == False
            assert str(self.failedCloneRam) == NOT_CONFORM_TEXT

            setattr(self.failedCloneRam, f"_{attributeName}", value)
            assert getattr(self.failedCloneRam, f"check_{attributeName}_conformity")() == True
            assert self.failedCloneRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCloneRam.set_target_from_instance(source) == True
        assert self.failedCloneRam.targetId == 55
        assert self.failedCloneRam.targetClassUuid == source.uuid
        assert self.failedCloneRam.targetClassName == source.className
        assert self.failedCloneRam.targetClassId == 12
        assert self.failedCloneRam.targetClassCode == 0x120
        assert self.failedCloneRam.targetComponentName == source.componentName
        assert self.failedCloneRam.targetComponentType == source.componentType
        assert self.failedCloneRam.targetSystemId == source.systemId
        assert self.failedCloneRam.targetFolderPath == ""
        assert self.failedCloneRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCloneRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCloneRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCloneRam.set_target_from_instance(badSource) == False
        assert self.failedCloneRam.targetId == 55

        source._componentName = 123
        assert self.failedCloneRam.set_target_from_instance(source) == False

        self.failedCloneRam.lock()
        assert self.failedCloneRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCloneRam.set_target_from_component(source) == True
        assert self.failedCloneRam.targetId == 55
        assert self.failedCloneRam.targetClassUuid == source.uuid
        assert self.failedCloneRam.targetClassName == source.className
        assert self.failedCloneRam.targetClassId == 12
        assert self.failedCloneRam.targetClassCode == 0x120
        assert self.failedCloneRam.targetComponentName == source.componentName
        assert self.failedCloneRam.targetComponentType == source.componentType
        assert self.failedCloneRam.targetSystemId == source.systemId
        assert self.failedCloneRam.targetFolderPath == ""
        assert self.failedCloneRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCloneRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCloneRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCloneRam.set_target_from_component(badSource) == False
        assert self.failedCloneRam.targetId == 55

        source._componentName = 123
        assert self.failedCloneRam.set_target_from_component(source) == False

        self.failedCloneRam.lock()
        assert self.failedCloneRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCloneRam.update({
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
        assert self.failedCloneRam.targetFolderPath == "data/new"
        assert self.failedCloneRam.targetFolderName == "new"
        assert self.failedCloneRam.targetFolderSize == 200
        assert self.failedCloneRam.targetFolderFileCount == 13
        assert self.failedCloneRam.targetStockageTotalMemory == 2000
        assert self.failedCloneRam.targetStockageAvailableMemory == 100
        assert self.failedCloneRam.targetStockageUsagePercentage == 95.5
        assert self.failedCloneRam.targetComponentName == "new component"
        assert self.failedCloneRam.targetComponentType == "soundCard"
        assert self.failedCloneRam.targetSystemId == 8
        assert self.failedCloneRam.targetId == 43
        assert self.failedCloneRam.targetClassUuid == "new-target-uuid"
        assert self.failedCloneRam.targetClassName == "NewTarget"
        assert self.failedCloneRam.targetClassId == 11
        assert self.failedCloneRam.targetClassCode == 257
        assert self.failedCloneRam.description == "updated"

        assert self.failedCloneRam.update({"unknownKey": 1}) == False
        assert self.failedCloneRam.update("not_a_dict") == False
        assert self.failedCloneRam.update({"readOnly": True}) == True
        assert self.failedCloneRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCloneRam.to_dict()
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
        assert data["checksum"] == self.failedCloneRam.checksum
        assert "checksum" not in self.failedCloneRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCloneRam(readOnly=False)
        assert target.from_dict(self.failedCloneRam.to_dict()) == True
        assert target == self.failedCloneRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCloneRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCloneRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCloneRam)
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
        assert self.failedCloneRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCloneRam.uuid == "restored-uuid"
        assert self.failedCloneRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCloneRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCloneRam.checksum
        assert self.failedCloneRam.restore_identity({}) == False
        assert self.failedCloneRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCloneRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCloneRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCloneRam.clone()
            assert clone.uuid != self.failedCloneRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCloneRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCloneRam = self.build_failedCloneRam(readOnly=True)
        assert lockedFailedCloneRam.unlock() == True
        assert lockedFailedCloneRam.instanceVersion == 2
        assert lockedFailedCloneRam.unlock() == False
        assert lockedFailedCloneRam.instanceVersion == 2
