"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramInspected import *

class Test_ramInspected_u(unittest.TestCase):
    """
        testing class of the RamInspected

            attribute:
                ramInspected: class to test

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

    def build_ramInspected(self, readOnly: bool = False):
        return RamInspected(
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
            eventType="ramInspected",
            event="ram inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamInspected",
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
            self.ramInspected = self.build_ramInspected()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramInspected, RamInspected)
        assert isinstance(self.ramInspected, RamAccessEvent)
        assert isinstance(self.ramInspected, RamEvent)
        assert isinstance(self.ramInspected, SystemStockageInspected)
        assert isinstance(self.ramInspected, SystemStockageAccessEvent)
        assert isinstance(self.ramInspected, SystemStockageEvent)
        assert isinstance(self.ramInspected, FolderInspected)
        assert isinstance(self.ramInspected, FolderAccessEvent)
        assert isinstance(self.ramInspected, FolderEvent)
        assert isinstance(self.ramInspected, SystemComponentInspected)
        assert isinstance(self.ramInspected, SystemComponentAccessEvent)
        assert isinstance(self.ramInspected, SystemComponentEvent)
        assert isinstance(self.ramInspected, ClassAccessEvent)
        assert isinstance(self.ramInspected, ClassEvent)
        assert isinstance(self.ramInspected, Event)
        assert isinstance(self.ramInspected, MainClass)
        assert isinstance(self.ramInspected, Exception)

        assert self.ramInspected.id == 1
        assert self.ramInspected.accessorName == "test user"
        assert self.ramInspected.accessType == "read"
        assert self.ramInspected.targetFolderPath == "data/disk"
        assert self.ramInspected.targetFolderName == "disk"
        assert self.ramInspected.targetFolderSize == 100
        assert self.ramInspected.targetFolderFileCount == 12
        assert self.ramInspected.targetStockageTotalMemory == 1000
        assert self.ramInspected.targetStockageAvailableMemory == 750
        assert self.ramInspected.targetStockageUsagePercentage == 25.0
        assert self.ramInspected.targetComponentName == "test component"
        assert self.ramInspected.targetComponentType == "graphicCard"
        assert self.ramInspected.targetSystemId == 7
        assert self.ramInspected.targetId == 42
        assert self.ramInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.ramInspected.targetClassName == "TestTarget"
        assert self.ramInspected.targetClassId == 10
        assert self.ramInspected.targetClassCode == 256
        assert self.ramInspected.eventType == "ramInspected"
        assert self.ramInspected.event == "ram inspected"
        assert self.ramInspected.classType == "RamInspected"
        assert self.ramInspected.className == "RamInspected"
        assert self.ramInspected.isConform == True

    def test_creation(self):
        defaultRamInspected = RamInspected()
        assert defaultRamInspected.id == 0
        assert defaultRamInspected.readOnly == True
        assert defaultRamInspected.accessorName == ""
        assert defaultRamInspected.accessType == "inspect"
        assert defaultRamInspected.targetFolderPath == ""
        assert defaultRamInspected.targetFolderName == ""
        assert defaultRamInspected.targetFolderSize == -1
        assert defaultRamInspected.targetFolderFileCount == -1
        assert defaultRamInspected.targetStockageTotalMemory == -1
        assert defaultRamInspected.targetStockageAvailableMemory == -1
        assert defaultRamInspected.targetStockageUsagePercentage == -1.0
        assert defaultRamInspected.targetComponentName == ""
        assert defaultRamInspected.targetComponentType == ""
        assert defaultRamInspected.targetSystemId == 0
        assert defaultRamInspected.targetId == 0
        assert defaultRamInspected.targetClassUuid == ""
        assert defaultRamInspected.targetClassName == ""
        assert defaultRamInspected.targetClassId == 0
        assert defaultRamInspected.targetClassCode == 0
        assert defaultRamInspected.eventType == "ramAccessEvent"
        assert defaultRamInspected.event == "ram inspected"
        assert defaultRamInspected.eventCode == 0
        assert defaultRamInspected.eventLevel == 0
        assert defaultRamInspected.classType == "RamInspected"
        assert defaultRamInspected.className == "RamInspected"
        assert defaultRamInspected.isConform == True

        with self.assertRaises(RamInspected):
            raise defaultRamInspected
        with self.assertRaises(RamAccessEvent):
            raise defaultRamInspected
        with self.assertRaises(RamEvent):
            raise defaultRamInspected
        with self.assertRaises(SystemStockageInspected):
            raise defaultRamInspected
        with self.assertRaises(SystemStockageAccessEvent):
            raise defaultRamInspected
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamInspected
        with self.assertRaises(FolderInspected):
            raise defaultRamInspected
        with self.assertRaises(FolderAccessEvent):
            raise defaultRamInspected
        with self.assertRaises(FolderEvent):
            raise defaultRamInspected
        with self.assertRaises(SystemComponentInspected):
            raise defaultRamInspected
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultRamInspected
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamInspected
        with self.assertRaises(ClassAccessEvent):
            raise defaultRamInspected
        with self.assertRaises(ClassEvent):
            raise defaultRamInspected
        with self.assertRaises(Event):
            raise defaultRamInspected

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
                RamInspected(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramInspected.to_dict()
        createdRamInspected = RamInspected.__init_from_dict__(validDict)
        assert isinstance(createdRamInspected, RamInspected)
        assert createdRamInspected == self.ramInspected
        assert createdRamInspected.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamInspected.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamInspected = RamInspected.__init_from_json__(self.ramInspected.to_json())
        assert isinstance(createdRamInspected, RamInspected)
        assert createdRamInspected == self.ramInspected

        with self.assertRaises(TypeError):
            RamInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamInspected.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamInspected = RamInspected.__init_from_bytes__(self.ramInspected.to_bytes())
        assert isinstance(createdRamInspected, RamInspected)
        assert createdRamInspected == self.ramInspected

        with self.assertRaises(TypeError):
            RamInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamInspected.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramInspected, attributeName, newValue)
            assert getattr(self.ramInspected, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramInspected, attributeName, badValue)
            assert getattr(self.ramInspected, attributeName) == newValue

            self.ramInspected.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramInspected, attributeName, newValue)
            self.ramInspected.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramInspected.check_attributes_conformity() == True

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
            value = getattr(self.ramInspected, attributeName)
            setattr(self.ramInspected, f"_{attributeName}", badValue)
            assert getattr(self.ramInspected, f"check_{attributeName}_conformity")() == False
            assert self.ramInspected.check_attributes_conformity() == False
            assert self.ramInspected.isConform == False
            assert str(self.ramInspected) == NOT_CONFORM_TEXT

            setattr(self.ramInspected, f"_{attributeName}", value)
            assert getattr(self.ramInspected, f"check_{attributeName}_conformity")() == True
            assert self.ramInspected.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramInspected.set_target_from_instance(source) == True
        assert self.ramInspected.targetId == 55
        assert self.ramInspected.targetClassUuid == source.uuid
        assert self.ramInspected.targetClassName == source.className
        assert self.ramInspected.targetClassId == 12
        assert self.ramInspected.targetClassCode == 0x120
        assert self.ramInspected.targetComponentName == source.componentName
        assert self.ramInspected.targetComponentType == source.componentType
        assert self.ramInspected.targetSystemId == source.systemId
        assert self.ramInspected.targetFolderPath == ""
        assert self.ramInspected.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInspected.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInspected.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramInspected.set_target_from_instance(badSource) == False
        assert self.ramInspected.targetId == 55

        source._componentName = 123
        assert self.ramInspected.set_target_from_instance(source) == False

        self.ramInspected.lock()
        assert self.ramInspected.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramInspected.set_target_from_component(source) == True
        assert self.ramInspected.targetId == 55
        assert self.ramInspected.targetClassUuid == source.uuid
        assert self.ramInspected.targetClassName == source.className
        assert self.ramInspected.targetClassId == 12
        assert self.ramInspected.targetClassCode == 0x120
        assert self.ramInspected.targetComponentName == source.componentName
        assert self.ramInspected.targetComponentType == source.componentType
        assert self.ramInspected.targetSystemId == source.systemId
        assert self.ramInspected.targetFolderPath == ""
        assert self.ramInspected.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramInspected.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramInspected.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramInspected.set_target_from_component(badSource) == False
        assert self.ramInspected.targetId == 55

        source._componentName = 123
        assert self.ramInspected.set_target_from_component(source) == False

        self.ramInspected.lock()
        assert self.ramInspected.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramInspected.update({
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
        assert self.ramInspected.accessorName == "new user"
        assert self.ramInspected.accessType == "write"
        assert self.ramInspected.targetFolderPath == "data/new"
        assert self.ramInspected.targetFolderName == "new"
        assert self.ramInspected.targetFolderSize == 200
        assert self.ramInspected.targetFolderFileCount == 13
        assert self.ramInspected.targetStockageTotalMemory == 2000
        assert self.ramInspected.targetStockageAvailableMemory == 100
        assert self.ramInspected.targetStockageUsagePercentage == 95.5
        assert self.ramInspected.targetComponentName == "new component"
        assert self.ramInspected.targetComponentType == "soundCard"
        assert self.ramInspected.targetSystemId == 8
        assert self.ramInspected.targetId == 43
        assert self.ramInspected.targetClassUuid == "new-target-uuid"
        assert self.ramInspected.targetClassName == "NewTarget"
        assert self.ramInspected.targetClassId == 11
        assert self.ramInspected.targetClassCode == 257
        assert self.ramInspected.description == "updated"

        assert self.ramInspected.update({"unknownKey": 1}) == False
        assert self.ramInspected.update("not_a_dict") == False
        assert self.ramInspected.update({"readOnly": True}) == True
        assert self.ramInspected.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramInspected.to_dict()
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
        assert data["checksum"] == self.ramInspected.checksum
        assert "checksum" not in self.ramInspected.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamInspected(readOnly=False)
        assert target.from_dict(self.ramInspected.to_dict()) == True
        assert target == self.ramInspected

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramInspected.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramInspected.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramInspected)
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
        assert self.ramInspected.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramInspected.uuid == "restored-uuid"
        assert self.ramInspected.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramInspected.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramInspected.checksum
        assert self.ramInspected.restore_identity({}) == False
        assert self.ramInspected.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramInspected.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramInspected.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramInspected.clone()
            assert clone.uuid != self.ramInspected.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramInspected.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamInspected = self.build_ramInspected(readOnly=True)
        assert lockedRamInspected.unlock() == True
        assert lockedRamInspected.instanceVersion == 2
        assert lockedRamInspected.unlock() == False
        assert lockedRamInspected.instanceVersion == 2
