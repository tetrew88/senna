"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveUpdated import *

class Test_ramTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the RamTimeToLiveUpdated

            attribute:
                ramTimeToLiveUpdated: class to test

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

    def build_ramTimeToLiveUpdated(self, readOnly: bool = False):
        return RamTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="ramTimeToLiveUpdated",
            event="ram time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTimeToLiveUpdated",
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
            self.ramTimeToLiveUpdated = self.build_ramTimeToLiveUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramTimeToLiveUpdated, RamTimeToLiveUpdated)
        assert isinstance(self.ramTimeToLiveUpdated, RamLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveUpdated, RamEvent)
        assert isinstance(self.ramTimeToLiveUpdated, SystemStockageTimeToLiveUpdated)
        assert isinstance(self.ramTimeToLiveUpdated, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveUpdated, SystemStockageEvent)
        assert isinstance(self.ramTimeToLiveUpdated, FolderTimeToLiveUpdated)
        assert isinstance(self.ramTimeToLiveUpdated, FolderLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveUpdated, FolderEvent)
        assert isinstance(self.ramTimeToLiveUpdated, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.ramTimeToLiveUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveUpdated, SystemComponentEvent)
        assert isinstance(self.ramTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.ramTimeToLiveUpdated, Event)
        assert isinstance(self.ramTimeToLiveUpdated, MainClass)
        assert isinstance(self.ramTimeToLiveUpdated, Exception)

        assert self.ramTimeToLiveUpdated.id == 1
        assert self.ramTimeToLiveUpdated.oldTimeToLive == 10
        assert self.ramTimeToLiveUpdated.newTimeToLive == 30
        assert self.ramTimeToLiveUpdated.targetFolderPath == "data/disk"
        assert self.ramTimeToLiveUpdated.targetFolderName == "disk"
        assert self.ramTimeToLiveUpdated.targetFolderSize == 100
        assert self.ramTimeToLiveUpdated.targetFolderFileCount == 12
        assert self.ramTimeToLiveUpdated.targetStockageTotalMemory == 1000
        assert self.ramTimeToLiveUpdated.targetStockageAvailableMemory == 750
        assert self.ramTimeToLiveUpdated.targetStockageUsagePercentage == 25.0
        assert self.ramTimeToLiveUpdated.targetComponentName == "test component"
        assert self.ramTimeToLiveUpdated.targetComponentType == "graphicCard"
        assert self.ramTimeToLiveUpdated.targetSystemId == 7
        assert self.ramTimeToLiveUpdated.targetId == 42
        assert self.ramTimeToLiveUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramTimeToLiveUpdated.targetClassName == "TestTarget"
        assert self.ramTimeToLiveUpdated.targetClassId == 10
        assert self.ramTimeToLiveUpdated.targetClassCode == 256
        assert self.ramTimeToLiveUpdated.eventType == "ramTimeToLiveUpdated"
        assert self.ramTimeToLiveUpdated.event == "ram time to live updated"
        assert self.ramTimeToLiveUpdated.classType == "RamTimeToLiveUpdated"
        assert self.ramTimeToLiveUpdated.className == "RamTimeToLiveUpdated"
        assert self.ramTimeToLiveUpdated.isConform == True

    def test_creation(self):
        defaultRamTimeToLiveUpdated = RamTimeToLiveUpdated()
        assert defaultRamTimeToLiveUpdated.id == 0
        assert defaultRamTimeToLiveUpdated.readOnly == True
        assert defaultRamTimeToLiveUpdated.oldTimeToLive == 0
        assert defaultRamTimeToLiveUpdated.newTimeToLive == 0
        assert defaultRamTimeToLiveUpdated.targetFolderPath == ""
        assert defaultRamTimeToLiveUpdated.targetFolderName == ""
        assert defaultRamTimeToLiveUpdated.targetFolderSize == -1
        assert defaultRamTimeToLiveUpdated.targetFolderFileCount == -1
        assert defaultRamTimeToLiveUpdated.targetStockageTotalMemory == -1
        assert defaultRamTimeToLiveUpdated.targetStockageAvailableMemory == -1
        assert defaultRamTimeToLiveUpdated.targetStockageUsagePercentage == -1.0
        assert defaultRamTimeToLiveUpdated.targetComponentName == ""
        assert defaultRamTimeToLiveUpdated.targetComponentType == ""
        assert defaultRamTimeToLiveUpdated.targetSystemId == 0
        assert defaultRamTimeToLiveUpdated.targetId == 0
        assert defaultRamTimeToLiveUpdated.targetClassUuid == ""
        assert defaultRamTimeToLiveUpdated.targetClassName == ""
        assert defaultRamTimeToLiveUpdated.targetClassId == 0
        assert defaultRamTimeToLiveUpdated.targetClassCode == 0
        assert defaultRamTimeToLiveUpdated.eventType == "ramLifeCycleEvent"
        assert defaultRamTimeToLiveUpdated.event == "ram time to live updated"
        assert defaultRamTimeToLiveUpdated.eventCode == 0
        assert defaultRamTimeToLiveUpdated.eventLevel == 0
        assert defaultRamTimeToLiveUpdated.classType == "RamTimeToLiveUpdated"
        assert defaultRamTimeToLiveUpdated.className == "RamTimeToLiveUpdated"
        assert defaultRamTimeToLiveUpdated.isConform == True

        with self.assertRaises(RamTimeToLiveUpdated):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(RamEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(SystemStockageTimeToLiveUpdated):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(FolderTimeToLiveUpdated):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(FolderEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise defaultRamTimeToLiveUpdated
        with self.assertRaises(Event):
            raise defaultRamTimeToLiveUpdated

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
                RamTimeToLiveUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramTimeToLiveUpdated.to_dict()
        createdRamTimeToLiveUpdated = RamTimeToLiveUpdated.__init_from_dict__(validDict)
        assert isinstance(createdRamTimeToLiveUpdated, RamTimeToLiveUpdated)
        assert createdRamTimeToLiveUpdated == self.ramTimeToLiveUpdated
        assert createdRamTimeToLiveUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamTimeToLiveUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamTimeToLiveUpdated = RamTimeToLiveUpdated.__init_from_json__(self.ramTimeToLiveUpdated.to_json())
        assert isinstance(createdRamTimeToLiveUpdated, RamTimeToLiveUpdated)
        assert createdRamTimeToLiveUpdated == self.ramTimeToLiveUpdated

        with self.assertRaises(TypeError):
            RamTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamTimeToLiveUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamTimeToLiveUpdated = RamTimeToLiveUpdated.__init_from_bytes__(self.ramTimeToLiveUpdated.to_bytes())
        assert isinstance(createdRamTimeToLiveUpdated, RamTimeToLiveUpdated)
        assert createdRamTimeToLiveUpdated == self.ramTimeToLiveUpdated

        with self.assertRaises(TypeError):
            RamTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamTimeToLiveUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("oldTimeToLive", 20, "bad_int"),
            ("newTimeToLive", 40, "bad_int"),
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
            setattr(self.ramTimeToLiveUpdated, attributeName, newValue)
            assert getattr(self.ramTimeToLiveUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramTimeToLiveUpdated, attributeName, badValue)
            assert getattr(self.ramTimeToLiveUpdated, attributeName) == newValue

            self.ramTimeToLiveUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramTimeToLiveUpdated, attributeName, newValue)
            self.ramTimeToLiveUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramTimeToLiveUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
            value = getattr(self.ramTimeToLiveUpdated, attributeName)
            setattr(self.ramTimeToLiveUpdated, f"_{attributeName}", badValue)
            assert getattr(self.ramTimeToLiveUpdated, f"check_{attributeName}_conformity")() == False
            assert self.ramTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.ramTimeToLiveUpdated.isConform == False
            assert str(self.ramTimeToLiveUpdated) == NOT_CONFORM_TEXT

            setattr(self.ramTimeToLiveUpdated, f"_{attributeName}", value)
            assert getattr(self.ramTimeToLiveUpdated, f"check_{attributeName}_conformity")() == True
            assert self.ramTimeToLiveUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.ramTimeToLiveUpdated.targetId == 55
        assert self.ramTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.ramTimeToLiveUpdated.targetClassName == source.className
        assert self.ramTimeToLiveUpdated.targetClassId == 12
        assert self.ramTimeToLiveUpdated.targetClassCode == 0x120
        assert self.ramTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.ramTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.ramTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.ramTimeToLiveUpdated.targetFolderPath == ""
        assert self.ramTimeToLiveUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTimeToLiveUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTimeToLiveUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTimeToLiveUpdated.set_target_from_instance(badSource) == False
        assert self.ramTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.ramTimeToLiveUpdated.set_target_from_instance(source) == False

        self.ramTimeToLiveUpdated.lock()
        assert self.ramTimeToLiveUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramTimeToLiveUpdated.set_target_from_component(source) == True
        assert self.ramTimeToLiveUpdated.targetId == 55
        assert self.ramTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.ramTimeToLiveUpdated.targetClassName == source.className
        assert self.ramTimeToLiveUpdated.targetClassId == 12
        assert self.ramTimeToLiveUpdated.targetClassCode == 0x120
        assert self.ramTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.ramTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.ramTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.ramTimeToLiveUpdated.targetFolderPath == ""
        assert self.ramTimeToLiveUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTimeToLiveUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTimeToLiveUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTimeToLiveUpdated.set_target_from_component(badSource) == False
        assert self.ramTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.ramTimeToLiveUpdated.set_target_from_component(source) == False

        self.ramTimeToLiveUpdated.lock()
        assert self.ramTimeToLiveUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramTimeToLiveUpdated.update({
            "oldTimeToLive": 20,
            "newTimeToLive": 40,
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
        assert self.ramTimeToLiveUpdated.oldTimeToLive == 20
        assert self.ramTimeToLiveUpdated.newTimeToLive == 40
        assert self.ramTimeToLiveUpdated.targetFolderPath == "data/new"
        assert self.ramTimeToLiveUpdated.targetFolderName == "new"
        assert self.ramTimeToLiveUpdated.targetFolderSize == 200
        assert self.ramTimeToLiveUpdated.targetFolderFileCount == 13
        assert self.ramTimeToLiveUpdated.targetStockageTotalMemory == 2000
        assert self.ramTimeToLiveUpdated.targetStockageAvailableMemory == 100
        assert self.ramTimeToLiveUpdated.targetStockageUsagePercentage == 95.5
        assert self.ramTimeToLiveUpdated.targetComponentName == "new component"
        assert self.ramTimeToLiveUpdated.targetComponentType == "soundCard"
        assert self.ramTimeToLiveUpdated.targetSystemId == 8
        assert self.ramTimeToLiveUpdated.targetId == 43
        assert self.ramTimeToLiveUpdated.targetClassUuid == "new-target-uuid"
        assert self.ramTimeToLiveUpdated.targetClassName == "NewTarget"
        assert self.ramTimeToLiveUpdated.targetClassId == 11
        assert self.ramTimeToLiveUpdated.targetClassCode == 257
        assert self.ramTimeToLiveUpdated.description == "updated"

        assert self.ramTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.ramTimeToLiveUpdated.update("not_a_dict") == False
        assert self.ramTimeToLiveUpdated.update({"readOnly": True}) == True
        assert self.ramTimeToLiveUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramTimeToLiveUpdated.to_dict()
        assert data["oldTimeToLive"] == 10
        assert data["newTimeToLive"] == 30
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
        assert data["checksum"] == self.ramTimeToLiveUpdated.checksum
        assert "checksum" not in self.ramTimeToLiveUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamTimeToLiveUpdated(readOnly=False)
        assert target.from_dict(self.ramTimeToLiveUpdated.to_dict()) == True
        assert target == self.ramTimeToLiveUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramTimeToLiveUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramTimeToLiveUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramTimeToLiveUpdated)
        assert "oldTimeToLive: 10" in text
        assert "newTimeToLive: 30" in text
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
        assert self.ramTimeToLiveUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramTimeToLiveUpdated.uuid == "restored-uuid"
        assert self.ramTimeToLiveUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramTimeToLiveUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramTimeToLiveUpdated.checksum
        assert self.ramTimeToLiveUpdated.restore_identity({}) == False
        assert self.ramTimeToLiveUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramTimeToLiveUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramTimeToLiveUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramTimeToLiveUpdated.clone()
            assert clone.uuid != self.ramTimeToLiveUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramTimeToLiveUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamTimeToLiveUpdated = self.build_ramTimeToLiveUpdated(readOnly=True)
        assert lockedRamTimeToLiveUpdated.unlock() == True
        assert lockedRamTimeToLiveUpdated.instanceVersion == 2
        assert lockedRamTimeToLiveUpdated.unlock() == False
        assert lockedRamTimeToLiveUpdated.instanceVersion == 2
