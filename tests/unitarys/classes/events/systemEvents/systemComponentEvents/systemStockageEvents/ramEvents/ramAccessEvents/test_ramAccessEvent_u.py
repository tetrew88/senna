"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramAccessEvent import *

class Test_ramAccessEvent_u(unittest.TestCase):
    """
        testing class of the RamAccessEvent

            attribute:
                ramAccessEvent: class to test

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

    def build_ramAccessEvent(self, readOnly: bool = False):
        return RamAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="ramAccessEvent",
            event="ram access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAccessEvent",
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
            self.ramAccessEvent = self.build_ramAccessEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramAccessEvent, RamAccessEvent)
        assert isinstance(self.ramAccessEvent, RamEvent)
        assert isinstance(self.ramAccessEvent, SystemStockageAccessEvent)
        assert isinstance(self.ramAccessEvent, SystemStockageEvent)
        assert isinstance(self.ramAccessEvent, FolderAccessEvent)
        assert isinstance(self.ramAccessEvent, FolderEvent)
        assert isinstance(self.ramAccessEvent, SystemComponentAccessEvent)
        assert isinstance(self.ramAccessEvent, SystemComponentEvent)
        assert isinstance(self.ramAccessEvent, ClassAccessEvent)
        assert isinstance(self.ramAccessEvent, ClassEvent)
        assert isinstance(self.ramAccessEvent, Event)
        assert isinstance(self.ramAccessEvent, MainClass)
        assert isinstance(self.ramAccessEvent, Exception)

        assert self.ramAccessEvent.id == 1
        assert self.ramAccessEvent.accessorName == "test user"
        assert self.ramAccessEvent.accessType == "read"
        assert self.ramAccessEvent.targetFolderPath == "data/disk"
        assert self.ramAccessEvent.targetFolderName == "disk"
        assert self.ramAccessEvent.targetFolderSize == 100
        assert self.ramAccessEvent.targetFolderFileCount == 12
        assert self.ramAccessEvent.targetStockageTotalMemory == 1000
        assert self.ramAccessEvent.targetStockageAvailableMemory == 750
        assert self.ramAccessEvent.targetStockageUsagePercentage == 25.0
        assert self.ramAccessEvent.targetComponentName == "test component"
        assert self.ramAccessEvent.targetComponentType == "graphicCard"
        assert self.ramAccessEvent.targetSystemId == 7
        assert self.ramAccessEvent.targetId == 42
        assert self.ramAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramAccessEvent.targetClassName == "TestTarget"
        assert self.ramAccessEvent.targetClassId == 10
        assert self.ramAccessEvent.targetClassCode == 256
        assert self.ramAccessEvent.eventType == "ramAccessEvent"
        assert self.ramAccessEvent.event == "ram access event"
        assert self.ramAccessEvent.classType == "RamAccessEvent"
        assert self.ramAccessEvent.className == "RamAccessEvent"
        assert self.ramAccessEvent.isConform == True

    def test_creation(self):
        defaultRamAccessEvent = RamAccessEvent()
        assert defaultRamAccessEvent.id == 0
        assert defaultRamAccessEvent.readOnly == True
        assert defaultRamAccessEvent.accessorName == ""
        assert defaultRamAccessEvent.accessType == "read"
        assert defaultRamAccessEvent.targetFolderPath == ""
        assert defaultRamAccessEvent.targetFolderName == ""
        assert defaultRamAccessEvent.targetFolderSize == -1
        assert defaultRamAccessEvent.targetFolderFileCount == -1
        assert defaultRamAccessEvent.targetStockageTotalMemory == -1
        assert defaultRamAccessEvent.targetStockageAvailableMemory == -1
        assert defaultRamAccessEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamAccessEvent.targetComponentName == ""
        assert defaultRamAccessEvent.targetComponentType == ""
        assert defaultRamAccessEvent.targetSystemId == 0
        assert defaultRamAccessEvent.targetId == 0
        assert defaultRamAccessEvent.targetClassUuid == ""
        assert defaultRamAccessEvent.targetClassName == ""
        assert defaultRamAccessEvent.targetClassId == 0
        assert defaultRamAccessEvent.targetClassCode == 0
        assert defaultRamAccessEvent.eventType == "ramAccessEvent"
        assert defaultRamAccessEvent.event == "ram access event"
        assert defaultRamAccessEvent.eventCode == 0
        assert defaultRamAccessEvent.eventLevel == 0
        assert defaultRamAccessEvent.classType == "RamAccessEvent"
        assert defaultRamAccessEvent.className == "RamAccessEvent"
        assert defaultRamAccessEvent.isConform == True

        with self.assertRaises(RamAccessEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(RamEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(SystemStockageAccessEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(FolderAccessEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamAccessEvent
        with self.assertRaises(Event):
            raise defaultRamAccessEvent

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                RamAccessEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramAccessEvent.to_dict()
        createdRamAccessEvent = RamAccessEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamAccessEvent, RamAccessEvent)
        assert createdRamAccessEvent == self.ramAccessEvent
        assert createdRamAccessEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamAccessEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamAccessEvent = RamAccessEvent.__init_from_json__(self.ramAccessEvent.to_json())
        assert isinstance(createdRamAccessEvent, RamAccessEvent)
        assert createdRamAccessEvent == self.ramAccessEvent

        with self.assertRaises(TypeError):
            RamAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamAccessEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamAccessEvent = RamAccessEvent.__init_from_bytes__(self.ramAccessEvent.to_bytes())
        assert isinstance(createdRamAccessEvent, RamAccessEvent)
        assert createdRamAccessEvent == self.ramAccessEvent

        with self.assertRaises(TypeError):
            RamAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamAccessEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.ramAccessEvent, attributeName, newValue)
            assert getattr(self.ramAccessEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramAccessEvent, attributeName, badValue)
            assert getattr(self.ramAccessEvent, attributeName) == newValue

            self.ramAccessEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramAccessEvent, attributeName, newValue)
            self.ramAccessEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramAccessEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.ramAccessEvent, attributeName)
            setattr(self.ramAccessEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramAccessEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramAccessEvent.check_attributes_conformity() == False
            assert self.ramAccessEvent.isConform == False
            assert str(self.ramAccessEvent) == NOT_CONFORM_TEXT

            setattr(self.ramAccessEvent, f"_{attributeName}", value)
            assert getattr(self.ramAccessEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramAccessEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramAccessEvent.set_target_from_instance(source) == True
        assert self.ramAccessEvent.targetId == 55
        assert self.ramAccessEvent.targetClassUuid == source.uuid
        assert self.ramAccessEvent.targetClassName == source.className
        assert self.ramAccessEvent.targetClassId == 12
        assert self.ramAccessEvent.targetClassCode == 0x120
        assert self.ramAccessEvent.targetComponentName == source.componentName
        assert self.ramAccessEvent.targetComponentType == source.componentType
        assert self.ramAccessEvent.targetSystemId == source.systemId
        assert self.ramAccessEvent.targetFolderPath == ""
        assert self.ramAccessEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAccessEvent.set_target_from_instance(badSource) == False
        assert self.ramAccessEvent.targetId == 55

        source._componentName = 123
        assert self.ramAccessEvent.set_target_from_instance(source) == False

        self.ramAccessEvent.lock()
        assert self.ramAccessEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramAccessEvent.set_target_from_component(source) == True
        assert self.ramAccessEvent.targetId == 55
        assert self.ramAccessEvent.targetClassUuid == source.uuid
        assert self.ramAccessEvent.targetClassName == source.className
        assert self.ramAccessEvent.targetClassId == 12
        assert self.ramAccessEvent.targetClassCode == 0x120
        assert self.ramAccessEvent.targetComponentName == source.componentName
        assert self.ramAccessEvent.targetComponentType == source.componentType
        assert self.ramAccessEvent.targetSystemId == source.systemId
        assert self.ramAccessEvent.targetFolderPath == ""
        assert self.ramAccessEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAccessEvent.set_target_from_component(badSource) == False
        assert self.ramAccessEvent.targetId == 55

        source._componentName = 123
        assert self.ramAccessEvent.set_target_from_component(source) == False

        self.ramAccessEvent.lock()
        assert self.ramAccessEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramAccessEvent.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.ramAccessEvent.accessorName == "new user"
        assert self.ramAccessEvent.accessType == "write"
        assert self.ramAccessEvent.targetFolderPath == "data/new"
        assert self.ramAccessEvent.targetFolderName == "new"
        assert self.ramAccessEvent.targetFolderSize == 200
        assert self.ramAccessEvent.targetFolderFileCount == 13
        assert self.ramAccessEvent.targetStockageTotalMemory == 2000
        assert self.ramAccessEvent.targetStockageAvailableMemory == 100
        assert self.ramAccessEvent.targetStockageUsagePercentage == 95.5
        assert self.ramAccessEvent.targetComponentName == "new component"
        assert self.ramAccessEvent.targetComponentType == "soundCard"
        assert self.ramAccessEvent.targetSystemId == 8
        assert self.ramAccessEvent.targetId == 43
        assert self.ramAccessEvent.targetClassUuid == "new-target-uuid"
        assert self.ramAccessEvent.targetClassName == "NewTarget"
        assert self.ramAccessEvent.targetClassId == 11
        assert self.ramAccessEvent.targetClassCode == 257
        assert self.ramAccessEvent.description == "updated"

        assert self.ramAccessEvent.update({"unknownKey": 1}) == False
        assert self.ramAccessEvent.update("not_a_dict") == False
        assert self.ramAccessEvent.update({"readOnly": True}) == True
        assert self.ramAccessEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramAccessEvent.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.ramAccessEvent.checksum
        assert "checksum" not in self.ramAccessEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamAccessEvent(readOnly=False)
        assert target.from_dict(self.ramAccessEvent.to_dict()) == True
        assert target == self.ramAccessEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramAccessEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramAccessEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramAccessEvent)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.ramAccessEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramAccessEvent.uuid == "restored-uuid"
        assert self.ramAccessEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramAccessEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramAccessEvent.checksum
        assert self.ramAccessEvent.restore_identity({}) == False
        assert self.ramAccessEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramAccessEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramAccessEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramAccessEvent.clone()
            assert clone.uuid != self.ramAccessEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramAccessEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamAccessEvent = self.build_ramAccessEvent(readOnly=True)
        assert lockedRamAccessEvent.unlock() == True
        assert lockedRamAccessEvent.instanceVersion == 2
        assert lockedRamAccessEvent.unlock() == False
        assert lockedRamAccessEvent.instanceVersion == 2
