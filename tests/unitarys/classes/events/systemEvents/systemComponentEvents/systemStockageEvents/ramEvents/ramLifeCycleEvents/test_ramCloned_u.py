"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCloned import *

class Test_ramCloned_u(unittest.TestCase):
    """
        testing class of the RamCloned

            attribute:
                ramCloned: class to test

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
                set_clone_from_instance
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_ramCloned(self, readOnly: bool = False):
        return RamCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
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
            eventType="ramCloned",
            event="ram cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamCloned",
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
            self.ramCloned = self.build_ramCloned()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramCloned, RamCloned)
        assert isinstance(self.ramCloned, RamLifeCycleEvent)
        assert isinstance(self.ramCloned, RamEvent)
        assert isinstance(self.ramCloned, SystemStockageCloned)
        assert isinstance(self.ramCloned, SystemStockageLifeCycleEvent)
        assert isinstance(self.ramCloned, SystemStockageEvent)
        assert isinstance(self.ramCloned, FolderCloned)
        assert isinstance(self.ramCloned, FolderLifeCycleEvent)
        assert isinstance(self.ramCloned, FolderEvent)
        assert isinstance(self.ramCloned, SystemComponentCloned)
        assert isinstance(self.ramCloned, SystemComponentLifeCycleEvent)
        assert isinstance(self.ramCloned, SystemComponentEvent)
        assert isinstance(self.ramCloned, ClassLifeCycleEvent)
        assert isinstance(self.ramCloned, ClassEvent)
        assert isinstance(self.ramCloned, Event)
        assert isinstance(self.ramCloned, MainClass)
        assert isinstance(self.ramCloned, Exception)

        assert self.ramCloned.id == 1
        assert self.ramCloned.cloneId == 60
        assert self.ramCloned.cloneUuid == "test-clone-uuid"
        assert self.ramCloned.targetFolderPath == "data/disk"
        assert self.ramCloned.targetFolderName == "disk"
        assert self.ramCloned.targetFolderSize == 100
        assert self.ramCloned.targetFolderFileCount == 12
        assert self.ramCloned.targetStockageTotalMemory == 1000
        assert self.ramCloned.targetStockageAvailableMemory == 750
        assert self.ramCloned.targetStockageUsagePercentage == 25.0
        assert self.ramCloned.targetComponentName == "test component"
        assert self.ramCloned.targetComponentType == "graphicCard"
        assert self.ramCloned.targetSystemId == 7
        assert self.ramCloned.targetId == 42
        assert self.ramCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.ramCloned.targetClassName == "TestTarget"
        assert self.ramCloned.targetClassId == 10
        assert self.ramCloned.targetClassCode == 256
        assert self.ramCloned.eventType == "ramCloned"
        assert self.ramCloned.event == "ram cloned"
        assert self.ramCloned.classType == "RamCloned"
        assert self.ramCloned.className == "RamCloned"
        assert self.ramCloned.isConform == True

    def test_creation(self):
        defaultRamCloned = RamCloned()
        assert defaultRamCloned.id == 0
        assert defaultRamCloned.readOnly == True
        assert defaultRamCloned.cloneId == 0
        assert defaultRamCloned.cloneUuid == ""
        assert defaultRamCloned.targetFolderPath == ""
        assert defaultRamCloned.targetFolderName == ""
        assert defaultRamCloned.targetFolderSize == -1
        assert defaultRamCloned.targetFolderFileCount == -1
        assert defaultRamCloned.targetStockageTotalMemory == -1
        assert defaultRamCloned.targetStockageAvailableMemory == -1
        assert defaultRamCloned.targetStockageUsagePercentage == -1.0
        assert defaultRamCloned.targetComponentName == ""
        assert defaultRamCloned.targetComponentType == ""
        assert defaultRamCloned.targetSystemId == 0
        assert defaultRamCloned.targetId == 0
        assert defaultRamCloned.targetClassUuid == ""
        assert defaultRamCloned.targetClassName == ""
        assert defaultRamCloned.targetClassId == 0
        assert defaultRamCloned.targetClassCode == 0
        assert defaultRamCloned.eventType == "ramLifeCycleEvent"
        assert defaultRamCloned.event == "ram cloned"
        assert defaultRamCloned.eventCode == 0
        assert defaultRamCloned.eventLevel == 0
        assert defaultRamCloned.classType == "RamCloned"
        assert defaultRamCloned.className == "RamCloned"
        assert defaultRamCloned.isConform == True

        with self.assertRaises(RamCloned):
            raise defaultRamCloned
        with self.assertRaises(RamLifeCycleEvent):
            raise defaultRamCloned
        with self.assertRaises(RamEvent):
            raise defaultRamCloned
        with self.assertRaises(SystemStockageCloned):
            raise defaultRamCloned
        with self.assertRaises(SystemStockageLifeCycleEvent):
            raise defaultRamCloned
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamCloned
        with self.assertRaises(FolderCloned):
            raise defaultRamCloned
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultRamCloned
        with self.assertRaises(FolderEvent):
            raise defaultRamCloned
        with self.assertRaises(SystemComponentCloned):
            raise defaultRamCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultRamCloned
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultRamCloned
        with self.assertRaises(ClassEvent):
            raise defaultRamCloned
        with self.assertRaises(Event):
            raise defaultRamCloned

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
                RamCloned(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramCloned.to_dict()
        createdRamCloned = RamCloned.__init_from_dict__(validDict)
        assert isinstance(createdRamCloned, RamCloned)
        assert createdRamCloned == self.ramCloned
        assert createdRamCloned.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamCloned.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamCloned = RamCloned.__init_from_json__(self.ramCloned.to_json())
        assert isinstance(createdRamCloned, RamCloned)
        assert createdRamCloned == self.ramCloned

        with self.assertRaises(TypeError):
            RamCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamCloned.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamCloned = RamCloned.__init_from_bytes__(self.ramCloned.to_bytes())
        assert isinstance(createdRamCloned, RamCloned)
        assert createdRamCloned == self.ramCloned

        with self.assertRaises(TypeError):
            RamCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamCloned.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("cloneId", 61, "bad_int"),
            ("cloneUuid", "new-clone-uuid", 123),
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
            setattr(self.ramCloned, attributeName, newValue)
            assert getattr(self.ramCloned, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramCloned, attributeName, badValue)
            assert getattr(self.ramCloned, attributeName) == newValue

            self.ramCloned.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramCloned, attributeName, newValue)
            self.ramCloned.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramCloned.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
            value = getattr(self.ramCloned, attributeName)
            setattr(self.ramCloned, f"_{attributeName}", badValue)
            assert getattr(self.ramCloned, f"check_{attributeName}_conformity")() == False
            assert self.ramCloned.check_attributes_conformity() == False
            assert self.ramCloned.isConform == False
            assert str(self.ramCloned) == NOT_CONFORM_TEXT

            setattr(self.ramCloned, f"_{attributeName}", value)
            assert getattr(self.ramCloned, f"check_{attributeName}_conformity")() == True
            assert self.ramCloned.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramCloned.set_target_from_instance(source) == True
        assert self.ramCloned.targetId == 55
        assert self.ramCloned.targetClassUuid == source.uuid
        assert self.ramCloned.targetClassName == source.className
        assert self.ramCloned.targetClassId == 12
        assert self.ramCloned.targetClassCode == 0x120
        assert self.ramCloned.targetComponentName == source.componentName
        assert self.ramCloned.targetComponentType == source.componentType
        assert self.ramCloned.targetSystemId == source.systemId
        assert self.ramCloned.targetFolderPath == ""
        assert self.ramCloned.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramCloned.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramCloned.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramCloned.set_target_from_instance(badSource) == False
        assert self.ramCloned.targetId == 55

        source._componentName = 123
        assert self.ramCloned.set_target_from_instance(source) == False

        self.ramCloned.lock()
        assert self.ramCloned.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramCloned.set_target_from_component(source) == True
        assert self.ramCloned.targetId == 55
        assert self.ramCloned.targetClassUuid == source.uuid
        assert self.ramCloned.targetClassName == source.className
        assert self.ramCloned.targetClassId == 12
        assert self.ramCloned.targetClassCode == 0x120
        assert self.ramCloned.targetComponentName == source.componentName
        assert self.ramCloned.targetComponentType == source.componentType
        assert self.ramCloned.targetSystemId == source.systemId
        assert self.ramCloned.targetFolderPath == ""
        assert self.ramCloned.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramCloned.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramCloned.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramCloned.set_target_from_component(badSource) == False
        assert self.ramCloned.targetId == 55

        source._componentName = 123
        assert self.ramCloned.set_target_from_component(source) == False

        self.ramCloned.lock()
        assert self.ramCloned.set_target_from_component(self.build_source()) == False

    def test_set_clone_from_instance(self):
        source = self.build_source()
        assert self.ramCloned.set_clone_from_instance(source) == True
        assert self.ramCloned.cloneId == 55
        assert self.ramCloned.cloneUuid == source.uuid
        assert self.ramCloned.set_clone_from_instance(SystemStockage()) == False

        source._componentName = 123
        assert self.ramCloned.set_clone_from_instance(source) == False

        self.ramCloned.lock()
        assert self.ramCloned.set_clone_from_instance(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramCloned.update({
            "cloneId": 61,
            "cloneUuid": "new-clone-uuid",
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
        assert self.ramCloned.cloneId == 61
        assert self.ramCloned.cloneUuid == "new-clone-uuid"
        assert self.ramCloned.targetFolderPath == "data/new"
        assert self.ramCloned.targetFolderName == "new"
        assert self.ramCloned.targetFolderSize == 200
        assert self.ramCloned.targetFolderFileCount == 13
        assert self.ramCloned.targetStockageTotalMemory == 2000
        assert self.ramCloned.targetStockageAvailableMemory == 100
        assert self.ramCloned.targetStockageUsagePercentage == 95.5
        assert self.ramCloned.targetComponentName == "new component"
        assert self.ramCloned.targetComponentType == "soundCard"
        assert self.ramCloned.targetSystemId == 8
        assert self.ramCloned.targetId == 43
        assert self.ramCloned.targetClassUuid == "new-target-uuid"
        assert self.ramCloned.targetClassName == "NewTarget"
        assert self.ramCloned.targetClassId == 11
        assert self.ramCloned.targetClassCode == 257
        assert self.ramCloned.description == "updated"

        assert self.ramCloned.update({"unknownKey": 1}) == False
        assert self.ramCloned.update("not_a_dict") == False
        assert self.ramCloned.update({"readOnly": True}) == True
        assert self.ramCloned.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramCloned.to_dict()
        assert data["cloneId"] == 60
        assert data["cloneUuid"] == "test-clone-uuid"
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
        assert data["checksum"] == self.ramCloned.checksum
        assert "checksum" not in self.ramCloned.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamCloned(readOnly=False)
        assert target.from_dict(self.ramCloned.to_dict()) == True
        assert target == self.ramCloned

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramCloned.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramCloned.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramCloned)
        assert "cloneId: 60" in text
        assert "cloneUuid: test-clone-uuid" in text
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
        assert self.ramCloned.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramCloned.uuid == "restored-uuid"
        assert self.ramCloned.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramCloned.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramCloned.checksum
        assert self.ramCloned.restore_identity({}) == False
        assert self.ramCloned.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramCloned.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramCloned.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramCloned.clone()
            assert clone.uuid != self.ramCloned.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramCloned.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamCloned = self.build_ramCloned(readOnly=True)
        assert lockedRamCloned.unlock() == True
        assert lockedRamCloned.instanceVersion == 2
        assert lockedRamCloned.unlock() == False
        assert lockedRamCloned.instanceVersion == 2
