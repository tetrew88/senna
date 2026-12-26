"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramComparisonEvent import *

class Test_ramComparisonEvent_u(unittest.TestCase):
    """
        testing class of the RamComparisonEvent

            attribute:
                ramComparisonEvent: class to test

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

    def build_ramComparisonEvent(self, readOnly: bool = False):
        return RamComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="ramComparisonEvent",
            event="ram comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamComparisonEvent",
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
            self.ramComparisonEvent = self.build_ramComparisonEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramComparisonEvent, RamComparisonEvent)
        assert isinstance(self.ramComparisonEvent, RamEvent)
        assert isinstance(self.ramComparisonEvent, SystemStockageComparisonEvent)
        assert isinstance(self.ramComparisonEvent, SystemStockageEvent)
        assert isinstance(self.ramComparisonEvent, FolderComparisonEvent)
        assert isinstance(self.ramComparisonEvent, FolderEvent)
        assert isinstance(self.ramComparisonEvent, SystemComponentComparisonEvent)
        assert isinstance(self.ramComparisonEvent, SystemComponentEvent)
        assert isinstance(self.ramComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.ramComparisonEvent, ClassEvent)
        assert isinstance(self.ramComparisonEvent, Event)
        assert isinstance(self.ramComparisonEvent, MainClass)
        assert isinstance(self.ramComparisonEvent, Exception)

        assert self.ramComparisonEvent.id == 1
        assert self.ramComparisonEvent.comparedId == 50
        assert self.ramComparisonEvent.comparedClassUuid == "test-compared-uuid"
        assert self.ramComparisonEvent.comparedClassName == "TestCompared"
        assert self.ramComparisonEvent.comparedClassId == 14
        assert self.ramComparisonEvent.comparedClassCode == 320
        assert self.ramComparisonEvent.targetFolderPath == "data/disk"
        assert self.ramComparisonEvent.targetFolderName == "disk"
        assert self.ramComparisonEvent.targetFolderSize == 100
        assert self.ramComparisonEvent.targetFolderFileCount == 12
        assert self.ramComparisonEvent.targetStockageTotalMemory == 1000
        assert self.ramComparisonEvent.targetStockageAvailableMemory == 750
        assert self.ramComparisonEvent.targetStockageUsagePercentage == 25.0
        assert self.ramComparisonEvent.targetComponentName == "test component"
        assert self.ramComparisonEvent.targetComponentType == "graphicCard"
        assert self.ramComparisonEvent.targetSystemId == 7
        assert self.ramComparisonEvent.targetId == 42
        assert self.ramComparisonEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramComparisonEvent.targetClassName == "TestTarget"
        assert self.ramComparisonEvent.targetClassId == 10
        assert self.ramComparisonEvent.targetClassCode == 256
        assert self.ramComparisonEvent.eventType == "ramComparisonEvent"
        assert self.ramComparisonEvent.event == "ram comparison event"
        assert self.ramComparisonEvent.classType == "RamComparisonEvent"
        assert self.ramComparisonEvent.className == "RamComparisonEvent"
        assert self.ramComparisonEvent.isConform == True

    def test_creation(self):
        defaultRamComparisonEvent = RamComparisonEvent()
        assert defaultRamComparisonEvent.id == 0
        assert defaultRamComparisonEvent.readOnly == True
        assert defaultRamComparisonEvent.comparedId == 0
        assert defaultRamComparisonEvent.comparedClassUuid == ""
        assert defaultRamComparisonEvent.comparedClassName == ""
        assert defaultRamComparisonEvent.comparedClassId == 0
        assert defaultRamComparisonEvent.comparedClassCode == 0
        assert defaultRamComparisonEvent.targetFolderPath == ""
        assert defaultRamComparisonEvent.targetFolderName == ""
        assert defaultRamComparisonEvent.targetFolderSize == -1
        assert defaultRamComparisonEvent.targetFolderFileCount == -1
        assert defaultRamComparisonEvent.targetStockageTotalMemory == -1
        assert defaultRamComparisonEvent.targetStockageAvailableMemory == -1
        assert defaultRamComparisonEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamComparisonEvent.targetComponentName == ""
        assert defaultRamComparisonEvent.targetComponentType == ""
        assert defaultRamComparisonEvent.targetSystemId == 0
        assert defaultRamComparisonEvent.targetId == 0
        assert defaultRamComparisonEvent.targetClassUuid == ""
        assert defaultRamComparisonEvent.targetClassName == ""
        assert defaultRamComparisonEvent.targetClassId == 0
        assert defaultRamComparisonEvent.targetClassCode == 0
        assert defaultRamComparisonEvent.eventType == "ramComparisonEvent"
        assert defaultRamComparisonEvent.event == "ram comparison event"
        assert defaultRamComparisonEvent.eventCode == 0
        assert defaultRamComparisonEvent.eventLevel == 0
        assert defaultRamComparisonEvent.classType == "RamComparisonEvent"
        assert defaultRamComparisonEvent.className == "RamComparisonEvent"
        assert defaultRamComparisonEvent.isConform == True

        with self.assertRaises(RamComparisonEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(RamEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(SystemStockageComparisonEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(FolderComparisonEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamComparisonEvent
        with self.assertRaises(Event):
            raise defaultRamComparisonEvent

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                RamComparisonEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramComparisonEvent.to_dict()
        createdRamComparisonEvent = RamComparisonEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamComparisonEvent, RamComparisonEvent)
        assert createdRamComparisonEvent == self.ramComparisonEvent
        assert createdRamComparisonEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamComparisonEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamComparisonEvent = RamComparisonEvent.__init_from_json__(self.ramComparisonEvent.to_json())
        assert isinstance(createdRamComparisonEvent, RamComparisonEvent)
        assert createdRamComparisonEvent == self.ramComparisonEvent

        with self.assertRaises(TypeError):
            RamComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamComparisonEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamComparisonEvent = RamComparisonEvent.__init_from_bytes__(self.ramComparisonEvent.to_bytes())
        assert isinstance(createdRamComparisonEvent, RamComparisonEvent)
        assert createdRamComparisonEvent == self.ramComparisonEvent

        with self.assertRaises(TypeError):
            RamComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamComparisonEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.ramComparisonEvent, attributeName, newValue)
            assert getattr(self.ramComparisonEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramComparisonEvent, attributeName, badValue)
            assert getattr(self.ramComparisonEvent, attributeName) == newValue

            self.ramComparisonEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramComparisonEvent, attributeName, newValue)
            self.ramComparisonEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramComparisonEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.ramComparisonEvent, attributeName)
            setattr(self.ramComparisonEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramComparisonEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramComparisonEvent.check_attributes_conformity() == False
            assert self.ramComparisonEvent.isConform == False
            assert str(self.ramComparisonEvent) == NOT_CONFORM_TEXT

            setattr(self.ramComparisonEvent, f"_{attributeName}", value)
            assert getattr(self.ramComparisonEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramComparisonEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramComparisonEvent.set_target_from_instance(source) == True
        assert self.ramComparisonEvent.targetId == 55
        assert self.ramComparisonEvent.targetClassUuid == source.uuid
        assert self.ramComparisonEvent.targetClassName == source.className
        assert self.ramComparisonEvent.targetClassId == 12
        assert self.ramComparisonEvent.targetClassCode == 0x120
        assert self.ramComparisonEvent.targetComponentName == source.componentName
        assert self.ramComparisonEvent.targetComponentType == source.componentType
        assert self.ramComparisonEvent.targetSystemId == source.systemId
        assert self.ramComparisonEvent.targetFolderPath == ""
        assert self.ramComparisonEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramComparisonEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramComparisonEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramComparisonEvent.set_target_from_instance(badSource) == False
        assert self.ramComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.ramComparisonEvent.set_target_from_instance(source) == False

        self.ramComparisonEvent.lock()
        assert self.ramComparisonEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramComparisonEvent.set_target_from_component(source) == True
        assert self.ramComparisonEvent.targetId == 55
        assert self.ramComparisonEvent.targetClassUuid == source.uuid
        assert self.ramComparisonEvent.targetClassName == source.className
        assert self.ramComparisonEvent.targetClassId == 12
        assert self.ramComparisonEvent.targetClassCode == 0x120
        assert self.ramComparisonEvent.targetComponentName == source.componentName
        assert self.ramComparisonEvent.targetComponentType == source.componentType
        assert self.ramComparisonEvent.targetSystemId == source.systemId
        assert self.ramComparisonEvent.targetFolderPath == ""
        assert self.ramComparisonEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramComparisonEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramComparisonEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramComparisonEvent.set_target_from_component(badSource) == False
        assert self.ramComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.ramComparisonEvent.set_target_from_component(source) == False

        self.ramComparisonEvent.lock()
        assert self.ramComparisonEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramComparisonEvent.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.ramComparisonEvent.comparedId == 51
        assert self.ramComparisonEvent.comparedClassUuid == "new-compared-uuid"
        assert self.ramComparisonEvent.comparedClassName == "NewCompared"
        assert self.ramComparisonEvent.comparedClassId == 15
        assert self.ramComparisonEvent.comparedClassCode == 321
        assert self.ramComparisonEvent.targetFolderPath == "data/new"
        assert self.ramComparisonEvent.targetFolderName == "new"
        assert self.ramComparisonEvent.targetFolderSize == 200
        assert self.ramComparisonEvent.targetFolderFileCount == 13
        assert self.ramComparisonEvent.targetStockageTotalMemory == 2000
        assert self.ramComparisonEvent.targetStockageAvailableMemory == 100
        assert self.ramComparisonEvent.targetStockageUsagePercentage == 95.5
        assert self.ramComparisonEvent.targetComponentName == "new component"
        assert self.ramComparisonEvent.targetComponentType == "soundCard"
        assert self.ramComparisonEvent.targetSystemId == 8
        assert self.ramComparisonEvent.targetId == 43
        assert self.ramComparisonEvent.targetClassUuid == "new-target-uuid"
        assert self.ramComparisonEvent.targetClassName == "NewTarget"
        assert self.ramComparisonEvent.targetClassId == 11
        assert self.ramComparisonEvent.targetClassCode == 257
        assert self.ramComparisonEvent.description == "updated"

        assert self.ramComparisonEvent.update({"unknownKey": 1}) == False
        assert self.ramComparisonEvent.update("not_a_dict") == False
        assert self.ramComparisonEvent.update({"readOnly": True}) == True
        assert self.ramComparisonEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramComparisonEvent.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.ramComparisonEvent.checksum
        assert "checksum" not in self.ramComparisonEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamComparisonEvent(readOnly=False)
        assert target.from_dict(self.ramComparisonEvent.to_dict()) == True
        assert target == self.ramComparisonEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramComparisonEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramComparisonEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramComparisonEvent)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.ramComparisonEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramComparisonEvent.uuid == "restored-uuid"
        assert self.ramComparisonEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramComparisonEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramComparisonEvent.checksum
        assert self.ramComparisonEvent.restore_identity({}) == False
        assert self.ramComparisonEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramComparisonEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramComparisonEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramComparisonEvent.clone()
            assert clone.uuid != self.ramComparisonEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramComparisonEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamComparisonEvent = self.build_ramComparisonEvent(readOnly=True)
        assert lockedRamComparisonEvent.unlock() == True
        assert lockedRamComparisonEvent.instanceVersion == 2
        assert lockedRamComparisonEvent.unlock() == False
        assert lockedRamComparisonEvent.instanceVersion == 2
