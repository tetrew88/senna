"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedCheckRamConformity import *

class Test_failedCheckRamConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckRamConformity

            attribute:
                failedCheckRamConformity: class to test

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

    def build_failedCheckRamConformity(self, readOnly: bool = False):
        return FailedCheckRamConformity(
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
            eventType="failedCheckRamConformity",
            event="failed check ram conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckRamConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckRamConformity",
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
            self.failedCheckRamConformity = self.build_failedCheckRamConformity()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckRamConformity, FailedCheckRamConformity)
        assert isinstance(self.failedCheckRamConformity, RamStateError)
        assert isinstance(self.failedCheckRamConformity, RamError)
        assert isinstance(self.failedCheckRamConformity, RamEvent)
        assert isinstance(self.failedCheckRamConformity, FailedCheckSystemStockageConformity)
        assert isinstance(self.failedCheckRamConformity, SystemStockageStateError)
        assert isinstance(self.failedCheckRamConformity, SystemStockageError)
        assert isinstance(self.failedCheckRamConformity, SystemStockageEvent)
        assert isinstance(self.failedCheckRamConformity, FailedCheckFolderConformity)
        assert isinstance(self.failedCheckRamConformity, FolderStateError)
        assert isinstance(self.failedCheckRamConformity, FolderError)
        assert isinstance(self.failedCheckRamConformity, FolderEvent)
        assert isinstance(self.failedCheckRamConformity, FailedCheckSystemComponentConformity)
        assert isinstance(self.failedCheckRamConformity, SystemComponentStateError)
        assert isinstance(self.failedCheckRamConformity, SystemComponentError)
        assert isinstance(self.failedCheckRamConformity, SystemComponentEvent)
        assert isinstance(self.failedCheckRamConformity, ClassStateError)
        assert isinstance(self.failedCheckRamConformity, ClassStateEvent)
        assert isinstance(self.failedCheckRamConformity, ClassError)
        assert isinstance(self.failedCheckRamConformity, ClassEvent)
        assert isinstance(self.failedCheckRamConformity, Error)
        assert isinstance(self.failedCheckRamConformity, Event)
        assert isinstance(self.failedCheckRamConformity, MainClass)
        assert isinstance(self.failedCheckRamConformity, Exception)

        assert self.failedCheckRamConformity.id == 1
        assert self.failedCheckRamConformity.stateName == "readOnly"
        assert self.failedCheckRamConformity.oldState == "False"
        assert self.failedCheckRamConformity.newState == "True"
        assert self.failedCheckRamConformity.targetFolderPath == "data/disk"
        assert self.failedCheckRamConformity.targetFolderName == "disk"
        assert self.failedCheckRamConformity.targetFolderSize == 100
        assert self.failedCheckRamConformity.targetFolderFileCount == 12
        assert self.failedCheckRamConformity.targetStockageTotalMemory == 1000
        assert self.failedCheckRamConformity.targetStockageAvailableMemory == 750
        assert self.failedCheckRamConformity.targetStockageUsagePercentage == 25.0
        assert self.failedCheckRamConformity.targetComponentName == "test component"
        assert self.failedCheckRamConformity.targetComponentType == "graphicCard"
        assert self.failedCheckRamConformity.targetSystemId == 7
        assert self.failedCheckRamConformity.targetId == 42
        assert self.failedCheckRamConformity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckRamConformity.targetClassName == "TestTarget"
        assert self.failedCheckRamConformity.targetClassId == 10
        assert self.failedCheckRamConformity.targetClassCode == 256
        assert self.failedCheckRamConformity.eventType == "failedCheckRamConformity"
        assert self.failedCheckRamConformity.event == "failed check ram conformity"
        assert self.failedCheckRamConformity.classType == "FailedCheckRamConformity"
        assert self.failedCheckRamConformity.className == "FailedCheckRamConformity"
        assert self.failedCheckRamConformity.isConform == True

    def test_creation(self):
        defaultFailedCheckRamConformity = FailedCheckRamConformity()
        assert defaultFailedCheckRamConformity.id == 0
        assert defaultFailedCheckRamConformity.readOnly == True
        assert defaultFailedCheckRamConformity.stateName == "isConform"
        assert defaultFailedCheckRamConformity.oldState == "False"
        assert defaultFailedCheckRamConformity.newState == "True"
        assert defaultFailedCheckRamConformity.targetFolderPath == ""
        assert defaultFailedCheckRamConformity.targetFolderName == ""
        assert defaultFailedCheckRamConformity.targetFolderSize == -1
        assert defaultFailedCheckRamConformity.targetFolderFileCount == -1
        assert defaultFailedCheckRamConformity.targetStockageTotalMemory == -1
        assert defaultFailedCheckRamConformity.targetStockageAvailableMemory == -1
        assert defaultFailedCheckRamConformity.targetStockageUsagePercentage == -1.0
        assert defaultFailedCheckRamConformity.targetComponentName == ""
        assert defaultFailedCheckRamConformity.targetComponentType == ""
        assert defaultFailedCheckRamConformity.targetSystemId == 0
        assert defaultFailedCheckRamConformity.targetId == 0
        assert defaultFailedCheckRamConformity.targetClassUuid == ""
        assert defaultFailedCheckRamConformity.targetClassName == ""
        assert defaultFailedCheckRamConformity.targetClassId == 0
        assert defaultFailedCheckRamConformity.targetClassCode == 0
        assert defaultFailedCheckRamConformity.eventType == "ramStateError"
        assert defaultFailedCheckRamConformity.event == "failed check ram conformity"
        assert defaultFailedCheckRamConformity.eventCode == 500
        assert defaultFailedCheckRamConformity.eventLevel == 2
        assert defaultFailedCheckRamConformity.classType == "FailedCheckRamConformity"
        assert defaultFailedCheckRamConformity.className == "FailedCheckRamConformity"
        assert defaultFailedCheckRamConformity.isConform == True

        with self.assertRaises(FailedCheckRamConformity):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(RamStateError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(RamError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(RamEvent):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(FailedCheckSystemStockageConformity):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(FailedCheckFolderConformity):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(FolderStateError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(FolderError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(FolderEvent):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(ClassStateError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(ClassError):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(Error):
            raise defaultFailedCheckRamConformity
        with self.assertRaises(Event):
            raise defaultFailedCheckRamConformity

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
                FailedCheckRamConformity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckRamConformity.to_dict()
        createdFailedCheckRamConformity = FailedCheckRamConformity.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckRamConformity, FailedCheckRamConformity)
        assert createdFailedCheckRamConformity == self.failedCheckRamConformity
        assert createdFailedCheckRamConformity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckRamConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamConformity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckRamConformity = FailedCheckRamConformity.__init_from_json__(self.failedCheckRamConformity.to_json())
        assert isinstance(createdFailedCheckRamConformity, FailedCheckRamConformity)
        assert createdFailedCheckRamConformity == self.failedCheckRamConformity

        with self.assertRaises(TypeError):
            FailedCheckRamConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamConformity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckRamConformity = FailedCheckRamConformity.__init_from_bytes__(self.failedCheckRamConformity.to_bytes())
        assert isinstance(createdFailedCheckRamConformity, FailedCheckRamConformity)
        assert createdFailedCheckRamConformity == self.failedCheckRamConformity

        with self.assertRaises(TypeError):
            FailedCheckRamConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamConformity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckRamConformity, attributeName, newValue)
            assert getattr(self.failedCheckRamConformity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckRamConformity, attributeName, badValue)
            assert getattr(self.failedCheckRamConformity, attributeName) == newValue

            self.failedCheckRamConformity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckRamConformity, attributeName, newValue)
            self.failedCheckRamConformity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckRamConformity.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckRamConformity, attributeName)
            setattr(self.failedCheckRamConformity, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckRamConformity, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckRamConformity.check_attributes_conformity() == False
            assert self.failedCheckRamConformity.isConform == False
            assert str(self.failedCheckRamConformity) == NOT_CONFORM_TEXT

            setattr(self.failedCheckRamConformity, f"_{attributeName}", value)
            assert getattr(self.failedCheckRamConformity, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckRamConformity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckRamConformity.set_target_from_instance(source) == True
        assert self.failedCheckRamConformity.targetId == 55
        assert self.failedCheckRamConformity.targetClassUuid == source.uuid
        assert self.failedCheckRamConformity.targetClassName == source.className
        assert self.failedCheckRamConformity.targetClassId == 12
        assert self.failedCheckRamConformity.targetClassCode == 0x120
        assert self.failedCheckRamConformity.targetComponentName == source.componentName
        assert self.failedCheckRamConformity.targetComponentType == source.componentType
        assert self.failedCheckRamConformity.targetSystemId == source.systemId
        assert self.failedCheckRamConformity.targetFolderPath == ""
        assert self.failedCheckRamConformity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamConformity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamConformity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCheckRamConformity.set_target_from_instance(badSource) == False
        assert self.failedCheckRamConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckRamConformity.set_target_from_instance(source) == False

        self.failedCheckRamConformity.lock()
        assert self.failedCheckRamConformity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckRamConformity.set_target_from_component(source) == True
        assert self.failedCheckRamConformity.targetId == 55
        assert self.failedCheckRamConformity.targetClassUuid == source.uuid
        assert self.failedCheckRamConformity.targetClassName == source.className
        assert self.failedCheckRamConformity.targetClassId == 12
        assert self.failedCheckRamConformity.targetClassCode == 0x120
        assert self.failedCheckRamConformity.targetComponentName == source.componentName
        assert self.failedCheckRamConformity.targetComponentType == source.componentType
        assert self.failedCheckRamConformity.targetSystemId == source.systemId
        assert self.failedCheckRamConformity.targetFolderPath == ""
        assert self.failedCheckRamConformity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamConformity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamConformity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCheckRamConformity.set_target_from_component(badSource) == False
        assert self.failedCheckRamConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckRamConformity.set_target_from_component(source) == False

        self.failedCheckRamConformity.lock()
        assert self.failedCheckRamConformity.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckRamConformity.update({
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
        assert self.failedCheckRamConformity.stateName == "isActive"
        assert self.failedCheckRamConformity.oldState == "old"
        assert self.failedCheckRamConformity.newState == "new"
        assert self.failedCheckRamConformity.targetFolderPath == "data/new"
        assert self.failedCheckRamConformity.targetFolderName == "new"
        assert self.failedCheckRamConformity.targetFolderSize == 200
        assert self.failedCheckRamConformity.targetFolderFileCount == 13
        assert self.failedCheckRamConformity.targetStockageTotalMemory == 2000
        assert self.failedCheckRamConformity.targetStockageAvailableMemory == 100
        assert self.failedCheckRamConformity.targetStockageUsagePercentage == 95.5
        assert self.failedCheckRamConformity.targetComponentName == "new component"
        assert self.failedCheckRamConformity.targetComponentType == "soundCard"
        assert self.failedCheckRamConformity.targetSystemId == 8
        assert self.failedCheckRamConformity.targetId == 43
        assert self.failedCheckRamConformity.targetClassUuid == "new-target-uuid"
        assert self.failedCheckRamConformity.targetClassName == "NewTarget"
        assert self.failedCheckRamConformity.targetClassId == 11
        assert self.failedCheckRamConformity.targetClassCode == 257
        assert self.failedCheckRamConformity.description == "updated"

        assert self.failedCheckRamConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckRamConformity.update("not_a_dict") == False
        assert self.failedCheckRamConformity.update({"readOnly": True}) == True
        assert self.failedCheckRamConformity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckRamConformity.to_dict()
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
        assert data["checksum"] == self.failedCheckRamConformity.checksum
        assert "checksum" not in self.failedCheckRamConformity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckRamConformity(readOnly=False)
        assert target.from_dict(self.failedCheckRamConformity.to_dict()) == True
        assert target == self.failedCheckRamConformity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckRamConformity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckRamConformity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckRamConformity)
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
        assert self.failedCheckRamConformity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckRamConformity.uuid == "restored-uuid"
        assert self.failedCheckRamConformity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckRamConformity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckRamConformity.checksum
        assert self.failedCheckRamConformity.restore_identity({}) == False
        assert self.failedCheckRamConformity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckRamConformity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckRamConformity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckRamConformity.clone()
            assert clone.uuid != self.failedCheckRamConformity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckRamConformity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckRamConformity = self.build_failedCheckRamConformity(readOnly=True)
        assert lockedFailedCheckRamConformity.unlock() == True
        assert lockedFailedCheckRamConformity.instanceVersion == 2
        assert lockedFailedCheckRamConformity.unlock() == False
        assert lockedFailedCheckRamConformity.instanceVersion == 2
