"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramLifeCycleEvent import *

class Test_ramLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the RamLifeCycleEvent

            attribute:
                ramLifeCycleEvent: class to test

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

    def build_ramLifeCycleEvent(self, readOnly: bool = False):
        return RamLifeCycleEvent(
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
            eventType="ramLifeCycleEvent",
            event="ram life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamLifeCycleEvent",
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
            self.ramLifeCycleEvent = self.build_ramLifeCycleEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramLifeCycleEvent, RamLifeCycleEvent)
        assert isinstance(self.ramLifeCycleEvent, RamEvent)
        assert isinstance(self.ramLifeCycleEvent, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramLifeCycleEvent, SystemStockageEvent)
        assert isinstance(self.ramLifeCycleEvent, FolderLifeCycleEvent)
        assert isinstance(self.ramLifeCycleEvent, FolderEvent)
        assert isinstance(self.ramLifeCycleEvent, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramLifeCycleEvent, SystemComponentEvent)
        assert isinstance(self.ramLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.ramLifeCycleEvent, ClassEvent)
        assert isinstance(self.ramLifeCycleEvent, Event)
        assert isinstance(self.ramLifeCycleEvent, MainClass)
        assert isinstance(self.ramLifeCycleEvent, Exception)

        assert self.ramLifeCycleEvent.id == 1
        assert self.ramLifeCycleEvent.targetFolderPath == "data/disk"
        assert self.ramLifeCycleEvent.targetFolderName == "disk"
        assert self.ramLifeCycleEvent.targetFolderSize == 100
        assert self.ramLifeCycleEvent.targetFolderFileCount == 12
        assert self.ramLifeCycleEvent.targetStockageTotalMemory == 1000
        assert self.ramLifeCycleEvent.targetStockageAvailableMemory == 750
        assert self.ramLifeCycleEvent.targetStockageUsagePercentage == 25.0
        assert self.ramLifeCycleEvent.targetComponentName == "test component"
        assert self.ramLifeCycleEvent.targetComponentType == "graphicCard"
        assert self.ramLifeCycleEvent.targetSystemId == 7
        assert self.ramLifeCycleEvent.targetId == 42
        assert self.ramLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramLifeCycleEvent.targetClassName == "TestTarget"
        assert self.ramLifeCycleEvent.targetClassId == 10
        assert self.ramLifeCycleEvent.targetClassCode == 256
        assert self.ramLifeCycleEvent.eventType == "ramLifeCycleEvent"
        assert self.ramLifeCycleEvent.event == "ram life cycle event"
        assert self.ramLifeCycleEvent.classType == "RamLifeCycleEvent"
        assert self.ramLifeCycleEvent.className == "RamLifeCycleEvent"
        assert self.ramLifeCycleEvent.isConform == True

    def test_creation(self):
        defaultRamLifeCycleEvent = RamLifeCycleEvent()
        assert defaultRamLifeCycleEvent.id == 0
        assert defaultRamLifeCycleEvent.readOnly == True
        assert defaultRamLifeCycleEvent.targetFolderPath == ""
        assert defaultRamLifeCycleEvent.targetFolderName == ""
        assert defaultRamLifeCycleEvent.targetFolderSize == -1
        assert defaultRamLifeCycleEvent.targetFolderFileCount == -1
        assert defaultRamLifeCycleEvent.targetStockageTotalMemory == -1
        assert defaultRamLifeCycleEvent.targetStockageAvailableMemory == -1
        assert defaultRamLifeCycleEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamLifeCycleEvent.targetComponentName == ""
        assert defaultRamLifeCycleEvent.targetComponentType == ""
        assert defaultRamLifeCycleEvent.targetSystemId == 0
        assert defaultRamLifeCycleEvent.targetId == 0
        assert defaultRamLifeCycleEvent.targetClassUuid == ""
        assert defaultRamLifeCycleEvent.targetClassName == ""
        assert defaultRamLifeCycleEvent.targetClassId == 0
        assert defaultRamLifeCycleEvent.targetClassCode == 0
        assert defaultRamLifeCycleEvent.eventType == "ramLifeCycleEvent"
        assert defaultRamLifeCycleEvent.event == "ram life cycle event"
        assert defaultRamLifeCycleEvent.eventCode == 0
        assert defaultRamLifeCycleEvent.eventLevel == 0
        assert defaultRamLifeCycleEvent.classType == "RamLifeCycleEvent"
        assert defaultRamLifeCycleEvent.className == "RamLifeCycleEvent"
        assert defaultRamLifeCycleEvent.isConform == True

        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(RamEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamLifeCycleEvent
        with self.assertRaises(Event):
            raise defaultRamLifeCycleEvent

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
                RamLifeCycleEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramLifeCycleEvent.to_dict()
        createdRamLifeCycleEvent = RamLifeCycleEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamLifeCycleEvent, RamLifeCycleEvent)
        assert createdRamLifeCycleEvent == self.ramLifeCycleEvent
        assert createdRamLifeCycleEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamLifeCycleEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamLifeCycleEvent = RamLifeCycleEvent.__init_from_json__(self.ramLifeCycleEvent.to_json())
        assert isinstance(createdRamLifeCycleEvent, RamLifeCycleEvent)
        assert createdRamLifeCycleEvent == self.ramLifeCycleEvent

        with self.assertRaises(TypeError):
            RamLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamLifeCycleEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamLifeCycleEvent = RamLifeCycleEvent.__init_from_bytes__(self.ramLifeCycleEvent.to_bytes())
        assert isinstance(createdRamLifeCycleEvent, RamLifeCycleEvent)
        assert createdRamLifeCycleEvent == self.ramLifeCycleEvent

        with self.assertRaises(TypeError):
            RamLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamLifeCycleEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramLifeCycleEvent, attributeName, newValue)
            assert getattr(self.ramLifeCycleEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramLifeCycleEvent, attributeName, badValue)
            assert getattr(self.ramLifeCycleEvent, attributeName) == newValue

            self.ramLifeCycleEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramLifeCycleEvent, attributeName, newValue)
            self.ramLifeCycleEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramLifeCycleEvent.check_attributes_conformity() == True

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
            value = getattr(self.ramLifeCycleEvent, attributeName)
            setattr(self.ramLifeCycleEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramLifeCycleEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramLifeCycleEvent.check_attributes_conformity() == False
            assert self.ramLifeCycleEvent.isConform == False
            assert str(self.ramLifeCycleEvent) == NOT_CONFORM_TEXT

            setattr(self.ramLifeCycleEvent, f"_{attributeName}", value)
            assert getattr(self.ramLifeCycleEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramLifeCycleEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramLifeCycleEvent.set_target_from_instance(source) == True
        assert self.ramLifeCycleEvent.targetId == 55
        assert self.ramLifeCycleEvent.targetClassUuid == source.uuid
        assert self.ramLifeCycleEvent.targetClassName == source.className
        assert self.ramLifeCycleEvent.targetClassId == 12
        assert self.ramLifeCycleEvent.targetClassCode == 0x120
        assert self.ramLifeCycleEvent.targetComponentName == source.componentName
        assert self.ramLifeCycleEvent.targetComponentType == source.componentType
        assert self.ramLifeCycleEvent.targetSystemId == source.systemId
        assert self.ramLifeCycleEvent.targetFolderPath == ""
        assert self.ramLifeCycleEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLifeCycleEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLifeCycleEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramLifeCycleEvent.set_target_from_instance(badSource) == False
        assert self.ramLifeCycleEvent.targetId == 55

        source._componentName = 123
        assert self.ramLifeCycleEvent.set_target_from_instance(source) == False

        self.ramLifeCycleEvent.lock()
        assert self.ramLifeCycleEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramLifeCycleEvent.set_target_from_component(source) == True
        assert self.ramLifeCycleEvent.targetId == 55
        assert self.ramLifeCycleEvent.targetClassUuid == source.uuid
        assert self.ramLifeCycleEvent.targetClassName == source.className
        assert self.ramLifeCycleEvent.targetClassId == 12
        assert self.ramLifeCycleEvent.targetClassCode == 0x120
        assert self.ramLifeCycleEvent.targetComponentName == source.componentName
        assert self.ramLifeCycleEvent.targetComponentType == source.componentType
        assert self.ramLifeCycleEvent.targetSystemId == source.systemId
        assert self.ramLifeCycleEvent.targetFolderPath == ""
        assert self.ramLifeCycleEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLifeCycleEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLifeCycleEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramLifeCycleEvent.set_target_from_component(badSource) == False
        assert self.ramLifeCycleEvent.targetId == 55

        source._componentName = 123
        assert self.ramLifeCycleEvent.set_target_from_component(source) == False

        self.ramLifeCycleEvent.lock()
        assert self.ramLifeCycleEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramLifeCycleEvent.update({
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
        assert self.ramLifeCycleEvent.targetFolderPath == "data/new"
        assert self.ramLifeCycleEvent.targetFolderName == "new"
        assert self.ramLifeCycleEvent.targetFolderSize == 200
        assert self.ramLifeCycleEvent.targetFolderFileCount == 13
        assert self.ramLifeCycleEvent.targetStockageTotalMemory == 2000
        assert self.ramLifeCycleEvent.targetStockageAvailableMemory == 100
        assert self.ramLifeCycleEvent.targetStockageUsagePercentage == 95.5
        assert self.ramLifeCycleEvent.targetComponentName == "new component"
        assert self.ramLifeCycleEvent.targetComponentType == "soundCard"
        assert self.ramLifeCycleEvent.targetSystemId == 8
        assert self.ramLifeCycleEvent.targetId == 43
        assert self.ramLifeCycleEvent.targetClassUuid == "new-target-uuid"
        assert self.ramLifeCycleEvent.targetClassName == "NewTarget"
        assert self.ramLifeCycleEvent.targetClassId == 11
        assert self.ramLifeCycleEvent.targetClassCode == 257
        assert self.ramLifeCycleEvent.description == "updated"

        assert self.ramLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.ramLifeCycleEvent.update("not_a_dict") == False
        assert self.ramLifeCycleEvent.update({"readOnly": True}) == True
        assert self.ramLifeCycleEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramLifeCycleEvent.to_dict()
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
        assert data["checksum"] == self.ramLifeCycleEvent.checksum
        assert "checksum" not in self.ramLifeCycleEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamLifeCycleEvent(readOnly=False)
        assert target.from_dict(self.ramLifeCycleEvent.to_dict()) == True
        assert target == self.ramLifeCycleEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramLifeCycleEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramLifeCycleEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramLifeCycleEvent)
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
        assert self.ramLifeCycleEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramLifeCycleEvent.uuid == "restored-uuid"
        assert self.ramLifeCycleEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramLifeCycleEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramLifeCycleEvent.checksum
        assert self.ramLifeCycleEvent.restore_identity({}) == False
        assert self.ramLifeCycleEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramLifeCycleEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramLifeCycleEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramLifeCycleEvent.clone()
            assert clone.uuid != self.ramLifeCycleEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramLifeCycleEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamLifeCycleEvent = self.build_ramLifeCycleEvent(readOnly=True)
        assert lockedRamLifeCycleEvent.unlock() == True
        assert lockedRamLifeCycleEvent.instanceVersion == 2
        assert lockedRamLifeCycleEvent.unlock() == False
        assert lockedRamLifeCycleEvent.instanceVersion == 2
