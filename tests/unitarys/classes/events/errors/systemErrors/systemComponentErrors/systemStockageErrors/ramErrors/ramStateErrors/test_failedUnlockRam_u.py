"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedUnlockRam import *

class Test_failedUnlockRam_u(unittest.TestCase):
    """
        testing class of the FailedUnlockRam

            attribute:
                failedUnlockRam: class to test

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

    def build_failedUnlockRam(self, readOnly: bool = False):
        return FailedUnlockRam(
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
            eventType="failedUnlockRam",
            event="failed unlock ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockRam",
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
            self.failedUnlockRam = self.build_failedUnlockRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnlockRam, FailedUnlockRam)
        assert isinstance(self.failedUnlockRam, RamStateError)
        assert isinstance(self.failedUnlockRam, RamError)
        assert isinstance(self.failedUnlockRam, RamEvent)
        assert isinstance(self.failedUnlockRam, FailedUnlockSystemStockage)
        assert isinstance(self.failedUnlockRam, SystemStockageStateError)
        assert isinstance(self.failedUnlockRam, SystemStockageError)
        assert isinstance(self.failedUnlockRam, SystemStockageEvent)
        assert isinstance(self.failedUnlockRam, FailedUnlockFolder)
        assert isinstance(self.failedUnlockRam, FolderStateError)
        assert isinstance(self.failedUnlockRam, FolderError)
        assert isinstance(self.failedUnlockRam, FolderEvent)
        assert isinstance(self.failedUnlockRam, FailedUnlockSystemComponent)
        assert isinstance(self.failedUnlockRam, SystemComponentStateError)
        assert isinstance(self.failedUnlockRam, SystemComponentError)
        assert isinstance(self.failedUnlockRam, SystemComponentEvent)
        assert isinstance(self.failedUnlockRam, ClassStateError)
        assert isinstance(self.failedUnlockRam, ClassStateEvent)
        assert isinstance(self.failedUnlockRam, ClassError)
        assert isinstance(self.failedUnlockRam, ClassEvent)
        assert isinstance(self.failedUnlockRam, Error)
        assert isinstance(self.failedUnlockRam, Event)
        assert isinstance(self.failedUnlockRam, MainClass)
        assert isinstance(self.failedUnlockRam, Exception)

        assert self.failedUnlockRam.id == 1
        assert self.failedUnlockRam.stateName == "readOnly"
        assert self.failedUnlockRam.oldState == "False"
        assert self.failedUnlockRam.newState == "True"
        assert self.failedUnlockRam.targetFolderPath == "data/disk"
        assert self.failedUnlockRam.targetFolderName == "disk"
        assert self.failedUnlockRam.targetFolderSize == 100
        assert self.failedUnlockRam.targetFolderFileCount == 12
        assert self.failedUnlockRam.targetStockageTotalMemory == 1000
        assert self.failedUnlockRam.targetStockageAvailableMemory == 750
        assert self.failedUnlockRam.targetStockageUsagePercentage == 25.0
        assert self.failedUnlockRam.targetComponentName == "test component"
        assert self.failedUnlockRam.targetComponentType == "graphicCard"
        assert self.failedUnlockRam.targetSystemId == 7
        assert self.failedUnlockRam.targetId == 42
        assert self.failedUnlockRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnlockRam.targetClassName == "TestTarget"
        assert self.failedUnlockRam.targetClassId == 10
        assert self.failedUnlockRam.targetClassCode == 256
        assert self.failedUnlockRam.eventType == "failedUnlockRam"
        assert self.failedUnlockRam.event == "failed unlock ram"
        assert self.failedUnlockRam.classType == "FailedUnlockRam"
        assert self.failedUnlockRam.className == "FailedUnlockRam"
        assert self.failedUnlockRam.isConform == True

    def test_creation(self):
        defaultFailedUnlockRam = FailedUnlockRam()
        assert defaultFailedUnlockRam.id == 0
        assert defaultFailedUnlockRam.readOnly == True
        assert defaultFailedUnlockRam.stateName == "readOnly"
        assert defaultFailedUnlockRam.oldState == "True"
        assert defaultFailedUnlockRam.newState == "False"
        assert defaultFailedUnlockRam.targetFolderPath == ""
        assert defaultFailedUnlockRam.targetFolderName == ""
        assert defaultFailedUnlockRam.targetFolderSize == -1
        assert defaultFailedUnlockRam.targetFolderFileCount == -1
        assert defaultFailedUnlockRam.targetStockageTotalMemory == -1
        assert defaultFailedUnlockRam.targetStockageAvailableMemory == -1
        assert defaultFailedUnlockRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedUnlockRam.targetComponentName == ""
        assert defaultFailedUnlockRam.targetComponentType == ""
        assert defaultFailedUnlockRam.targetSystemId == 0
        assert defaultFailedUnlockRam.targetId == 0
        assert defaultFailedUnlockRam.targetClassUuid == ""
        assert defaultFailedUnlockRam.targetClassName == ""
        assert defaultFailedUnlockRam.targetClassId == 0
        assert defaultFailedUnlockRam.targetClassCode == 0
        assert defaultFailedUnlockRam.eventType == "ramStateError"
        assert defaultFailedUnlockRam.event == "failed unlock ram"
        assert defaultFailedUnlockRam.eventCode == 500
        assert defaultFailedUnlockRam.eventLevel == 2
        assert defaultFailedUnlockRam.classType == "FailedUnlockRam"
        assert defaultFailedUnlockRam.className == "FailedUnlockRam"
        assert defaultFailedUnlockRam.isConform == True

        with self.assertRaises(FailedUnlockRam):
            raise defaultFailedUnlockRam
        with self.assertRaises(RamStateError):
            raise defaultFailedUnlockRam
        with self.assertRaises(RamError):
            raise defaultFailedUnlockRam
        with self.assertRaises(RamEvent):
            raise defaultFailedUnlockRam
        with self.assertRaises(FailedUnlockSystemStockage):
            raise defaultFailedUnlockRam
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedUnlockRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUnlockRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUnlockRam
        with self.assertRaises(FailedUnlockFolder):
            raise defaultFailedUnlockRam
        with self.assertRaises(FolderStateError):
            raise defaultFailedUnlockRam
        with self.assertRaises(FolderError):
            raise defaultFailedUnlockRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedUnlockRam
        with self.assertRaises(FailedUnlockSystemComponent):
            raise defaultFailedUnlockRam
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedUnlockRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnlockRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnlockRam
        with self.assertRaises(ClassStateError):
            raise defaultFailedUnlockRam
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedUnlockRam
        with self.assertRaises(ClassError):
            raise defaultFailedUnlockRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnlockRam
        with self.assertRaises(Error):
            raise defaultFailedUnlockRam
        with self.assertRaises(Event):
            raise defaultFailedUnlockRam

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
                FailedUnlockRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnlockRam.to_dict()
        createdFailedUnlockRam = FailedUnlockRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnlockRam, FailedUnlockRam)
        assert createdFailedUnlockRam == self.failedUnlockRam
        assert createdFailedUnlockRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnlockRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnlockRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnlockRam = FailedUnlockRam.__init_from_json__(self.failedUnlockRam.to_json())
        assert isinstance(createdFailedUnlockRam, FailedUnlockRam)
        assert createdFailedUnlockRam == self.failedUnlockRam

        with self.assertRaises(TypeError):
            FailedUnlockRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnlockRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnlockRam = FailedUnlockRam.__init_from_bytes__(self.failedUnlockRam.to_bytes())
        assert isinstance(createdFailedUnlockRam, FailedUnlockRam)
        assert createdFailedUnlockRam == self.failedUnlockRam

        with self.assertRaises(TypeError):
            FailedUnlockRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnlockRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnlockRam, attributeName, newValue)
            assert getattr(self.failedUnlockRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnlockRam, attributeName, badValue)
            assert getattr(self.failedUnlockRam, attributeName) == newValue

            self.failedUnlockRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnlockRam, attributeName, newValue)
            self.failedUnlockRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnlockRam.check_attributes_conformity() == True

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
            value = getattr(self.failedUnlockRam, attributeName)
            setattr(self.failedUnlockRam, f"_{attributeName}", badValue)
            assert getattr(self.failedUnlockRam, f"check_{attributeName}_conformity")() == False
            assert self.failedUnlockRam.check_attributes_conformity() == False
            assert self.failedUnlockRam.isConform == False
            assert str(self.failedUnlockRam) == NOT_CONFORM_TEXT

            setattr(self.failedUnlockRam, f"_{attributeName}", value)
            assert getattr(self.failedUnlockRam, f"check_{attributeName}_conformity")() == True
            assert self.failedUnlockRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnlockRam.set_target_from_instance(source) == True
        assert self.failedUnlockRam.targetId == 55
        assert self.failedUnlockRam.targetClassUuid == source.uuid
        assert self.failedUnlockRam.targetClassName == source.className
        assert self.failedUnlockRam.targetClassId == 12
        assert self.failedUnlockRam.targetClassCode == 0x120
        assert self.failedUnlockRam.targetComponentName == source.componentName
        assert self.failedUnlockRam.targetComponentType == source.componentType
        assert self.failedUnlockRam.targetSystemId == source.systemId
        assert self.failedUnlockRam.targetFolderPath == ""
        assert self.failedUnlockRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnlockRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnlockRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUnlockRam.set_target_from_instance(badSource) == False
        assert self.failedUnlockRam.targetId == 55

        source._componentName = 123
        assert self.failedUnlockRam.set_target_from_instance(source) == False

        self.failedUnlockRam.lock()
        assert self.failedUnlockRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnlockRam.set_target_from_component(source) == True
        assert self.failedUnlockRam.targetId == 55
        assert self.failedUnlockRam.targetClassUuid == source.uuid
        assert self.failedUnlockRam.targetClassName == source.className
        assert self.failedUnlockRam.targetClassId == 12
        assert self.failedUnlockRam.targetClassCode == 0x120
        assert self.failedUnlockRam.targetComponentName == source.componentName
        assert self.failedUnlockRam.targetComponentType == source.componentType
        assert self.failedUnlockRam.targetSystemId == source.systemId
        assert self.failedUnlockRam.targetFolderPath == ""
        assert self.failedUnlockRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUnlockRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUnlockRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUnlockRam.set_target_from_component(badSource) == False
        assert self.failedUnlockRam.targetId == 55

        source._componentName = 123
        assert self.failedUnlockRam.set_target_from_component(source) == False

        self.failedUnlockRam.lock()
        assert self.failedUnlockRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnlockRam.update({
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
        assert self.failedUnlockRam.stateName == "isActive"
        assert self.failedUnlockRam.oldState == "old"
        assert self.failedUnlockRam.newState == "new"
        assert self.failedUnlockRam.targetFolderPath == "data/new"
        assert self.failedUnlockRam.targetFolderName == "new"
        assert self.failedUnlockRam.targetFolderSize == 200
        assert self.failedUnlockRam.targetFolderFileCount == 13
        assert self.failedUnlockRam.targetStockageTotalMemory == 2000
        assert self.failedUnlockRam.targetStockageAvailableMemory == 100
        assert self.failedUnlockRam.targetStockageUsagePercentage == 95.5
        assert self.failedUnlockRam.targetComponentName == "new component"
        assert self.failedUnlockRam.targetComponentType == "soundCard"
        assert self.failedUnlockRam.targetSystemId == 8
        assert self.failedUnlockRam.targetId == 43
        assert self.failedUnlockRam.targetClassUuid == "new-target-uuid"
        assert self.failedUnlockRam.targetClassName == "NewTarget"
        assert self.failedUnlockRam.targetClassId == 11
        assert self.failedUnlockRam.targetClassCode == 257
        assert self.failedUnlockRam.description == "updated"

        assert self.failedUnlockRam.update({"unknownKey": 1}) == False
        assert self.failedUnlockRam.update("not_a_dict") == False
        assert self.failedUnlockRam.update({"readOnly": True}) == True
        assert self.failedUnlockRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnlockRam.to_dict()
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
        assert data["checksum"] == self.failedUnlockRam.checksum
        assert "checksum" not in self.failedUnlockRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnlockRam(readOnly=False)
        assert target.from_dict(self.failedUnlockRam.to_dict()) == True
        assert target == self.failedUnlockRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnlockRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnlockRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnlockRam)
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
        assert self.failedUnlockRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnlockRam.uuid == "restored-uuid"
        assert self.failedUnlockRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnlockRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnlockRam.checksum
        assert self.failedUnlockRam.restore_identity({}) == False
        assert self.failedUnlockRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnlockRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnlockRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnlockRam.clone()
            assert clone.uuid != self.failedUnlockRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnlockRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnlockRam = self.build_failedUnlockRam(readOnly=True)
        assert lockedFailedUnlockRam.unlock() == True
        assert lockedFailedUnlockRam.instanceVersion == 2
        assert lockedFailedUnlockRam.unlock() == False
        assert lockedFailedUnlockRam.instanceVersion == 2
