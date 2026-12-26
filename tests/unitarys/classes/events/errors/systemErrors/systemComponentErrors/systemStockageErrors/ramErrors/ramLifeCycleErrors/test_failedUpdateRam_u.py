"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRam import *

class Test_failedUpdateRam_u(unittest.TestCase):
    """
        testing class of the FailedUpdateRam

            attribute:
                failedUpdateRam: class to test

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

    def build_failedUpdateRam(self, readOnly: bool = False):
        return FailedUpdateRam(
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
            eventType="failedUpdateRam",
            event="failed update ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRam",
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
            self.failedUpdateRam = self.build_failedUpdateRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateRam, FailedUpdateRam)
        assert isinstance(self.failedUpdateRam, RamLifeCycleError)
        assert isinstance(self.failedUpdateRam, RamError)
        assert isinstance(self.failedUpdateRam, RamEvent)
        assert isinstance(self.failedUpdateRam, FailedUpdateSystemStockage)
        assert isinstance(self.failedUpdateRam, SystemStockageLifeCycleError)
        assert isinstance(self.failedUpdateRam, SystemStockageError)
        assert isinstance(self.failedUpdateRam, SystemStockageEvent)
        assert isinstance(self.failedUpdateRam, FailedUpdateFolder)
        assert isinstance(self.failedUpdateRam, FolderLifeCycleError)
        assert isinstance(self.failedUpdateRam, FolderError)
        assert isinstance(self.failedUpdateRam, FolderEvent)
        assert isinstance(self.failedUpdateRam, FailedUpdateSystemComponent)
        assert isinstance(self.failedUpdateRam, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateRam, SystemComponentError)
        assert isinstance(self.failedUpdateRam, SystemComponentEvent)
        assert isinstance(self.failedUpdateRam, ClassLifeCycleError)
        assert isinstance(self.failedUpdateRam, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateRam, ClassError)
        assert isinstance(self.failedUpdateRam, ClassEvent)
        assert isinstance(self.failedUpdateRam, Error)
        assert isinstance(self.failedUpdateRam, Event)
        assert isinstance(self.failedUpdateRam, MainClass)
        assert isinstance(self.failedUpdateRam, Exception)

        assert self.failedUpdateRam.id == 1
        assert self.failedUpdateRam.targetFolderPath == "data/disk"
        assert self.failedUpdateRam.targetFolderName == "disk"
        assert self.failedUpdateRam.targetFolderSize == 100
        assert self.failedUpdateRam.targetFolderFileCount == 12
        assert self.failedUpdateRam.targetStockageTotalMemory == 1000
        assert self.failedUpdateRam.targetStockageAvailableMemory == 750
        assert self.failedUpdateRam.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateRam.targetComponentName == "test component"
        assert self.failedUpdateRam.targetComponentType == "graphicCard"
        assert self.failedUpdateRam.targetSystemId == 7
        assert self.failedUpdateRam.targetId == 42
        assert self.failedUpdateRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateRam.targetClassName == "TestTarget"
        assert self.failedUpdateRam.targetClassId == 10
        assert self.failedUpdateRam.targetClassCode == 256
        assert self.failedUpdateRam.eventType == "failedUpdateRam"
        assert self.failedUpdateRam.event == "failed update ram"
        assert self.failedUpdateRam.classType == "FailedUpdateRam"
        assert self.failedUpdateRam.className == "FailedUpdateRam"
        assert self.failedUpdateRam.isConform == True

    def test_creation(self):
        defaultFailedUpdateRam = FailedUpdateRam()
        assert defaultFailedUpdateRam.id == 0
        assert defaultFailedUpdateRam.readOnly == True
        assert defaultFailedUpdateRam.targetFolderPath == ""
        assert defaultFailedUpdateRam.targetFolderName == ""
        assert defaultFailedUpdateRam.targetFolderSize == -1
        assert defaultFailedUpdateRam.targetFolderFileCount == -1
        assert defaultFailedUpdateRam.targetStockageTotalMemory == -1
        assert defaultFailedUpdateRam.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateRam.targetComponentName == ""
        assert defaultFailedUpdateRam.targetComponentType == ""
        assert defaultFailedUpdateRam.targetSystemId == 0
        assert defaultFailedUpdateRam.targetId == 0
        assert defaultFailedUpdateRam.targetClassUuid == ""
        assert defaultFailedUpdateRam.targetClassName == ""
        assert defaultFailedUpdateRam.targetClassId == 0
        assert defaultFailedUpdateRam.targetClassCode == 0
        assert defaultFailedUpdateRam.eventType == "ramLifeCycleError"
        assert defaultFailedUpdateRam.event == "failed update ram"
        assert defaultFailedUpdateRam.eventCode == 500
        assert defaultFailedUpdateRam.eventLevel == 2
        assert defaultFailedUpdateRam.classType == "FailedUpdateRam"
        assert defaultFailedUpdateRam.className == "FailedUpdateRam"
        assert defaultFailedUpdateRam.isConform == True

        with self.assertRaises(FailedUpdateRam):
            raise defaultFailedUpdateRam
        with self.assertRaises(RamLifeCycleError):
            raise defaultFailedUpdateRam
        with self.assertRaises(RamError):
            raise defaultFailedUpdateRam
        with self.assertRaises(RamEvent):
            raise defaultFailedUpdateRam
        with self.assertRaises(FailedUpdateSystemStockage):
            raise defaultFailedUpdateRam
        with self.assertRaises(SystemStockageLifeCycleError):
            raise defaultFailedUpdateRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateRam
        with self.assertRaises(FailedUpdateFolder):
            raise defaultFailedUpdateRam
        with self.assertRaises(FolderLifeCycleError):
            raise defaultFailedUpdateRam
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateRam
        with self.assertRaises(FailedUpdateSystemComponent):
            raise defaultFailedUpdateRam
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateRam
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateRam
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateRam
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateRam
        with self.assertRaises(Error):
            raise defaultFailedUpdateRam
        with self.assertRaises(Event):
            raise defaultFailedUpdateRam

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
                FailedUpdateRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateRam.to_dict()
        createdFailedUpdateRam = FailedUpdateRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateRam, FailedUpdateRam)
        assert createdFailedUpdateRam == self.failedUpdateRam
        assert createdFailedUpdateRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateRam = FailedUpdateRam.__init_from_json__(self.failedUpdateRam.to_json())
        assert isinstance(createdFailedUpdateRam, FailedUpdateRam)
        assert createdFailedUpdateRam == self.failedUpdateRam

        with self.assertRaises(TypeError):
            FailedUpdateRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateRam = FailedUpdateRam.__init_from_bytes__(self.failedUpdateRam.to_bytes())
        assert isinstance(createdFailedUpdateRam, FailedUpdateRam)
        assert createdFailedUpdateRam == self.failedUpdateRam

        with self.assertRaises(TypeError):
            FailedUpdateRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateRam, attributeName, newValue)
            assert getattr(self.failedUpdateRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateRam, attributeName, badValue)
            assert getattr(self.failedUpdateRam, attributeName) == newValue

            self.failedUpdateRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateRam, attributeName, newValue)
            self.failedUpdateRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateRam.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateRam, attributeName)
            setattr(self.failedUpdateRam, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateRam, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateRam.check_attributes_conformity() == False
            assert self.failedUpdateRam.isConform == False
            assert str(self.failedUpdateRam) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateRam, f"_{attributeName}", value)
            assert getattr(self.failedUpdateRam, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateRam.set_target_from_instance(source) == True
        assert self.failedUpdateRam.targetId == 55
        assert self.failedUpdateRam.targetClassUuid == source.uuid
        assert self.failedUpdateRam.targetClassName == source.className
        assert self.failedUpdateRam.targetClassId == 12
        assert self.failedUpdateRam.targetClassCode == 0x120
        assert self.failedUpdateRam.targetComponentName == source.componentName
        assert self.failedUpdateRam.targetComponentType == source.componentType
        assert self.failedUpdateRam.targetSystemId == source.systemId
        assert self.failedUpdateRam.targetFolderPath == ""
        assert self.failedUpdateRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRam.set_target_from_instance(badSource) == False
        assert self.failedUpdateRam.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRam.set_target_from_instance(source) == False

        self.failedUpdateRam.lock()
        assert self.failedUpdateRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateRam.set_target_from_component(source) == True
        assert self.failedUpdateRam.targetId == 55
        assert self.failedUpdateRam.targetClassUuid == source.uuid
        assert self.failedUpdateRam.targetClassName == source.className
        assert self.failedUpdateRam.targetClassId == 12
        assert self.failedUpdateRam.targetClassCode == 0x120
        assert self.failedUpdateRam.targetComponentName == source.componentName
        assert self.failedUpdateRam.targetComponentType == source.componentType
        assert self.failedUpdateRam.targetSystemId == source.systemId
        assert self.failedUpdateRam.targetFolderPath == ""
        assert self.failedUpdateRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRam.set_target_from_component(badSource) == False
        assert self.failedUpdateRam.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRam.set_target_from_component(source) == False

        self.failedUpdateRam.lock()
        assert self.failedUpdateRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateRam.update({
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
        assert self.failedUpdateRam.targetFolderPath == "data/new"
        assert self.failedUpdateRam.targetFolderName == "new"
        assert self.failedUpdateRam.targetFolderSize == 200
        assert self.failedUpdateRam.targetFolderFileCount == 13
        assert self.failedUpdateRam.targetStockageTotalMemory == 2000
        assert self.failedUpdateRam.targetStockageAvailableMemory == 100
        assert self.failedUpdateRam.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateRam.targetComponentName == "new component"
        assert self.failedUpdateRam.targetComponentType == "soundCard"
        assert self.failedUpdateRam.targetSystemId == 8
        assert self.failedUpdateRam.targetId == 43
        assert self.failedUpdateRam.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateRam.targetClassName == "NewTarget"
        assert self.failedUpdateRam.targetClassId == 11
        assert self.failedUpdateRam.targetClassCode == 257
        assert self.failedUpdateRam.description == "updated"

        assert self.failedUpdateRam.update({"unknownKey": 1}) == False
        assert self.failedUpdateRam.update("not_a_dict") == False
        assert self.failedUpdateRam.update({"readOnly": True}) == True
        assert self.failedUpdateRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateRam.to_dict()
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
        assert data["checksum"] == self.failedUpdateRam.checksum
        assert "checksum" not in self.failedUpdateRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateRam(readOnly=False)
        assert target.from_dict(self.failedUpdateRam.to_dict()) == True
        assert target == self.failedUpdateRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateRam)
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
        assert self.failedUpdateRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateRam.uuid == "restored-uuid"
        assert self.failedUpdateRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateRam.checksum
        assert self.failedUpdateRam.restore_identity({}) == False
        assert self.failedUpdateRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateRam.clone()
            assert clone.uuid != self.failedUpdateRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateRam = self.build_failedUpdateRam(readOnly=True)
        assert lockedFailedUpdateRam.unlock() == True
        assert lockedFailedUpdateRam.instanceVersion == 2
        assert lockedFailedUpdateRam.unlock() == False
        assert lockedFailedUpdateRam.instanceVersion == 2
