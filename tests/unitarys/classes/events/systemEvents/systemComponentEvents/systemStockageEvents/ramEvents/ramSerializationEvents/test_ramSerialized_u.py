"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerialized import *

class Test_ramSerialized_u(unittest.TestCase):
    """
        testing class of the RamSerialized

            attribute:
                ramSerialized: class to test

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

    def build_ramSerialized(self, readOnly: bool = False):
        return RamSerialized(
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
            eventType="ramSerialized",
            event="ram serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSerialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSerialized",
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
            self.ramSerialized = self.build_ramSerialized()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramSerialized, RamSerialized)
        assert isinstance(self.ramSerialized, RamSerializationEvent)
        assert isinstance(self.ramSerialized, RamEvent)
        assert isinstance(self.ramSerialized, SystemStockageSerialized)
        assert isinstance(self.ramSerialized, SystemStockageSerializationEvent)
        assert isinstance(self.ramSerialized, SystemStockageEvent)
        assert isinstance(self.ramSerialized, FolderSerialized)
        assert isinstance(self.ramSerialized, FolderSerializationEvent)
        assert isinstance(self.ramSerialized, FolderEvent)
        assert isinstance(self.ramSerialized, SystemComponentSerialized)
        assert isinstance(self.ramSerialized, SystemComponentSerializationEvent)
        assert isinstance(self.ramSerialized, SystemComponentEvent)
        assert isinstance(self.ramSerialized, ClassSerializationEvent)
        assert isinstance(self.ramSerialized, ClassEvent)
        assert isinstance(self.ramSerialized, Event)
        assert isinstance(self.ramSerialized, MainClass)
        assert isinstance(self.ramSerialized, Exception)

        assert self.ramSerialized.id == 1
        assert self.ramSerialized.serializationFormat == "json"
        assert self.ramSerialized.targetFolderPath == "data/disk"
        assert self.ramSerialized.targetFolderName == "disk"
        assert self.ramSerialized.targetFolderSize == 100
        assert self.ramSerialized.targetFolderFileCount == 12
        assert self.ramSerialized.targetStockageTotalMemory == 1000
        assert self.ramSerialized.targetStockageAvailableMemory == 750
        assert self.ramSerialized.targetStockageUsagePercentage == 25.0
        assert self.ramSerialized.targetComponentName == "test component"
        assert self.ramSerialized.targetComponentType == "graphicCard"
        assert self.ramSerialized.targetSystemId == 7
        assert self.ramSerialized.targetId == 42
        assert self.ramSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.ramSerialized.targetClassName == "TestTarget"
        assert self.ramSerialized.targetClassId == 10
        assert self.ramSerialized.targetClassCode == 256
        assert self.ramSerialized.eventType == "ramSerialized"
        assert self.ramSerialized.event == "ram serialized"
        assert self.ramSerialized.classType == "RamSerialized"
        assert self.ramSerialized.className == "RamSerialized"
        assert self.ramSerialized.isConform == True

    def test_creation(self):
        defaultRamSerialized = RamSerialized()
        assert defaultRamSerialized.id == 0
        assert defaultRamSerialized.readOnly == True
        assert defaultRamSerialized.serializationFormat == "json"
        assert defaultRamSerialized.targetFolderPath == ""
        assert defaultRamSerialized.targetFolderName == ""
        assert defaultRamSerialized.targetFolderSize == -1
        assert defaultRamSerialized.targetFolderFileCount == -1
        assert defaultRamSerialized.targetStockageTotalMemory == -1
        assert defaultRamSerialized.targetStockageAvailableMemory == -1
        assert defaultRamSerialized.targetStockageUsagePercentage == -1.0
        assert defaultRamSerialized.targetComponentName == ""
        assert defaultRamSerialized.targetComponentType == ""
        assert defaultRamSerialized.targetSystemId == 0
        assert defaultRamSerialized.targetId == 0
        assert defaultRamSerialized.targetClassUuid == ""
        assert defaultRamSerialized.targetClassName == ""
        assert defaultRamSerialized.targetClassId == 0
        assert defaultRamSerialized.targetClassCode == 0
        assert defaultRamSerialized.eventType == "ramSerializationEvent"
        assert defaultRamSerialized.event == "ram serialized"
        assert defaultRamSerialized.eventCode == 0
        assert defaultRamSerialized.eventLevel == 0
        assert defaultRamSerialized.classType == "RamSerialized"
        assert defaultRamSerialized.className == "RamSerialized"
        assert defaultRamSerialized.isConform == True

        with self.assertRaises(RamSerialized):
            raise defaultRamSerialized
        with self.assertRaises(RamSerializationEvent):
            raise defaultRamSerialized
        with self.assertRaises(RamEvent):
            raise defaultRamSerialized
        with self.assertRaises(SystemStockageSerialized):
            raise defaultRamSerialized
        with self.assertRaises(SystemStockageSerializationEvent):
            raise defaultRamSerialized
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamSerialized
        with self.assertRaises(FolderSerialized):
            raise defaultRamSerialized
        with self.assertRaises(FolderSerializationEvent):
            raise defaultRamSerialized
        with self.assertRaises(FolderEvent):
            raise defaultRamSerialized
        with self.assertRaises(SystemComponentSerialized):
            raise defaultRamSerialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultRamSerialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultRamSerialized
        with self.assertRaises(ClassEvent):
            raise defaultRamSerialized
        with self.assertRaises(Event):
            raise defaultRamSerialized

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
                RamSerialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramSerialized.to_dict()
        createdRamSerialized = RamSerialized.__init_from_dict__(validDict)
        assert isinstance(createdRamSerialized, RamSerialized)
        assert createdRamSerialized == self.ramSerialized
        assert createdRamSerialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamSerialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamSerialized = RamSerialized.__init_from_json__(self.ramSerialized.to_json())
        assert isinstance(createdRamSerialized, RamSerialized)
        assert createdRamSerialized == self.ramSerialized

        with self.assertRaises(TypeError):
            RamSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamSerialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamSerialized = RamSerialized.__init_from_bytes__(self.ramSerialized.to_bytes())
        assert isinstance(createdRamSerialized, RamSerialized)
        assert createdRamSerialized == self.ramSerialized

        with self.assertRaises(TypeError):
            RamSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamSerialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramSerialized, attributeName, newValue)
            assert getattr(self.ramSerialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramSerialized, attributeName, badValue)
            assert getattr(self.ramSerialized, attributeName) == newValue

            self.ramSerialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramSerialized, attributeName, newValue)
            self.ramSerialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramSerialized.check_attributes_conformity() == True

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
            value = getattr(self.ramSerialized, attributeName)
            setattr(self.ramSerialized, f"_{attributeName}", badValue)
            assert getattr(self.ramSerialized, f"check_{attributeName}_conformity")() == False
            assert self.ramSerialized.check_attributes_conformity() == False
            assert self.ramSerialized.isConform == False
            assert str(self.ramSerialized) == NOT_CONFORM_TEXT

            setattr(self.ramSerialized, f"_{attributeName}", value)
            assert getattr(self.ramSerialized, f"check_{attributeName}_conformity")() == True
            assert self.ramSerialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramSerialized.set_target_from_instance(source) == True
        assert self.ramSerialized.targetId == 55
        assert self.ramSerialized.targetClassUuid == source.uuid
        assert self.ramSerialized.targetClassName == source.className
        assert self.ramSerialized.targetClassId == 12
        assert self.ramSerialized.targetClassCode == 0x120
        assert self.ramSerialized.targetComponentName == source.componentName
        assert self.ramSerialized.targetComponentType == source.componentType
        assert self.ramSerialized.targetSystemId == source.systemId
        assert self.ramSerialized.targetFolderPath == ""
        assert self.ramSerialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSerialized.set_target_from_instance(badSource) == False
        assert self.ramSerialized.targetId == 55

        source._componentName = 123
        assert self.ramSerialized.set_target_from_instance(source) == False

        self.ramSerialized.lock()
        assert self.ramSerialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramSerialized.set_target_from_component(source) == True
        assert self.ramSerialized.targetId == 55
        assert self.ramSerialized.targetClassUuid == source.uuid
        assert self.ramSerialized.targetClassName == source.className
        assert self.ramSerialized.targetClassId == 12
        assert self.ramSerialized.targetClassCode == 0x120
        assert self.ramSerialized.targetComponentName == source.componentName
        assert self.ramSerialized.targetComponentType == source.componentType
        assert self.ramSerialized.targetSystemId == source.systemId
        assert self.ramSerialized.targetFolderPath == ""
        assert self.ramSerialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSerialized.set_target_from_component(badSource) == False
        assert self.ramSerialized.targetId == 55

        source._componentName = 123
        assert self.ramSerialized.set_target_from_component(source) == False

        self.ramSerialized.lock()
        assert self.ramSerialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramSerialized.update({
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
        assert self.ramSerialized.serializationFormat == "bytes"
        assert self.ramSerialized.targetFolderPath == "data/new"
        assert self.ramSerialized.targetFolderName == "new"
        assert self.ramSerialized.targetFolderSize == 200
        assert self.ramSerialized.targetFolderFileCount == 13
        assert self.ramSerialized.targetStockageTotalMemory == 2000
        assert self.ramSerialized.targetStockageAvailableMemory == 100
        assert self.ramSerialized.targetStockageUsagePercentage == 95.5
        assert self.ramSerialized.targetComponentName == "new component"
        assert self.ramSerialized.targetComponentType == "soundCard"
        assert self.ramSerialized.targetSystemId == 8
        assert self.ramSerialized.targetId == 43
        assert self.ramSerialized.targetClassUuid == "new-target-uuid"
        assert self.ramSerialized.targetClassName == "NewTarget"
        assert self.ramSerialized.targetClassId == 11
        assert self.ramSerialized.targetClassCode == 257
        assert self.ramSerialized.description == "updated"

        assert self.ramSerialized.update({"unknownKey": 1}) == False
        assert self.ramSerialized.update("not_a_dict") == False
        assert self.ramSerialized.update({"readOnly": True}) == True
        assert self.ramSerialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramSerialized.to_dict()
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
        assert data["checksum"] == self.ramSerialized.checksum
        assert "checksum" not in self.ramSerialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamSerialized(readOnly=False)
        assert target.from_dict(self.ramSerialized.to_dict()) == True
        assert target == self.ramSerialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramSerialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramSerialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramSerialized)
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
        assert self.ramSerialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramSerialized.uuid == "restored-uuid"
        assert self.ramSerialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramSerialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramSerialized.checksum
        assert self.ramSerialized.restore_identity({}) == False
        assert self.ramSerialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramSerialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramSerialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramSerialized.clone()
            assert clone.uuid != self.ramSerialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramSerialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamSerialized = self.build_ramSerialized(readOnly=True)
        assert lockedRamSerialized.unlock() == True
        assert lockedRamSerialized.instanceVersion == 2
        assert lockedRamSerialized.unlock() == False
        assert lockedRamSerialized.instanceVersion == 2
