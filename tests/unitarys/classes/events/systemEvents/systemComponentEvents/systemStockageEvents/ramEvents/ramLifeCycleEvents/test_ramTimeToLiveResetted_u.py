"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveResetted import *

class Test_ramTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the RamTimeToLiveResetted

            attribute:
                ramTimeToLiveResetted: class to test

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

    def build_ramTimeToLiveResetted(self, readOnly: bool = False):
        return RamTimeToLiveResetted(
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
            eventType="ramTimeToLiveResetted",
            event="ram time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTimeToLiveResetted",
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
            self.ramTimeToLiveResetted = self.build_ramTimeToLiveResetted()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramTimeToLiveResetted, RamTimeToLiveResetted)
        assert isinstance(self.ramTimeToLiveResetted, RamTimeToLiveUpdated)
        assert isinstance(self.ramTimeToLiveResetted, RamLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveResetted, RamEvent)
        assert isinstance(self.ramTimeToLiveResetted, SystemStockageTimeToLiveResetted)
        assert isinstance(self.ramTimeToLiveResetted, SystemStockageTimeToLiveUpdated)
        assert isinstance(self.ramTimeToLiveResetted, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveResetted, SystemStockageEvent)
        assert isinstance(self.ramTimeToLiveResetted, FolderTimeToLiveResetted)
        assert isinstance(self.ramTimeToLiveResetted, FolderTimeToLiveUpdated)
        assert isinstance(self.ramTimeToLiveResetted, FolderLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveResetted, FolderEvent)
        assert isinstance(self.ramTimeToLiveResetted, SystemComponentTimeToLiveResetted)
        assert isinstance(self.ramTimeToLiveResetted, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.ramTimeToLiveResetted, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveResetted, SystemComponentEvent)
        assert isinstance(self.ramTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.ramTimeToLiveResetted, ClassEvent)
        assert isinstance(self.ramTimeToLiveResetted, Event)
        assert isinstance(self.ramTimeToLiveResetted, MainClass)
        assert isinstance(self.ramTimeToLiveResetted, Exception)

        assert self.ramTimeToLiveResetted.id == 1
        assert self.ramTimeToLiveResetted.oldTimeToLive == 10
        assert self.ramTimeToLiveResetted.newTimeToLive == 30
        assert self.ramTimeToLiveResetted.targetFolderPath == "data/disk"
        assert self.ramTimeToLiveResetted.targetFolderName == "disk"
        assert self.ramTimeToLiveResetted.targetFolderSize == 100
        assert self.ramTimeToLiveResetted.targetFolderFileCount == 12
        assert self.ramTimeToLiveResetted.targetStockageTotalMemory == 1000
        assert self.ramTimeToLiveResetted.targetStockageAvailableMemory == 750
        assert self.ramTimeToLiveResetted.targetStockageUsagePercentage == 25.0
        assert self.ramTimeToLiveResetted.targetComponentName == "test component"
        assert self.ramTimeToLiveResetted.targetComponentType == "graphicCard"
        assert self.ramTimeToLiveResetted.targetSystemId == 7
        assert self.ramTimeToLiveResetted.targetId == 42
        assert self.ramTimeToLiveResetted.targetClassUuid == "test-target-uuid-1234"
        assert self.ramTimeToLiveResetted.targetClassName == "TestTarget"
        assert self.ramTimeToLiveResetted.targetClassId == 10
        assert self.ramTimeToLiveResetted.targetClassCode == 256
        assert self.ramTimeToLiveResetted.eventType == "ramTimeToLiveResetted"
        assert self.ramTimeToLiveResetted.event == "ram time to live resetted"
        assert self.ramTimeToLiveResetted.classType == "RamTimeToLiveResetted"
        assert self.ramTimeToLiveResetted.className == "RamTimeToLiveResetted"
        assert self.ramTimeToLiveResetted.isConform == True

    def test_creation(self):
        defaultRamTimeToLiveResetted = RamTimeToLiveResetted()
        assert defaultRamTimeToLiveResetted.id == 0
        assert defaultRamTimeToLiveResetted.readOnly == True
        assert defaultRamTimeToLiveResetted.oldTimeToLive == 0
        assert defaultRamTimeToLiveResetted.newTimeToLive == 0
        assert defaultRamTimeToLiveResetted.targetFolderPath == ""
        assert defaultRamTimeToLiveResetted.targetFolderName == ""
        assert defaultRamTimeToLiveResetted.targetFolderSize == -1
        assert defaultRamTimeToLiveResetted.targetFolderFileCount == -1
        assert defaultRamTimeToLiveResetted.targetStockageTotalMemory == -1
        assert defaultRamTimeToLiveResetted.targetStockageAvailableMemory == -1
        assert defaultRamTimeToLiveResetted.targetStockageUsagePercentage == -1.0
        assert defaultRamTimeToLiveResetted.targetComponentName == ""
        assert defaultRamTimeToLiveResetted.targetComponentType == ""
        assert defaultRamTimeToLiveResetted.targetSystemId == 0
        assert defaultRamTimeToLiveResetted.targetId == 0
        assert defaultRamTimeToLiveResetted.targetClassUuid == ""
        assert defaultRamTimeToLiveResetted.targetClassName == ""
        assert defaultRamTimeToLiveResetted.targetClassId == 0
        assert defaultRamTimeToLiveResetted.targetClassCode == 0
        assert defaultRamTimeToLiveResetted.eventType == "ramLifeCycleEvent"
        assert defaultRamTimeToLiveResetted.event == "ram time to live resetted"
        assert defaultRamTimeToLiveResetted.eventCode == 0
        assert defaultRamTimeToLiveResetted.eventLevel == 0
        assert defaultRamTimeToLiveResetted.classType == "RamTimeToLiveResetted"
        assert defaultRamTimeToLiveResetted.className == "RamTimeToLiveResetted"
        assert defaultRamTimeToLiveResetted.isConform == True

        with self.assertRaises(RamTimeToLiveResetted):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(RamTimeToLiveUpdated):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(RamEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(SystemStockageTimeToLiveResetted):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(SystemStockageTimeToLiveUpdated):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(FolderTimeToLiveResetted):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(FolderTimeToLiveUpdated):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(FolderEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise defaultRamTimeToLiveResetted
        with self.assertRaises(Event):
            raise defaultRamTimeToLiveResetted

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
                RamTimeToLiveResetted(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramTimeToLiveResetted.to_dict()
        createdRamTimeToLiveResetted = RamTimeToLiveResetted.__init_from_dict__(validDict)
        assert isinstance(createdRamTimeToLiveResetted, RamTimeToLiveResetted)
        assert createdRamTimeToLiveResetted == self.ramTimeToLiveResetted
        assert createdRamTimeToLiveResetted.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamTimeToLiveResetted.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamTimeToLiveResetted = RamTimeToLiveResetted.__init_from_json__(self.ramTimeToLiveResetted.to_json())
        assert isinstance(createdRamTimeToLiveResetted, RamTimeToLiveResetted)
        assert createdRamTimeToLiveResetted == self.ramTimeToLiveResetted

        with self.assertRaises(TypeError):
            RamTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamTimeToLiveResetted.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamTimeToLiveResetted = RamTimeToLiveResetted.__init_from_bytes__(self.ramTimeToLiveResetted.to_bytes())
        assert isinstance(createdRamTimeToLiveResetted, RamTimeToLiveResetted)
        assert createdRamTimeToLiveResetted == self.ramTimeToLiveResetted

        with self.assertRaises(TypeError):
            RamTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamTimeToLiveResetted.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramTimeToLiveResetted, attributeName, newValue)
            assert getattr(self.ramTimeToLiveResetted, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramTimeToLiveResetted, attributeName, badValue)
            assert getattr(self.ramTimeToLiveResetted, attributeName) == newValue

            self.ramTimeToLiveResetted.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramTimeToLiveResetted, attributeName, newValue)
            self.ramTimeToLiveResetted.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramTimeToLiveResetted.check_attributes_conformity() == True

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
            value = getattr(self.ramTimeToLiveResetted, attributeName)
            setattr(self.ramTimeToLiveResetted, f"_{attributeName}", badValue)
            assert getattr(self.ramTimeToLiveResetted, f"check_{attributeName}_conformity")() == False
            assert self.ramTimeToLiveResetted.check_attributes_conformity() == False
            assert self.ramTimeToLiveResetted.isConform == False
            assert str(self.ramTimeToLiveResetted) == NOT_CONFORM_TEXT

            setattr(self.ramTimeToLiveResetted, f"_{attributeName}", value)
            assert getattr(self.ramTimeToLiveResetted, f"check_{attributeName}_conformity")() == True
            assert self.ramTimeToLiveResetted.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.ramTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.ramTimeToLiveResetted.targetId == 55
        assert self.ramTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.ramTimeToLiveResetted.targetClassName == source.className
        assert self.ramTimeToLiveResetted.targetClassId == 12
        assert self.ramTimeToLiveResetted.targetClassCode == 0x120
        assert self.ramTimeToLiveResetted.targetComponentName == source.componentName
        assert self.ramTimeToLiveResetted.targetComponentType == source.componentType
        assert self.ramTimeToLiveResetted.targetSystemId == source.systemId
        assert self.ramTimeToLiveResetted.targetFolderPath == ""
        assert self.ramTimeToLiveResetted.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTimeToLiveResetted.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTimeToLiveResetted.targetStockageUsagePercentage == source.stockageUsagePercentage
        assert self.ramTimeToLiveResetted.oldTimeToLive == 90
        assert self.ramTimeToLiveResetted.newTimeToLive == 90

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTimeToLiveResetted.set_target_from_instance(badSource) == False
        assert self.ramTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.ramTimeToLiveResetted.set_target_from_instance(source) == False

        self.ramTimeToLiveResetted.lock()
        assert self.ramTimeToLiveResetted.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.ramTimeToLiveResetted.set_target_from_component(source) == True
        assert self.ramTimeToLiveResetted.targetId == 55
        assert self.ramTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.ramTimeToLiveResetted.targetClassName == source.className
        assert self.ramTimeToLiveResetted.targetClassId == 12
        assert self.ramTimeToLiveResetted.targetClassCode == 0x120
        assert self.ramTimeToLiveResetted.targetComponentName == source.componentName
        assert self.ramTimeToLiveResetted.targetComponentType == source.componentType
        assert self.ramTimeToLiveResetted.targetSystemId == source.systemId
        assert self.ramTimeToLiveResetted.targetFolderPath == ""
        assert self.ramTimeToLiveResetted.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTimeToLiveResetted.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTimeToLiveResetted.targetStockageUsagePercentage == source.stockageUsagePercentage
        assert self.ramTimeToLiveResetted.oldTimeToLive == 90
        assert self.ramTimeToLiveResetted.newTimeToLive == 90

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTimeToLiveResetted.set_target_from_component(badSource) == False
        assert self.ramTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.ramTimeToLiveResetted.set_target_from_component(source) == False

        self.ramTimeToLiveResetted.lock()
        assert self.ramTimeToLiveResetted.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramTimeToLiveResetted.update({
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
        assert self.ramTimeToLiveResetted.oldTimeToLive == 20
        assert self.ramTimeToLiveResetted.newTimeToLive == 40
        assert self.ramTimeToLiveResetted.targetFolderPath == "data/new"
        assert self.ramTimeToLiveResetted.targetFolderName == "new"
        assert self.ramTimeToLiveResetted.targetFolderSize == 200
        assert self.ramTimeToLiveResetted.targetFolderFileCount == 13
        assert self.ramTimeToLiveResetted.targetStockageTotalMemory == 2000
        assert self.ramTimeToLiveResetted.targetStockageAvailableMemory == 100
        assert self.ramTimeToLiveResetted.targetStockageUsagePercentage == 95.5
        assert self.ramTimeToLiveResetted.targetComponentName == "new component"
        assert self.ramTimeToLiveResetted.targetComponentType == "soundCard"
        assert self.ramTimeToLiveResetted.targetSystemId == 8
        assert self.ramTimeToLiveResetted.targetId == 43
        assert self.ramTimeToLiveResetted.targetClassUuid == "new-target-uuid"
        assert self.ramTimeToLiveResetted.targetClassName == "NewTarget"
        assert self.ramTimeToLiveResetted.targetClassId == 11
        assert self.ramTimeToLiveResetted.targetClassCode == 257
        assert self.ramTimeToLiveResetted.description == "updated"

        assert self.ramTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.ramTimeToLiveResetted.update("not_a_dict") == False
        assert self.ramTimeToLiveResetted.update({"readOnly": True}) == True
        assert self.ramTimeToLiveResetted.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramTimeToLiveResetted.to_dict()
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
        assert data["checksum"] == self.ramTimeToLiveResetted.checksum
        assert "checksum" not in self.ramTimeToLiveResetted.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamTimeToLiveResetted(readOnly=False)
        assert target.from_dict(self.ramTimeToLiveResetted.to_dict()) == True
        assert target == self.ramTimeToLiveResetted

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramTimeToLiveResetted.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramTimeToLiveResetted.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramTimeToLiveResetted)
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
        assert self.ramTimeToLiveResetted.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramTimeToLiveResetted.uuid == "restored-uuid"
        assert self.ramTimeToLiveResetted.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramTimeToLiveResetted.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramTimeToLiveResetted.checksum
        assert self.ramTimeToLiveResetted.restore_identity({}) == False
        assert self.ramTimeToLiveResetted.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramTimeToLiveResetted.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramTimeToLiveResetted.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramTimeToLiveResetted.clone()
            assert clone.uuid != self.ramTimeToLiveResetted.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramTimeToLiveResetted.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamTimeToLiveResetted = self.build_ramTimeToLiveResetted(readOnly=True)
        assert lockedRamTimeToLiveResetted.unlock() == True
        assert lockedRamTimeToLiveResetted.instanceVersion == 2
        assert lockedRamTimeToLiveResetted.unlock() == False
        assert lockedRamTimeToLiveResetted.instanceVersion == 2
