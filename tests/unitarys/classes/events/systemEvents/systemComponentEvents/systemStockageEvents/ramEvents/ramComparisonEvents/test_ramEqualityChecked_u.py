"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramEqualityChecked import *

class Test_ramEqualityChecked_u(unittest.TestCase):
    """
        testing class of the RamEqualityChecked

            attribute:
                ramEqualityChecked: class to test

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
                check_equality
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_ramEqualityChecked(self, readOnly: bool = False):
        return RamEqualityChecked(
            id=1,
            isEqual=False,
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
            eventType="ramEqualityChecked",
            event="ram equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamEqualityChecked",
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
            self.ramEqualityChecked = self.build_ramEqualityChecked()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramEqualityChecked, RamEqualityChecked)
        assert isinstance(self.ramEqualityChecked, RamComparisonEvent)
        assert isinstance(self.ramEqualityChecked, RamEvent)
        assert isinstance(self.ramEqualityChecked, SystemStockageEqualityChecked)
        assert isinstance(self.ramEqualityChecked, SystemStockageComparisonEvent)
        assert isinstance(self.ramEqualityChecked, SystemStockageEvent)
        assert isinstance(self.ramEqualityChecked, FolderEqualityChecked)
        assert isinstance(self.ramEqualityChecked, FolderComparisonEvent)
        assert isinstance(self.ramEqualityChecked, FolderEvent)
        assert isinstance(self.ramEqualityChecked, SystemComponentEqualityChecked)
        assert isinstance(self.ramEqualityChecked, SystemComponentComparisonEvent)
        assert isinstance(self.ramEqualityChecked, SystemComponentEvent)
        assert isinstance(self.ramEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.ramEqualityChecked, ClassEvent)
        assert isinstance(self.ramEqualityChecked, Event)
        assert isinstance(self.ramEqualityChecked, MainClass)
        assert isinstance(self.ramEqualityChecked, Exception)

        assert self.ramEqualityChecked.id == 1
        assert self.ramEqualityChecked.isEqual == False
        assert self.ramEqualityChecked.comparedId == 50
        assert self.ramEqualityChecked.comparedClassUuid == "test-compared-uuid"
        assert self.ramEqualityChecked.comparedClassName == "TestCompared"
        assert self.ramEqualityChecked.comparedClassId == 14
        assert self.ramEqualityChecked.comparedClassCode == 320
        assert self.ramEqualityChecked.targetFolderPath == "data/disk"
        assert self.ramEqualityChecked.targetFolderName == "disk"
        assert self.ramEqualityChecked.targetFolderSize == 100
        assert self.ramEqualityChecked.targetFolderFileCount == 12
        assert self.ramEqualityChecked.targetStockageTotalMemory == 1000
        assert self.ramEqualityChecked.targetStockageAvailableMemory == 750
        assert self.ramEqualityChecked.targetStockageUsagePercentage == 25.0
        assert self.ramEqualityChecked.targetComponentName == "test component"
        assert self.ramEqualityChecked.targetComponentType == "graphicCard"
        assert self.ramEqualityChecked.targetSystemId == 7
        assert self.ramEqualityChecked.targetId == 42
        assert self.ramEqualityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.ramEqualityChecked.targetClassName == "TestTarget"
        assert self.ramEqualityChecked.targetClassId == 10
        assert self.ramEqualityChecked.targetClassCode == 256
        assert self.ramEqualityChecked.eventType == "ramEqualityChecked"
        assert self.ramEqualityChecked.event == "ram equality checked"
        assert self.ramEqualityChecked.classType == "RamEqualityChecked"
        assert self.ramEqualityChecked.className == "RamEqualityChecked"
        assert self.ramEqualityChecked.isConform == True

    def test_creation(self):
        defaultRamEqualityChecked = RamEqualityChecked()
        assert defaultRamEqualityChecked.id == 0
        assert defaultRamEqualityChecked.readOnly == True
        assert defaultRamEqualityChecked.isEqual == True
        assert defaultRamEqualityChecked.comparedId == 0
        assert defaultRamEqualityChecked.comparedClassUuid == ""
        assert defaultRamEqualityChecked.comparedClassName == ""
        assert defaultRamEqualityChecked.comparedClassId == 0
        assert defaultRamEqualityChecked.comparedClassCode == 0
        assert defaultRamEqualityChecked.targetFolderPath == ""
        assert defaultRamEqualityChecked.targetFolderName == ""
        assert defaultRamEqualityChecked.targetFolderSize == -1
        assert defaultRamEqualityChecked.targetFolderFileCount == -1
        assert defaultRamEqualityChecked.targetStockageTotalMemory == -1
        assert defaultRamEqualityChecked.targetStockageAvailableMemory == -1
        assert defaultRamEqualityChecked.targetStockageUsagePercentage == -1.0
        assert defaultRamEqualityChecked.targetComponentName == ""
        assert defaultRamEqualityChecked.targetComponentType == ""
        assert defaultRamEqualityChecked.targetSystemId == 0
        assert defaultRamEqualityChecked.targetId == 0
        assert defaultRamEqualityChecked.targetClassUuid == ""
        assert defaultRamEqualityChecked.targetClassName == ""
        assert defaultRamEqualityChecked.targetClassId == 0
        assert defaultRamEqualityChecked.targetClassCode == 0
        assert defaultRamEqualityChecked.eventType == "ramComparisonEvent"
        assert defaultRamEqualityChecked.event == "ram equality checked"
        assert defaultRamEqualityChecked.eventCode == 0
        assert defaultRamEqualityChecked.eventLevel == 0
        assert defaultRamEqualityChecked.classType == "RamEqualityChecked"
        assert defaultRamEqualityChecked.className == "RamEqualityChecked"
        assert defaultRamEqualityChecked.isConform == True

        with self.assertRaises(RamEqualityChecked):
            raise defaultRamEqualityChecked
        with self.assertRaises(RamComparisonEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(RamEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(SystemStockageEqualityChecked):
            raise defaultRamEqualityChecked
        with self.assertRaises(SystemStockageComparisonEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(FolderEqualityChecked):
            raise defaultRamEqualityChecked
        with self.assertRaises(FolderComparisonEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(FolderEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(SystemComponentEqualityChecked):
            raise defaultRamEqualityChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(ClassEvent):
            raise defaultRamEqualityChecked
        with self.assertRaises(Event):
            raise defaultRamEqualityChecked

        for attributeName, badValue in [
            ("isEqual", "bad_bool"),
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
                RamEqualityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramEqualityChecked.to_dict()
        createdRamEqualityChecked = RamEqualityChecked.__init_from_dict__(validDict)
        assert isinstance(createdRamEqualityChecked, RamEqualityChecked)
        assert createdRamEqualityChecked == self.ramEqualityChecked
        assert createdRamEqualityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamEqualityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamEqualityChecked = RamEqualityChecked.__init_from_json__(self.ramEqualityChecked.to_json())
        assert isinstance(createdRamEqualityChecked, RamEqualityChecked)
        assert createdRamEqualityChecked == self.ramEqualityChecked

        with self.assertRaises(TypeError):
            RamEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamEqualityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamEqualityChecked = RamEqualityChecked.__init_from_bytes__(self.ramEqualityChecked.to_bytes())
        assert isinstance(createdRamEqualityChecked, RamEqualityChecked)
        assert createdRamEqualityChecked == self.ramEqualityChecked

        with self.assertRaises(TypeError):
            RamEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamEqualityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isEqual", True, "bad_bool"),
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
            setattr(self.ramEqualityChecked, attributeName, newValue)
            assert getattr(self.ramEqualityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramEqualityChecked, attributeName, badValue)
            assert getattr(self.ramEqualityChecked, attributeName) == newValue

            self.ramEqualityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramEqualityChecked, attributeName, newValue)
            self.ramEqualityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramEqualityChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isEqual", "bad_bool"),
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
            value = getattr(self.ramEqualityChecked, attributeName)
            setattr(self.ramEqualityChecked, f"_{attributeName}", badValue)
            assert getattr(self.ramEqualityChecked, f"check_{attributeName}_conformity")() == False
            assert self.ramEqualityChecked.check_attributes_conformity() == False
            assert self.ramEqualityChecked.isConform == False
            assert str(self.ramEqualityChecked) == NOT_CONFORM_TEXT

            setattr(self.ramEqualityChecked, f"_{attributeName}", value)
            assert getattr(self.ramEqualityChecked, f"check_{attributeName}_conformity")() == True
            assert self.ramEqualityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramEqualityChecked.set_target_from_instance(source) == True
        assert self.ramEqualityChecked.targetId == 55
        assert self.ramEqualityChecked.targetClassUuid == source.uuid
        assert self.ramEqualityChecked.targetClassName == source.className
        assert self.ramEqualityChecked.targetClassId == 12
        assert self.ramEqualityChecked.targetClassCode == 0x120
        assert self.ramEqualityChecked.targetComponentName == source.componentName
        assert self.ramEqualityChecked.targetComponentType == source.componentType
        assert self.ramEqualityChecked.targetSystemId == source.systemId
        assert self.ramEqualityChecked.targetFolderPath == ""
        assert self.ramEqualityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramEqualityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramEqualityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramEqualityChecked.set_target_from_instance(badSource) == False
        assert self.ramEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.ramEqualityChecked.set_target_from_instance(source) == False

        self.ramEqualityChecked.lock()
        assert self.ramEqualityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramEqualityChecked.set_target_from_component(source) == True
        assert self.ramEqualityChecked.targetId == 55
        assert self.ramEqualityChecked.targetClassUuid == source.uuid
        assert self.ramEqualityChecked.targetClassName == source.className
        assert self.ramEqualityChecked.targetClassId == 12
        assert self.ramEqualityChecked.targetClassCode == 0x120
        assert self.ramEqualityChecked.targetComponentName == source.componentName
        assert self.ramEqualityChecked.targetComponentType == source.componentType
        assert self.ramEqualityChecked.targetSystemId == source.systemId
        assert self.ramEqualityChecked.targetFolderPath == ""
        assert self.ramEqualityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramEqualityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramEqualityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramEqualityChecked.set_target_from_component(badSource) == False
        assert self.ramEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.ramEqualityChecked.set_target_from_component(source) == False

        self.ramEqualityChecked.lock()
        assert self.ramEqualityChecked.set_target_from_component(self.build_source()) == False

    """compare methods tests"""
    def test_check_equality(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.ramEqualityChecked.check_equality(source, same) == True
        assert self.ramEqualityChecked.isEqual == True
        assert self.ramEqualityChecked.targetClassUuid == source.uuid
        assert self.ramEqualityChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.ramEqualityChecked.check_equality(source, other) == True
        assert self.ramEqualityChecked.isEqual == False
        assert self.ramEqualityChecked.comparedClassUuid == other.uuid

        assert self.ramEqualityChecked.check_equality(source, SystemStockage()) == False
        assert self.ramEqualityChecked.check_equality(SystemStockage(), source) == False

        other._componentName = 123
        assert self.ramEqualityChecked.check_equality(source, other) == False
        assert self.ramEqualityChecked.check_equality(other, source) == False

        self.ramEqualityChecked.lock()
        assert self.ramEqualityChecked.check_equality(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramEqualityChecked.update({
            "isEqual": True,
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
        assert self.ramEqualityChecked.isEqual == True
        assert self.ramEqualityChecked.comparedId == 51
        assert self.ramEqualityChecked.comparedClassUuid == "new-compared-uuid"
        assert self.ramEqualityChecked.comparedClassName == "NewCompared"
        assert self.ramEqualityChecked.comparedClassId == 15
        assert self.ramEqualityChecked.comparedClassCode == 321
        assert self.ramEqualityChecked.targetFolderPath == "data/new"
        assert self.ramEqualityChecked.targetFolderName == "new"
        assert self.ramEqualityChecked.targetFolderSize == 200
        assert self.ramEqualityChecked.targetFolderFileCount == 13
        assert self.ramEqualityChecked.targetStockageTotalMemory == 2000
        assert self.ramEqualityChecked.targetStockageAvailableMemory == 100
        assert self.ramEqualityChecked.targetStockageUsagePercentage == 95.5
        assert self.ramEqualityChecked.targetComponentName == "new component"
        assert self.ramEqualityChecked.targetComponentType == "soundCard"
        assert self.ramEqualityChecked.targetSystemId == 8
        assert self.ramEqualityChecked.targetId == 43
        assert self.ramEqualityChecked.targetClassUuid == "new-target-uuid"
        assert self.ramEqualityChecked.targetClassName == "NewTarget"
        assert self.ramEqualityChecked.targetClassId == 11
        assert self.ramEqualityChecked.targetClassCode == 257
        assert self.ramEqualityChecked.description == "updated"

        assert self.ramEqualityChecked.update({"unknownKey": 1}) == False
        assert self.ramEqualityChecked.update("not_a_dict") == False
        assert self.ramEqualityChecked.update({"readOnly": True}) == True
        assert self.ramEqualityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramEqualityChecked.to_dict()
        assert data["isEqual"] == False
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
        assert data["checksum"] == self.ramEqualityChecked.checksum
        assert "checksum" not in self.ramEqualityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamEqualityChecked(readOnly=False)
        assert target.from_dict(self.ramEqualityChecked.to_dict()) == True
        assert target == self.ramEqualityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramEqualityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramEqualityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramEqualityChecked)
        assert "isEqual: False" in text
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
        assert self.ramEqualityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramEqualityChecked.uuid == "restored-uuid"
        assert self.ramEqualityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramEqualityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramEqualityChecked.checksum
        assert self.ramEqualityChecked.restore_identity({}) == False
        assert self.ramEqualityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramEqualityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramEqualityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramEqualityChecked.clone()
            assert clone.uuid != self.ramEqualityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramEqualityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamEqualityChecked = self.build_ramEqualityChecked(readOnly=True)
        assert lockedRamEqualityChecked.unlock() == True
        assert lockedRamEqualityChecked.instanceVersion == 2
        assert lockedRamEqualityChecked.unlock() == False
        assert lockedRamEqualityChecked.instanceVersion == 2
