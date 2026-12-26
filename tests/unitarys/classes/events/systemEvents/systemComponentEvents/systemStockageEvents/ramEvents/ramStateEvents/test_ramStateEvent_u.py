"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramStateEvent import *

class Test_ramStateEvent_u(unittest.TestCase):
    """
        testing class of the RamStateEvent

            attribute:
                ramStateEvent: class to test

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

    def build_ramStateEvent(self, readOnly: bool = False):
        return RamStateEvent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="ramStateEvent",
            event="ram state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamStateEvent",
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
            self.ramStateEvent = self.build_ramStateEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramStateEvent, RamStateEvent)
        assert isinstance(self.ramStateEvent, RamEvent)
        assert isinstance(self.ramStateEvent, SystemStockageStateEvent)
        assert isinstance(self.ramStateEvent, SystemStockageEvent)
        assert isinstance(self.ramStateEvent, FolderStateEvent)
        assert isinstance(self.ramStateEvent, FolderEvent)
        assert isinstance(self.ramStateEvent, SystemComponentStateEvent)
        assert isinstance(self.ramStateEvent, SystemComponentEvent)
        assert isinstance(self.ramStateEvent, ClassStateEvent)
        assert isinstance(self.ramStateEvent, ClassEvent)
        assert isinstance(self.ramStateEvent, Event)
        assert isinstance(self.ramStateEvent, MainClass)
        assert isinstance(self.ramStateEvent, Exception)

        assert self.ramStateEvent.id == 1
        assert self.ramStateEvent.stateName == "readOnly"
        assert self.ramStateEvent.oldState == "False"
        assert self.ramStateEvent.newState == "True"
        assert self.ramStateEvent.targetFolderPath == "data/disk"
        assert self.ramStateEvent.targetFolderName == "disk"
        assert self.ramStateEvent.targetFolderSize == 100
        assert self.ramStateEvent.targetFolderFileCount == 12
        assert self.ramStateEvent.targetStockageTotalMemory == 1000
        assert self.ramStateEvent.targetStockageAvailableMemory == 750
        assert self.ramStateEvent.targetStockageUsagePercentage == 25.0
        assert self.ramStateEvent.targetComponentName == "test component"
        assert self.ramStateEvent.targetComponentType == "graphicCard"
        assert self.ramStateEvent.targetSystemId == 7
        assert self.ramStateEvent.targetId == 42
        assert self.ramStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.ramStateEvent.targetClassName == "TestTarget"
        assert self.ramStateEvent.targetClassId == 10
        assert self.ramStateEvent.targetClassCode == 256
        assert self.ramStateEvent.eventType == "ramStateEvent"
        assert self.ramStateEvent.event == "ram state event"
        assert self.ramStateEvent.classType == "RamStateEvent"
        assert self.ramStateEvent.className == "RamStateEvent"
        assert self.ramStateEvent.isConform == True

    def test_creation(self):
        defaultRamStateEvent = RamStateEvent()
        assert defaultRamStateEvent.id == 0
        assert defaultRamStateEvent.readOnly == True
        assert defaultRamStateEvent.stateName == ""
        assert defaultRamStateEvent.oldState == ""
        assert defaultRamStateEvent.newState == ""
        assert defaultRamStateEvent.targetFolderPath == ""
        assert defaultRamStateEvent.targetFolderName == ""
        assert defaultRamStateEvent.targetFolderSize == -1
        assert defaultRamStateEvent.targetFolderFileCount == -1
        assert defaultRamStateEvent.targetStockageTotalMemory == -1
        assert defaultRamStateEvent.targetStockageAvailableMemory == -1
        assert defaultRamStateEvent.targetStockageUsagePercentage == -1.0
        assert defaultRamStateEvent.targetComponentName == ""
        assert defaultRamStateEvent.targetComponentType == ""
        assert defaultRamStateEvent.targetSystemId == 0
        assert defaultRamStateEvent.targetId == 0
        assert defaultRamStateEvent.targetClassUuid == ""
        assert defaultRamStateEvent.targetClassName == ""
        assert defaultRamStateEvent.targetClassId == 0
        assert defaultRamStateEvent.targetClassCode == 0
        assert defaultRamStateEvent.eventType == "ramStateEvent"
        assert defaultRamStateEvent.event == "ram state event"
        assert defaultRamStateEvent.eventCode == 0
        assert defaultRamStateEvent.eventLevel == 0
        assert defaultRamStateEvent.classType == "RamStateEvent"
        assert defaultRamStateEvent.className == "RamStateEvent"
        assert defaultRamStateEvent.isConform == True

        with self.assertRaises(RamStateEvent):
            raise defaultRamStateEvent
        with self.assertRaises(RamEvent):
            raise defaultRamStateEvent
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamStateEvent
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamStateEvent
        with self.assertRaises(FolderStateEvent):
            raise defaultRamStateEvent
        with self.assertRaises(FolderEvent):
            raise defaultRamStateEvent
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamStateEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamStateEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultRamStateEvent
        with self.assertRaises(ClassEvent):
            raise defaultRamStateEvent
        with self.assertRaises(Event):
            raise defaultRamStateEvent

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                RamStateEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramStateEvent.to_dict()
        createdRamStateEvent = RamStateEvent.__init_from_dict__(validDict)
        assert isinstance(createdRamStateEvent, RamStateEvent)
        assert createdRamStateEvent == self.ramStateEvent
        assert createdRamStateEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamStateEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamStateEvent = RamStateEvent.__init_from_json__(self.ramStateEvent.to_json())
        assert isinstance(createdRamStateEvent, RamStateEvent)
        assert createdRamStateEvent == self.ramStateEvent

        with self.assertRaises(TypeError):
            RamStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamStateEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamStateEvent = RamStateEvent.__init_from_bytes__(self.ramStateEvent.to_bytes())
        assert isinstance(createdRamStateEvent, RamStateEvent)
        assert createdRamStateEvent == self.ramStateEvent

        with self.assertRaises(TypeError):
            RamStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamStateEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.ramStateEvent, attributeName, newValue)
            assert getattr(self.ramStateEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramStateEvent, attributeName, badValue)
            assert getattr(self.ramStateEvent, attributeName) == newValue

            self.ramStateEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramStateEvent, attributeName, newValue)
            self.ramStateEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramStateEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.ramStateEvent, attributeName)
            setattr(self.ramStateEvent, f"_{attributeName}", badValue)
            assert getattr(self.ramStateEvent, f"check_{attributeName}_conformity")() == False
            assert self.ramStateEvent.check_attributes_conformity() == False
            assert self.ramStateEvent.isConform == False
            assert str(self.ramStateEvent) == NOT_CONFORM_TEXT

            setattr(self.ramStateEvent, f"_{attributeName}", value)
            assert getattr(self.ramStateEvent, f"check_{attributeName}_conformity")() == True
            assert self.ramStateEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramStateEvent.set_target_from_instance(source) == True
        assert self.ramStateEvent.targetId == 55
        assert self.ramStateEvent.targetClassUuid == source.uuid
        assert self.ramStateEvent.targetClassName == source.className
        assert self.ramStateEvent.targetClassId == 12
        assert self.ramStateEvent.targetClassCode == 0x120
        assert self.ramStateEvent.targetComponentName == source.componentName
        assert self.ramStateEvent.targetComponentType == source.componentType
        assert self.ramStateEvent.targetSystemId == source.systemId
        assert self.ramStateEvent.targetFolderPath == ""
        assert self.ramStateEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStateEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStateEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStateEvent.set_target_from_instance(badSource) == False
        assert self.ramStateEvent.targetId == 55

        source._componentName = 123
        assert self.ramStateEvent.set_target_from_instance(source) == False

        self.ramStateEvent.lock()
        assert self.ramStateEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramStateEvent.set_target_from_component(source) == True
        assert self.ramStateEvent.targetId == 55
        assert self.ramStateEvent.targetClassUuid == source.uuid
        assert self.ramStateEvent.targetClassName == source.className
        assert self.ramStateEvent.targetClassId == 12
        assert self.ramStateEvent.targetClassCode == 0x120
        assert self.ramStateEvent.targetComponentName == source.componentName
        assert self.ramStateEvent.targetComponentType == source.componentType
        assert self.ramStateEvent.targetSystemId == source.systemId
        assert self.ramStateEvent.targetFolderPath == ""
        assert self.ramStateEvent.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStateEvent.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStateEvent.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStateEvent.set_target_from_component(badSource) == False
        assert self.ramStateEvent.targetId == 55

        source._componentName = 123
        assert self.ramStateEvent.set_target_from_component(source) == False

        self.ramStateEvent.lock()
        assert self.ramStateEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramStateEvent.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.ramStateEvent.stateName == "isActive"
        assert self.ramStateEvent.oldState == "old"
        assert self.ramStateEvent.newState == "new"
        assert self.ramStateEvent.targetFolderPath == "data/new"
        assert self.ramStateEvent.targetFolderName == "new"
        assert self.ramStateEvent.targetFolderSize == 200
        assert self.ramStateEvent.targetFolderFileCount == 13
        assert self.ramStateEvent.targetStockageTotalMemory == 2000
        assert self.ramStateEvent.targetStockageAvailableMemory == 100
        assert self.ramStateEvent.targetStockageUsagePercentage == 95.5
        assert self.ramStateEvent.targetComponentName == "new component"
        assert self.ramStateEvent.targetComponentType == "soundCard"
        assert self.ramStateEvent.targetSystemId == 8
        assert self.ramStateEvent.targetId == 43
        assert self.ramStateEvent.targetClassUuid == "new-target-uuid"
        assert self.ramStateEvent.targetClassName == "NewTarget"
        assert self.ramStateEvent.targetClassId == 11
        assert self.ramStateEvent.targetClassCode == 257
        assert self.ramStateEvent.description == "updated"

        assert self.ramStateEvent.update({"unknownKey": 1}) == False
        assert self.ramStateEvent.update("not_a_dict") == False
        assert self.ramStateEvent.update({"readOnly": True}) == True
        assert self.ramStateEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramStateEvent.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.ramStateEvent.checksum
        assert "checksum" not in self.ramStateEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamStateEvent(readOnly=False)
        assert target.from_dict(self.ramStateEvent.to_dict()) == True
        assert target == self.ramStateEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramStateEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramStateEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramStateEvent)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.ramStateEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramStateEvent.uuid == "restored-uuid"
        assert self.ramStateEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramStateEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramStateEvent.checksum
        assert self.ramStateEvent.restore_identity({}) == False
        assert self.ramStateEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramStateEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramStateEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramStateEvent.clone()
            assert clone.uuid != self.ramStateEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramStateEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamStateEvent = self.build_ramStateEvent(readOnly=True)
        assert lockedRamStateEvent.unlock() == True
        assert lockedRamStateEvent.instanceVersion == 2
        assert lockedRamStateEvent.unlock() == False
        assert lockedRamStateEvent.instanceVersion == 2
