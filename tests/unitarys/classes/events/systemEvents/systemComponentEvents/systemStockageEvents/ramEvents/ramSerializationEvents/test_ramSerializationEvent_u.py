"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerializationEvent import *

class Test_ramSerializationEvent_u(unittest.TestCase):
    """
        testing class of the RamSerializationEvent

            attribute:
                ramSerializationEvent: class to test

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

    def build_ramSerializationEvent(self, readOnly: bool = False):
        return RamSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="ramSerializationEvent",
            event="ram serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSerializationEvent",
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
            self.ramSerializationEvent = self.build_ramSerializationEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramSerializationEvent, RamSerializationEvent)
        assert isinstance(self.ramSerializationEvent, RamEvent)
        assert isinstance(self.ramSerializationEvent, SystemStockageSerializationEvent)
        assert isinstance(self.ramSerializationEvent, SystemStockageEvent)
        assert isinstance(self.ramSerializationEvent, FolderSerializationEvent)
        assert isinstance(self.ramSerializationEvent, FolderEvent)
        assert isinstance(self.ramSerializationEvent, SystemComponentSerializationEvent)
        assert isinstance(self.ramSerializationEvent, SystemComponentEvent)
        assert isinstance(self.ramSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.ramSerializationEvent, ClassEvent)
        assert isinstance(self.ramSerializationEvent, Event)
        assert isinstance(self.ramSerializationEvent, MainClass)
        assert isinstance(self.ramSerializationEvent, Exception)

        assert self.ramSerializationEvent.id == 1
        assert self.ramSerializationEvent.serializationFormat == "json"
        assert self.ramSerializationEvent.targetFolderPath == "data/disk"
        assert self.ramSerializationEvent.targetFolderName == "disk"
        assert self.ramSerializationEvent.targetFolderSize == 100
        assert self.ramSerializationEvent.targetFolderFileCount == 12
        assert self.ramSerializationEvent.targetStockageTotalMemory == 1000
        assert self.ramSerializationEvent.targetStockageAvailableMemory == 750
        assert self.ramSerializationEvent.targetStockageUsagePercentage == 25.0
        assert self.ramSerializationEvent.targetComponentName == "test component"
        assert self.ramSerializationEvent.targetComponentType == "graphicCard"
        assert self.ramSerializationEvent.targetSystemId == 7
        assert self.ramSerializationEvent.targetId == 42
        assert self.ramSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramSerializationEvent.targetClassName == "TestTarget"
        assert self.ramSerializationEvent.targetClassId == 10
        assert self.ramSerializationEvent.targetClassCode == 256
        assert self.ramSerializationEvent.eventType == "ramSerializationEvent"
        assert self.ramSerializationEvent.event == "ram serialization event"
        assert self.ramSerializationEvent.classType == "RamSerializationEvent"
        assert self.ramSerializationEvent.className == "RamSerializationEvent"
        assert self.ramSerializationEvent.isConform == True

    def test_creation(self):
        defaultRamSerializationEvent = RamSerializationEvent()
        assert defaultRamSerializationEvent.id == 0
        assert defaultRamSerializationEvent.readOnly == True
        assert defaultRamSerializationEvent.serializationFormat == "json"
        assert defaultRamSerializationEvent.targetFolderPath == ""
        assert defaultRamSerializationEvent.targetFolderName == ""
        assert defaultRamSerializationEvent.targetFolderSize == -1
        assert defaultRamSerializationEvent.targetFolderFileCount == -1
        assert defaultRamSerializationEvent.targetStockageTotalMemory == -1
        assert defaultRamSerializationEvent.targetStockageAvailableMemory == -1
        assert defaultRamSerializationEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamSerializationEvent.targetComponentName == ""
        assert defaultRamSerializationEvent.targetComponentType == ""
        assert defaultRamSerializationEvent.targetSystemId == 0
        assert defaultRamSerializationEvent.targetId == 0
        assert defaultRamSerializationEvent.targetClassUuid == ""
        assert defaultRamSerializationEvent.targetClassName == ""
        assert defaultRamSerializationEvent.targetClassId == 0
        assert defaultRamSerializationEvent.targetClassCode == 0
        assert defaultRamSerializationEvent.eventType == "ramSerializationEvent"
        assert defaultRamSerializationEvent.event == "ram serialization event"
        assert defaultRamSerializationEvent.eventCode == 0
        assert defaultRamSerializationEvent.eventLevel == 0
        assert defaultRamSerializationEvent.classType == "RamSerializationEvent"
        assert defaultRamSerializationEvent.className == "RamSerializationEvent"
        assert defaultRamSerializationEvent.isConform == True

        with self.assertRaises(RamSerializationEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(RamEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(SystemStockageSerializationEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(FolderSerializationEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamSerializationEvent
        with self.assertRaises(Event):
            raise defaultRamSerializationEvent

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                RamSerializationEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramSerializationEvent.to_dict()
        createdRamSerializationEvent = RamSerializationEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamSerializationEvent, RamSerializationEvent)
        assert createdRamSerializationEvent == self.ramSerializationEvent
        assert createdRamSerializationEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamSerializationEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamSerializationEvent = RamSerializationEvent.__init_from_json__(self.ramSerializationEvent.to_json())
        assert isinstance(createdRamSerializationEvent, RamSerializationEvent)
        assert createdRamSerializationEvent == self.ramSerializationEvent

        with self.assertRaises(TypeError):
            RamSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamSerializationEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamSerializationEvent = RamSerializationEvent.__init_from_bytes__(self.ramSerializationEvent.to_bytes())
        assert isinstance(createdRamSerializationEvent, RamSerializationEvent)
        assert createdRamSerializationEvent == self.ramSerializationEvent

        with self.assertRaises(TypeError):
            RamSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamSerializationEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.ramSerializationEvent, attributeName, newValue)
            assert getattr(self.ramSerializationEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramSerializationEvent, attributeName, badValue)
            assert getattr(self.ramSerializationEvent, attributeName) == newValue

            self.ramSerializationEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramSerializationEvent, attributeName, newValue)
            self.ramSerializationEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramSerializationEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.ramSerializationEvent, attributeName)
            setattr(self.ramSerializationEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramSerializationEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramSerializationEvent.check_attributes_conformity() == False
            assert self.ramSerializationEvent.isConform == False
            assert str(self.ramSerializationEvent) == NOT_CONFORM_TEXT

            setattr(self.ramSerializationEvent, f"_{attributeName}", value)
            assert getattr(self.ramSerializationEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramSerializationEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramSerializationEvent.set_target_from_instance(source) == True
        assert self.ramSerializationEvent.targetId == 55
        assert self.ramSerializationEvent.targetClassUuid == source.uuid
        assert self.ramSerializationEvent.targetClassName == source.className
        assert self.ramSerializationEvent.targetClassId == 12
        assert self.ramSerializationEvent.targetClassCode == 0x120
        assert self.ramSerializationEvent.targetComponentName == source.componentName
        assert self.ramSerializationEvent.targetComponentType == source.componentType
        assert self.ramSerializationEvent.targetSystemId == source.systemId
        assert self.ramSerializationEvent.targetFolderPath == ""
        assert self.ramSerializationEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerializationEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerializationEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSerializationEvent.set_target_from_instance(badSource) == False
        assert self.ramSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.ramSerializationEvent.set_target_from_instance(source) == False

        self.ramSerializationEvent.lock()
        assert self.ramSerializationEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramSerializationEvent.set_target_from_component(source) == True
        assert self.ramSerializationEvent.targetId == 55
        assert self.ramSerializationEvent.targetClassUuid == source.uuid
        assert self.ramSerializationEvent.targetClassName == source.className
        assert self.ramSerializationEvent.targetClassId == 12
        assert self.ramSerializationEvent.targetClassCode == 0x120
        assert self.ramSerializationEvent.targetComponentName == source.componentName
        assert self.ramSerializationEvent.targetComponentType == source.componentType
        assert self.ramSerializationEvent.targetSystemId == source.systemId
        assert self.ramSerializationEvent.targetFolderPath == ""
        assert self.ramSerializationEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerializationEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerializationEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSerializationEvent.set_target_from_component(badSource) == False
        assert self.ramSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.ramSerializationEvent.set_target_from_component(source) == False

        self.ramSerializationEvent.lock()
        assert self.ramSerializationEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramSerializationEvent.update({
            "serializationFormat": "bytes",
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
        assert self.ramSerializationEvent.serializationFormat == "bytes"
        assert self.ramSerializationEvent.targetFolderPath == "data/new"
        assert self.ramSerializationEvent.targetFolderName == "new"
        assert self.ramSerializationEvent.targetFolderSize == 200
        assert self.ramSerializationEvent.targetFolderFileCount == 13
        assert self.ramSerializationEvent.targetStockageTotalMemory == 2000
        assert self.ramSerializationEvent.targetStockageAvailableMemory == 100
        assert self.ramSerializationEvent.targetStockageUsagePercentage == 95.5
        assert self.ramSerializationEvent.targetComponentName == "new component"
        assert self.ramSerializationEvent.targetComponentType == "soundCard"
        assert self.ramSerializationEvent.targetSystemId == 8
        assert self.ramSerializationEvent.targetId == 43
        assert self.ramSerializationEvent.targetClassUuid == "new-target-uuid"
        assert self.ramSerializationEvent.targetClassName == "NewTarget"
        assert self.ramSerializationEvent.targetClassId == 11
        assert self.ramSerializationEvent.targetClassCode == 257
        assert self.ramSerializationEvent.description == "updated"

        assert self.ramSerializationEvent.update({"unknownKey": 1}) == False
        assert self.ramSerializationEvent.update("not_a_dict") == False
        assert self.ramSerializationEvent.update({"readOnly": True}) == True
        assert self.ramSerializationEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramSerializationEvent.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.ramSerializationEvent.checksum
        assert "checksum" not in self.ramSerializationEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamSerializationEvent(readOnly=False)
        assert target.from_dict(self.ramSerializationEvent.to_dict()) == True
        assert target == self.ramSerializationEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramSerializationEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramSerializationEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramSerializationEvent)
        assert "serializationFormat: json" in text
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
        assert self.ramSerializationEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramSerializationEvent.uuid == "restored-uuid"
        assert self.ramSerializationEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramSerializationEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramSerializationEvent.checksum
        assert self.ramSerializationEvent.restore_identity({}) == False
        assert self.ramSerializationEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramSerializationEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramSerializationEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramSerializationEvent.clone()
            assert clone.uuid != self.ramSerializationEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramSerializationEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamSerializationEvent = self.build_ramSerializationEvent(readOnly=True)
        assert lockedRamSerializationEvent.unlock() == True
        assert lockedRamSerializationEvent.instanceVersion == 2
        assert lockedRamSerializationEvent.unlock() == False
        assert lockedRamSerializationEvent.instanceVersion == 2
