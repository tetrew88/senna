"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramRefreshed import *

class Test_ramRefreshed_u(unittest.TestCase):
    """
        testing class of the RamRefreshed

            attribute:
                ramRefreshed: class to test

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

    def build_ramRefreshed(self, readOnly: bool = False):
        return RamRefreshed(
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
            eventType="ramRefreshed",
            event="ram refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamRefreshed",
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
            self.ramRefreshed = self.build_ramRefreshed()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramRefreshed, RamRefreshed)
        assert isinstance(self.ramRefreshed, RamLifeCycleEvent)
        assert isinstance(self.ramRefreshed, RamEvent)
        assert isinstance(self.ramRefreshed, SystemStockageRefreshed)
        assert isinstance(self.ramRefreshed, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramRefreshed, SystemStockageEvent)
        assert isinstance(self.ramRefreshed, FolderLifeCycleEvent)
        assert isinstance(self.ramRefreshed, FolderEvent)
        assert isinstance(self.ramRefreshed, SystemComponentRefreshed)
        assert isinstance(self.ramRefreshed, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramRefreshed, SystemComponentEvent)
        assert isinstance(self.ramRefreshed, ClassLifeCycleEvent)
        assert isinstance(self.ramRefreshed, ClassEvent)
        assert isinstance(self.ramRefreshed, Event)
        assert isinstance(self.ramRefreshed, MainClass)
        assert isinstance(self.ramRefreshed, Exception)

        assert self.ramRefreshed.id == 1
        assert self.ramRefreshed.targetFolderPath == "data/disk"
        assert self.ramRefreshed.targetFolderName == "disk"
        assert self.ramRefreshed.targetFolderSize == 100
        assert self.ramRefreshed.targetFolderFileCount == 12
        assert self.ramRefreshed.targetStockageTotalMemory == 1000
        assert self.ramRefreshed.targetStockageAvailableMemory == 750
        assert self.ramRefreshed.targetStockageUsagePercentage == 25.0
        assert self.ramRefreshed.targetComponentName == "test component"
        assert self.ramRefreshed.targetComponentType == "graphicCard"
        assert self.ramRefreshed.targetSystemId == 7
        assert self.ramRefreshed.targetId == 42
        assert self.ramRefreshed.targetClassUuid == "test-target-uuid-1234"
        assert self.ramRefreshed.targetClassName == "TestTarget"
        assert self.ramRefreshed.targetClassId == 10
        assert self.ramRefreshed.targetClassCode == 256
        assert self.ramRefreshed.eventType == "ramRefreshed"
        assert self.ramRefreshed.event == "ram refreshed"
        assert self.ramRefreshed.classType == "RamRefreshed"
        assert self.ramRefreshed.className == "RamRefreshed"
        assert self.ramRefreshed.isConform == True

    def test_creation(self):
        defaultRamRefreshed = RamRefreshed()
        assert defaultRamRefreshed.id == 0
        assert defaultRamRefreshed.readOnly == True
        assert defaultRamRefreshed.targetFolderPath == ""
        assert defaultRamRefreshed.targetFolderName == ""
        assert defaultRamRefreshed.targetFolderSize == -1
        assert defaultRamRefreshed.targetFolderFileCount == -1
        assert defaultRamRefreshed.targetStockageTotalMemory == -1
        assert defaultRamRefreshed.targetStockageAvailableMemory == -1
        assert defaultRamRefreshed.targetStockageUsagePercentage == -1.0
        assert defaultRamRefreshed.targetComponentName == ""
        assert defaultRamRefreshed.targetComponentType == ""
        assert defaultRamRefreshed.targetSystemId == 0
        assert defaultRamRefreshed.targetId == 0
        assert defaultRamRefreshed.targetClassUuid == ""
        assert defaultRamRefreshed.targetClassName == ""
        assert defaultRamRefreshed.targetClassId == 0
        assert defaultRamRefreshed.targetClassCode == 0
        assert defaultRamRefreshed.eventType == "ramLifeCycleEvent"
        assert defaultRamRefreshed.event == "ram refreshed"
        assert defaultRamRefreshed.eventCode == 0
        assert defaultRamRefreshed.eventLevel == 0
        assert defaultRamRefreshed.classType == "RamRefreshed"
        assert defaultRamRefreshed.className == "RamRefreshed"
        assert defaultRamRefreshed.isConform == True

        with self.assertRaises(RamRefreshed):
            raise defaultRamRefreshed
        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamRefreshed
        with self.assertRaises(RamEvent):
            raise defaultRamRefreshed
        with self.assertRaises(SystemStockageRefreshed):
            raise defaultRamRefreshed
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamRefreshed
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamRefreshed
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamRefreshed
        with self.assertRaises(FolderEvent):
            raise defaultRamRefreshed
        with self.assertRaises(SystemComponentRefreshed):
            raise defaultRamRefreshed
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamRefreshed
        with self.assertRaises(ClassEvent):
            raise defaultRamRefreshed
        with self.assertRaises(Event):
            raise defaultRamRefreshed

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
                RamRefreshed(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramRefreshed.to_dict()
        createdRamRefreshed = RamRefreshed.__init_from_dict__(validDict)
        assert isinstance(createdRamRefreshed, RamRefreshed)
        assert createdRamRefreshed == self.ramRefreshed
        assert createdRamRefreshed.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamRefreshed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamRefreshed.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamRefreshed = RamRefreshed.__init_from_json__(self.ramRefreshed.to_json())
        assert isinstance(createdRamRefreshed, RamRefreshed)
        assert createdRamRefreshed == self.ramRefreshed

        with self.assertRaises(TypeError):
            RamRefreshed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamRefreshed.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamRefreshed = RamRefreshed.__init_from_bytes__(self.ramRefreshed.to_bytes())
        assert isinstance(createdRamRefreshed, RamRefreshed)
        assert createdRamRefreshed == self.ramRefreshed

        with self.assertRaises(TypeError):
            RamRefreshed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamRefreshed.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramRefreshed, attributeName, newValue)
            assert getattr(self.ramRefreshed, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramRefreshed, attributeName, badValue)
            assert getattr(self.ramRefreshed, attributeName) == newValue

            self.ramRefreshed.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramRefreshed, attributeName, newValue)
            self.ramRefreshed.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramRefreshed.check_attributes_conformity() == True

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
            value = getattr(self.ramRefreshed, attributeName)
            setattr(self.ramRefreshed, f"_{attributeName}", badValue)
            assert getattr(self.ramRefreshed, f"check_{attributeName}_conformity")() == False
            assert self.ramRefreshed.check_attributes_conformity() == False
            assert self.ramRefreshed.isConform == False
            assert str(self.ramRefreshed) == NOT_CONFORM_TEXT

            setattr(self.ramRefreshed, f"_{attributeName}", value)
            assert getattr(self.ramRefreshed, f"check_{attributeName}_conformity")() == True
            assert self.ramRefreshed.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramRefreshed.set_target_from_instance(source) == True
        assert self.ramRefreshed.targetId == 55
        assert self.ramRefreshed.targetClassUuid == source.uuid
        assert self.ramRefreshed.targetClassName == source.className
        assert self.ramRefreshed.targetClassId == 12
        assert self.ramRefreshed.targetClassCode == 0x120
        assert self.ramRefreshed.targetComponentName == source.componentName
        assert self.ramRefreshed.targetComponentType == source.componentType
        assert self.ramRefreshed.targetSystemId == source.systemId
        assert self.ramRefreshed.targetFolderPath == ""
        assert self.ramRefreshed.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramRefreshed.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramRefreshed.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramRefreshed.set_target_from_instance(badSource) == False
        assert self.ramRefreshed.targetId == 55

        source._componentName = 123
        assert self.ramRefreshed.set_target_from_instance(source) == False

        self.ramRefreshed.lock()
        assert self.ramRefreshed.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramRefreshed.set_target_from_component(source) == True
        assert self.ramRefreshed.targetId == 55
        assert self.ramRefreshed.targetClassUuid == source.uuid
        assert self.ramRefreshed.targetClassName == source.className
        assert self.ramRefreshed.targetClassId == 12
        assert self.ramRefreshed.targetClassCode == 0x120
        assert self.ramRefreshed.targetComponentName == source.componentName
        assert self.ramRefreshed.targetComponentType == source.componentType
        assert self.ramRefreshed.targetSystemId == source.systemId
        assert self.ramRefreshed.targetFolderPath == ""
        assert self.ramRefreshed.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramRefreshed.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramRefreshed.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramRefreshed.set_target_from_component(badSource) == False
        assert self.ramRefreshed.targetId == 55

        source._componentName = 123
        assert self.ramRefreshed.set_target_from_component(source) == False

        self.ramRefreshed.lock()
        assert self.ramRefreshed.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramRefreshed.update({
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
        assert self.ramRefreshed.targetFolderPath == "data/new"
        assert self.ramRefreshed.targetFolderName == "new"
        assert self.ramRefreshed.targetFolderSize == 200
        assert self.ramRefreshed.targetFolderFileCount == 13
        assert self.ramRefreshed.targetStockageTotalMemory == 2000
        assert self.ramRefreshed.targetStockageAvailableMemory == 100
        assert self.ramRefreshed.targetStockageUsagePercentage == 95.5
        assert self.ramRefreshed.targetComponentName == "new component"
        assert self.ramRefreshed.targetComponentType == "soundCard"
        assert self.ramRefreshed.targetSystemId == 8
        assert self.ramRefreshed.targetId == 43
        assert self.ramRefreshed.targetClassUuid == "new-target-uuid"
        assert self.ramRefreshed.targetClassName == "NewTarget"
        assert self.ramRefreshed.targetClassId == 11
        assert self.ramRefreshed.targetClassCode == 257
        assert self.ramRefreshed.description == "updated"

        assert self.ramRefreshed.update({"unknownKey": 1}) == False
        assert self.ramRefreshed.update("not_a_dict") == False
        assert self.ramRefreshed.update({"readOnly": True}) == True
        assert self.ramRefreshed.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramRefreshed.to_dict()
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
        assert data["checksum"] == self.ramRefreshed.checksum
        assert "checksum" not in self.ramRefreshed.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamRefreshed(readOnly=False)
        assert target.from_dict(self.ramRefreshed.to_dict()) == True
        assert target == self.ramRefreshed

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramRefreshed.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramRefreshed.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramRefreshed)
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
        assert self.ramRefreshed.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramRefreshed.uuid == "restored-uuid"
        assert self.ramRefreshed.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramRefreshed.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramRefreshed.checksum
        assert self.ramRefreshed.restore_identity({}) == False
        assert self.ramRefreshed.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramRefreshed.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramRefreshed.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramRefreshed.clone()
            assert clone.uuid != self.ramRefreshed.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramRefreshed.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamRefreshed = self.build_ramRefreshed(readOnly=True)
        assert lockedRamRefreshed.unlock() == True
        assert lockedRamRefreshed.instanceVersion == 2
        assert lockedRamRefreshed.unlock() == False
        assert lockedRamRefreshed.instanceVersion == 2
