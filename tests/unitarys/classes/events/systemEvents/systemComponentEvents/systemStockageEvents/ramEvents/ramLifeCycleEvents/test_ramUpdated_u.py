"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramUpdated import *

class Test_ramUpdated_u(unittest.TestCase):
    """
        testing class of the RamUpdated

            attribute:
                ramUpdated: class to test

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

    def build_ramUpdated(self, readOnly: bool = False):
        return RamUpdated(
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
            eventType="ramUpdated",
            event="ram updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamUpdated",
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
            self.ramUpdated = self.build_ramUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramUpdated, RamUpdated)
        assert isinstance(self.ramUpdated, RamLifeCycleEvent)
        assert isinstance(self.ramUpdated, RamEvent)
        assert isinstance(self.ramUpdated, SystemStockageUpdated)
        assert isinstance(self.ramUpdated, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramUpdated, SystemStockageEvent)
        assert isinstance(self.ramUpdated, FolderUpdated)
        assert isinstance(self.ramUpdated, FolderLifeCycleEvent)
        assert isinstance(self.ramUpdated, FolderEvent)
        assert isinstance(self.ramUpdated, SystemComponentUpdated)
        assert isinstance(self.ramUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramUpdated, SystemComponentEvent)
        assert isinstance(self.ramUpdated, ClassLifeCycleEvent)
        assert isinstance(self.ramUpdated, ClassEvent)
        assert isinstance(self.ramUpdated, Event)
        assert isinstance(self.ramUpdated, MainClass)
        assert isinstance(self.ramUpdated, Exception)

        assert self.ramUpdated.id == 1
        assert self.ramUpdated.targetFolderPath == "data/disk"
        assert self.ramUpdated.targetFolderName == "disk"
        assert self.ramUpdated.targetFolderSize == 100
        assert self.ramUpdated.targetFolderFileCount == 12
        assert self.ramUpdated.targetStockageTotalMemory == 1000
        assert self.ramUpdated.targetStockageAvailableMemory == 750
        assert self.ramUpdated.targetStockageUsagePercentage == 25.0
        assert self.ramUpdated.targetComponentName == "test component"
        assert self.ramUpdated.targetComponentType == "graphicCard"
        assert self.ramUpdated.targetSystemId == 7
        assert self.ramUpdated.targetId == 42
        assert self.ramUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramUpdated.targetClassName == "TestTarget"
        assert self.ramUpdated.targetClassId == 10
        assert self.ramUpdated.targetClassCode == 256
        assert self.ramUpdated.eventType == "ramUpdated"
        assert self.ramUpdated.event == "ram updated"
        assert self.ramUpdated.classType == "RamUpdated"
        assert self.ramUpdated.className == "RamUpdated"
        assert self.ramUpdated.isConform == True

    def test_creation(self):
        defaultRamUpdated = RamUpdated()
        assert defaultRamUpdated.id == 0
        assert defaultRamUpdated.readOnly == True
        assert defaultRamUpdated.targetFolderPath == ""
        assert defaultRamUpdated.targetFolderName == ""
        assert defaultRamUpdated.targetFolderSize == -1
        assert defaultRamUpdated.targetFolderFileCount == -1
        assert defaultRamUpdated.targetStockageTotalMemory == -1
        assert defaultRamUpdated.targetStockageAvailableMemory == -1
        assert defaultRamUpdated.targetStockageUsagePercentage == -1.0
        assert defaultRamUpdated.targetComponentName == ""
        assert defaultRamUpdated.targetComponentType == ""
        assert defaultRamUpdated.targetSystemId == 0
        assert defaultRamUpdated.targetId == 0
        assert defaultRamUpdated.targetClassUuid == ""
        assert defaultRamUpdated.targetClassName == ""
        assert defaultRamUpdated.targetClassId == 0
        assert defaultRamUpdated.targetClassCode == 0
        assert defaultRamUpdated.eventType == "ramLifeCycleEvent"
        assert defaultRamUpdated.event == "ram updated"
        assert defaultRamUpdated.eventCode == 0
        assert defaultRamUpdated.eventLevel == 0
        assert defaultRamUpdated.classType == "RamUpdated"
        assert defaultRamUpdated.className == "RamUpdated"
        assert defaultRamUpdated.isConform == True

        with self.assertRaises(RamUpdated):
            raise defaultRamUpdated
        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamUpdated
        with self.assertRaises(RamEvent):
            raise defaultRamUpdated
        with self.assertRaises(SystemStockageUpdated):
            raise defaultRamUpdated
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamUpdated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamUpdated
        with self.assertRaises(FolderUpdated):
            raise defaultRamUpdated
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamUpdated
        with self.assertRaises(FolderEvent):
            raise defaultRamUpdated
        with self.assertRaises(SystemComponentUpdated):
            raise defaultRamUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamUpdated
        with self.assertRaises(ClassEvent):
            raise defaultRamUpdated
        with self.assertRaises(Event):
            raise defaultRamUpdated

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
                RamUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramUpdated.to_dict()
        createdRamUpdated = RamUpdated.__init_from_dict__(validDict)
        assert isinstance(createdRamUpdated, RamUpdated)
        assert createdRamUpdated == self.ramUpdated
        assert createdRamUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamUpdated = RamUpdated.__init_from_json__(self.ramUpdated.to_json())
        assert isinstance(createdRamUpdated, RamUpdated)
        assert createdRamUpdated == self.ramUpdated

        with self.assertRaises(TypeError):
            RamUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamUpdated = RamUpdated.__init_from_bytes__(self.ramUpdated.to_bytes())
        assert isinstance(createdRamUpdated, RamUpdated)
        assert createdRamUpdated == self.ramUpdated

        with self.assertRaises(TypeError):
            RamUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramUpdated, attributeName, newValue)
            assert getattr(self.ramUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramUpdated, attributeName, badValue)
            assert getattr(self.ramUpdated, attributeName) == newValue

            self.ramUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramUpdated, attributeName, newValue)
            self.ramUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramUpdated.check_attributes_conformity() == True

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
            value = getattr(self.ramUpdated, attributeName)
            setattr(self.ramUpdated, f"_{attributeName}", badValue)
            assert getattr(self.ramUpdated, f"check_{attributeName}_conformity")() == False
            assert self.ramUpdated.check_attributes_conformity() == False
            assert self.ramUpdated.isConform == False
            assert str(self.ramUpdated) == NOT_CONFORM_TEXT

            setattr(self.ramUpdated, f"_{attributeName}", value)
            assert getattr(self.ramUpdated, f"check_{attributeName}_conformity")() == True
            assert self.ramUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramUpdated.set_target_from_instance(source) == True
        assert self.ramUpdated.targetId == 55
        assert self.ramUpdated.targetClassUuid == source.uuid
        assert self.ramUpdated.targetClassName == source.className
        assert self.ramUpdated.targetClassId == 12
        assert self.ramUpdated.targetClassCode == 0x120
        assert self.ramUpdated.targetComponentName == source.componentName
        assert self.ramUpdated.targetComponentType == source.componentType
        assert self.ramUpdated.targetSystemId == source.systemId
        assert self.ramUpdated.targetFolderPath == ""
        assert self.ramUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramUpdated.set_target_from_instance(badSource) == False
        assert self.ramUpdated.targetId == 55

        source._componentName = 123
        assert self.ramUpdated.set_target_from_instance(source) == False

        self.ramUpdated.lock()
        assert self.ramUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramUpdated.set_target_from_component(source) == True
        assert self.ramUpdated.targetId == 55
        assert self.ramUpdated.targetClassUuid == source.uuid
        assert self.ramUpdated.targetClassName == source.className
        assert self.ramUpdated.targetClassId == 12
        assert self.ramUpdated.targetClassCode == 0x120
        assert self.ramUpdated.targetComponentName == source.componentName
        assert self.ramUpdated.targetComponentType == source.componentType
        assert self.ramUpdated.targetSystemId == source.systemId
        assert self.ramUpdated.targetFolderPath == ""
        assert self.ramUpdated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUpdated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUpdated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramUpdated.set_target_from_component(badSource) == False
        assert self.ramUpdated.targetId == 55

        source._componentName = 123
        assert self.ramUpdated.set_target_from_component(source) == False

        self.ramUpdated.lock()
        assert self.ramUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramUpdated.update({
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
        assert self.ramUpdated.targetFolderPath == "data/new"
        assert self.ramUpdated.targetFolderName == "new"
        assert self.ramUpdated.targetFolderSize == 200
        assert self.ramUpdated.targetFolderFileCount == 13
        assert self.ramUpdated.targetStockageTotalMemory == 2000
        assert self.ramUpdated.targetStockageAvailableMemory == 100
        assert self.ramUpdated.targetStockageUsagePercentage == 95.5
        assert self.ramUpdated.targetComponentName == "new component"
        assert self.ramUpdated.targetComponentType == "soundCard"
        assert self.ramUpdated.targetSystemId == 8
        assert self.ramUpdated.targetId == 43
        assert self.ramUpdated.targetClassUuid == "new-target-uuid"
        assert self.ramUpdated.targetClassName == "NewTarget"
        assert self.ramUpdated.targetClassId == 11
        assert self.ramUpdated.targetClassCode == 257
        assert self.ramUpdated.description == "updated"

        assert self.ramUpdated.update({"unknownKey": 1}) == False
        assert self.ramUpdated.update("not_a_dict") == False
        assert self.ramUpdated.update({"readOnly": True}) == True
        assert self.ramUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramUpdated.to_dict()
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
        assert data["checksum"] == self.ramUpdated.checksum
        assert "checksum" not in self.ramUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamUpdated(readOnly=False)
        assert target.from_dict(self.ramUpdated.to_dict()) == True
        assert target == self.ramUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramUpdated)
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
        assert self.ramUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramUpdated.uuid == "restored-uuid"
        assert self.ramUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramUpdated.checksum
        assert self.ramUpdated.restore_identity({}) == False
        assert self.ramUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramUpdated.clone()
            assert clone.uuid != self.ramUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamUpdated = self.build_ramUpdated(readOnly=True)
        assert lockedRamUpdated.unlock() == True
        assert lockedRamUpdated.instanceVersion == 2
        assert lockedRamUpdated.unlock() == False
        assert lockedRamUpdated.instanceVersion == 2
