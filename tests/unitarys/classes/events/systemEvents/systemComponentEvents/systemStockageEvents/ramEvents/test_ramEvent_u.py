"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramEvent import *

class Test_ramEvent_u(unittest.TestCase):
    """
        testing class of the RamEvent

            attribute:
                ramEvent: class to test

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

    def build_ramEvent(self, readOnly: bool = False):
        return RamEvent(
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
            eventType="ramEvent",
            event="ram event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamEvent",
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
            self.ramEvent = self.build_ramEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramEvent, RamEvent)
        assert isinstance(self.ramEvent, SystemStockageEvent)
        assert isinstance(self.ramEvent, FolderEvent)
        assert isinstance(self.ramEvent, SystemComponentEvent)
        assert isinstance(self.ramEvent, ClassEvent)
        assert isinstance(self.ramEvent, Event)
        assert isinstance(self.ramEvent, MainClass)
        assert isinstance(self.ramEvent, Exception)

        assert self.ramEvent.id == 1
        assert self.ramEvent.targetFolderPath == "data/disk"
        assert self.ramEvent.targetFolderName == "disk"
        assert self.ramEvent.targetFolderSize == 100
        assert self.ramEvent.targetFolderFileCount == 12
        assert self.ramEvent.targetStockageTotalMemory == 1000
        assert self.ramEvent.targetStockageAvailableMemory == 750
        assert self.ramEvent.targetStockageUsagePercentage == 25.0
        assert self.ramEvent.targetComponentName == "test component"
        assert self.ramEvent.targetComponentType == "graphicCard"
        assert self.ramEvent.targetSystemId == 7
        assert self.ramEvent.targetId == 42
        assert self.ramEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramEvent.targetClassName == "TestTarget"
        assert self.ramEvent.targetClassId == 10
        assert self.ramEvent.targetClassCode == 256
        assert self.ramEvent.eventType == "ramEvent"
        assert self.ramEvent.event == "ram event"
        assert self.ramEvent.classType == "RamEvent"
        assert self.ramEvent.className == "RamEvent"
        assert self.ramEvent.isConform == True

    def test_creation(self):
        defaultRamEvent = RamEvent()
        assert defaultRamEvent.id == 0
        assert defaultRamEvent.readOnly == True
        assert defaultRamEvent.targetFolderPath == ""
        assert defaultRamEvent.targetFolderName == ""
        assert defaultRamEvent.targetFolderSize == -1
        assert defaultRamEvent.targetFolderFileCount == -1
        assert defaultRamEvent.targetStockageTotalMemory == -1
        assert defaultRamEvent.targetStockageAvailableMemory == -1
        assert defaultRamEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamEvent.targetComponentName == ""
        assert defaultRamEvent.targetComponentType == ""
        assert defaultRamEvent.targetSystemId == 0
        assert defaultRamEvent.targetId == 0
        assert defaultRamEvent.targetClassUuid == ""
        assert defaultRamEvent.targetClassName == ""
        assert defaultRamEvent.targetClassId == 0
        assert defaultRamEvent.targetClassCode == 0
        assert defaultRamEvent.eventType == "ramEvent"
        assert defaultRamEvent.event == "ram event"
        assert defaultRamEvent.eventCode == 0
        assert defaultRamEvent.eventLevel == 0
        assert defaultRamEvent.classType == "RamEvent"
        assert defaultRamEvent.className == "RamEvent"
        assert defaultRamEvent.isConform == True

        with self.assertRaises(RamEvent):
            raise defaultRamEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamEvent
        with self.assertRaises(Event):
            raise defaultRamEvent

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
                RamEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramEvent.to_dict()
        createdRamEvent = RamEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamEvent, RamEvent)
        assert createdRamEvent == self.ramEvent
        assert createdRamEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamEvent = RamEvent.__init_from_json__(self.ramEvent.to_json())
        assert isinstance(createdRamEvent, RamEvent)
        assert createdRamEvent == self.ramEvent

        with self.assertRaises(TypeError):
            RamEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamEvent = RamEvent.__init_from_bytes__(self.ramEvent.to_bytes())
        assert isinstance(createdRamEvent, RamEvent)
        assert createdRamEvent == self.ramEvent

        with self.assertRaises(TypeError):
            RamEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramEvent, attributeName, newValue)
            assert getattr(self.ramEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramEvent, attributeName, badValue)
            assert getattr(self.ramEvent, attributeName) == newValue

            self.ramEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramEvent, attributeName, newValue)
            self.ramEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramEvent.check_attributes_conformity() == True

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
            value = getattr(self.ramEvent, attributeName)
            setattr(self.ramEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramEvent.check_attributes_conformity() == False
            assert self.ramEvent.isConform == False
            assert str(self.ramEvent) == NOT_CONFORM_TEXT

            setattr(self.ramEvent, f"_{attributeName}", value)
            assert getattr(self.ramEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramEvent.set_target_from_instance(source) == True
        assert self.ramEvent.targetId == 55
        assert self.ramEvent.targetClassUuid == source.uuid
        assert self.ramEvent.targetClassName == source.className
        assert self.ramEvent.targetClassId == 12
        assert self.ramEvent.targetClassCode == 0x120
        assert self.ramEvent.targetComponentName == source.componentName
        assert self.ramEvent.targetComponentType == source.componentType
        assert self.ramEvent.targetSystemId == source.systemId
        assert self.ramEvent.targetFolderPath == ""
        assert self.ramEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramEvent.set_target_from_instance(badSource) == False
        assert self.ramEvent.targetId == 55

        source._componentName = 123
        assert self.ramEvent.set_target_from_instance(source) == False

        self.ramEvent.lock()
        assert self.ramEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramEvent.set_target_from_component(source) == True
        assert self.ramEvent.targetId == 55
        assert self.ramEvent.targetClassUuid == source.uuid
        assert self.ramEvent.targetClassName == source.className
        assert self.ramEvent.targetClassId == 12
        assert self.ramEvent.targetClassCode == 0x120
        assert self.ramEvent.targetComponentName == source.componentName
        assert self.ramEvent.targetComponentType == source.componentType
        assert self.ramEvent.targetSystemId == source.systemId
        assert self.ramEvent.targetFolderPath == ""
        assert self.ramEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramEvent.set_target_from_component(badSource) == False
        assert self.ramEvent.targetId == 55

        source._componentName = 123
        assert self.ramEvent.set_target_from_component(source) == False

        self.ramEvent.lock()
        assert self.ramEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramEvent.update({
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
        assert self.ramEvent.targetFolderPath == "data/new"
        assert self.ramEvent.targetFolderName == "new"
        assert self.ramEvent.targetFolderSize == 200
        assert self.ramEvent.targetFolderFileCount == 13
        assert self.ramEvent.targetStockageTotalMemory == 2000
        assert self.ramEvent.targetStockageAvailableMemory == 100
        assert self.ramEvent.targetStockageUsagePercentage == 95.5
        assert self.ramEvent.targetComponentName == "new component"
        assert self.ramEvent.targetComponentType == "soundCard"
        assert self.ramEvent.targetSystemId == 8
        assert self.ramEvent.targetId == 43
        assert self.ramEvent.targetClassUuid == "new-target-uuid"
        assert self.ramEvent.targetClassName == "NewTarget"
        assert self.ramEvent.targetClassId == 11
        assert self.ramEvent.targetClassCode == 257
        assert self.ramEvent.description == "updated"

        assert self.ramEvent.update({"unknownKey": 1}) == False
        assert self.ramEvent.update("not_a_dict") == False
        assert self.ramEvent.update({"readOnly": True}) == True
        assert self.ramEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramEvent.to_dict()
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
        assert data["checksum"] == self.ramEvent.checksum
        assert "checksum" not in self.ramEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamEvent(readOnly=False)
        assert target.from_dict(self.ramEvent.to_dict()) == True
        assert target == self.ramEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramEvent)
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
        assert self.ramEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramEvent.uuid == "restored-uuid"
        assert self.ramEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramEvent.checksum
        assert self.ramEvent.restore_identity({}) == False
        assert self.ramEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramEvent.clone()
            assert clone.uuid != self.ramEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamEvent = self.build_ramEvent(readOnly=True)
        assert lockedRamEvent.unlock() == True
        assert lockedRamEvent.instanceVersion == 2
        assert lockedRamEvent.unlock() == False
        assert lockedRamEvent.instanceVersion == 2
