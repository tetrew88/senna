"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCreateRam import *

class Test_failedCreateRam_u(unittest.TestCase):
    """
        testing class of the FailedCreateRam

            attribute:
                failedCreateRam: class to test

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

    def build_failedCreateRam(self, readOnly: bool = False):
        return FailedCreateRam(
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
            eventType="failedCreateRam",
            event="failed create ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCreateRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCreateRam",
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
            self.failedCreateRam = self.build_failedCreateRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCreateRam, FailedCreateRam)
        assert isinstance(self.failedCreateRam, RamLifeCycleError)
        assert isinstance(self.failedCreateRam, RamError)
        assert isinstance(self.failedCreateRam, RamEvent)
        assert isinstance(self.failedCreateRam, FailedCreateSystemStockage)
        assert isinstance(self.failedCreateRam, SystemStockageLifeCycleError)
        assert isinstance(self.failedCreateRam, SystemStockageError)
        assert isinstance(self.failedCreateRam, SystemStockageEvent)
        assert isinstance(self.failedCreateRam, FailedCreateFolder)
        assert isinstance(self.failedCreateRam, FolderLifeCycleError)
        assert isinstance(self.failedCreateRam, FolderError)
        assert isinstance(self.failedCreateRam, FolderEvent)
        assert isinstance(self.failedCreateRam, FailedCreateSystemComponent)
        assert isinstance(self.failedCreateRam, SystemComponentLifeCycleError)
        assert isinstance(self.failedCreateRam, SystemComponentError)
        assert isinstance(self.failedCreateRam, SystemComponentEvent)
        assert isinstance(self.failedCreateRam, ClassLifeCycleError)
        assert isinstance(self.failedCreateRam, ClassLifeCycleEvent)
        assert isinstance(self.failedCreateRam, ClassError)
        assert isinstance(self.failedCreateRam, ClassEvent)
        assert isinstance(self.failedCreateRam, Error)
        assert isinstance(self.failedCreateRam, Event)
        assert isinstance(self.failedCreateRam, MainClass)
        assert isinstance(self.failedCreateRam, Exception)

        assert self.failedCreateRam.id == 1
        assert self.failedCreateRam.targetFolderPath == "data/disk"
        assert self.failedCreateRam.targetFolderName == "disk"
        assert self.failedCreateRam.targetFolderSize == 100
        assert self.failedCreateRam.targetFolderFileCount == 12
        assert self.failedCreateRam.targetStockageTotalMemory == 1000
        assert self.failedCreateRam.targetStockageAvailableMemory == 750
        assert self.failedCreateRam.targetStockageUsagePercentage == 25.0
        assert self.failedCreateRam.targetComponentName == "test component"
        assert self.failedCreateRam.targetComponentType == "graphicCard"
        assert self.failedCreateRam.targetSystemId == 7
        assert self.failedCreateRam.targetId == 42
        assert self.failedCreateRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCreateRam.targetClassName == "TestTarget"
        assert self.failedCreateRam.targetClassId == 10
        assert self.failedCreateRam.targetClassCode == 256
        assert self.failedCreateRam.eventType == "failedCreateRam"
        assert self.failedCreateRam.event == "failed create ram"
        assert self.failedCreateRam.classType == "FailedCreateRam"
        assert self.failedCreateRam.className == "FailedCreateRam"
        assert self.failedCreateRam.isConform == True

    def test_creation(self):
        defaultFailedCreateRam = FailedCreateRam()
        assert defaultFailedCreateRam.id == 0
        assert defaultFailedCreateRam.readOnly == True
        assert defaultFailedCreateRam.targetFolderPath == ""
        assert defaultFailedCreateRam.targetFolderName == ""
        assert defaultFailedCreateRam.targetFolderSize == -1
        assert defaultFailedCreateRam.targetFolderFileCount == -1
        assert defaultFailedCreateRam.targetStockageTotalMemory == -1
        assert defaultFailedCreateRam.targetStockageAvailableMemory == -1
        assert defaultFailedCreateRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedCreateRam.targetComponentName == ""
        assert defaultFailedCreateRam.targetComponentType == ""
        assert defaultFailedCreateRam.targetSystemId == 0
        assert defaultFailedCreateRam.targetId == 0
        assert defaultFailedCreateRam.targetClassUuid == ""
        assert defaultFailedCreateRam.targetClassName == ""
        assert defaultFailedCreateRam.targetClassId == 0
        assert defaultFailedCreateRam.targetClassCode == 0
        assert defaultFailedCreateRam.eventType == "ramLifeCycleError"
        assert defaultFailedCreateRam.event == "failed create ram"
        assert defaultFailedCreateRam.eventCode == 500
        assert defaultFailedCreateRam.eventLevel == 2
        assert defaultFailedCreateRam.classType == "FailedCreateRam"
        assert defaultFailedCreateRam.className == "FailedCreateRam"
        assert defaultFailedCreateRam.isConform == True

        with self.assertRaises(FailedCreateRam):
            raise defaultFailedCreateRam
        with self.assertRaises(RamLifeCycleError):
            raise defaultFailedCreateRam
        with self.assertRaises(RamError):
            raise defaultFailedCreateRam
        with self.assertRaises(RamEvent):
            raise defaultFailedCreateRam
        with self.assertRaises(FailedCreateSystemStockage):
            raise defaultFailedCreateRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedCreateRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCreateRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCreateRam
        with self.assertRaises(FailedCreateFolder):
            raise defaultFailedCreateRam
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedCreateRam
        with self.assertRaises(FolderError):
            raise defaultFailedCreateRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedCreateRam
        with self.assertRaises(FailedCreateSystemComponent):
            raise defaultFailedCreateRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCreateRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCreateRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCreateRam
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCreateRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCreateRam
        with self.assertRaises(ClassError):
            raise defaultFailedCreateRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedCreateRam
        with self.assertRaises(Error):
            raise defaultFailedCreateRam
        with self.assertRaises(Event):
            raise defaultFailedCreateRam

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
                FailedCreateRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCreateRam.to_dict()
        createdFailedCreateRam = FailedCreateRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedCreateRam, FailedCreateRam)
        assert createdFailedCreateRam == self.failedCreateRam
        assert createdFailedCreateRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCreateRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCreateRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCreateRam = FailedCreateRam.__init_from_json__(self.failedCreateRam.to_json())
        assert isinstance(createdFailedCreateRam, FailedCreateRam)
        assert createdFailedCreateRam == self.failedCreateRam

        with self.assertRaises(TypeError):
            FailedCreateRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCreateRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCreateRam = FailedCreateRam.__init_from_bytes__(self.failedCreateRam.to_bytes())
        assert isinstance(createdFailedCreateRam, FailedCreateRam)
        assert createdFailedCreateRam == self.failedCreateRam

        with self.assertRaises(TypeError):
            FailedCreateRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCreateRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCreateRam, attributeName, newValue)
            assert getattr(self.failedCreateRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCreateRam, attributeName, badValue)
            assert getattr(self.failedCreateRam, attributeName) == newValue

            self.failedCreateRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCreateRam, attributeName, newValue)
            self.failedCreateRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCreateRam.check_attributes_conformity() == True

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
            value = getattr(self.failedCreateRam, attributeName)
            setattr(self.failedCreateRam, f"_{attributeName}", badValue)
            assert getattr(self.failedCreateRam, f"check_{attributeName}_conformity")() == False
            assert self.failedCreateRam.check_attributes_conformity() == False
            assert self.failedCreateRam.isConform == False
            assert str(self.failedCreateRam) == NOT_CONFORM_TEXT

            setattr(self.failedCreateRam, f"_{attributeName}", value)
            assert getattr(self.failedCreateRam, f"check_{attributeName}_conformity")() == True
            assert self.failedCreateRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCreateRam.set_target_from_instance(source) == True
        assert self.failedCreateRam.targetId == 55
        assert self.failedCreateRam.targetClassUuid == source.uuid
        assert self.failedCreateRam.targetClassName == source.className
        assert self.failedCreateRam.targetClassId == 12
        assert self.failedCreateRam.targetClassCode == 0x120
        assert self.failedCreateRam.targetComponentName == source.componentName
        assert self.failedCreateRam.targetComponentType == source.componentType
        assert self.failedCreateRam.targetSystemId == source.systemId
        assert self.failedCreateRam.targetFolderPath == ""
        assert self.failedCreateRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCreateRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCreateRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCreateRam.set_target_from_instance(badSource) == False
        assert self.failedCreateRam.targetId == 55

        source._componentName = 123
        assert self.failedCreateRam.set_target_from_instance(source) == False

        self.failedCreateRam.lock()
        assert self.failedCreateRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCreateRam.set_target_from_component(source) == True
        assert self.failedCreateRam.targetId == 55
        assert self.failedCreateRam.targetClassUuid == source.uuid
        assert self.failedCreateRam.targetClassName == source.className
        assert self.failedCreateRam.targetClassId == 12
        assert self.failedCreateRam.targetClassCode == 0x120
        assert self.failedCreateRam.targetComponentName == source.componentName
        assert self.failedCreateRam.targetComponentType == source.componentType
        assert self.failedCreateRam.targetSystemId == source.systemId
        assert self.failedCreateRam.targetFolderPath == ""
        assert self.failedCreateRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCreateRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCreateRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCreateRam.set_target_from_component(badSource) == False
        assert self.failedCreateRam.targetId == 55

        source._componentName = 123
        assert self.failedCreateRam.set_target_from_component(source) == False

        self.failedCreateRam.lock()
        assert self.failedCreateRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCreateRam.update({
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
        assert self.failedCreateRam.targetFolderPath == "data/new"
        assert self.failedCreateRam.targetFolderName == "new"
        assert self.failedCreateRam.targetFolderSize == 200
        assert self.failedCreateRam.targetFolderFileCount == 13
        assert self.failedCreateRam.targetStockageTotalMemory == 2000
        assert self.failedCreateRam.targetStockageAvailableMemory == 100
        assert self.failedCreateRam.targetStockageUsagePercentage == 95.5
        assert self.failedCreateRam.targetComponentName == "new component"
        assert self.failedCreateRam.targetComponentType == "soundCard"
        assert self.failedCreateRam.targetSystemId == 8
        assert self.failedCreateRam.targetId == 43
        assert self.failedCreateRam.targetClassUuid == "new-target-uuid"
        assert self.failedCreateRam.targetClassName == "NewTarget"
        assert self.failedCreateRam.targetClassId == 11
        assert self.failedCreateRam.targetClassCode == 257
        assert self.failedCreateRam.description == "updated"

        assert self.failedCreateRam.update({"unknownKey": 1}) == False
        assert self.failedCreateRam.update("not_a_dict") == False
        assert self.failedCreateRam.update({"readOnly": True}) == True
        assert self.failedCreateRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCreateRam.to_dict()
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
        assert data["checksum"] == self.failedCreateRam.checksum
        assert "checksum" not in self.failedCreateRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCreateRam(readOnly=False)
        assert target.from_dict(self.failedCreateRam.to_dict()) == True
        assert target == self.failedCreateRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCreateRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCreateRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCreateRam)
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
        assert self.failedCreateRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCreateRam.uuid == "restored-uuid"
        assert self.failedCreateRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCreateRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCreateRam.checksum
        assert self.failedCreateRam.restore_identity({}) == False
        assert self.failedCreateRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCreateRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCreateRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCreateRam.clone()
            assert clone.uuid != self.failedCreateRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCreateRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCreateRam = self.build_failedCreateRam(readOnly=True)
        assert lockedFailedCreateRam.unlock() == True
        assert lockedFailedCreateRam.instanceVersion == 2
        assert lockedFailedCreateRam.unlock() == False
        assert lockedFailedCreateRam.instanceVersion == 2
