"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamPriority import *

class Test_failedChangeRamPriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeRamPriority

            attribute:
                failedChangeRamPriority: class to test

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

    def build_failedChangeRamPriority(self, readOnly: bool = False):
        return FailedChangeRamPriority(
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
            eventType="failedChangeRamPriority",
            event="failed change ram priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeRamPriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeRamPriority",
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
            self.failedChangeRamPriority = self.build_failedChangeRamPriority()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeRamPriority, FailedChangeRamPriority)
        assert isinstance(self.failedChangeRamPriority, RamStateError)
        assert isinstance(self.failedChangeRamPriority, RamError)
        assert isinstance(self.failedChangeRamPriority, RamEvent)
        assert isinstance(self.failedChangeRamPriority, FailedChangeSystemStockagePriority)
        assert isinstance(self.failedChangeRamPriority, SystemStockageStateError)
        assert isinstance(self.failedChangeRamPriority, SystemStockageError)
        assert isinstance(self.failedChangeRamPriority, SystemStockageEvent)
        assert isinstance(self.failedChangeRamPriority, FailedChangeFolderPriority)
        assert isinstance(self.failedChangeRamPriority, FolderStateError)
        assert isinstance(self.failedChangeRamPriority, FolderError)
        assert isinstance(self.failedChangeRamPriority, FolderEvent)
        assert isinstance(self.failedChangeRamPriority, FailedChangeSystemComponentPriority)
        assert isinstance(self.failedChangeRamPriority, SystemComponentStateError)
        assert isinstance(self.failedChangeRamPriority, SystemComponentError)
        assert isinstance(self.failedChangeRamPriority, SystemComponentEvent)
        assert isinstance(self.failedChangeRamPriority, ClassStateError)
        assert isinstance(self.failedChangeRamPriority, ClassStateEvent)
        assert isinstance(self.failedChangeRamPriority, ClassError)
        assert isinstance(self.failedChangeRamPriority, ClassEvent)
        assert isinstance(self.failedChangeRamPriority, Error)
        assert isinstance(self.failedChangeRamPriority, Event)
        assert isinstance(self.failedChangeRamPriority, MainClass)
        assert isinstance(self.failedChangeRamPriority, Exception)

        assert self.failedChangeRamPriority.id == 1
        assert self.failedChangeRamPriority.stateName == "readOnly"
        assert self.failedChangeRamPriority.oldState == "False"
        assert self.failedChangeRamPriority.newState == "True"
        assert self.failedChangeRamPriority.targetFolderPath == "data/disk"
        assert self.failedChangeRamPriority.targetFolderName == "disk"
        assert self.failedChangeRamPriority.targetFolderSize == 100
        assert self.failedChangeRamPriority.targetFolderFileCount == 12
        assert self.failedChangeRamPriority.targetStockageTotalMemory == 1000
        assert self.failedChangeRamPriority.targetStockageAvailableMemory == 750
        assert self.failedChangeRamPriority.targetStockageUsagePercentage == 25.0
        assert self.failedChangeRamPriority.targetComponentName == "test component"
        assert self.failedChangeRamPriority.targetComponentType == "graphicCard"
        assert self.failedChangeRamPriority.targetSystemId == 7
        assert self.failedChangeRamPriority.targetId == 42
        assert self.failedChangeRamPriority.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeRamPriority.targetClassName == "TestTarget"
        assert self.failedChangeRamPriority.targetClassId == 10
        assert self.failedChangeRamPriority.targetClassCode == 256
        assert self.failedChangeRamPriority.eventType == "failedChangeRamPriority"
        assert self.failedChangeRamPriority.event == "failed change ram priority"
        assert self.failedChangeRamPriority.classType == "FailedChangeRamPriority"
        assert self.failedChangeRamPriority.className == "FailedChangeRamPriority"
        assert self.failedChangeRamPriority.isConform == True

    def test_creation(self):
        defaultFailedChangeRamPriority = FailedChangeRamPriority()
        assert defaultFailedChangeRamPriority.id == 0
        assert defaultFailedChangeRamPriority.readOnly == True
        assert defaultFailedChangeRamPriority.stateName == "priority"
        assert defaultFailedChangeRamPriority.oldState == "0"
        assert defaultFailedChangeRamPriority.newState == "1"
        assert defaultFailedChangeRamPriority.targetFolderPath == ""
        assert defaultFailedChangeRamPriority.targetFolderName == ""
        assert defaultFailedChangeRamPriority.targetFolderSize == -1
        assert defaultFailedChangeRamPriority.targetFolderFileCount == -1
        assert defaultFailedChangeRamPriority.targetStockageTotalMemory == -1
        assert defaultFailedChangeRamPriority.targetStockageAvailableMemory == -1
        assert defaultFailedChangeRamPriority.targetStockageUsagePercentage == -1.0
        assert defaultFailedChangeRamPriority.targetComponentName == ""
        assert defaultFailedChangeRamPriority.targetComponentType == ""
        assert defaultFailedChangeRamPriority.targetSystemId == 0
        assert defaultFailedChangeRamPriority.targetId == 0
        assert defaultFailedChangeRamPriority.targetClassUuid == ""
        assert defaultFailedChangeRamPriority.targetClassName == ""
        assert defaultFailedChangeRamPriority.targetClassId == 0
        assert defaultFailedChangeRamPriority.targetClassCode == 0
        assert defaultFailedChangeRamPriority.eventType == "ramStateError"
        assert defaultFailedChangeRamPriority.event == "failed change ram priority"
        assert defaultFailedChangeRamPriority.eventCode == 500
        assert defaultFailedChangeRamPriority.eventLevel == 2
        assert defaultFailedChangeRamPriority.classType == "FailedChangeRamPriority"
        assert defaultFailedChangeRamPriority.className == "FailedChangeRamPriority"
        assert defaultFailedChangeRamPriority.isConform == True

        with self.assertRaises(FailedChangeRamPriority):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(RamStateError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(RamError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(RamEvent):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(FailedChangeSystemStockagePriority):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(SystemStockageError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(FailedChangeFolderPriority):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(FolderStateError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(FolderError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(FolderEvent):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(FailedChangeSystemComponentPriority):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(ClassError):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(Error):
            raise defaultFailedChangeRamPriority
        with self.assertRaises(Event):
            raise defaultFailedChangeRamPriority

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
                FailedChangeRamPriority(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeRamPriority.to_dict()
        createdFailedChangeRamPriority = FailedChangeRamPriority.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeRamPriority, FailedChangeRamPriority)
        assert createdFailedChangeRamPriority == self.failedChangeRamPriority
        assert createdFailedChangeRamPriority.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeRamPriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeRamPriority.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeRamPriority = FailedChangeRamPriority.__init_from_json__(self.failedChangeRamPriority.to_json())
        assert isinstance(createdFailedChangeRamPriority, FailedChangeRamPriority)
        assert createdFailedChangeRamPriority == self.failedChangeRamPriority

        with self.assertRaises(TypeError):
            FailedChangeRamPriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeRamPriority.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeRamPriority = FailedChangeRamPriority.__init_from_bytes__(self.failedChangeRamPriority.to_bytes())
        assert isinstance(createdFailedChangeRamPriority, FailedChangeRamPriority)
        assert createdFailedChangeRamPriority == self.failedChangeRamPriority

        with self.assertRaises(TypeError):
            FailedChangeRamPriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeRamPriority.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedChangeRamPriority, attributeName, newValue)
            assert getattr(self.failedChangeRamPriority, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeRamPriority, attributeName, badValue)
            assert getattr(self.failedChangeRamPriority, attributeName) == newValue

            self.failedChangeRamPriority.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeRamPriority, attributeName, newValue)
            self.failedChangeRamPriority.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeRamPriority.check_attributes_conformity() == True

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
            value = getattr(self.failedChangeRamPriority, attributeName)
            setattr(self.failedChangeRamPriority, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeRamPriority, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeRamPriority.check_attributes_conformity() == False
            assert self.failedChangeRamPriority.isConform == False
            assert str(self.failedChangeRamPriority) == NOT_CONFORM_TEXT

            setattr(self.failedChangeRamPriority, f"_{attributeName}", value)
            assert getattr(self.failedChangeRamPriority, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeRamPriority.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeRamPriority.set_target_from_instance(source) == True
        assert self.failedChangeRamPriority.targetId == 55
        assert self.failedChangeRamPriority.targetClassUuid == source.uuid
        assert self.failedChangeRamPriority.targetClassName == source.className
        assert self.failedChangeRamPriority.targetClassId == 12
        assert self.failedChangeRamPriority.targetClassCode == 0x120
        assert self.failedChangeRamPriority.targetComponentName == source.componentName
        assert self.failedChangeRamPriority.targetComponentType == source.componentType
        assert self.failedChangeRamPriority.targetSystemId == source.systemId
        assert self.failedChangeRamPriority.targetFolderPath == ""
        assert self.failedChangeRamPriority.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeRamPriority.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeRamPriority.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedChangeRamPriority.set_target_from_instance(badSource) == False
        assert self.failedChangeRamPriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeRamPriority.set_target_from_instance(source) == False

        self.failedChangeRamPriority.lock()
        assert self.failedChangeRamPriority.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeRamPriority.set_target_from_component(source) == True
        assert self.failedChangeRamPriority.targetId == 55
        assert self.failedChangeRamPriority.targetClassUuid == source.uuid
        assert self.failedChangeRamPriority.targetClassName == source.className
        assert self.failedChangeRamPriority.targetClassId == 12
        assert self.failedChangeRamPriority.targetClassCode == 0x120
        assert self.failedChangeRamPriority.targetComponentName == source.componentName
        assert self.failedChangeRamPriority.targetComponentType == source.componentType
        assert self.failedChangeRamPriority.targetSystemId == source.systemId
        assert self.failedChangeRamPriority.targetFolderPath == ""
        assert self.failedChangeRamPriority.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedChangeRamPriority.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedChangeRamPriority.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedChangeRamPriority.set_target_from_component(badSource) == False
        assert self.failedChangeRamPriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeRamPriority.set_target_from_component(source) == False

        self.failedChangeRamPriority.lock()
        assert self.failedChangeRamPriority.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeRamPriority.update({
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
        assert self.failedChangeRamPriority.stateName == "isActive"
        assert self.failedChangeRamPriority.oldState == "old"
        assert self.failedChangeRamPriority.newState == "new"
        assert self.failedChangeRamPriority.targetFolderPath == "data/new"
        assert self.failedChangeRamPriority.targetFolderName == "new"
        assert self.failedChangeRamPriority.targetFolderSize == 200
        assert self.failedChangeRamPriority.targetFolderFileCount == 13
        assert self.failedChangeRamPriority.targetStockageTotalMemory == 2000
        assert self.failedChangeRamPriority.targetStockageAvailableMemory == 100
        assert self.failedChangeRamPriority.targetStockageUsagePercentage == 95.5
        assert self.failedChangeRamPriority.targetComponentName == "new component"
        assert self.failedChangeRamPriority.targetComponentType == "soundCard"
        assert self.failedChangeRamPriority.targetSystemId == 8
        assert self.failedChangeRamPriority.targetId == 43
        assert self.failedChangeRamPriority.targetClassUuid == "new-target-uuid"
        assert self.failedChangeRamPriority.targetClassName == "NewTarget"
        assert self.failedChangeRamPriority.targetClassId == 11
        assert self.failedChangeRamPriority.targetClassCode == 257
        assert self.failedChangeRamPriority.description == "updated"

        assert self.failedChangeRamPriority.update({"unknownKey": 1}) == False
        assert self.failedChangeRamPriority.update("not_a_dict") == False
        assert self.failedChangeRamPriority.update({"readOnly": True}) == True
        assert self.failedChangeRamPriority.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeRamPriority.to_dict()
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
        assert data["checksum"] == self.failedChangeRamPriority.checksum
        assert "checksum" not in self.failedChangeRamPriority.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeRamPriority(readOnly=False)
        assert target.from_dict(self.failedChangeRamPriority.to_dict()) == True
        assert target == self.failedChangeRamPriority

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeRamPriority.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeRamPriority.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeRamPriority)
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
        assert self.failedChangeRamPriority.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeRamPriority.uuid == "restored-uuid"
        assert self.failedChangeRamPriority.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeRamPriority.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeRamPriority.checksum
        assert self.failedChangeRamPriority.restore_identity({}) == False
        assert self.failedChangeRamPriority.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeRamPriority.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeRamPriority.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeRamPriority.clone()
            assert clone.uuid != self.failedChangeRamPriority.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeRamPriority.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeRamPriority = self.build_failedChangeRamPriority(readOnly=True)
        assert lockedFailedChangeRamPriority.unlock() == True
        assert lockedFailedChangeRamPriority.instanceVersion == 2
        assert lockedFailedChangeRamPriority.unlock() == False
        assert lockedFailedChangeRamPriority.instanceVersion == 2
