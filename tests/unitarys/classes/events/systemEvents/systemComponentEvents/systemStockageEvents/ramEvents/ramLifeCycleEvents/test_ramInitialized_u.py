"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramInitialized import *

class Test_ramInitialized_u(unittest.TestCase):
    """
        testing class of the RamInitialized

            attribute:
                ramInitialized: class to test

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

    def build_ramInitialized(self, readOnly: bool = False):
        return RamInitialized(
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
            eventType="ramInitialized",
            event="ram initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamInitialized",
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
            self.ramInitialized = self.build_ramInitialized()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramInitialized, RamInitialized)
        assert isinstance(self.ramInitialized, RamLifeCycleEvent)
        assert isinstance(self.ramInitialized, RamEvent)
        assert isinstance(self.ramInitialized, SystemStockageInitialized)
        assert isinstance(self.ramInitialized, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramInitialized, SystemStockageEvent)
        assert isinstance(self.ramInitialized, FolderInitialized)
        assert isinstance(self.ramInitialized, FolderLifeCycleEvent)
        assert isinstance(self.ramInitialized, FolderEvent)
        assert isinstance(self.ramInitialized, SystemComponentInitialized)
        assert isinstance(self.ramInitialized, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramInitialized, SystemComponentEvent)
        assert isinstance(self.ramInitialized, ClassLifeCycleEvent)
        assert isinstance(self.ramInitialized, ClassEvent)
        assert isinstance(self.ramInitialized, Event)
        assert isinstance(self.ramInitialized, MainClass)
        assert isinstance(self.ramInitialized, Exception)

        assert self.ramInitialized.id == 1
        assert self.ramInitialized.targetFolderPath == "data/disk"
        assert self.ramInitialized.targetFolderName == "disk"
        assert self.ramInitialized.targetFolderSize == 100
        assert self.ramInitialized.targetFolderFileCount == 12
        assert self.ramInitialized.targetStockageTotalMemory == 1000
        assert self.ramInitialized.targetStockageAvailableMemory == 750
        assert self.ramInitialized.targetStockageUsagePercentage == 25.0
        assert self.ramInitialized.targetComponentName == "test component"
        assert self.ramInitialized.targetComponentType == "graphicCard"
        assert self.ramInitialized.targetSystemId == 7
        assert self.ramInitialized.targetId == 42
        assert self.ramInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.ramInitialized.targetClassName == "TestTarget"
        assert self.ramInitialized.targetClassId == 10
        assert self.ramInitialized.targetClassCode == 256
        assert self.ramInitialized.eventType == "ramInitialized"
        assert self.ramInitialized.event == "ram initialized"
        assert self.ramInitialized.classType == "RamInitialized"
        assert self.ramInitialized.className == "RamInitialized"
        assert self.ramInitialized.isConform == True

    def test_creation(self):
        defaultRamInitialized = RamInitialized()
        assert defaultRamInitialized.id == 0
        assert defaultRamInitialized.readOnly == True
        assert defaultRamInitialized.targetFolderPath == ""
        assert defaultRamInitialized.targetFolderName == ""
        assert defaultRamInitialized.targetFolderSize == -1
        assert defaultRamInitialized.targetFolderFileCount == -1
        assert defaultRamInitialized.targetStockageTotalMemory == -1
        assert defaultRamInitialized.targetStockageAvailableMemory == -1
        assert defaultRamInitialized.targetStockageUsagePercentage == -1.0
        assert defaultRamInitialized.targetComponentName == ""
        assert defaultRamInitialized.targetComponentType == ""
        assert defaultRamInitialized.targetSystemId == 0
        assert defaultRamInitialized.targetId == 0
        assert defaultRamInitialized.targetClassUuid == ""
        assert defaultRamInitialized.targetClassName == ""
        assert defaultRamInitialized.targetClassId == 0
        assert defaultRamInitialized.targetClassCode == 0
        assert defaultRamInitialized.eventType == "ramLifeCycleEvent"
        assert defaultRamInitialized.event == "ram initialized"
        assert defaultRamInitialized.eventCode == 0
        assert defaultRamInitialized.eventLevel == 0
        assert defaultRamInitialized.classType == "RamInitialized"
        assert defaultRamInitialized.className == "RamInitialized"
        assert defaultRamInitialized.isConform == True

        with self.assertRaises(RamInitialized):
            raise defaultRamInitialized
        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamInitialized
        with self.assertRaises(RamEvent):
            raise defaultRamInitialized
        with self.assertRaises(SystemStockageInitialized):
            raise defaultRamInitialized
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamInitialized
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamInitialized
        with self.assertRaises(FolderInitialized):
            raise defaultRamInitialized
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamInitialized
        with self.assertRaises(FolderEvent):
            raise defaultRamInitialized
        with self.assertRaises(SystemComponentInitialized):
            raise defaultRamInitialized
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamInitialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamInitialized
        with self.assertRaises(ClassEvent):
            raise defaultRamInitialized
        with self.assertRaises(Event):
            raise defaultRamInitialized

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
                RamInitialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramInitialized.to_dict()
        createdRamInitialized = RamInitialized.__init_from_dict__(validDict)
        assert isinstance(createdRamInitialized, RamInitialized)
        assert createdRamInitialized == self.ramInitialized
        assert createdRamInitialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamInitialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamInitialized = RamInitialized.__init_from_json__(self.ramInitialized.to_json())
        assert isinstance(createdRamInitialized, RamInitialized)
        assert createdRamInitialized == self.ramInitialized

        with self.assertRaises(TypeError):
            RamInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamInitialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamInitialized = RamInitialized.__init_from_bytes__(self.ramInitialized.to_bytes())
        assert isinstance(createdRamInitialized, RamInitialized)
        assert createdRamInitialized == self.ramInitialized

        with self.assertRaises(TypeError):
            RamInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamInitialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramInitialized, attributeName, newValue)
            assert getattr(self.ramInitialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramInitialized, attributeName, badValue)
            assert getattr(self.ramInitialized, attributeName) == newValue

            self.ramInitialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramInitialized, attributeName, newValue)
            self.ramInitialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramInitialized.check_attributes_conformity() == True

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
            value = getattr(self.ramInitialized, attributeName)
            setattr(self.ramInitialized, f"_{attributeName}", badValue)
            assert getattr(self.ramInitialized, f"check_{attributeName}_conformity")() == False
            assert self.ramInitialized.check_attributes_conformity() == False
            assert self.ramInitialized.isConform == False
            assert str(self.ramInitialized) == NOT_CONFORM_TEXT

            setattr(self.ramInitialized, f"_{attributeName}", value)
            assert getattr(self.ramInitialized, f"check_{attributeName}_conformity")() == True
            assert self.ramInitialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramInitialized.set_target_from_instance(source) == True
        assert self.ramInitialized.targetId == 55
        assert self.ramInitialized.targetClassUuid == source.uuid
        assert self.ramInitialized.targetClassName == source.className
        assert self.ramInitialized.targetClassId == 12
        assert self.ramInitialized.targetClassCode == 0x120
        assert self.ramInitialized.targetComponentName == source.componentName
        assert self.ramInitialized.targetComponentType == source.componentType
        assert self.ramInitialized.targetSystemId == source.systemId
        assert self.ramInitialized.targetFolderPath == ""
        assert self.ramInitialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInitialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInitialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramInitialized.set_target_from_instance(badSource) == False
        assert self.ramInitialized.targetId == 55

        source._componentName = 123
        assert self.ramInitialized.set_target_from_instance(source) == False

        self.ramInitialized.lock()
        assert self.ramInitialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramInitialized.set_target_from_component(source) == True
        assert self.ramInitialized.targetId == 55
        assert self.ramInitialized.targetClassUuid == source.uuid
        assert self.ramInitialized.targetClassName == source.className
        assert self.ramInitialized.targetClassId == 12
        assert self.ramInitialized.targetClassCode == 0x120
        assert self.ramInitialized.targetComponentName == source.componentName
        assert self.ramInitialized.targetComponentType == source.componentType
        assert self.ramInitialized.targetSystemId == source.systemId
        assert self.ramInitialized.targetFolderPath == ""
        assert self.ramInitialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInitialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInitialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramInitialized.set_target_from_component(badSource) == False
        assert self.ramInitialized.targetId == 55

        source._componentName = 123
        assert self.ramInitialized.set_target_from_component(source) == False

        self.ramInitialized.lock()
        assert self.ramInitialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramInitialized.update({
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
        assert self.ramInitialized.targetFolderPath == "data/new"
        assert self.ramInitialized.targetFolderName == "new"
        assert self.ramInitialized.targetFolderSize == 200
        assert self.ramInitialized.targetFolderFileCount == 13
        assert self.ramInitialized.targetStockageTotalMemory == 2000
        assert self.ramInitialized.targetStockageAvailableMemory == 100
        assert self.ramInitialized.targetStockageUsagePercentage == 95.5
        assert self.ramInitialized.targetComponentName == "new component"
        assert self.ramInitialized.targetComponentType == "soundCard"
        assert self.ramInitialized.targetSystemId == 8
        assert self.ramInitialized.targetId == 43
        assert self.ramInitialized.targetClassUuid == "new-target-uuid"
        assert self.ramInitialized.targetClassName == "NewTarget"
        assert self.ramInitialized.targetClassId == 11
        assert self.ramInitialized.targetClassCode == 257
        assert self.ramInitialized.description == "updated"

        assert self.ramInitialized.update({"unknownKey": 1}) == False
        assert self.ramInitialized.update("not_a_dict") == False
        assert self.ramInitialized.update({"readOnly": True}) == True
        assert self.ramInitialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramInitialized.to_dict()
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
        assert data["checksum"] == self.ramInitialized.checksum
        assert "checksum" not in self.ramInitialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamInitialized(readOnly=False)
        assert target.from_dict(self.ramInitialized.to_dict()) == True
        assert target == self.ramInitialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramInitialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramInitialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramInitialized)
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
        assert self.ramInitialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramInitialized.uuid == "restored-uuid"
        assert self.ramInitialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramInitialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramInitialized.checksum
        assert self.ramInitialized.restore_identity({}) == False
        assert self.ramInitialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramInitialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramInitialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramInitialized.clone()
            assert clone.uuid != self.ramInitialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramInitialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamInitialized = self.build_ramInitialized(readOnly=True)
        assert lockedRamInitialized.unlock() == True
        assert lockedRamInitialized.instanceVersion == 2
        assert lockedRamInitialized.unlock() == False
        assert lockedRamInitialized.instanceVersion == 2
