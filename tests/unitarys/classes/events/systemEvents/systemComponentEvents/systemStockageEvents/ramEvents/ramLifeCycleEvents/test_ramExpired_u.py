"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramExpired import *

class Test_ramExpired_u(unittest.TestCase):
    """
        testing class of the RamExpired

            attribute:
                ramExpired: class to test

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

    def build_ramExpired(self, readOnly: bool = False):
        return RamExpired(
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
            eventType="ramExpired",
            event="ram expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamExpired",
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
            self.ramExpired = self.build_ramExpired()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramExpired, RamExpired)
        assert isinstance(self.ramExpired, RamLifeCycleEvent)
        assert isinstance(self.ramExpired, RamEvent)
        assert isinstance(self.ramExpired, SystemStockageExpired)
        assert isinstance(self.ramExpired, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramExpired, SystemStockageEvent)
        assert isinstance(self.ramExpired, FolderExpired)
        assert isinstance(self.ramExpired, FolderLifeCycleEvent)
        assert isinstance(self.ramExpired, FolderEvent)
        assert isinstance(self.ramExpired, SystemComponentExpired)
        assert isinstance(self.ramExpired, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramExpired, SystemComponentEvent)
        assert isinstance(self.ramExpired, ClassLifeCycleEvent)
        assert isinstance(self.ramExpired, ClassEvent)
        assert isinstance(self.ramExpired, Event)
        assert isinstance(self.ramExpired, MainClass)
        assert isinstance(self.ramExpired, Exception)

        assert self.ramExpired.id == 1
        assert self.ramExpired.targetFolderPath == "data/disk"
        assert self.ramExpired.targetFolderName == "disk"
        assert self.ramExpired.targetFolderSize == 100
        assert self.ramExpired.targetFolderFileCount == 12
        assert self.ramExpired.targetStockageTotalMemory == 1000
        assert self.ramExpired.targetStockageAvailableMemory == 750
        assert self.ramExpired.targetStockageUsagePercentage == 25.0
        assert self.ramExpired.targetComponentName == "test component"
        assert self.ramExpired.targetComponentType == "graphicCard"
        assert self.ramExpired.targetSystemId == 7
        assert self.ramExpired.targetId == 42
        assert self.ramExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.ramExpired.targetClassName == "TestTarget"
        assert self.ramExpired.targetClassId == 10
        assert self.ramExpired.targetClassCode == 256
        assert self.ramExpired.eventType == "ramExpired"
        assert self.ramExpired.event == "ram expired"
        assert self.ramExpired.classType == "RamExpired"
        assert self.ramExpired.className == "RamExpired"
        assert self.ramExpired.isConform == True

    def test_creation(self):
        defaultRamExpired = RamExpired()
        assert defaultRamExpired.id == 0
        assert defaultRamExpired.readOnly == True
        assert defaultRamExpired.targetFolderPath == ""
        assert defaultRamExpired.targetFolderName == ""
        assert defaultRamExpired.targetFolderSize == -1
        assert defaultRamExpired.targetFolderFileCount == -1
        assert defaultRamExpired.targetStockageTotalMemory == -1
        assert defaultRamExpired.targetStockageAvailableMemory == -1
        assert defaultRamExpired.targetStockageUsagePercentage == -1.0
        assert defaultRamExpired.targetComponentName == ""
        assert defaultRamExpired.targetComponentType == ""
        assert defaultRamExpired.targetSystemId == 0
        assert defaultRamExpired.targetId == 0
        assert defaultRamExpired.targetClassUuid == ""
        assert defaultRamExpired.targetClassName == ""
        assert defaultRamExpired.targetClassId == 0
        assert defaultRamExpired.targetClassCode == 0
        assert defaultRamExpired.eventType == "ramLifeCycleEvent"
        assert defaultRamExpired.event == "ram expired"
        assert defaultRamExpired.eventCode == 0
        assert defaultRamExpired.eventLevel == 0
        assert defaultRamExpired.classType == "RamExpired"
        assert defaultRamExpired.className == "RamExpired"
        assert defaultRamExpired.isConform == True

        with self.assertRaises(RamExpired):
            raise defaultRamExpired
        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamExpired
        with self.assertRaises(RamEvent):
            raise defaultRamExpired
        with self.assertRaises(SystemStockageExpired):
            raise defaultRamExpired
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamExpired
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamExpired
        with self.assertRaises(FolderExpired):
            raise defaultRamExpired
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamExpired
        with self.assertRaises(FolderEvent):
            raise defaultRamExpired
        with self.assertRaises(SystemComponentExpired):
            raise defaultRamExpired
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamExpired
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamExpired
        with self.assertRaises(ClassEvent):
            raise defaultRamExpired
        with self.assertRaises(Event):
            raise defaultRamExpired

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
                RamExpired(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramExpired.to_dict()
        createdRamExpired = RamExpired.__init_from_dict__(validDict)
        assert isinstance(createdRamExpired, RamExpired)
        assert createdRamExpired == self.ramExpired
        assert createdRamExpired.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamExpired.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamExpired = RamExpired.__init_from_json__(self.ramExpired.to_json())
        assert isinstance(createdRamExpired, RamExpired)
        assert createdRamExpired == self.ramExpired

        with self.assertRaises(TypeError):
            RamExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamExpired.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamExpired = RamExpired.__init_from_bytes__(self.ramExpired.to_bytes())
        assert isinstance(createdRamExpired, RamExpired)
        assert createdRamExpired == self.ramExpired

        with self.assertRaises(TypeError):
            RamExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamExpired.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramExpired, attributeName, newValue)
            assert getattr(self.ramExpired, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramExpired, attributeName, badValue)
            assert getattr(self.ramExpired, attributeName) == newValue

            self.ramExpired.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramExpired, attributeName, newValue)
            self.ramExpired.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramExpired.check_attributes_conformity() == True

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
            value = getattr(self.ramExpired, attributeName)
            setattr(self.ramExpired, f"_{attributeName}", badValue)
            assert getattr(self.ramExpired, f"check_{attributeName}_conformity")() == False
            assert self.ramExpired.check_attributes_conformity() == False
            assert self.ramExpired.isConform == False
            assert str(self.ramExpired) == NOT_CONFORM_TEXT

            setattr(self.ramExpired, f"_{attributeName}", value)
            assert getattr(self.ramExpired, f"check_{attributeName}_conformity")() == True
            assert self.ramExpired.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramExpired.set_target_from_instance(source) == True
        assert self.ramExpired.targetId == 55
        assert self.ramExpired.targetClassUuid == source.uuid
        assert self.ramExpired.targetClassName == source.className
        assert self.ramExpired.targetClassId == 12
        assert self.ramExpired.targetClassCode == 0x120
        assert self.ramExpired.targetComponentName == source.componentName
        assert self.ramExpired.targetComponentType == source.componentType
        assert self.ramExpired.targetSystemId == source.systemId
        assert self.ramExpired.targetFolderPath == ""
        assert self.ramExpired.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramExpired.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramExpired.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramExpired.set_target_from_instance(badSource) == False
        assert self.ramExpired.targetId == 55

        source._componentName = 123
        assert self.ramExpired.set_target_from_instance(source) == False

        self.ramExpired.lock()
        assert self.ramExpired.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramExpired.set_target_from_component(source) == True
        assert self.ramExpired.targetId == 55
        assert self.ramExpired.targetClassUuid == source.uuid
        assert self.ramExpired.targetClassName == source.className
        assert self.ramExpired.targetClassId == 12
        assert self.ramExpired.targetClassCode == 0x120
        assert self.ramExpired.targetComponentName == source.componentName
        assert self.ramExpired.targetComponentType == source.componentType
        assert self.ramExpired.targetSystemId == source.systemId
        assert self.ramExpired.targetFolderPath == ""
        assert self.ramExpired.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramExpired.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramExpired.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramExpired.set_target_from_component(badSource) == False
        assert self.ramExpired.targetId == 55

        source._componentName = 123
        assert self.ramExpired.set_target_from_component(source) == False

        self.ramExpired.lock()
        assert self.ramExpired.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramExpired.update({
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
        assert self.ramExpired.targetFolderPath == "data/new"
        assert self.ramExpired.targetFolderName == "new"
        assert self.ramExpired.targetFolderSize == 200
        assert self.ramExpired.targetFolderFileCount == 13
        assert self.ramExpired.targetStockageTotalMemory == 2000
        assert self.ramExpired.targetStockageAvailableMemory == 100
        assert self.ramExpired.targetStockageUsagePercentage == 95.5
        assert self.ramExpired.targetComponentName == "new component"
        assert self.ramExpired.targetComponentType == "soundCard"
        assert self.ramExpired.targetSystemId == 8
        assert self.ramExpired.targetId == 43
        assert self.ramExpired.targetClassUuid == "new-target-uuid"
        assert self.ramExpired.targetClassName == "NewTarget"
        assert self.ramExpired.targetClassId == 11
        assert self.ramExpired.targetClassCode == 257
        assert self.ramExpired.description == "updated"

        assert self.ramExpired.update({"unknownKey": 1}) == False
        assert self.ramExpired.update("not_a_dict") == False
        assert self.ramExpired.update({"readOnly": True}) == True
        assert self.ramExpired.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramExpired.to_dict()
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
        assert data["checksum"] == self.ramExpired.checksum
        assert "checksum" not in self.ramExpired.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamExpired(readOnly=False)
        assert target.from_dict(self.ramExpired.to_dict()) == True
        assert target == self.ramExpired

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramExpired.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramExpired.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramExpired)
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
        assert self.ramExpired.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramExpired.uuid == "restored-uuid"
        assert self.ramExpired.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramExpired.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramExpired.checksum
        assert self.ramExpired.restore_identity({}) == False
        assert self.ramExpired.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramExpired.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramExpired.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramExpired.clone()
            assert clone.uuid != self.ramExpired.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramExpired.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamExpired = self.build_ramExpired(readOnly=True)
        assert lockedRamExpired.unlock() == True
        assert lockedRamExpired.instanceVersion == 2
        assert lockedRamExpired.unlock() == False
        assert lockedRamExpired.instanceVersion == 2
