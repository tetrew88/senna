"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedLockRam import *

class Test_failedLockRam_u(unittest.TestCase):
    """
        testing class of the FailedLockRam

            attribute:
                failedLockRam: class to test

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

    def build_failedLockRam(self, readOnly: bool = False):
        return FailedLockRam(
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
            eventType="failedLockRam",
            event="failed lock ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLockRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLockRam",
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
            self.failedLockRam = self.build_failedLockRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLockRam, FailedLockRam)
        assert isinstance(self.failedLockRam, RamStateError)
        assert isinstance(self.failedLockRam, RamError)
        assert isinstance(self.failedLockRam, RamEvent)
        assert isinstance(self.failedLockRam, FailedLockSystemStockage)
        assert isinstance(self.failedLockRam, SystemStockageStateError)
        assert isinstance(self.failedLockRam, SystemStockageError)
        assert isinstance(self.failedLockRam, SystemStockageEvent)
        assert isinstance(self.failedLockRam, FailedLockFolder)
        assert isinstance(self.failedLockRam, FolderStateError)
        assert isinstance(self.failedLockRam, FolderError)
        assert isinstance(self.failedLockRam, FolderEvent)
        assert isinstance(self.failedLockRam, FailedLockSystemComponent)
        assert isinstance(self.failedLockRam, SystemComponentStateError)
        assert isinstance(self.failedLockRam, SystemComponentError)
        assert isinstance(self.failedLockRam, SystemComponentEvent)
        assert isinstance(self.failedLockRam, ClassStateError)
        assert isinstance(self.failedLockRam, ClassStateEvent)
        assert isinstance(self.failedLockRam, ClassError)
        assert isinstance(self.failedLockRam, ClassEvent)
        assert isinstance(self.failedLockRam, Error)
        assert isinstance(self.failedLockRam, Event)
        assert isinstance(self.failedLockRam, MainClass)
        assert isinstance(self.failedLockRam, Exception)

        assert self.failedLockRam.id == 1
        assert self.failedLockRam.stateName == "readOnly"
        assert self.failedLockRam.oldState == "False"
        assert self.failedLockRam.newState == "True"
        assert self.failedLockRam.targetFolderPath == "data/disk"
        assert self.failedLockRam.targetFolderName == "disk"
        assert self.failedLockRam.targetFolderSize == 100
        assert self.failedLockRam.targetFolderFileCount == 12
        assert self.failedLockRam.targetStockageTotalMemory == 1000
        assert self.failedLockRam.targetStockageAvailableMemory == 750
        assert self.failedLockRam.targetStockageUsagePercentage == 25.0
        assert self.failedLockRam.targetComponentName == "test component"
        assert self.failedLockRam.targetComponentType == "graphicCard"
        assert self.failedLockRam.targetSystemId == 7
        assert self.failedLockRam.targetId == 42
        assert self.failedLockRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLockRam.targetClassName == "TestTarget"
        assert self.failedLockRam.targetClassId == 10
        assert self.failedLockRam.targetClassCode == 256
        assert self.failedLockRam.eventType == "failedLockRam"
        assert self.failedLockRam.event == "failed lock ram"
        assert self.failedLockRam.classType == "FailedLockRam"
        assert self.failedLockRam.className == "FailedLockRam"
        assert self.failedLockRam.isConform == True

    def test_creation(self):
        defaultFailedLockRam = FailedLockRam()
        assert defaultFailedLockRam.id == 0
        assert defaultFailedLockRam.readOnly == True
        assert defaultFailedLockRam.stateName == "readOnly"
        assert defaultFailedLockRam.oldState == "False"
        assert defaultFailedLockRam.newState == "True"
        assert defaultFailedLockRam.targetFolderPath == ""
        assert defaultFailedLockRam.targetFolderName == ""
        assert defaultFailedLockRam.targetFolderSize == -1
        assert defaultFailedLockRam.targetFolderFileCount == -1
        assert defaultFailedLockRam.targetStockageTotalMemory == -1
        assert defaultFailedLockRam.targetStockageAvailableMemory == -1
        assert defaultFailedLockRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedLockRam.targetComponentName == ""
        assert defaultFailedLockRam.targetComponentType == ""
        assert defaultFailedLockRam.targetSystemId == 0
        assert defaultFailedLockRam.targetId == 0
        assert defaultFailedLockRam.targetClassUuid == ""
        assert defaultFailedLockRam.targetClassName == ""
        assert defaultFailedLockRam.targetClassId == 0
        assert defaultFailedLockRam.targetClassCode == 0
        assert defaultFailedLockRam.eventType == "ramStateError"
        assert defaultFailedLockRam.event == "failed lock ram"
        assert defaultFailedLockRam.eventCode == 500
        assert defaultFailedLockRam.eventLevel == 2
        assert defaultFailedLockRam.classType == "FailedLockRam"
        assert defaultFailedLockRam.className == "FailedLockRam"
        assert defaultFailedLockRam.isConform == True

        with self.assertRaises(FailedLockRam):
            raise defaultFailedLockRam
        with self.assertRaises(RamStateError):
            raise defaultFailedLockRam
        with self.assertRaises(RamError):
            raise defaultFailedLockRam
        with self.assertRaises(RamEvent):
            raise defaultFailedLockRam
        with self.assertRaises(FailedLockSystemStockage):
            raise defaultFailedLockRam
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedLockRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedLockRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedLockRam
        with self.assertRaises(FailedLockFolder):
            raise defaultFailedLockRam
        with self.assertRaises(FolderStateError):
            raise defaultFailedLockRam
        with self.assertRaises(FolderError):
            raise defaultFailedLockRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedLockRam
        with self.assertRaises(FailedLockSystemComponent):
            raise defaultFailedLockRam
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedLockRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLockRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLockRam
        with self.assertRaises(ClassStateError):
            raise defaultFailedLockRam
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedLockRam
        with self.assertRaises(ClassError):
            raise defaultFailedLockRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedLockRam
        with self.assertRaises(Error):
            raise defaultFailedLockRam
        with self.assertRaises(Event):
            raise defaultFailedLockRam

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
                FailedLockRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLockRam.to_dict()
        createdFailedLockRam = FailedLockRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedLockRam, FailedLockRam)
        assert createdFailedLockRam == self.failedLockRam
        assert createdFailedLockRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLockRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLockRam = FailedLockRam.__init_from_json__(self.failedLockRam.to_json())
        assert isinstance(createdFailedLockRam, FailedLockRam)
        assert createdFailedLockRam == self.failedLockRam

        with self.assertRaises(TypeError):
            FailedLockRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLockRam = FailedLockRam.__init_from_bytes__(self.failedLockRam.to_bytes())
        assert isinstance(createdFailedLockRam, FailedLockRam)
        assert createdFailedLockRam == self.failedLockRam

        with self.assertRaises(TypeError):
            FailedLockRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLockRam, attributeName, newValue)
            assert getattr(self.failedLockRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockRam, attributeName, badValue)
            assert getattr(self.failedLockRam, attributeName) == newValue

            self.failedLockRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLockRam, attributeName, newValue)
            self.failedLockRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLockRam.check_attributes_conformity() == True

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
            value = getattr(self.failedLockRam, attributeName)
            setattr(self.failedLockRam, f"_{attributeName}", badValue)
            assert getattr(self.failedLockRam, f"check_{attributeName}_conformity")() == False
            assert self.failedLockRam.check_attributes_conformity() == False
            assert self.failedLockRam.isConform == False
            assert str(self.failedLockRam) == NOT_CONFORM_TEXT

            setattr(self.failedLockRam, f"_{attributeName}", value)
            assert getattr(self.failedLockRam, f"check_{attributeName}_conformity")() == True
            assert self.failedLockRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLockRam.set_target_from_instance(source) == True
        assert self.failedLockRam.targetId == 55
        assert self.failedLockRam.targetClassUuid == source.uuid
        assert self.failedLockRam.targetClassName == source.className
        assert self.failedLockRam.targetClassId == 12
        assert self.failedLockRam.targetClassCode == 0x120
        assert self.failedLockRam.targetComponentName == source.componentName
        assert self.failedLockRam.targetComponentType == source.componentType
        assert self.failedLockRam.targetSystemId == source.systemId
        assert self.failedLockRam.targetFolderPath == ""
        assert self.failedLockRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLockRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLockRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedLockRam.set_target_from_instance(badSource) == False
        assert self.failedLockRam.targetId == 55

        source._componentName = 123
        assert self.failedLockRam.set_target_from_instance(source) == False

        self.failedLockRam.lock()
        assert self.failedLockRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLockRam.set_target_from_component(source) == True
        assert self.failedLockRam.targetId == 55
        assert self.failedLockRam.targetClassUuid == source.uuid
        assert self.failedLockRam.targetClassName == source.className
        assert self.failedLockRam.targetClassId == 12
        assert self.failedLockRam.targetClassCode == 0x120
        assert self.failedLockRam.targetComponentName == source.componentName
        assert self.failedLockRam.targetComponentType == source.componentType
        assert self.failedLockRam.targetSystemId == source.systemId
        assert self.failedLockRam.targetFolderPath == ""
        assert self.failedLockRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedLockRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedLockRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedLockRam.set_target_from_component(badSource) == False
        assert self.failedLockRam.targetId == 55

        source._componentName = 123
        assert self.failedLockRam.set_target_from_component(source) == False

        self.failedLockRam.lock()
        assert self.failedLockRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLockRam.update({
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
        assert self.failedLockRam.stateName == "isActive"
        assert self.failedLockRam.oldState == "old"
        assert self.failedLockRam.newState == "new"
        assert self.failedLockRam.targetFolderPath == "data/new"
        assert self.failedLockRam.targetFolderName == "new"
        assert self.failedLockRam.targetFolderSize == 200
        assert self.failedLockRam.targetFolderFileCount == 13
        assert self.failedLockRam.targetStockageTotalMemory == 2000
        assert self.failedLockRam.targetStockageAvailableMemory == 100
        assert self.failedLockRam.targetStockageUsagePercentage == 95.5
        assert self.failedLockRam.targetComponentName == "new component"
        assert self.failedLockRam.targetComponentType == "soundCard"
        assert self.failedLockRam.targetSystemId == 8
        assert self.failedLockRam.targetId == 43
        assert self.failedLockRam.targetClassUuid == "new-target-uuid"
        assert self.failedLockRam.targetClassName == "NewTarget"
        assert self.failedLockRam.targetClassId == 11
        assert self.failedLockRam.targetClassCode == 257
        assert self.failedLockRam.description == "updated"

        assert self.failedLockRam.update({"unknownKey": 1}) == False
        assert self.failedLockRam.update("not_a_dict") == False
        assert self.failedLockRam.update({"readOnly": True}) == True
        assert self.failedLockRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLockRam.to_dict()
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
        assert data["checksum"] == self.failedLockRam.checksum
        assert "checksum" not in self.failedLockRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLockRam(readOnly=False)
        assert target.from_dict(self.failedLockRam.to_dict()) == True
        assert target == self.failedLockRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLockRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLockRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLockRam)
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
        assert self.failedLockRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLockRam.uuid == "restored-uuid"
        assert self.failedLockRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLockRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLockRam.checksum
        assert self.failedLockRam.restore_identity({}) == False
        assert self.failedLockRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLockRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLockRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLockRam.clone()
            assert clone.uuid != self.failedLockRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLockRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLockRam = self.build_failedLockRam(readOnly=True)
        assert lockedFailedLockRam.unlock() == True
        assert lockedFailedLockRam.instanceVersion == 2
        assert lockedFailedLockRam.unlock() == False
        assert lockedFailedLockRam.instanceVersion == 2
