"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedActivateRam import *

class Test_failedActivateRam_u(unittest.TestCase):
    """
        testing class of the FailedActivateRam

            attribute:
                failedActivateRam: class to test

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

    def build_failedActivateRam(self, readOnly: bool = False):
        return FailedActivateRam(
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
            eventType="failedActivateRam",
            event="failed activate ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateRam",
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
            self.failedActivateRam = self.build_failedActivateRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedActivateRam, FailedActivateRam)
        assert isinstance(self.failedActivateRam, RamStateError)
        assert isinstance(self.failedActivateRam, RamError)
        assert isinstance(self.failedActivateRam, RamEvent)
        assert isinstance(self.failedActivateRam, FailedActivateSystemStockage)
        assert isinstance(self.failedActivateRam, SystemStockageStateError)
        assert isinstance(self.failedActivateRam, SystemStockageError)
        assert isinstance(self.failedActivateRam, SystemStockageEvent)
        assert isinstance(self.failedActivateRam, FailedActivateFolder)
        assert isinstance(self.failedActivateRam, FolderStateError)
        assert isinstance(self.failedActivateRam, FolderError)
        assert isinstance(self.failedActivateRam, FolderEvent)
        assert isinstance(self.failedActivateRam, FailedActivateSystemComponent)
        assert isinstance(self.failedActivateRam, SystemComponentStateError)
        assert isinstance(self.failedActivateRam, SystemComponentError)
        assert isinstance(self.failedActivateRam, SystemComponentEvent)
        assert isinstance(self.failedActivateRam, ClassStateError)
        assert isinstance(self.failedActivateRam, ClassStateEvent)
        assert isinstance(self.failedActivateRam, ClassError)
        assert isinstance(self.failedActivateRam, ClassEvent)
        assert isinstance(self.failedActivateRam, Error)
        assert isinstance(self.failedActivateRam, Event)
        assert isinstance(self.failedActivateRam, MainClass)
        assert isinstance(self.failedActivateRam, Exception)

        assert self.failedActivateRam.id == 1
        assert self.failedActivateRam.stateName == "readOnly"
        assert self.failedActivateRam.oldState == "False"
        assert self.failedActivateRam.newState == "True"
        assert self.failedActivateRam.targetFolderPath == "data/disk"
        assert self.failedActivateRam.targetFolderName == "disk"
        assert self.failedActivateRam.targetFolderSize == 100
        assert self.failedActivateRam.targetFolderFileCount == 12
        assert self.failedActivateRam.targetStockageTotalMemory == 1000
        assert self.failedActivateRam.targetStockageAvailableMemory == 750
        assert self.failedActivateRam.targetStockageUsagePercentage == 25.0
        assert self.failedActivateRam.targetComponentName == "test component"
        assert self.failedActivateRam.targetComponentType == "graphicCard"
        assert self.failedActivateRam.targetSystemId == 7
        assert self.failedActivateRam.targetId == 42
        assert self.failedActivateRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedActivateRam.targetClassName == "TestTarget"
        assert self.failedActivateRam.targetClassId == 10
        assert self.failedActivateRam.targetClassCode == 256
        assert self.failedActivateRam.eventType == "failedActivateRam"
        assert self.failedActivateRam.event == "failed activate ram"
        assert self.failedActivateRam.classType == "FailedActivateRam"
        assert self.failedActivateRam.className == "FailedActivateRam"
        assert self.failedActivateRam.isConform == True

    def test_creation(self):
        defaultFailedActivateRam = FailedActivateRam()
        assert defaultFailedActivateRam.id == 0
        assert defaultFailedActivateRam.readOnly == True
        assert defaultFailedActivateRam.stateName == "isActive"
        assert defaultFailedActivateRam.oldState == "False"
        assert defaultFailedActivateRam.newState == "True"
        assert defaultFailedActivateRam.targetFolderPath == ""
        assert defaultFailedActivateRam.targetFolderName == ""
        assert defaultFailedActivateRam.targetFolderSize == -1
        assert defaultFailedActivateRam.targetFolderFileCount == -1
        assert defaultFailedActivateRam.targetStockageTotalMemory == -1
        assert defaultFailedActivateRam.targetStockageAvailableMemory == -1
        assert defaultFailedActivateRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedActivateRam.targetComponentName == ""
        assert defaultFailedActivateRam.targetComponentType == ""
        assert defaultFailedActivateRam.targetSystemId == 0
        assert defaultFailedActivateRam.targetId == 0
        assert defaultFailedActivateRam.targetClassUuid == ""
        assert defaultFailedActivateRam.targetClassName == ""
        assert defaultFailedActivateRam.targetClassId == 0
        assert defaultFailedActivateRam.targetClassCode == 0
        assert defaultFailedActivateRam.eventType == "ramStateError"
        assert defaultFailedActivateRam.event == "failed activate ram"
        assert defaultFailedActivateRam.eventCode == 500
        assert defaultFailedActivateRam.eventLevel == 2
        assert defaultFailedActivateRam.classType == "FailedActivateRam"
        assert defaultFailedActivateRam.className == "FailedActivateRam"
        assert defaultFailedActivateRam.isConform == True

        with self.assertRaises(FailedActivateRam):
            raise defaultFailedActivateRam
        with self.assertRaises(RamStateError):
            raise defaultFailedActivateRam
        with self.assertRaises(RamError):
            raise defaultFailedActivateRam
        with self.assertRaises(RamEvent):
            raise defaultFailedActivateRam
        with self.assertRaises(FailedActivateSystemStockage):
            raise defaultFailedActivateRam
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedActivateRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedActivateRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedActivateRam
        with self.assertRaises(FailedActivateFolder):
            raise defaultFailedActivateRam
        with self.assertRaises(FolderStateError):
            raise defaultFailedActivateRam
        with self.assertRaises(FolderError):
            raise defaultFailedActivateRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedActivateRam
        with self.assertRaises(FailedActivateSystemComponent):
            raise defaultFailedActivateRam
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedActivateRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedActivateRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedActivateRam
        with self.assertRaises(ClassStateError):
            raise defaultFailedActivateRam
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedActivateRam
        with self.assertRaises(ClassError):
            raise defaultFailedActivateRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedActivateRam
        with self.assertRaises(Error):
            raise defaultFailedActivateRam
        with self.assertRaises(Event):
            raise defaultFailedActivateRam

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
                FailedActivateRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedActivateRam.to_dict()
        createdFailedActivateRam = FailedActivateRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedActivateRam, FailedActivateRam)
        assert createdFailedActivateRam == self.failedActivateRam
        assert createdFailedActivateRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedActivateRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedActivateRam = FailedActivateRam.__init_from_json__(self.failedActivateRam.to_json())
        assert isinstance(createdFailedActivateRam, FailedActivateRam)
        assert createdFailedActivateRam == self.failedActivateRam

        with self.assertRaises(TypeError):
            FailedActivateRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedActivateRam = FailedActivateRam.__init_from_bytes__(self.failedActivateRam.to_bytes())
        assert isinstance(createdFailedActivateRam, FailedActivateRam)
        assert createdFailedActivateRam == self.failedActivateRam

        with self.assertRaises(TypeError):
            FailedActivateRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedActivateRam, attributeName, newValue)
            assert getattr(self.failedActivateRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateRam, attributeName, badValue)
            assert getattr(self.failedActivateRam, attributeName) == newValue

            self.failedActivateRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedActivateRam, attributeName, newValue)
            self.failedActivateRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedActivateRam.check_attributes_conformity() == True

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
            value = getattr(self.failedActivateRam, attributeName)
            setattr(self.failedActivateRam, f"_{attributeName}", badValue)
            assert getattr(self.failedActivateRam, f"check_{attributeName}_conformity")() == False
            assert self.failedActivateRam.check_attributes_conformity() == False
            assert self.failedActivateRam.isConform == False
            assert str(self.failedActivateRam) == NOT_CONFORM_TEXT

            setattr(self.failedActivateRam, f"_{attributeName}", value)
            assert getattr(self.failedActivateRam, f"check_{attributeName}_conformity")() == True
            assert self.failedActivateRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedActivateRam.set_target_from_instance(source) == True
        assert self.failedActivateRam.targetId == 55
        assert self.failedActivateRam.targetClassUuid == source.uuid
        assert self.failedActivateRam.targetClassName == source.className
        assert self.failedActivateRam.targetClassId == 12
        assert self.failedActivateRam.targetClassCode == 0x120
        assert self.failedActivateRam.targetComponentName == source.componentName
        assert self.failedActivateRam.targetComponentType == source.componentType
        assert self.failedActivateRam.targetSystemId == source.systemId
        assert self.failedActivateRam.targetFolderPath == ""
        assert self.failedActivateRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedActivateRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedActivateRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedActivateRam.set_target_from_instance(badSource) == False
        assert self.failedActivateRam.targetId == 55

        source._componentName = 123
        assert self.failedActivateRam.set_target_from_instance(source) == False

        self.failedActivateRam.lock()
        assert self.failedActivateRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedActivateRam.set_target_from_component(source) == True
        assert self.failedActivateRam.targetId == 55
        assert self.failedActivateRam.targetClassUuid == source.uuid
        assert self.failedActivateRam.targetClassName == source.className
        assert self.failedActivateRam.targetClassId == 12
        assert self.failedActivateRam.targetClassCode == 0x120
        assert self.failedActivateRam.targetComponentName == source.componentName
        assert self.failedActivateRam.targetComponentType == source.componentType
        assert self.failedActivateRam.targetSystemId == source.systemId
        assert self.failedActivateRam.targetFolderPath == ""
        assert self.failedActivateRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedActivateRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedActivateRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedActivateRam.set_target_from_component(badSource) == False
        assert self.failedActivateRam.targetId == 55

        source._componentName = 123
        assert self.failedActivateRam.set_target_from_component(source) == False

        self.failedActivateRam.lock()
        assert self.failedActivateRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedActivateRam.update({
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
        assert self.failedActivateRam.stateName == "isActive"
        assert self.failedActivateRam.oldState == "old"
        assert self.failedActivateRam.newState == "new"
        assert self.failedActivateRam.targetFolderPath == "data/new"
        assert self.failedActivateRam.targetFolderName == "new"
        assert self.failedActivateRam.targetFolderSize == 200
        assert self.failedActivateRam.targetFolderFileCount == 13
        assert self.failedActivateRam.targetStockageTotalMemory == 2000
        assert self.failedActivateRam.targetStockageAvailableMemory == 100
        assert self.failedActivateRam.targetStockageUsagePercentage == 95.5
        assert self.failedActivateRam.targetComponentName == "new component"
        assert self.failedActivateRam.targetComponentType == "soundCard"
        assert self.failedActivateRam.targetSystemId == 8
        assert self.failedActivateRam.targetId == 43
        assert self.failedActivateRam.targetClassUuid == "new-target-uuid"
        assert self.failedActivateRam.targetClassName == "NewTarget"
        assert self.failedActivateRam.targetClassId == 11
        assert self.failedActivateRam.targetClassCode == 257
        assert self.failedActivateRam.description == "updated"

        assert self.failedActivateRam.update({"unknownKey": 1}) == False
        assert self.failedActivateRam.update("not_a_dict") == False
        assert self.failedActivateRam.update({"readOnly": True}) == True
        assert self.failedActivateRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedActivateRam.to_dict()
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
        assert data["checksum"] == self.failedActivateRam.checksum
        assert "checksum" not in self.failedActivateRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedActivateRam(readOnly=False)
        assert target.from_dict(self.failedActivateRam.to_dict()) == True
        assert target == self.failedActivateRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedActivateRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedActivateRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedActivateRam)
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
        assert self.failedActivateRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedActivateRam.uuid == "restored-uuid"
        assert self.failedActivateRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedActivateRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedActivateRam.checksum
        assert self.failedActivateRam.restore_identity({}) == False
        assert self.failedActivateRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedActivateRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedActivateRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedActivateRam.clone()
            assert clone.uuid != self.failedActivateRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedActivateRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedActivateRam = self.build_failedActivateRam(readOnly=True)
        assert lockedFailedActivateRam.unlock() == True
        assert lockedFailedActivateRam.instanceVersion == 2
        assert lockedFailedActivateRam.unlock() == False
        assert lockedFailedActivateRam.instanceVersion == 2
