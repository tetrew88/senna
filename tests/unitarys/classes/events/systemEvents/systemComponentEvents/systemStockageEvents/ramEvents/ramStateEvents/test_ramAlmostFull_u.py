"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramAlmostFull import *

class Test_ramAlmostFull_u(unittest.TestCase):
    """
        testing class of the RamAlmostFull

            attribute:
                ramAlmostFull: class to test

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

    def build_ramAlmostFull(self, readOnly: bool = False):
        return RamAlmostFull(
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
            eventType="ramAlmostFull",
            event="ram almost full",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAlmostFull",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAlmostFull",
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
            self.ramAlmostFull = self.build_ramAlmostFull()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramAlmostFull, RamAlmostFull)
        assert isinstance(self.ramAlmostFull, RamStateEvent)
        assert isinstance(self.ramAlmostFull, RamEvent)
        assert isinstance(self.ramAlmostFull, SystemStockageAlmostFull)
        assert isinstance(self.ramAlmostFull, SystemStockageStateEvent)
        assert isinstance(self.ramAlmostFull, SystemStockageEvent)
        assert isinstance(self.ramAlmostFull, FolderStateEvent)
        assert isinstance(self.ramAlmostFull, FolderEvent)
        assert isinstance(self.ramAlmostFull, SystemComponentStateEvent)
        assert isinstance(self.ramAlmostFull, SystemComponentEvent)
        assert isinstance(self.ramAlmostFull, ClassStateEvent)
        assert isinstance(self.ramAlmostFull, ClassEvent)
        assert isinstance(self.ramAlmostFull, Event)
        assert isinstance(self.ramAlmostFull, MainClass)
        assert isinstance(self.ramAlmostFull, Exception)

        assert self.ramAlmostFull.id == 1
        assert self.ramAlmostFull.stateName == "readOnly"
        assert self.ramAlmostFull.oldState == "False"
        assert self.ramAlmostFull.newState == "True"
        assert self.ramAlmostFull.targetFolderPath == "data/disk"
        assert self.ramAlmostFull.targetFolderName == "disk"
        assert self.ramAlmostFull.targetFolderSize == 100
        assert self.ramAlmostFull.targetFolderFileCount == 12
        assert self.ramAlmostFull.targetStockageTotalMemory == 1000
        assert self.ramAlmostFull.targetStockageAvailableMemory == 750
        assert self.ramAlmostFull.targetStockageUsagePercentage == 25.0
        assert self.ramAlmostFull.targetComponentName == "test component"
        assert self.ramAlmostFull.targetComponentType == "graphicCard"
        assert self.ramAlmostFull.targetSystemId == 7
        assert self.ramAlmostFull.targetId == 42
        assert self.ramAlmostFull.targetClassUuid == "test-target-uuid-1234"
        assert self.ramAlmostFull.targetClassName == "TestTarget"
        assert self.ramAlmostFull.targetClassId == 10
        assert self.ramAlmostFull.targetClassCode == 256
        assert self.ramAlmostFull.eventType == "ramAlmostFull"
        assert self.ramAlmostFull.event == "ram almost full"
        assert self.ramAlmostFull.classType == "RamAlmostFull"
        assert self.ramAlmostFull.className == "RamAlmostFull"
        assert self.ramAlmostFull.isConform == True

    def test_creation(self):
        defaultRamAlmostFull = RamAlmostFull()
        assert defaultRamAlmostFull.id == 0
        assert defaultRamAlmostFull.readOnly == True
        assert defaultRamAlmostFull.stateName == "stockageUsagePercentage"
        assert defaultRamAlmostFull.oldState == ""
        assert defaultRamAlmostFull.newState == ""
        assert defaultRamAlmostFull.targetFolderPath == ""
        assert defaultRamAlmostFull.targetFolderName == ""
        assert defaultRamAlmostFull.targetFolderSize == -1
        assert defaultRamAlmostFull.targetFolderFileCount == -1
        assert defaultRamAlmostFull.targetStockageTotalMemory == -1
        assert defaultRamAlmostFull.targetStockageAvailableMemory == -1
        assert defaultRamAlmostFull.targetStockageUsagePercentage == -1.0
        assert defaultRamAlmostFull.targetComponentName == ""
        assert defaultRamAlmostFull.targetComponentType == ""
        assert defaultRamAlmostFull.targetSystemId == 0
        assert defaultRamAlmostFull.targetId == 0
        assert defaultRamAlmostFull.targetClassUuid == ""
        assert defaultRamAlmostFull.targetClassName == ""
        assert defaultRamAlmostFull.targetClassId == 0
        assert defaultRamAlmostFull.targetClassCode == 0
        assert defaultRamAlmostFull.eventType == "ramStateEvent"
        assert defaultRamAlmostFull.event == "ram almost full"
        assert defaultRamAlmostFull.eventCode == 0
        assert defaultRamAlmostFull.eventLevel == 2
        assert defaultRamAlmostFull.classType == "RamAlmostFull"
        assert defaultRamAlmostFull.className == "RamAlmostFull"
        assert defaultRamAlmostFull.isConform == True

        with self.assertRaises(RamAlmostFull):
            raise defaultRamAlmostFull
        with self.assertRaises(RamStateEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(RamEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(SystemStockageAlmostFull):
            raise defaultRamAlmostFull
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(FolderStateEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(FolderEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(ClassStateEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(ClassEvent):
            raise defaultRamAlmostFull
        with self.assertRaises(Event):
            raise defaultRamAlmostFull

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
                RamAlmostFull(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramAlmostFull.to_dict()
        createdRamAlmostFull = RamAlmostFull.__init_from_dict__(validDict)
        assert isinstance(createdRamAlmostFull, RamAlmostFull)
        assert createdRamAlmostFull == self.ramAlmostFull
        assert createdRamAlmostFull.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamAlmostFull.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamAlmostFull.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamAlmostFull = RamAlmostFull.__init_from_json__(self.ramAlmostFull.to_json())
        assert isinstance(createdRamAlmostFull, RamAlmostFull)
        assert createdRamAlmostFull == self.ramAlmostFull

        with self.assertRaises(TypeError):
            RamAlmostFull.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamAlmostFull.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamAlmostFull = RamAlmostFull.__init_from_bytes__(self.ramAlmostFull.to_bytes())
        assert isinstance(createdRamAlmostFull, RamAlmostFull)
        assert createdRamAlmostFull == self.ramAlmostFull

        with self.assertRaises(TypeError):
            RamAlmostFull.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamAlmostFull.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramAlmostFull, attributeName, newValue)
            assert getattr(self.ramAlmostFull, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramAlmostFull, attributeName, badValue)
            assert getattr(self.ramAlmostFull, attributeName) == newValue

            self.ramAlmostFull.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramAlmostFull, attributeName, newValue)
            self.ramAlmostFull.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramAlmostFull.check_attributes_conformity() == True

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
            value = getattr(self.ramAlmostFull, attributeName)
            setattr(self.ramAlmostFull, f"_{attributeName}", badValue)
            assert getattr(self.ramAlmostFull, f"check_{attributeName}_conformity")() == False
            assert self.ramAlmostFull.check_attributes_conformity() == False
            assert self.ramAlmostFull.isConform == False
            assert str(self.ramAlmostFull) == NOT_CONFORM_TEXT

            setattr(self.ramAlmostFull, f"_{attributeName}", value)
            assert getattr(self.ramAlmostFull, f"check_{attributeName}_conformity")() == True
            assert self.ramAlmostFull.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramAlmostFull.set_target_from_instance(source) == True
        assert self.ramAlmostFull.targetId == 55
        assert self.ramAlmostFull.targetClassUuid == source.uuid
        assert self.ramAlmostFull.targetClassName == source.className
        assert self.ramAlmostFull.targetClassId == 12
        assert self.ramAlmostFull.targetClassCode == 0x120
        assert self.ramAlmostFull.targetComponentName == source.componentName
        assert self.ramAlmostFull.targetComponentType == source.componentType
        assert self.ramAlmostFull.targetSystemId == source.systemId
        assert self.ramAlmostFull.targetFolderPath == ""
        assert self.ramAlmostFull.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAlmostFull.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAlmostFull.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAlmostFull.set_target_from_instance(badSource) == False
        assert self.ramAlmostFull.targetId == 55

        source._componentName = 123
        assert self.ramAlmostFull.set_target_from_instance(source) == False

        self.ramAlmostFull.lock()
        assert self.ramAlmostFull.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramAlmostFull.set_target_from_component(source) == True
        assert self.ramAlmostFull.targetId == 55
        assert self.ramAlmostFull.targetClassUuid == source.uuid
        assert self.ramAlmostFull.targetClassName == source.className
        assert self.ramAlmostFull.targetClassId == 12
        assert self.ramAlmostFull.targetClassCode == 0x120
        assert self.ramAlmostFull.targetComponentName == source.componentName
        assert self.ramAlmostFull.targetComponentType == source.componentType
        assert self.ramAlmostFull.targetSystemId == source.systemId
        assert self.ramAlmostFull.targetFolderPath == ""
        assert self.ramAlmostFull.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAlmostFull.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAlmostFull.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAlmostFull.set_target_from_component(badSource) == False
        assert self.ramAlmostFull.targetId == 55

        source._componentName = 123
        assert self.ramAlmostFull.set_target_from_component(source) == False

        self.ramAlmostFull.lock()
        assert self.ramAlmostFull.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramAlmostFull.update({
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
        assert self.ramAlmostFull.stateName == "isActive"
        assert self.ramAlmostFull.oldState == "old"
        assert self.ramAlmostFull.newState == "new"
        assert self.ramAlmostFull.targetFolderPath == "data/new"
        assert self.ramAlmostFull.targetFolderName == "new"
        assert self.ramAlmostFull.targetFolderSize == 200
        assert self.ramAlmostFull.targetFolderFileCount == 13
        assert self.ramAlmostFull.targetStockageTotalMemory == 2000
        assert self.ramAlmostFull.targetStockageAvailableMemory == 100
        assert self.ramAlmostFull.targetStockageUsagePercentage == 95.5
        assert self.ramAlmostFull.targetComponentName == "new component"
        assert self.ramAlmostFull.targetComponentType == "soundCard"
        assert self.ramAlmostFull.targetSystemId == 8
        assert self.ramAlmostFull.targetId == 43
        assert self.ramAlmostFull.targetClassUuid == "new-target-uuid"
        assert self.ramAlmostFull.targetClassName == "NewTarget"
        assert self.ramAlmostFull.targetClassId == 11
        assert self.ramAlmostFull.targetClassCode == 257
        assert self.ramAlmostFull.description == "updated"

        assert self.ramAlmostFull.update({"unknownKey": 1}) == False
        assert self.ramAlmostFull.update("not_a_dict") == False
        assert self.ramAlmostFull.update({"readOnly": True}) == True
        assert self.ramAlmostFull.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramAlmostFull.to_dict()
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
        assert data["checksum"] == self.ramAlmostFull.checksum
        assert "checksum" not in self.ramAlmostFull.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamAlmostFull(readOnly=False)
        assert target.from_dict(self.ramAlmostFull.to_dict()) == True
        assert target == self.ramAlmostFull

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramAlmostFull.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramAlmostFull.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramAlmostFull)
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
        assert self.ramAlmostFull.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramAlmostFull.uuid == "restored-uuid"
        assert self.ramAlmostFull.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramAlmostFull.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramAlmostFull.checksum
        assert self.ramAlmostFull.restore_identity({}) == False
        assert self.ramAlmostFull.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramAlmostFull.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramAlmostFull.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramAlmostFull.clone()
            assert clone.uuid != self.ramAlmostFull.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramAlmostFull.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamAlmostFull = self.build_ramAlmostFull(readOnly=True)
        assert lockedRamAlmostFull.unlock() == True
        assert lockedRamAlmostFull.instanceVersion == 2
        assert lockedRamAlmostFull.unlock() == False
        assert lockedRamAlmostFull.instanceVersion == 2
