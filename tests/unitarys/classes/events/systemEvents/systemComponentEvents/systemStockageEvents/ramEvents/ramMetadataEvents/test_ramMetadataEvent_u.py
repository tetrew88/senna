"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramMetadataEvent import *

class Test_ramMetadataEvent_u(unittest.TestCase):
    """
        testing class of the RamMetadataEvent

            attribute:
                ramMetadataEvent: class to test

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

    def build_ramMetadataEvent(self, readOnly: bool = False):
        return RamMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="ramMetadataEvent",
            event="ram metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamMetadataEvent",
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
            self.ramMetadataEvent = self.build_ramMetadataEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramMetadataEvent, RamMetadataEvent)
        assert isinstance(self.ramMetadataEvent, RamEvent)
        assert isinstance(self.ramMetadataEvent, SystemStockageMetadataEvent)
        assert isinstance(self.ramMetadataEvent, SystemStockageEvent)
        assert isinstance(self.ramMetadataEvent, FolderMetadataEvent)
        assert isinstance(self.ramMetadataEvent, FolderEvent)
        assert isinstance(self.ramMetadataEvent, SystemComponentMetadataEvent)
        assert isinstance(self.ramMetadataEvent, SystemComponentEvent)
        assert isinstance(self.ramMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.ramMetadataEvent, ClassEvent)
        assert isinstance(self.ramMetadataEvent, Event)
        assert isinstance(self.ramMetadataEvent, MainClass)
        assert isinstance(self.ramMetadataEvent, Exception)

        assert self.ramMetadataEvent.id == 1
        assert self.ramMetadataEvent.metadataField == "description"
        assert self.ramMetadataEvent.modifiedKeys == ["description"]
        assert self.ramMetadataEvent.targetFolderPath == "data/disk"
        assert self.ramMetadataEvent.targetFolderName == "disk"
        assert self.ramMetadataEvent.targetFolderSize == 100
        assert self.ramMetadataEvent.targetFolderFileCount == 12
        assert self.ramMetadataEvent.targetStockageTotalMemory == 1000
        assert self.ramMetadataEvent.targetStockageAvailableMemory == 750
        assert self.ramMetadataEvent.targetStockageUsagePercentage == 25.0
        assert self.ramMetadataEvent.targetComponentName == "test component"
        assert self.ramMetadataEvent.targetComponentType == "graphicCard"
        assert self.ramMetadataEvent.targetSystemId == 7
        assert self.ramMetadataEvent.targetId == 42
        assert self.ramMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramMetadataEvent.targetClassName == "TestTarget"
        assert self.ramMetadataEvent.targetClassId == 10
        assert self.ramMetadataEvent.targetClassCode == 256
        assert self.ramMetadataEvent.eventType == "ramMetadataEvent"
        assert self.ramMetadataEvent.event == "ram metadata event"
        assert self.ramMetadataEvent.classType == "RamMetadataEvent"
        assert self.ramMetadataEvent.className == "RamMetadataEvent"
        assert self.ramMetadataEvent.isConform == True

    def test_creation(self):
        defaultRamMetadataEvent = RamMetadataEvent()
        assert defaultRamMetadataEvent.id == 0
        assert defaultRamMetadataEvent.readOnly == True
        assert defaultRamMetadataEvent.metadataField == ""
        assert defaultRamMetadataEvent.modifiedKeys == []
        assert defaultRamMetadataEvent.targetFolderPath == ""
        assert defaultRamMetadataEvent.targetFolderName == ""
        assert defaultRamMetadataEvent.targetFolderSize == -1
        assert defaultRamMetadataEvent.targetFolderFileCount == -1
        assert defaultRamMetadataEvent.targetStockageTotalMemory == -1
        assert defaultRamMetadataEvent.targetStockageAvailableMemory == -1
        assert defaultRamMetadataEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamMetadataEvent.targetComponentName == ""
        assert defaultRamMetadataEvent.targetComponentType == ""
        assert defaultRamMetadataEvent.targetSystemId == 0
        assert defaultRamMetadataEvent.targetId == 0
        assert defaultRamMetadataEvent.targetClassUuid == ""
        assert defaultRamMetadataEvent.targetClassName == ""
        assert defaultRamMetadataEvent.targetClassId == 0
        assert defaultRamMetadataEvent.targetClassCode == 0
        assert defaultRamMetadataEvent.eventType == "ramMetadataEvent"
        assert defaultRamMetadataEvent.event == "ram metadata event"
        assert defaultRamMetadataEvent.eventCode == 0
        assert defaultRamMetadataEvent.eventLevel == 0
        assert defaultRamMetadataEvent.classType == "RamMetadataEvent"
        assert defaultRamMetadataEvent.className == "RamMetadataEvent"
        assert defaultRamMetadataEvent.isConform == True

        with self.assertRaises(RamMetadataEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(RamEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(SystemStockageMetadataEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(FolderMetadataEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamMetadataEvent
        with self.assertRaises(Event):
            raise defaultRamMetadataEvent

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                RamMetadataEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramMetadataEvent.to_dict()
        createdRamMetadataEvent = RamMetadataEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamMetadataEvent, RamMetadataEvent)
        assert createdRamMetadataEvent == self.ramMetadataEvent
        assert createdRamMetadataEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamMetadataEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamMetadataEvent = RamMetadataEvent.__init_from_json__(self.ramMetadataEvent.to_json())
        assert isinstance(createdRamMetadataEvent, RamMetadataEvent)
        assert createdRamMetadataEvent == self.ramMetadataEvent

        with self.assertRaises(TypeError):
            RamMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamMetadataEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamMetadataEvent = RamMetadataEvent.__init_from_bytes__(self.ramMetadataEvent.to_bytes())
        assert isinstance(createdRamMetadataEvent, RamMetadataEvent)
        assert createdRamMetadataEvent == self.ramMetadataEvent

        with self.assertRaises(TypeError):
            RamMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamMetadataEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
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
            setattr(self.ramMetadataEvent, attributeName, newValue)
            assert getattr(self.ramMetadataEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramMetadataEvent, attributeName, badValue)
            assert getattr(self.ramMetadataEvent, attributeName) == newValue

            self.ramMetadataEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramMetadataEvent, attributeName, newValue)
            self.ramMetadataEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramMetadataEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
            value = getattr(self.ramMetadataEvent, attributeName)
            setattr(self.ramMetadataEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramMetadataEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramMetadataEvent.check_attributes_conformity() == False
            assert self.ramMetadataEvent.isConform == False
            assert str(self.ramMetadataEvent) == NOT_CONFORM_TEXT

            setattr(self.ramMetadataEvent, f"_{attributeName}", value)
            assert getattr(self.ramMetadataEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramMetadataEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramMetadataEvent.set_target_from_instance(source) == True
        assert self.ramMetadataEvent.targetId == 55
        assert self.ramMetadataEvent.targetClassUuid == source.uuid
        assert self.ramMetadataEvent.targetClassName == source.className
        assert self.ramMetadataEvent.targetClassId == 12
        assert self.ramMetadataEvent.targetClassCode == 0x120
        assert self.ramMetadataEvent.targetComponentName == source.componentName
        assert self.ramMetadataEvent.targetComponentType == source.componentType
        assert self.ramMetadataEvent.targetSystemId == source.systemId
        assert self.ramMetadataEvent.targetFolderPath == ""
        assert self.ramMetadataEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramMetadataEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramMetadataEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramMetadataEvent.set_target_from_instance(badSource) == False
        assert self.ramMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.ramMetadataEvent.set_target_from_instance(source) == False

        self.ramMetadataEvent.lock()
        assert self.ramMetadataEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramMetadataEvent.set_target_from_component(source) == True
        assert self.ramMetadataEvent.targetId == 55
        assert self.ramMetadataEvent.targetClassUuid == source.uuid
        assert self.ramMetadataEvent.targetClassName == source.className
        assert self.ramMetadataEvent.targetClassId == 12
        assert self.ramMetadataEvent.targetClassCode == 0x120
        assert self.ramMetadataEvent.targetComponentName == source.componentName
        assert self.ramMetadataEvent.targetComponentType == source.componentType
        assert self.ramMetadataEvent.targetSystemId == source.systemId
        assert self.ramMetadataEvent.targetFolderPath == ""
        assert self.ramMetadataEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramMetadataEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramMetadataEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramMetadataEvent.set_target_from_component(badSource) == False
        assert self.ramMetadataEvent.targetId == 55

        source._componentName = 123
        assert self.ramMetadataEvent.set_target_from_component(source) == False

        self.ramMetadataEvent.lock()
        assert self.ramMetadataEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramMetadataEvent.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.ramMetadataEvent.metadataField == "tags"
        assert self.ramMetadataEvent.modifiedKeys == ["tags"]
        assert self.ramMetadataEvent.targetFolderPath == "data/new"
        assert self.ramMetadataEvent.targetFolderName == "new"
        assert self.ramMetadataEvent.targetFolderSize == 200
        assert self.ramMetadataEvent.targetFolderFileCount == 13
        assert self.ramMetadataEvent.targetStockageTotalMemory == 2000
        assert self.ramMetadataEvent.targetStockageAvailableMemory == 100
        assert self.ramMetadataEvent.targetStockageUsagePercentage == 95.5
        assert self.ramMetadataEvent.targetComponentName == "new component"
        assert self.ramMetadataEvent.targetComponentType == "soundCard"
        assert self.ramMetadataEvent.targetSystemId == 8
        assert self.ramMetadataEvent.targetId == 43
        assert self.ramMetadataEvent.targetClassUuid == "new-target-uuid"
        assert self.ramMetadataEvent.targetClassName == "NewTarget"
        assert self.ramMetadataEvent.targetClassId == 11
        assert self.ramMetadataEvent.targetClassCode == 257
        assert self.ramMetadataEvent.description == "updated"

        assert self.ramMetadataEvent.update({"unknownKey": 1}) == False
        assert self.ramMetadataEvent.update("not_a_dict") == False
        assert self.ramMetadataEvent.update({"readOnly": True}) == True
        assert self.ramMetadataEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramMetadataEvent.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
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
        assert data["checksum"] == self.ramMetadataEvent.checksum
        assert "checksum" not in self.ramMetadataEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamMetadataEvent(readOnly=False)
        assert target.from_dict(self.ramMetadataEvent.to_dict()) == True
        assert target == self.ramMetadataEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramMetadataEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramMetadataEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramMetadataEvent)
        assert "metadataField: description" in text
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
        assert self.ramMetadataEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramMetadataEvent.uuid == "restored-uuid"
        assert self.ramMetadataEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramMetadataEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramMetadataEvent.checksum
        assert self.ramMetadataEvent.restore_identity({}) == False
        assert self.ramMetadataEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramMetadataEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramMetadataEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramMetadataEvent.clone()
            assert clone.uuid != self.ramMetadataEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramMetadataEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamMetadataEvent = self.build_ramMetadataEvent(readOnly=True)
        assert lockedRamMetadataEvent.unlock() == True
        assert lockedRamMetadataEvent.instanceVersion == 2
        assert lockedRamMetadataEvent.unlock() == False
        assert lockedRamMetadataEvent.instanceVersion == 2
