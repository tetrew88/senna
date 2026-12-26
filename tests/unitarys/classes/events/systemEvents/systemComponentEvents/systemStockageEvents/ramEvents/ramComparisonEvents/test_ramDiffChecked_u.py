"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramDiffChecked import *

class Test_ramDiffChecked_u(unittest.TestCase):
    """
        testing class of the RamDiffChecked

            attribute:
                ramDiffChecked: class to test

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
                compare_instances
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_ramDiffChecked(self, readOnly: bool = False):
        return RamDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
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
            eventType="ramDiffChecked",
            event="ram diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamDiffChecked",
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
            self.ramDiffChecked = self.build_ramDiffChecked()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramDiffChecked, RamDiffChecked)
        assert isinstance(self.ramDiffChecked, RamComparisonEvent)
        assert isinstance(self.ramDiffChecked, RamEvent)
        assert isinstance(self.ramDiffChecked, SystemStockageDiffChecked)
        assert isinstance(self.ramDiffChecked, SystemStockageComparisonEvent)
        assert isinstance(self.ramDiffChecked, SystemStockageEvent)
        assert isinstance(self.ramDiffChecked, FolderDiffChecked)
        assert isinstance(self.ramDiffChecked, FolderComparisonEvent)
        assert isinstance(self.ramDiffChecked, FolderEvent)
        assert isinstance(self.ramDiffChecked, SystemComponentDiffChecked)
        assert isinstance(self.ramDiffChecked, SystemComponentComparisonEvent)
        assert isinstance(self.ramDiffChecked, SystemComponentEvent)
        assert isinstance(self.ramDiffChecked, ClassComparisonEvent)
        assert isinstance(self.ramDiffChecked, ClassEvent)
        assert isinstance(self.ramDiffChecked, Event)
        assert isinstance(self.ramDiffChecked, MainClass)
        assert isinstance(self.ramDiffChecked, Exception)

        assert self.ramDiffChecked.id == 1
        assert self.ramDiffChecked.differences == {"description": {"old": "a", "new": "b"}}
        assert self.ramDiffChecked.isEqual == False
        assert self.ramDiffChecked.comparedId == 50
        assert self.ramDiffChecked.comparedClassUuid == "test-compared-uuid"
        assert self.ramDiffChecked.comparedClassName == "TestCompared"
        assert self.ramDiffChecked.comparedClassId == 14
        assert self.ramDiffChecked.comparedClassCode == 320
        assert self.ramDiffChecked.targetFolderPath == "data/disk"
        assert self.ramDiffChecked.targetFolderName == "disk"
        assert self.ramDiffChecked.targetFolderSize == 100
        assert self.ramDiffChecked.targetFolderFileCount == 12
        assert self.ramDiffChecked.targetStockageTotalMemory == 1000
        assert self.ramDiffChecked.targetStockageAvailableMemory == 750
        assert self.ramDiffChecked.targetStockageUsagePercentage == 25.0
        assert self.ramDiffChecked.targetComponentName == "test component"
        assert self.ramDiffChecked.targetComponentType == "graphicCard"
        assert self.ramDiffChecked.targetSystemId == 7
        assert self.ramDiffChecked.targetId == 42
        assert self.ramDiffChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.ramDiffChecked.targetClassName == "TestTarget"
        assert self.ramDiffChecked.targetClassId == 10
        assert self.ramDiffChecked.targetClassCode == 256
        assert self.ramDiffChecked.eventType == "ramDiffChecked"
        assert self.ramDiffChecked.event == "ram diff checked"
        assert self.ramDiffChecked.classType == "RamDiffChecked"
        assert self.ramDiffChecked.className == "RamDiffChecked"
        assert self.ramDiffChecked.isConform == True

    def test_creation(self):
        defaultRamDiffChecked = RamDiffChecked()
        assert defaultRamDiffChecked.id == 0
        assert defaultRamDiffChecked.readOnly == True
        assert defaultRamDiffChecked.differences == {}
        assert defaultRamDiffChecked.isEqual == True
        assert defaultRamDiffChecked.comparedId == 0
        assert defaultRamDiffChecked.comparedClassUuid == ""
        assert defaultRamDiffChecked.comparedClassName == ""
        assert defaultRamDiffChecked.comparedClassId == 0
        assert defaultRamDiffChecked.comparedClassCode == 0
        assert defaultRamDiffChecked.targetFolderPath == ""
        assert defaultRamDiffChecked.targetFolderName == ""
        assert defaultRamDiffChecked.targetFolderSize == -1
        assert defaultRamDiffChecked.targetFolderFileCount == -1
        assert defaultRamDiffChecked.targetStockageTotalMemory == -1
        assert defaultRamDiffChecked.targetStockageAvailableMemory == -1
        assert defaultRamDiffChecked.targetStockageUsagePercentage == -1.0
        assert defaultRamDiffChecked.targetComponentName == ""
        assert defaultRamDiffChecked.targetComponentType == ""
        assert defaultRamDiffChecked.targetSystemId == 0
        assert defaultRamDiffChecked.targetId == 0
        assert defaultRamDiffChecked.targetClassUuid == ""
        assert defaultRamDiffChecked.targetClassName == ""
        assert defaultRamDiffChecked.targetClassId == 0
        assert defaultRamDiffChecked.targetClassCode == 0
        assert defaultRamDiffChecked.eventType == "ramComparisonEvent"
        assert defaultRamDiffChecked.event == "ram diff checked"
        assert defaultRamDiffChecked.eventCode == 0
        assert defaultRamDiffChecked.eventLevel == 0
        assert defaultRamDiffChecked.classType == "RamDiffChecked"
        assert defaultRamDiffChecked.className == "RamDiffChecked"
        assert defaultRamDiffChecked.isConform == True

        with self.assertRaises(RamDiffChecked):
            raise defaultRamDiffChecked
        with self.assertRaises(RamComparisonEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(RamEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(SystemStockageDiffChecked):
            raise defaultRamDiffChecked
        with self.assertRaises(SystemStockageComparisonEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(FolderDiffChecked):
            raise defaultRamDiffChecked
        with self.assertRaises(FolderComparisonEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(FolderEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(SystemComponentDiffChecked):
            raise defaultRamDiffChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(ClassEvent):
            raise defaultRamDiffChecked
        with self.assertRaises(Event):
            raise defaultRamDiffChecked

        for attributeName, badValue in [
            ("differences", "bad_dict"),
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
                RamDiffChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramDiffChecked.to_dict()
        createdRamDiffChecked = RamDiffChecked.__init_from_dict__(validDict)
        assert isinstance(createdRamDiffChecked, RamDiffChecked)
        assert createdRamDiffChecked == self.ramDiffChecked
        assert createdRamDiffChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamDiffChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamDiffChecked = RamDiffChecked.__init_from_json__(self.ramDiffChecked.to_json())
        assert isinstance(createdRamDiffChecked, RamDiffChecked)
        assert createdRamDiffChecked == self.ramDiffChecked

        with self.assertRaises(TypeError):
            RamDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamDiffChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamDiffChecked = RamDiffChecked.__init_from_bytes__(self.ramDiffChecked.to_bytes())
        assert isinstance(createdRamDiffChecked, RamDiffChecked)
        assert createdRamDiffChecked == self.ramDiffChecked

        with self.assertRaises(TypeError):
            RamDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamDiffChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("differences", {"tags": {"old": ["a"], "new": ["b"]}}, "bad_dict"),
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
            setattr(self.ramDiffChecked, attributeName, newValue)
            assert getattr(self.ramDiffChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramDiffChecked, attributeName, badValue)
            assert getattr(self.ramDiffChecked, attributeName) == newValue

            self.ramDiffChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramDiffChecked, attributeName, newValue)
            self.ramDiffChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramDiffChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("differences", "bad_dict"),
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
            value = getattr(self.ramDiffChecked, attributeName)
            setattr(self.ramDiffChecked, f"_{attributeName}", badValue)
            assert getattr(self.ramDiffChecked, f"check_{attributeName}_conformity")() == False
            assert self.ramDiffChecked.check_attributes_conformity() == False
            assert self.ramDiffChecked.isConform == False
            assert str(self.ramDiffChecked) == NOT_CONFORM_TEXT

            setattr(self.ramDiffChecked, f"_{attributeName}", value)
            assert getattr(self.ramDiffChecked, f"check_{attributeName}_conformity")() == True
            assert self.ramDiffChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramDiffChecked.set_target_from_instance(source) == True
        assert self.ramDiffChecked.targetId == 55
        assert self.ramDiffChecked.targetClassUuid == source.uuid
        assert self.ramDiffChecked.targetClassName == source.className
        assert self.ramDiffChecked.targetClassId == 12
        assert self.ramDiffChecked.targetClassCode == 0x120
        assert self.ramDiffChecked.targetComponentName == source.componentName
        assert self.ramDiffChecked.targetComponentType == source.componentType
        assert self.ramDiffChecked.targetSystemId == source.systemId
        assert self.ramDiffChecked.targetFolderPath == ""
        assert self.ramDiffChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramDiffChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramDiffChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramDiffChecked.set_target_from_instance(badSource) == False
        assert self.ramDiffChecked.targetId == 55

        source._componentName = 123
        assert self.ramDiffChecked.set_target_from_instance(source) == False

        self.ramDiffChecked.lock()
        assert self.ramDiffChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramDiffChecked.set_target_from_component(source) == True
        assert self.ramDiffChecked.targetId == 55
        assert self.ramDiffChecked.targetClassUuid == source.uuid
        assert self.ramDiffChecked.targetClassName == source.className
        assert self.ramDiffChecked.targetClassId == 12
        assert self.ramDiffChecked.targetClassCode == 0x120
        assert self.ramDiffChecked.targetComponentName == source.componentName
        assert self.ramDiffChecked.targetComponentType == source.componentType
        assert self.ramDiffChecked.targetSystemId == source.systemId
        assert self.ramDiffChecked.targetFolderPath == ""
        assert self.ramDiffChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramDiffChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramDiffChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramDiffChecked.set_target_from_component(badSource) == False
        assert self.ramDiffChecked.targetId == 55

        source._componentName = 123
        assert self.ramDiffChecked.set_target_from_component(source) == False

        self.ramDiffChecked.lock()
        assert self.ramDiffChecked.set_target_from_component(self.build_source()) == False

    """compare methods tests"""
    def test_compare_instances(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.ramDiffChecked.compare_instances(source, same) == True
        assert self.ramDiffChecked.isEqual == True
        assert self.ramDiffChecked.differences == {}
        assert self.ramDiffChecked.targetClassUuid == source.uuid
        assert self.ramDiffChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.ramDiffChecked.compare_instances(source, other) == True
        assert self.ramDiffChecked.isEqual == False
        assert self.ramDiffChecked.comparedClassUuid == other.uuid
        assert self.ramDiffChecked.differences["componentName"] == {"old": source.componentName, "new": "other name"}

        assert self.ramDiffChecked.compare_instances(source, SystemStockage()) == False
        assert self.ramDiffChecked.compare_instances(SystemStockage(), source) == False

        other._componentName = 123
        assert self.ramDiffChecked.compare_instances(source, other) == False
        assert self.ramDiffChecked.compare_instances(other, source) == False

        self.ramDiffChecked.lock()
        assert self.ramDiffChecked.compare_instances(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramDiffChecked.update({
            "differences": {"tags": {"old": ["a"], "new": ["b"]}},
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
        assert self.ramDiffChecked.differences == {"tags": {"old": ["a"], "new": ["b"]}}
        assert self.ramDiffChecked.isEqual == True
        assert self.ramDiffChecked.comparedId == 51
        assert self.ramDiffChecked.comparedClassUuid == "new-compared-uuid"
        assert self.ramDiffChecked.comparedClassName == "NewCompared"
        assert self.ramDiffChecked.comparedClassId == 15
        assert self.ramDiffChecked.comparedClassCode == 321
        assert self.ramDiffChecked.targetFolderPath == "data/new"
        assert self.ramDiffChecked.targetFolderName == "new"
        assert self.ramDiffChecked.targetFolderSize == 200
        assert self.ramDiffChecked.targetFolderFileCount == 13
        assert self.ramDiffChecked.targetStockageTotalMemory == 2000
        assert self.ramDiffChecked.targetStockageAvailableMemory == 100
        assert self.ramDiffChecked.targetStockageUsagePercentage == 95.5
        assert self.ramDiffChecked.targetComponentName == "new component"
        assert self.ramDiffChecked.targetComponentType == "soundCard"
        assert self.ramDiffChecked.targetSystemId == 8
        assert self.ramDiffChecked.targetId == 43
        assert self.ramDiffChecked.targetClassUuid == "new-target-uuid"
        assert self.ramDiffChecked.targetClassName == "NewTarget"
        assert self.ramDiffChecked.targetClassId == 11
        assert self.ramDiffChecked.targetClassCode == 257
        assert self.ramDiffChecked.description == "updated"

        assert self.ramDiffChecked.update({"unknownKey": 1}) == False
        assert self.ramDiffChecked.update("not_a_dict") == False
        assert self.ramDiffChecked.update({"readOnly": True}) == True
        assert self.ramDiffChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramDiffChecked.to_dict()
        assert data["differences"] == {"description": {"old": "a", "new": "b"}}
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
        assert data["checksum"] == self.ramDiffChecked.checksum
        assert "checksum" not in self.ramDiffChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamDiffChecked(readOnly=False)
        assert target.from_dict(self.ramDiffChecked.to_dict()) == True
        assert target == self.ramDiffChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramDiffChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramDiffChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramDiffChecked)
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
        assert self.ramDiffChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramDiffChecked.uuid == "restored-uuid"
        assert self.ramDiffChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramDiffChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramDiffChecked.checksum
        assert self.ramDiffChecked.restore_identity({}) == False
        assert self.ramDiffChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramDiffChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramDiffChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramDiffChecked.clone()
            assert clone.uuid != self.ramDiffChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramDiffChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamDiffChecked = self.build_ramDiffChecked(readOnly=True)
        assert lockedRamDiffChecked.unlock() == True
        assert lockedRamDiffChecked.instanceVersion == 2
        assert lockedRamDiffChecked.unlock() == False
        assert lockedRamDiffChecked.instanceVersion == 2
