"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramConformityChecked import *

class Test_ramConformityChecked_u(unittest.TestCase):
    """
        testing class of the RamConformityChecked

            attribute:
                ramConformityChecked: class to test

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

    def build_ramConformityChecked(self, readOnly: bool = False):
        return RamConformityChecked(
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
            eventType="ramConformityChecked",
            event="ram conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamConformityChecked",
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
            self.ramConformityChecked = self.build_ramConformityChecked()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramConformityChecked, RamConformityChecked)
        assert isinstance(self.ramConformityChecked, RamStateChanged)
        assert isinstance(self.ramConformityChecked, RamStateEvent)
        assert isinstance(self.ramConformityChecked, RamEvent)
        assert isinstance(self.ramConformityChecked, SystemStockageConformityChecked)
        assert isinstance(self.ramConformityChecked, SystemStockageStateChanged)
        assert isinstance(self.ramConformityChecked, SystemStockageStateEvent)
        assert isinstance(self.ramConformityChecked, SystemStockageEvent)
        assert isinstance(self.ramConformityChecked, FolderConformityChecked)
        assert isinstance(self.ramConformityChecked, FolderStateChanged)
        assert isinstance(self.ramConformityChecked, FolderStateEvent)
        assert isinstance(self.ramConformityChecked, FolderEvent)
        assert isinstance(self.ramConformityChecked, SystemComponentConformityChecked)
        assert isinstance(self.ramConformityChecked, SystemComponentStateChanged)
        assert isinstance(self.ramConformityChecked, SystemComponentStateEvent)
        assert isinstance(self.ramConformityChecked, SystemComponentEvent)
        assert isinstance(self.ramConformityChecked, ClassStateEvent)
        assert isinstance(self.ramConformityChecked, ClassEvent)
        assert isinstance(self.ramConformityChecked, Event)
        assert isinstance(self.ramConformityChecked, MainClass)
        assert isinstance(self.ramConformityChecked, Exception)

        assert self.ramConformityChecked.id == 1
        assert self.ramConformityChecked.stateName == "readOnly"
        assert self.ramConformityChecked.oldState == "False"
        assert self.ramConformityChecked.newState == "True"
        assert self.ramConformityChecked.targetFolderPath == "data/disk"
        assert self.ramConformityChecked.targetFolderName == "disk"
        assert self.ramConformityChecked.targetFolderSize == 100
        assert self.ramConformityChecked.targetFolderFileCount == 12
        assert self.ramConformityChecked.targetStockageTotalMemory == 1000
        assert self.ramConformityChecked.targetStockageAvailableMemory == 750
        assert self.ramConformityChecked.targetStockageUsagePercentage == 25.0
        assert self.ramConformityChecked.targetComponentName == "test component"
        assert self.ramConformityChecked.targetComponentType == "graphicCard"
        assert self.ramConformityChecked.targetSystemId == 7
        assert self.ramConformityChecked.targetId == 42
        assert self.ramConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.ramConformityChecked.targetClassName == "TestTarget"
        assert self.ramConformityChecked.targetClassId == 10
        assert self.ramConformityChecked.targetClassCode == 256
        assert self.ramConformityChecked.eventType == "ramConformityChecked"
        assert self.ramConformityChecked.event == "ram conformity checked"
        assert self.ramConformityChecked.classType == "RamConformityChecked"
        assert self.ramConformityChecked.className == "RamConformityChecked"
        assert self.ramConformityChecked.isConform == True

    def test_creation(self):
        defaultRamConformityChecked = RamConformityChecked()
        assert defaultRamConformityChecked.id == 0
        assert defaultRamConformityChecked.readOnly == True
        assert defaultRamConformityChecked.stateName == "isConform"
        assert defaultRamConformityChecked.oldState == "False"
        assert defaultRamConformityChecked.newState == "True"
        assert defaultRamConformityChecked.targetFolderPath == ""
        assert defaultRamConformityChecked.targetFolderName == ""
        assert defaultRamConformityChecked.targetFolderSize == -1
        assert defaultRamConformityChecked.targetFolderFileCount == -1
        assert defaultRamConformityChecked.targetStockageTotalMemory == -1
        assert defaultRamConformityChecked.targetStockageAvailableMemory == -1
        assert defaultRamConformityChecked.targetStockageUsagePercentage == -1.0
        assert defaultRamConformityChecked.targetComponentName == ""
        assert defaultRamConformityChecked.targetComponentType == ""
        assert defaultRamConformityChecked.targetSystemId == 0
        assert defaultRamConformityChecked.targetId == 0
        assert defaultRamConformityChecked.targetClassUuid == ""
        assert defaultRamConformityChecked.targetClassName == ""
        assert defaultRamConformityChecked.targetClassId == 0
        assert defaultRamConformityChecked.targetClassCode == 0
        assert defaultRamConformityChecked.eventType == "ramStateEvent"
        assert defaultRamConformityChecked.event == "ram conformity checked"
        assert defaultRamConformityChecked.eventCode == 0
        assert defaultRamConformityChecked.eventLevel == 0
        assert defaultRamConformityChecked.classType == "RamConformityChecked"
        assert defaultRamConformityChecked.className == "RamConformityChecked"
        assert defaultRamConformityChecked.isConform == True

        with self.assertRaises(RamConformityChecked):
            raise defaultRamConformityChecked
        with self.assertRaises(RamStateChanged):
            raise defaultRamConformityChecked
        with self.assertRaises(RamStateEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(RamEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(SystemStockageConformityChecked):
            raise defaultRamConformityChecked
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultRamConformityChecked
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(FolderConformityChecked):
            raise defaultRamConformityChecked
        with self.assertRaises(FolderStateChanged):
            raise defaultRamConformityChecked
        with self.assertRaises(FolderStateEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(FolderEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(SystemComponentConformityChecked):
            raise defaultRamConformityChecked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultRamConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(ClassEvent):
            raise defaultRamConformityChecked
        with self.assertRaises(Event):
            raise defaultRamConformityChecked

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
                RamConformityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramConformityChecked.to_dict()
        createdRamConformityChecked = RamConformityChecked.__init_from_dict__(validDict)
        assert isinstance(createdRamConformityChecked, RamConformityChecked)
        assert createdRamConformityChecked == self.ramConformityChecked
        assert createdRamConformityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamConformityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamConformityChecked = RamConformityChecked.__init_from_json__(self.ramConformityChecked.to_json())
        assert isinstance(createdRamConformityChecked, RamConformityChecked)
        assert createdRamConformityChecked == self.ramConformityChecked

        with self.assertRaises(TypeError):
            RamConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamConformityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamConformityChecked = RamConformityChecked.__init_from_bytes__(self.ramConformityChecked.to_bytes())
        assert isinstance(createdRamConformityChecked, RamConformityChecked)
        assert createdRamConformityChecked == self.ramConformityChecked

        with self.assertRaises(TypeError):
            RamConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamConformityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramConformityChecked, attributeName, newValue)
            assert getattr(self.ramConformityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramConformityChecked, attributeName, badValue)
            assert getattr(self.ramConformityChecked, attributeName) == newValue

            self.ramConformityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramConformityChecked, attributeName, newValue)
            self.ramConformityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramConformityChecked.check_attributes_conformity() == True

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
            value = getattr(self.ramConformityChecked, attributeName)
            setattr(self.ramConformityChecked, f"_{attributeName}", badValue)
            assert getattr(self.ramConformityChecked, f"check_{attributeName}_conformity")() == False
            assert self.ramConformityChecked.check_attributes_conformity() == False
            assert self.ramConformityChecked.isConform == False
            assert str(self.ramConformityChecked) == NOT_CONFORM_TEXT

            setattr(self.ramConformityChecked, f"_{attributeName}", value)
            assert getattr(self.ramConformityChecked, f"check_{attributeName}_conformity")() == True
            assert self.ramConformityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramConformityChecked.set_target_from_instance(source) == True
        assert self.ramConformityChecked.targetId == 55
        assert self.ramConformityChecked.targetClassUuid == source.uuid
        assert self.ramConformityChecked.targetClassName == source.className
        assert self.ramConformityChecked.targetClassId == 12
        assert self.ramConformityChecked.targetClassCode == 0x120
        assert self.ramConformityChecked.targetComponentName == source.componentName
        assert self.ramConformityChecked.targetComponentType == source.componentType
        assert self.ramConformityChecked.targetSystemId == source.systemId
        assert self.ramConformityChecked.targetFolderPath == ""
        assert self.ramConformityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramConformityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramConformityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramConformityChecked.set_target_from_instance(badSource) == False
        assert self.ramConformityChecked.targetId == 55

        source._componentName = 123
        assert self.ramConformityChecked.set_target_from_instance(source) == False

        self.ramConformityChecked.lock()
        assert self.ramConformityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramConformityChecked.set_target_from_component(source) == True
        assert self.ramConformityChecked.targetId == 55
        assert self.ramConformityChecked.targetClassUuid == source.uuid
        assert self.ramConformityChecked.targetClassName == source.className
        assert self.ramConformityChecked.targetClassId == 12
        assert self.ramConformityChecked.targetClassCode == 0x120
        assert self.ramConformityChecked.targetComponentName == source.componentName
        assert self.ramConformityChecked.targetComponentType == source.componentType
        assert self.ramConformityChecked.targetSystemId == source.systemId
        assert self.ramConformityChecked.targetFolderPath == ""
        assert self.ramConformityChecked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramConformityChecked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramConformityChecked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramConformityChecked.set_target_from_component(badSource) == False
        assert self.ramConformityChecked.targetId == 55

        source._componentName = 123
        assert self.ramConformityChecked.set_target_from_component(source) == False

        self.ramConformityChecked.lock()
        assert self.ramConformityChecked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramConformityChecked.update({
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
        assert self.ramConformityChecked.stateName == "isActive"
        assert self.ramConformityChecked.oldState == "old"
        assert self.ramConformityChecked.newState == "new"
        assert self.ramConformityChecked.targetFolderPath == "data/new"
        assert self.ramConformityChecked.targetFolderName == "new"
        assert self.ramConformityChecked.targetFolderSize == 200
        assert self.ramConformityChecked.targetFolderFileCount == 13
        assert self.ramConformityChecked.targetStockageTotalMemory == 2000
        assert self.ramConformityChecked.targetStockageAvailableMemory == 100
        assert self.ramConformityChecked.targetStockageUsagePercentage == 95.5
        assert self.ramConformityChecked.targetComponentName == "new component"
        assert self.ramConformityChecked.targetComponentType == "soundCard"
        assert self.ramConformityChecked.targetSystemId == 8
        assert self.ramConformityChecked.targetId == 43
        assert self.ramConformityChecked.targetClassUuid == "new-target-uuid"
        assert self.ramConformityChecked.targetClassName == "NewTarget"
        assert self.ramConformityChecked.targetClassId == 11
        assert self.ramConformityChecked.targetClassCode == 257
        assert self.ramConformityChecked.description == "updated"

        assert self.ramConformityChecked.update({"unknownKey": 1}) == False
        assert self.ramConformityChecked.update("not_a_dict") == False
        assert self.ramConformityChecked.update({"readOnly": True}) == True
        assert self.ramConformityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramConformityChecked.to_dict()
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
        assert data["checksum"] == self.ramConformityChecked.checksum
        assert "checksum" not in self.ramConformityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamConformityChecked(readOnly=False)
        assert target.from_dict(self.ramConformityChecked.to_dict()) == True
        assert target == self.ramConformityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramConformityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramConformityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramConformityChecked)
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
        assert self.ramConformityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramConformityChecked.uuid == "restored-uuid"
        assert self.ramConformityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramConformityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramConformityChecked.checksum
        assert self.ramConformityChecked.restore_identity({}) == False
        assert self.ramConformityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramConformityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramConformityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramConformityChecked.clone()
            assert clone.uuid != self.ramConformityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramConformityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamConformityChecked = self.build_ramConformityChecked(readOnly=True)
        assert lockedRamConformityChecked.unlock() == True
        assert lockedRamConformityChecked.instanceVersion == 2
        assert lockedRamConformityChecked.unlock() == False
        assert lockedRamConformityChecked.instanceVersion == 2
