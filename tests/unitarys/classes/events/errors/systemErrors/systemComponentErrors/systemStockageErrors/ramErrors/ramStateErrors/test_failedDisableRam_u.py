"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedDisableRam import *

class Test_failedDisableRam_u(unittest.TestCase):
    """
        testing class of the FailedDisableRam

            attribute:
                failedDisableRam: class to test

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

    def build_failedDisableRam(self, readOnly: bool = False):
        return FailedDisableRam(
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
            eventType="failedDisableRam",
            event="failed disable ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableRam",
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
            self.failedDisableRam = self.build_failedDisableRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDisableRam, FailedDisableRam)
        assert isinstance(self.failedDisableRam, RamStateError)
        assert isinstance(self.failedDisableRam, RamError)
        assert isinstance(self.failedDisableRam, RamEvent)
        assert isinstance(self.failedDisableRam, FailedDisableSystemStockage)
        assert isinstance(self.failedDisableRam, SystemStockageStateError)
        assert isinstance(self.failedDisableRam, SystemStockageError)
        assert isinstance(self.failedDisableRam, SystemStockageEvent)
        assert isinstance(self.failedDisableRam, FailedDisableFolder)
        assert isinstance(self.failedDisableRam, FolderStateError)
        assert isinstance(self.failedDisableRam, FolderError)
        assert isinstance(self.failedDisableRam, FolderEvent)
        assert isinstance(self.failedDisableRam, FailedDisableSystemComponent)
        assert isinstance(self.failedDisableRam, SystemComponentStateError)
        assert isinstance(self.failedDisableRam, SystemComponentError)
        assert isinstance(self.failedDisableRam, SystemComponentEvent)
        assert isinstance(self.failedDisableRam, ClassStateError)
        assert isinstance(self.failedDisableRam, ClassStateEvent)
        assert isinstance(self.failedDisableRam, ClassError)
        assert isinstance(self.failedDisableRam, ClassEvent)
        assert isinstance(self.failedDisableRam, Error)
        assert isinstance(self.failedDisableRam, Event)
        assert isinstance(self.failedDisableRam, MainClass)
        assert isinstance(self.failedDisableRam, Exception)

        assert self.failedDisableRam.id == 1
        assert self.failedDisableRam.stateName == "readOnly"
        assert self.failedDisableRam.oldState == "False"
        assert self.failedDisableRam.newState == "True"
        assert self.failedDisableRam.targetFolderPath == "data/disk"
        assert self.failedDisableRam.targetFolderName == "disk"
        assert self.failedDisableRam.targetFolderSize == 100
        assert self.failedDisableRam.targetFolderFileCount == 12
        assert self.failedDisableRam.targetStockageTotalMemory == 1000
        assert self.failedDisableRam.targetStockageAvailableMemory == 750
        assert self.failedDisableRam.targetStockageUsagePercentage == 25.0
        assert self.failedDisableRam.targetComponentName == "test component"
        assert self.failedDisableRam.targetComponentType == "graphicCard"
        assert self.failedDisableRam.targetSystemId == 7
        assert self.failedDisableRam.targetId == 42
        assert self.failedDisableRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDisableRam.targetClassName == "TestTarget"
        assert self.failedDisableRam.targetClassId == 10
        assert self.failedDisableRam.targetClassCode == 256
        assert self.failedDisableRam.eventType == "failedDisableRam"
        assert self.failedDisableRam.event == "failed disable ram"
        assert self.failedDisableRam.classType == "FailedDisableRam"
        assert self.failedDisableRam.className == "FailedDisableRam"
        assert self.failedDisableRam.isConform == True

    def test_creation(self):
        defaultFailedDisableRam = FailedDisableRam()
        assert defaultFailedDisableRam.id == 0
        assert defaultFailedDisableRam.readOnly == True
        assert defaultFailedDisableRam.stateName == "isActive"
        assert defaultFailedDisableRam.oldState == "True"
        assert defaultFailedDisableRam.newState == "False"
        assert defaultFailedDisableRam.targetFolderPath == ""
        assert defaultFailedDisableRam.targetFolderName == ""
        assert defaultFailedDisableRam.targetFolderSize == -1
        assert defaultFailedDisableRam.targetFolderFileCount == -1
        assert defaultFailedDisableRam.targetStockageTotalMemory == -1
        assert defaultFailedDisableRam.targetStockageAvailableMemory == -1
        assert defaultFailedDisableRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedDisableRam.targetComponentName == ""
        assert defaultFailedDisableRam.targetComponentType == ""
        assert defaultFailedDisableRam.targetSystemId == 0
        assert defaultFailedDisableRam.targetId == 0
        assert defaultFailedDisableRam.targetClassUuid == ""
        assert defaultFailedDisableRam.targetClassName == ""
        assert defaultFailedDisableRam.targetClassId == 0
        assert defaultFailedDisableRam.targetClassCode == 0
        assert defaultFailedDisableRam.eventType == "ramStateError"
        assert defaultFailedDisableRam.event == "failed disable ram"
        assert defaultFailedDisableRam.eventCode == 500
        assert defaultFailedDisableRam.eventLevel == 2
        assert defaultFailedDisableRam.classType == "FailedDisableRam"
        assert defaultFailedDisableRam.className == "FailedDisableRam"
        assert defaultFailedDisableRam.isConform == True

        with self.assertRaises(FailedDisableRam):
            raise defaultFailedDisableRam
        with self.assertRaises(RamStateError):
            raise defaultFailedDisableRam
        with self.assertRaises(RamError):
            raise defaultFailedDisableRam
        with self.assertRaises(RamEvent):
            raise defaultFailedDisableRam
        with self.assertRaises(FailedDisableSystemStockage):
            raise defaultFailedDisableRam
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedDisableRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedDisableRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedDisableRam
        with self.assertRaises(FailedDisableFolder):
            raise defaultFailedDisableRam
        with self.assertRaises(FolderStateError):
            raise defaultFailedDisableRam
        with self.assertRaises(FolderError):
            raise defaultFailedDisableRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedDisableRam
        with self.assertRaises(FailedDisableSystemComponent):
            raise defaultFailedDisableRam
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedDisableRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDisableRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDisableRam
        with self.assertRaises(ClassStateError):
            raise defaultFailedDisableRam
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedDisableRam
        with self.assertRaises(ClassError):
            raise defaultFailedDisableRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedDisableRam
        with self.assertRaises(Error):
            raise defaultFailedDisableRam
        with self.assertRaises(Event):
            raise defaultFailedDisableRam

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
                FailedDisableRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDisableRam.to_dict()
        createdFailedDisableRam = FailedDisableRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedDisableRam, FailedDisableRam)
        assert createdFailedDisableRam == self.failedDisableRam
        assert createdFailedDisableRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDisableRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDisableRam = FailedDisableRam.__init_from_json__(self.failedDisableRam.to_json())
        assert isinstance(createdFailedDisableRam, FailedDisableRam)
        assert createdFailedDisableRam == self.failedDisableRam

        with self.assertRaises(TypeError):
            FailedDisableRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDisableRam = FailedDisableRam.__init_from_bytes__(self.failedDisableRam.to_bytes())
        assert isinstance(createdFailedDisableRam, FailedDisableRam)
        assert createdFailedDisableRam == self.failedDisableRam

        with self.assertRaises(TypeError):
            FailedDisableRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedDisableRam, attributeName, newValue)
            assert getattr(self.failedDisableRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDisableRam, attributeName, badValue)
            assert getattr(self.failedDisableRam, attributeName) == newValue

            self.failedDisableRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDisableRam, attributeName, newValue)
            self.failedDisableRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDisableRam.check_attributes_conformity() == True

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
            value = getattr(self.failedDisableRam, attributeName)
            setattr(self.failedDisableRam, f"_{attributeName}", badValue)
            assert getattr(self.failedDisableRam, f"check_{attributeName}_conformity")() == False
            assert self.failedDisableRam.check_attributes_conformity() == False
            assert self.failedDisableRam.isConform == False
            assert str(self.failedDisableRam) == NOT_CONFORM_TEXT

            setattr(self.failedDisableRam, f"_{attributeName}", value)
            assert getattr(self.failedDisableRam, f"check_{attributeName}_conformity")() == True
            assert self.failedDisableRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDisableRam.set_target_from_instance(source) == True
        assert self.failedDisableRam.targetId == 55
        assert self.failedDisableRam.targetClassUuid == source.uuid
        assert self.failedDisableRam.targetClassName == source.className
        assert self.failedDisableRam.targetClassId == 12
        assert self.failedDisableRam.targetClassCode == 0x120
        assert self.failedDisableRam.targetComponentName == source.componentName
        assert self.failedDisableRam.targetComponentType == source.componentType
        assert self.failedDisableRam.targetSystemId == source.systemId
        assert self.failedDisableRam.targetFolderPath == ""
        assert self.failedDisableRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDisableRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDisableRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedDisableRam.set_target_from_instance(badSource) == False
        assert self.failedDisableRam.targetId == 55

        source._componentName = 123
        assert self.failedDisableRam.set_target_from_instance(source) == False

        self.failedDisableRam.lock()
        assert self.failedDisableRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDisableRam.set_target_from_component(source) == True
        assert self.failedDisableRam.targetId == 55
        assert self.failedDisableRam.targetClassUuid == source.uuid
        assert self.failedDisableRam.targetClassName == source.className
        assert self.failedDisableRam.targetClassId == 12
        assert self.failedDisableRam.targetClassCode == 0x120
        assert self.failedDisableRam.targetComponentName == source.componentName
        assert self.failedDisableRam.targetComponentType == source.componentType
        assert self.failedDisableRam.targetSystemId == source.systemId
        assert self.failedDisableRam.targetFolderPath == ""
        assert self.failedDisableRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDisableRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDisableRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedDisableRam.set_target_from_component(badSource) == False
        assert self.failedDisableRam.targetId == 55

        source._componentName = 123
        assert self.failedDisableRam.set_target_from_component(source) == False

        self.failedDisableRam.lock()
        assert self.failedDisableRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDisableRam.update({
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
        assert self.failedDisableRam.stateName == "isActive"
        assert self.failedDisableRam.oldState == "old"
        assert self.failedDisableRam.newState == "new"
        assert self.failedDisableRam.targetFolderPath == "data/new"
        assert self.failedDisableRam.targetFolderName == "new"
        assert self.failedDisableRam.targetFolderSize == 200
        assert self.failedDisableRam.targetFolderFileCount == 13
        assert self.failedDisableRam.targetStockageTotalMemory == 2000
        assert self.failedDisableRam.targetStockageAvailableMemory == 100
        assert self.failedDisableRam.targetStockageUsagePercentage == 95.5
        assert self.failedDisableRam.targetComponentName == "new component"
        assert self.failedDisableRam.targetComponentType == "soundCard"
        assert self.failedDisableRam.targetSystemId == 8
        assert self.failedDisableRam.targetId == 43
        assert self.failedDisableRam.targetClassUuid == "new-target-uuid"
        assert self.failedDisableRam.targetClassName == "NewTarget"
        assert self.failedDisableRam.targetClassId == 11
        assert self.failedDisableRam.targetClassCode == 257
        assert self.failedDisableRam.description == "updated"

        assert self.failedDisableRam.update({"unknownKey": 1}) == False
        assert self.failedDisableRam.update("not_a_dict") == False
        assert self.failedDisableRam.update({"readOnly": True}) == True
        assert self.failedDisableRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDisableRam.to_dict()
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
        assert data["checksum"] == self.failedDisableRam.checksum
        assert "checksum" not in self.failedDisableRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDisableRam(readOnly=False)
        assert target.from_dict(self.failedDisableRam.to_dict()) == True
        assert target == self.failedDisableRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDisableRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDisableRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDisableRam)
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
        assert self.failedDisableRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDisableRam.uuid == "restored-uuid"
        assert self.failedDisableRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDisableRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDisableRam.checksum
        assert self.failedDisableRam.restore_identity({}) == False
        assert self.failedDisableRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDisableRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDisableRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDisableRam.clone()
            assert clone.uuid != self.failedDisableRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDisableRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDisableRam = self.build_failedDisableRam(readOnly=True)
        assert lockedFailedDisableRam.unlock() == True
        assert lockedFailedDisableRam.instanceVersion == 2
        assert lockedFailedDisableRam.unlock() == False
        assert lockedFailedDisableRam.instanceVersion == 2
