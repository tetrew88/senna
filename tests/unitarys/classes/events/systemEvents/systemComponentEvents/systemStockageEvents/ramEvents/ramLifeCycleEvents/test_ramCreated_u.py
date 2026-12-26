"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCreated import *

class Test_ramCreated_u(unittest.TestCase):
    """
        testing class of the RamCreated

            attribute:
                ramCreated: class to test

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

    def build_ramCreated(self, readOnly: bool = False):
        return RamCreated(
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
            eventType="ramCreated",
            event="ram created",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamCreated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamCreated",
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
            self.ramCreated = self.build_ramCreated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramCreated, RamCreated)
        assert isinstance(self.ramCreated, RamLifeCycleEvent)
        assert isinstance(self.ramCreated, RamEvent)
        assert isinstance(self.ramCreated, SystemStockageCreated)
        assert isinstance(self.ramCreated, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramCreated, SystemStockageEvent)
        assert isinstance(self.ramCreated, FolderCreated)
        assert isinstance(self.ramCreated, FolderLifeCycleEvent)
        assert isinstance(self.ramCreated, FolderEvent)
        assert isinstance(self.ramCreated, SystemComponentCreated)
        assert isinstance(self.ramCreated, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramCreated, SystemComponentEvent)
        assert isinstance(self.ramCreated, ClassLifeCycleEvent)
        assert isinstance(self.ramCreated, ClassEvent)
        assert isinstance(self.ramCreated, Event)
        assert isinstance(self.ramCreated, MainClass)
        assert isinstance(self.ramCreated, Exception)

        assert self.ramCreated.id == 1
        assert self.ramCreated.targetFolderPath == "data/disk"
        assert self.ramCreated.targetFolderName == "disk"
        assert self.ramCreated.targetFolderSize == 100
        assert self.ramCreated.targetFolderFileCount == 12
        assert self.ramCreated.targetStockageTotalMemory == 1000
        assert self.ramCreated.targetStockageAvailableMemory == 750
        assert self.ramCreated.targetStockageUsagePercentage == 25.0
        assert self.ramCreated.targetComponentName == "test component"
        assert self.ramCreated.targetComponentType == "graphicCard"
        assert self.ramCreated.targetSystemId == 7
        assert self.ramCreated.targetId == 42
        assert self.ramCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramCreated.targetClassName == "TestTarget"
        assert self.ramCreated.targetClassId == 10
        assert self.ramCreated.targetClassCode == 256
        assert self.ramCreated.eventType == "ramCreated"
        assert self.ramCreated.event == "ram created"
        assert self.ramCreated.classType == "RamCreated"
        assert self.ramCreated.className == "RamCreated"
        assert self.ramCreated.isConform == True

    def test_creation(self):
        defaultRamCreated = RamCreated()
        assert defaultRamCreated.id == 0
        assert defaultRamCreated.readOnly == True
        assert defaultRamCreated.targetFolderPath == ""
        assert defaultRamCreated.targetFolderName == ""
        assert defaultRamCreated.targetFolderSize == -1
        assert defaultRamCreated.targetFolderFileCount == -1
        assert defaultRamCreated.targetStockageTotalMemory == -1
        assert defaultRamCreated.targetStockageAvailableMemory == -1
        assert defaultRamCreated.targetStockageUsagePercentage == -1.0
        assert defaultRamCreated.targetComponentName == ""
        assert defaultRamCreated.targetComponentType == ""
        assert defaultRamCreated.targetSystemId == 0
        assert defaultRamCreated.targetId == 0
        assert defaultRamCreated.targetClassUuid == ""
        assert defaultRamCreated.targetClassName == ""
        assert defaultRamCreated.targetClassId == 0
        assert defaultRamCreated.targetClassCode == 0
        assert defaultRamCreated.eventType == "ramLifeCycleEvent"
        assert defaultRamCreated.event == "ram created"
        assert defaultRamCreated.eventCode == 0
        assert defaultRamCreated.eventLevel == 0
        assert defaultRamCreated.classType == "RamCreated"
        assert defaultRamCreated.className == "RamCreated"
        assert defaultRamCreated.isConform == True

        with self.assertRaises(RamCreated):
            raise defaultRamCreated
        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamCreated
        with self.assertRaises(RamEvent):
            raise defaultRamCreated
        with self.assertRaises(SystemStockageCreated):
            raise defaultRamCreated
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamCreated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamCreated
        with self.assertRaises(FolderCreated):
            raise defaultRamCreated
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamCreated
        with self.assertRaises(FolderEvent):
            raise defaultRamCreated
        with self.assertRaises(SystemComponentCreated):
            raise defaultRamCreated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamCreated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamCreated
        with self.assertRaises(ClassEvent):
            raise defaultRamCreated
        with self.assertRaises(Event):
            raise defaultRamCreated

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
                RamCreated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramCreated.to_dict()
        createdRamCreated = RamCreated.__init_from_dict__(validDict)
        assert isinstance(createdRamCreated, RamCreated)
        assert createdRamCreated == self.ramCreated
        assert createdRamCreated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamCreated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamCreated = RamCreated.__init_from_json__(self.ramCreated.to_json())
        assert isinstance(createdRamCreated, RamCreated)
        assert createdRamCreated == self.ramCreated

        with self.assertRaises(TypeError):
            RamCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamCreated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamCreated = RamCreated.__init_from_bytes__(self.ramCreated.to_bytes())
        assert isinstance(createdRamCreated, RamCreated)
        assert createdRamCreated == self.ramCreated

        with self.assertRaises(TypeError):
            RamCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamCreated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramCreated, attributeName, newValue)
            assert getattr(self.ramCreated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramCreated, attributeName, badValue)
            assert getattr(self.ramCreated, attributeName) == newValue

            self.ramCreated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramCreated, attributeName, newValue)
            self.ramCreated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramCreated.check_attributes_conformity() == True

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
            value = getattr(self.ramCreated, attributeName)
            setattr(self.ramCreated, f"_{attributeName}", badValue)
            assert getattr(self.ramCreated, f"check_{attributeName}_conformity")() == False
            assert self.ramCreated.check_attributes_conformity() == False
            assert self.ramCreated.isConform == False
            assert str(self.ramCreated) == NOT_CONFORM_TEXT

            setattr(self.ramCreated, f"_{attributeName}", value)
            assert getattr(self.ramCreated, f"check_{attributeName}_conformity")() == True
            assert self.ramCreated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramCreated.set_target_from_instance(source) == True
        assert self.ramCreated.targetId == 55
        assert self.ramCreated.targetClassUuid == source.uuid
        assert self.ramCreated.targetClassName == source.className
        assert self.ramCreated.targetClassId == 12
        assert self.ramCreated.targetClassCode == 0x120
        assert self.ramCreated.targetComponentName == source.componentName
        assert self.ramCreated.targetComponentType == source.componentType
        assert self.ramCreated.targetSystemId == source.systemId
        assert self.ramCreated.targetFolderPath == ""
        assert self.ramCreated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramCreated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramCreated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramCreated.set_target_from_instance(badSource) == False
        assert self.ramCreated.targetId == 55

        source._componentName = 123
        assert self.ramCreated.set_target_from_instance(source) == False

        self.ramCreated.lock()
        assert self.ramCreated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramCreated.set_target_from_component(source) == True
        assert self.ramCreated.targetId == 55
        assert self.ramCreated.targetClassUuid == source.uuid
        assert self.ramCreated.targetClassName == source.className
        assert self.ramCreated.targetClassId == 12
        assert self.ramCreated.targetClassCode == 0x120
        assert self.ramCreated.targetComponentName == source.componentName
        assert self.ramCreated.targetComponentType == source.componentType
        assert self.ramCreated.targetSystemId == source.systemId
        assert self.ramCreated.targetFolderPath == ""
        assert self.ramCreated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramCreated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramCreated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramCreated.set_target_from_component(badSource) == False
        assert self.ramCreated.targetId == 55

        source._componentName = 123
        assert self.ramCreated.set_target_from_component(source) == False

        self.ramCreated.lock()
        assert self.ramCreated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramCreated.update({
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
        assert self.ramCreated.targetFolderPath == "data/new"
        assert self.ramCreated.targetFolderName == "new"
        assert self.ramCreated.targetFolderSize == 200
        assert self.ramCreated.targetFolderFileCount == 13
        assert self.ramCreated.targetStockageTotalMemory == 2000
        assert self.ramCreated.targetStockageAvailableMemory == 100
        assert self.ramCreated.targetStockageUsagePercentage == 95.5
        assert self.ramCreated.targetComponentName == "new component"
        assert self.ramCreated.targetComponentType == "soundCard"
        assert self.ramCreated.targetSystemId == 8
        assert self.ramCreated.targetId == 43
        assert self.ramCreated.targetClassUuid == "new-target-uuid"
        assert self.ramCreated.targetClassName == "NewTarget"
        assert self.ramCreated.targetClassId == 11
        assert self.ramCreated.targetClassCode == 257
        assert self.ramCreated.description == "updated"

        assert self.ramCreated.update({"unknownKey": 1}) == False
        assert self.ramCreated.update("not_a_dict") == False
        assert self.ramCreated.update({"readOnly": True}) == True
        assert self.ramCreated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramCreated.to_dict()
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
        assert data["checksum"] == self.ramCreated.checksum
        assert "checksum" not in self.ramCreated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamCreated(readOnly=False)
        assert target.from_dict(self.ramCreated.to_dict()) == True
        assert target == self.ramCreated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramCreated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramCreated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramCreated)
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
        assert self.ramCreated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramCreated.uuid == "restored-uuid"
        assert self.ramCreated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramCreated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramCreated.checksum
        assert self.ramCreated.restore_identity({}) == False
        assert self.ramCreated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramCreated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramCreated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramCreated.clone()
            assert clone.uuid != self.ramCreated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramCreated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamCreated = self.build_ramCreated(readOnly=True)
        assert lockedRamCreated.unlock() == True
        assert lockedRamCreated.instanceVersion == 2
        assert lockedRamCreated.unlock() == False
        assert lockedRamCreated.instanceVersion == 2
