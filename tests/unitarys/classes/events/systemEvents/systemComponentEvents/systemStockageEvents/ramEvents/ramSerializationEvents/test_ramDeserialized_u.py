"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramDeserialized import *

class Test_ramDeserialized_u(unittest.TestCase):
    """
        testing class of the RamDeserialized

            attribute:
                ramDeserialized: class to test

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

    def build_ramDeserialized(self, readOnly: bool = False):
        return RamDeserialized(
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
            eventType="ramDeserialized",
            event="ram deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamDeserialized",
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
            self.ramDeserialized = self.build_ramDeserialized()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramDeserialized, RamDeserialized)
        assert isinstance(self.ramDeserialized, RamSerializationEvent)
        assert isinstance(self.ramDeserialized, RamEvent)
        assert isinstance(self.ramDeserialized, SystemStockageDeserialized)
        assert isinstance(self.ramDeserialized, SystemStockageSerializationEvent)
        assert isinstance(self.ramDeserialized, SystemStockageEvent)
        assert isinstance(self.ramDeserialized, FolderDeserialized)
        assert isinstance(self.ramDeserialized, FolderSerializationEvent)
        assert isinstance(self.ramDeserialized, FolderEvent)
        assert isinstance(self.ramDeserialized, SystemComponentDeserialized)
        assert isinstance(self.ramDeserialized, SystemComponentSerializationEvent)
        assert isinstance(self.ramDeserialized, SystemComponentEvent)
        assert isinstance(self.ramDeserialized, ClassSerializationEvent)
        assert isinstance(self.ramDeserialized, ClassEvent)
        assert isinstance(self.ramDeserialized, Event)
        assert isinstance(self.ramDeserialized, MainClass)
        assert isinstance(self.ramDeserialized, Exception)

        assert self.ramDeserialized.id == 1
        assert self.ramDeserialized.serializationFormat == "json"
        assert self.ramDeserialized.targetFolderPath == "data/disk"
        assert self.ramDeserialized.targetFolderName == "disk"
        assert self.ramDeserialized.targetFolderSize == 100
        assert self.ramDeserialized.targetFolderFileCount == 12
        assert self.ramDeserialized.targetStockageTotalMemory == 1000
        assert self.ramDeserialized.targetStockageAvailableMemory == 750
        assert self.ramDeserialized.targetStockageUsagePercentage == 25.0
        assert self.ramDeserialized.targetComponentName == "test component"
        assert self.ramDeserialized.targetComponentType == "graphicCard"
        assert self.ramDeserialized.targetSystemId == 7
        assert self.ramDeserialized.targetId == 42
        assert self.ramDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.ramDeserialized.targetClassName == "TestTarget"
        assert self.ramDeserialized.targetClassId == 10
        assert self.ramDeserialized.targetClassCode == 256
        assert self.ramDeserialized.eventType == "ramDeserialized"
        assert self.ramDeserialized.event == "ram deserialized"
        assert self.ramDeserialized.classType == "RamDeserialized"
        assert self.ramDeserialized.className == "RamDeserialized"
        assert self.ramDeserialized.isConform == True

    def test_creation(self):
        defaultRamDeserialized = RamDeserialized()
        assert defaultRamDeserialized.id == 0
        assert defaultRamDeserialized.readOnly == True
        assert defaultRamDeserialized.serializationFormat == "json"
        assert defaultRamDeserialized.targetFolderPath == ""
        assert defaultRamDeserialized.targetFolderName == ""
        assert defaultRamDeserialized.targetFolderSize == -1
        assert defaultRamDeserialized.targetFolderFileCount == -1
        assert defaultRamDeserialized.targetStockageTotalMemory == -1
        assert defaultRamDeserialized.targetStockageAvailableMemory == -1
        assert defaultRamDeserialized.targetStockageUsagePercentage == -1.0
        assert defaultRamDeserialized.targetComponentName == ""
        assert defaultRamDeserialized.targetComponentType == ""
        assert defaultRamDeserialized.targetSystemId == 0
        assert defaultRamDeserialized.targetId == 0
        assert defaultRamDeserialized.targetClassUuid == ""
        assert defaultRamDeserialized.targetClassName == ""
        assert defaultRamDeserialized.targetClassId == 0
        assert defaultRamDeserialized.targetClassCode == 0
        assert defaultRamDeserialized.eventType == "ramSerializationEvent"
        assert defaultRamDeserialized.event == "ram deserialized"
        assert defaultRamDeserialized.eventCode == 0
        assert defaultRamDeserialized.eventLevel == 0
        assert defaultRamDeserialized.classType == "RamDeserialized"
        assert defaultRamDeserialized.className == "RamDeserialized"
        assert defaultRamDeserialized.isConform == True

        with self.assertRaises(RamDeserialized):
            raise defaultRamDeserialized
        with self.assertRaises(RamSerializationEvent):
            raise defaultRamDeserialized
        with self.assertRaises(RamEvent):
            raise defaultRamDeserialized
        with self.assertRaises(SystemStockageDeserialized):
            raise defaultRamDeserialized
        with self.assertRaises(SystemStockageSerializationEvent):
            raise defaultRamDeserialized
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamDeserialized
        with self.assertRaises(FolderDeserialized):
            raise defaultRamDeserialized
        with self.assertRaises(FolderSerializationEvent):
            raise defaultRamDeserialized
        with self.assertRaises(FolderEvent):
            raise defaultRamDeserialized
        with self.assertRaises(SystemComponentDeserialized):
            raise defaultRamDeserialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultRamDeserialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultRamDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultRamDeserialized
        with self.assertRaises(Event):
            raise defaultRamDeserialized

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
                RamDeserialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramDeserialized.to_dict()
        createdRamDeserialized = RamDeserialized.__init_from_dict__(validDict)
        assert isinstance(createdRamDeserialized, RamDeserialized)
        assert createdRamDeserialized == self.ramDeserialized
        assert createdRamDeserialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamDeserialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamDeserialized = RamDeserialized.__init_from_json__(self.ramDeserialized.to_json())
        assert isinstance(createdRamDeserialized, RamDeserialized)
        assert createdRamDeserialized == self.ramDeserialized

        with self.assertRaises(TypeError):
            RamDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamDeserialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamDeserialized = RamDeserialized.__init_from_bytes__(self.ramDeserialized.to_bytes())
        assert isinstance(createdRamDeserialized, RamDeserialized)
        assert createdRamDeserialized == self.ramDeserialized

        with self.assertRaises(TypeError):
            RamDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamDeserialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramDeserialized, attributeName, newValue)
            assert getattr(self.ramDeserialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramDeserialized, attributeName, badValue)
            assert getattr(self.ramDeserialized, attributeName) == newValue

            self.ramDeserialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramDeserialized, attributeName, newValue)
            self.ramDeserialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramDeserialized.check_attributes_conformity() == True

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
            value = getattr(self.ramDeserialized, attributeName)
            setattr(self.ramDeserialized, f"_{attributeName}", badValue)
            assert getattr(self.ramDeserialized, f"check_{attributeName}_conformity")() == False
            assert self.ramDeserialized.check_attributes_conformity() == False
            assert self.ramDeserialized.isConform == False
            assert str(self.ramDeserialized) == NOT_CONFORM_TEXT

            setattr(self.ramDeserialized, f"_{attributeName}", value)
            assert getattr(self.ramDeserialized, f"check_{attributeName}_conformity")() == True
            assert self.ramDeserialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramDeserialized.set_target_from_instance(source) == True
        assert self.ramDeserialized.targetId == 55
        assert self.ramDeserialized.targetClassUuid == source.uuid
        assert self.ramDeserialized.targetClassName == source.className
        assert self.ramDeserialized.targetClassId == 12
        assert self.ramDeserialized.targetClassCode == 0x120
        assert self.ramDeserialized.targetComponentName == source.componentName
        assert self.ramDeserialized.targetComponentType == source.componentType
        assert self.ramDeserialized.targetSystemId == source.systemId
        assert self.ramDeserialized.targetFolderPath == ""
        assert self.ramDeserialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramDeserialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramDeserialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramDeserialized.set_target_from_instance(badSource) == False
        assert self.ramDeserialized.targetId == 55

        source._componentName = 123
        assert self.ramDeserialized.set_target_from_instance(source) == False

        self.ramDeserialized.lock()
        assert self.ramDeserialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramDeserialized.set_target_from_component(source) == True
        assert self.ramDeserialized.targetId == 55
        assert self.ramDeserialized.targetClassUuid == source.uuid
        assert self.ramDeserialized.targetClassName == source.className
        assert self.ramDeserialized.targetClassId == 12
        assert self.ramDeserialized.targetClassCode == 0x120
        assert self.ramDeserialized.targetComponentName == source.componentName
        assert self.ramDeserialized.targetComponentType == source.componentType
        assert self.ramDeserialized.targetSystemId == source.systemId
        assert self.ramDeserialized.targetFolderPath == ""
        assert self.ramDeserialized.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramDeserialized.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramDeserialized.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramDeserialized.set_target_from_component(badSource) == False
        assert self.ramDeserialized.targetId == 55

        source._componentName = 123
        assert self.ramDeserialized.set_target_from_component(source) == False

        self.ramDeserialized.lock()
        assert self.ramDeserialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramDeserialized.update({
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
        assert self.ramDeserialized.serializationFormat == "bytes"
        assert self.ramDeserialized.targetFolderPath == "data/new"
        assert self.ramDeserialized.targetFolderName == "new"
        assert self.ramDeserialized.targetFolderSize == 200
        assert self.ramDeserialized.targetFolderFileCount == 13
        assert self.ramDeserialized.targetStockageTotalMemory == 2000
        assert self.ramDeserialized.targetStockageAvailableMemory == 100
        assert self.ramDeserialized.targetStockageUsagePercentage == 95.5
        assert self.ramDeserialized.targetComponentName == "new component"
        assert self.ramDeserialized.targetComponentType == "soundCard"
        assert self.ramDeserialized.targetSystemId == 8
        assert self.ramDeserialized.targetId == 43
        assert self.ramDeserialized.targetClassUuid == "new-target-uuid"
        assert self.ramDeserialized.targetClassName == "NewTarget"
        assert self.ramDeserialized.targetClassId == 11
        assert self.ramDeserialized.targetClassCode == 257
        assert self.ramDeserialized.description == "updated"

        assert self.ramDeserialized.update({"unknownKey": 1}) == False
        assert self.ramDeserialized.update("not_a_dict") == False
        assert self.ramDeserialized.update({"readOnly": True}) == True
        assert self.ramDeserialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramDeserialized.to_dict()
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
        assert data["checksum"] == self.ramDeserialized.checksum
        assert "checksum" not in self.ramDeserialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamDeserialized(readOnly=False)
        assert target.from_dict(self.ramDeserialized.to_dict()) == True
        assert target == self.ramDeserialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramDeserialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramDeserialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramDeserialized)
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
        assert self.ramDeserialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramDeserialized.uuid == "restored-uuid"
        assert self.ramDeserialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramDeserialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramDeserialized.checksum
        assert self.ramDeserialized.restore_identity({}) == False
        assert self.ramDeserialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramDeserialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramDeserialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramDeserialized.clone()
            assert clone.uuid != self.ramDeserialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramDeserialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamDeserialized = self.build_ramDeserialized(readOnly=True)
        assert lockedRamDeserialized.unlock() == True
        assert lockedRamDeserialized.instanceVersion == 2
        assert lockedRamDeserialized.unlock() == False
        assert lockedRamDeserialized.instanceVersion == 2
