"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagsEvent import *

class Test_ramTagsEvent_u(unittest.TestCase):
    """
        testing class of the RamTagsEvent

            attribute:
                ramTagsEvent: class to test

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

    def build_ramTagsEvent(self, readOnly: bool = False):
        return RamTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="ramTagsEvent",
            event="ram tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTagsEvent",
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
            self.ramTagsEvent = self.build_ramTagsEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramTagsEvent, RamTagsEvent)
        assert isinstance(self.ramTagsEvent, RamEvent)
        assert isinstance(self.ramTagsEvent, SystemStockageTagsEvent)
        assert isinstance(self.ramTagsEvent, SystemStockageEvent)
        assert isinstance(self.ramTagsEvent, FolderTagsEvent)
        assert isinstance(self.ramTagsEvent, FolderEvent)
        assert isinstance(self.ramTagsEvent, SystemComponentTagsEvent)
        assert isinstance(self.ramTagsEvent, SystemComponentEvent)
        assert isinstance(self.ramTagsEvent, ClassTagsEvent)
        assert isinstance(self.ramTagsEvent, ClassEvent)
        assert isinstance(self.ramTagsEvent, Event)
        assert isinstance(self.ramTagsEvent, MainClass)
        assert isinstance(self.ramTagsEvent, Exception)

        assert self.ramTagsEvent.id == 1
        assert self.ramTagsEvent.tagAction == "added"
        assert self.ramTagsEvent.targetTag == "office"
        assert self.ramTagsEvent.targetFolderPath == "data/disk"
        assert self.ramTagsEvent.targetFolderName == "disk"
        assert self.ramTagsEvent.targetFolderSize == 100
        assert self.ramTagsEvent.targetFolderFileCount == 12
        assert self.ramTagsEvent.targetStockageTotalMemory == 1000
        assert self.ramTagsEvent.targetStockageAvailableMemory == 750
        assert self.ramTagsEvent.targetStockageUsagePercentage == 25.0
        assert self.ramTagsEvent.targetComponentName == "test component"
        assert self.ramTagsEvent.targetComponentType == "graphicCard"
        assert self.ramTagsEvent.targetSystemId == 7
        assert self.ramTagsEvent.targetId == 42
        assert self.ramTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramTagsEvent.targetClassName == "TestTarget"
        assert self.ramTagsEvent.targetClassId == 10
        assert self.ramTagsEvent.targetClassCode == 256
        assert self.ramTagsEvent.eventType == "ramTagsEvent"
        assert self.ramTagsEvent.event == "ram tags event"
        assert self.ramTagsEvent.classType == "RamTagsEvent"
        assert self.ramTagsEvent.className == "RamTagsEvent"
        assert self.ramTagsEvent.isConform == True

    def test_creation(self):
        defaultRamTagsEvent = RamTagsEvent()
        assert defaultRamTagsEvent.id == 0
        assert defaultRamTagsEvent.readOnly == True
        assert defaultRamTagsEvent.tagAction == ""
        assert defaultRamTagsEvent.targetTag == ""
        assert defaultRamTagsEvent.targetFolderPath == ""
        assert defaultRamTagsEvent.targetFolderName == ""
        assert defaultRamTagsEvent.targetFolderSize == -1
        assert defaultRamTagsEvent.targetFolderFileCount == -1
        assert defaultRamTagsEvent.targetStockageTotalMemory == -1
        assert defaultRamTagsEvent.targetStockageAvailableMemory == -1
        assert defaultRamTagsEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamTagsEvent.targetComponentName == ""
        assert defaultRamTagsEvent.targetComponentType == ""
        assert defaultRamTagsEvent.targetSystemId == 0
        assert defaultRamTagsEvent.targetId == 0
        assert defaultRamTagsEvent.targetClassUuid == ""
        assert defaultRamTagsEvent.targetClassName == ""
        assert defaultRamTagsEvent.targetClassId == 0
        assert defaultRamTagsEvent.targetClassCode == 0
        assert defaultRamTagsEvent.eventType == "ramTagsEvent"
        assert defaultRamTagsEvent.event == "ram tags event"
        assert defaultRamTagsEvent.eventCode == 0
        assert defaultRamTagsEvent.eventLevel == 0
        assert defaultRamTagsEvent.classType == "RamTagsEvent"
        assert defaultRamTagsEvent.className == "RamTagsEvent"
        assert defaultRamTagsEvent.isConform == True

        with self.assertRaises(RamTagsEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(RamEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(SystemStockageTagsEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(FolderTagsEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamTagsEvent
        with self.assertRaises(Event):
            raise defaultRamTagsEvent

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                RamTagsEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramTagsEvent.to_dict()
        createdRamTagsEvent = RamTagsEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamTagsEvent, RamTagsEvent)
        assert createdRamTagsEvent == self.ramTagsEvent
        assert createdRamTagsEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamTagsEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamTagsEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamTagsEvent = RamTagsEvent.__init_from_json__(self.ramTagsEvent.to_json())
        assert isinstance(createdRamTagsEvent, RamTagsEvent)
        assert createdRamTagsEvent == self.ramTagsEvent

        with self.assertRaises(TypeError):
            RamTagsEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamTagsEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamTagsEvent = RamTagsEvent.__init_from_bytes__(self.ramTagsEvent.to_bytes())
        assert isinstance(createdRamTagsEvent, RamTagsEvent)
        assert createdRamTagsEvent == self.ramTagsEvent

        with self.assertRaises(TypeError):
            RamTagsEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamTagsEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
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
            setattr(self.ramTagsEvent, attributeName, newValue)
            assert getattr(self.ramTagsEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramTagsEvent, attributeName, badValue)
            assert getattr(self.ramTagsEvent, attributeName) == newValue

            self.ramTagsEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramTagsEvent, attributeName, newValue)
            self.ramTagsEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramTagsEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
            value = getattr(self.ramTagsEvent, attributeName)
            setattr(self.ramTagsEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramTagsEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramTagsEvent.check_attributes_conformity() == False
            assert self.ramTagsEvent.isConform == False
            assert str(self.ramTagsEvent) == NOT_CONFORM_TEXT

            setattr(self.ramTagsEvent, f"_{attributeName}", value)
            assert getattr(self.ramTagsEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramTagsEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramTagsEvent.set_target_from_instance(source) == True
        assert self.ramTagsEvent.targetId == 55
        assert self.ramTagsEvent.targetClassUuid == source.uuid
        assert self.ramTagsEvent.targetClassName == source.className
        assert self.ramTagsEvent.targetClassId == 12
        assert self.ramTagsEvent.targetClassCode == 0x120
        assert self.ramTagsEvent.targetComponentName == source.componentName
        assert self.ramTagsEvent.targetComponentType == source.componentType
        assert self.ramTagsEvent.targetSystemId == source.systemId
        assert self.ramTagsEvent.targetFolderPath == ""
        assert self.ramTagsEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagsEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagsEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagsEvent.set_target_from_instance(badSource) == False
        assert self.ramTagsEvent.targetId == 55

        source._componentName = 123
        assert self.ramTagsEvent.set_target_from_instance(source) == False

        self.ramTagsEvent.lock()
        assert self.ramTagsEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramTagsEvent.set_target_from_component(source) == True
        assert self.ramTagsEvent.targetId == 55
        assert self.ramTagsEvent.targetClassUuid == source.uuid
        assert self.ramTagsEvent.targetClassName == source.className
        assert self.ramTagsEvent.targetClassId == 12
        assert self.ramTagsEvent.targetClassCode == 0x120
        assert self.ramTagsEvent.targetComponentName == source.componentName
        assert self.ramTagsEvent.targetComponentType == source.componentType
        assert self.ramTagsEvent.targetSystemId == source.systemId
        assert self.ramTagsEvent.targetFolderPath == ""
        assert self.ramTagsEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagsEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagsEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagsEvent.set_target_from_component(badSource) == False
        assert self.ramTagsEvent.targetId == 55

        source._componentName = 123
        assert self.ramTagsEvent.set_target_from_component(source) == False

        self.ramTagsEvent.lock()
        assert self.ramTagsEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.ramTagsEvent.tagAction == "removed"
        assert self.ramTagsEvent.targetTag == "home"
        assert self.ramTagsEvent.targetFolderPath == "data/new"
        assert self.ramTagsEvent.targetFolderName == "new"
        assert self.ramTagsEvent.targetFolderSize == 200
        assert self.ramTagsEvent.targetFolderFileCount == 13
        assert self.ramTagsEvent.targetStockageTotalMemory == 2000
        assert self.ramTagsEvent.targetStockageAvailableMemory == 100
        assert self.ramTagsEvent.targetStockageUsagePercentage == 95.5
        assert self.ramTagsEvent.targetComponentName == "new component"
        assert self.ramTagsEvent.targetComponentType == "soundCard"
        assert self.ramTagsEvent.targetSystemId == 8
        assert self.ramTagsEvent.targetId == 43
        assert self.ramTagsEvent.targetClassUuid == "new-target-uuid"
        assert self.ramTagsEvent.targetClassName == "NewTarget"
        assert self.ramTagsEvent.targetClassId == 11
        assert self.ramTagsEvent.targetClassCode == 257
        assert self.ramTagsEvent.description == "updated"

        assert self.ramTagsEvent.update({"unknownKey": 1}) == False
        assert self.ramTagsEvent.update("not_a_dict") == False
        assert self.ramTagsEvent.update({"readOnly": True}) == True
        assert self.ramTagsEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramTagsEvent.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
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
        assert data["checksum"] == self.ramTagsEvent.checksum
        assert "checksum" not in self.ramTagsEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamTagsEvent(readOnly=False)
        assert target.from_dict(self.ramTagsEvent.to_dict()) == True
        assert target == self.ramTagsEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramTagsEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramTagsEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramTagsEvent)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.ramTagsEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramTagsEvent.uuid == "restored-uuid"
        assert self.ramTagsEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramTagsEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramTagsEvent.checksum
        assert self.ramTagsEvent.restore_identity({}) == False
        assert self.ramTagsEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramTagsEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramTagsEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramTagsEvent.clone()
            assert clone.uuid != self.ramTagsEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramTagsEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamTagsEvent = self.build_ramTagsEvent(readOnly=True)
        assert lockedRamTagsEvent.unlock() == True
        assert lockedRamTagsEvent.instanceVersion == 2
        assert lockedRamTagsEvent.unlock() == False
        assert lockedRamTagsEvent.instanceVersion == 2
