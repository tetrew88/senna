"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramUnlocked import *

class Test_ramUnlocked_u(unittest.TestCase):
    """
        testing class of the RamUnlocked

            attribute:
                ramUnlocked: class to test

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

    def build_ramUnlocked(self, readOnly: bool = False):
        return RamUnlocked(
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
            eventType="ramUnlocked",
            event="ram unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamUnlocked",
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
            self.ramUnlocked = self.build_ramUnlocked()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramUnlocked, RamUnlocked)
        assert isinstance(self.ramUnlocked, RamStateChanged)
        assert isinstance(self.ramUnlocked, RamStateEvent)
        assert isinstance(self.ramUnlocked, RamEvent)
        assert isinstance(self.ramUnlocked, SystemStockageUnlocked)
        assert isinstance(self.ramUnlocked, SystemStockageStateChanged)
        assert isinstance(self.ramUnlocked, SystemStockageStateEvent)
        assert isinstance(self.ramUnlocked, SystemStockageEvent)
        assert isinstance(self.ramUnlocked, FolderUnlocked)
        assert isinstance(self.ramUnlocked, FolderStateChanged)
        assert isinstance(self.ramUnlocked, FolderStateEvent)
        assert isinstance(self.ramUnlocked, FolderEvent)
        assert isinstance(self.ramUnlocked, SystemComponentUnlocked)
        assert isinstance(self.ramUnlocked, SystemComponentStateChanged)
        assert isinstance(self.ramUnlocked, SystemComponentStateEvent)
        assert isinstance(self.ramUnlocked, SystemComponentEvent)
        assert isinstance(self.ramUnlocked, ClassStateEvent)
        assert isinstance(self.ramUnlocked, ClassEvent)
        assert isinstance(self.ramUnlocked, Event)
        assert isinstance(self.ramUnlocked, MainClass)
        assert isinstance(self.ramUnlocked, Exception)

        assert self.ramUnlocked.id == 1
        assert self.ramUnlocked.stateName == "readOnly"
        assert self.ramUnlocked.oldState == "False"
        assert self.ramUnlocked.newState == "True"
        assert self.ramUnlocked.targetFolderPath == "data/disk"
        assert self.ramUnlocked.targetFolderName == "disk"
        assert self.ramUnlocked.targetFolderSize == 100
        assert self.ramUnlocked.targetFolderFileCount == 12
        assert self.ramUnlocked.targetStockageTotalMemory == 1000
        assert self.ramUnlocked.targetStockageAvailableMemory == 750
        assert self.ramUnlocked.targetStockageUsagePercentage == 25.0
        assert self.ramUnlocked.targetComponentName == "test component"
        assert self.ramUnlocked.targetComponentType == "graphicCard"
        assert self.ramUnlocked.targetSystemId == 7
        assert self.ramUnlocked.targetId == 42
        assert self.ramUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.ramUnlocked.targetClassName == "TestTarget"
        assert self.ramUnlocked.targetClassId == 10
        assert self.ramUnlocked.targetClassCode == 256
        assert self.ramUnlocked.eventType == "ramUnlocked"
        assert self.ramUnlocked.event == "ram unlocked"
        assert self.ramUnlocked.classType == "RamUnlocked"
        assert self.ramUnlocked.className == "RamUnlocked"
        assert self.ramUnlocked.isConform == True

    def test_creation(self):
        defaultRamUnlocked = RamUnlocked()
        assert defaultRamUnlocked.id == 0
        assert defaultRamUnlocked.readOnly == True
        assert defaultRamUnlocked.stateName == "readOnly"
        assert defaultRamUnlocked.oldState == "True"
        assert defaultRamUnlocked.newState == "False"
        assert defaultRamUnlocked.targetFolderPath == ""
        assert defaultRamUnlocked.targetFolderName == ""
        assert defaultRamUnlocked.targetFolderSize == -1
        assert defaultRamUnlocked.targetFolderFileCount == -1
        assert defaultRamUnlocked.targetStockageTotalMemory == -1
        assert defaultRamUnlocked.targetStockageAvailableMemory == -1
        assert defaultRamUnlocked.targetStockageUsagePercentage == -1.0
        assert defaultRamUnlocked.targetComponentName == ""
        assert defaultRamUnlocked.targetComponentType == ""
        assert defaultRamUnlocked.targetSystemId == 0
        assert defaultRamUnlocked.targetId == 0
        assert defaultRamUnlocked.targetClassUuid == ""
        assert defaultRamUnlocked.targetClassName == ""
        assert defaultRamUnlocked.targetClassId == 0
        assert defaultRamUnlocked.targetClassCode == 0
        assert defaultRamUnlocked.eventType == "ramStateEvent"
        assert defaultRamUnlocked.event == "ram unlocked"
        assert defaultRamUnlocked.eventCode == 0
        assert defaultRamUnlocked.eventLevel == 0
        assert defaultRamUnlocked.classType == "RamUnlocked"
        assert defaultRamUnlocked.className == "RamUnlocked"
        assert defaultRamUnlocked.isConform == True

        with self.assertRaises(RamUnlocked):
            raise defaultRamUnlocked
        with self.assertRaises(RamStateChanged):
            raise defaultRamUnlocked
        with self.assertRaises(RamStateEvent):
            raise defaultRamUnlocked
        with self.assertRaises(RamEvent):
            raise defaultRamUnlocked
        with self.assertRaises(SystemStockageUnlocked):
            raise defaultRamUnlocked
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultRamUnlocked
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamUnlocked
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamUnlocked
        with self.assertRaises(FolderUnlocked):
            raise defaultRamUnlocked
        with self.assertRaises(FolderStateChanged):
            raise defaultRamUnlocked
        with self.assertRaises(FolderStateEvent):
            raise defaultRamUnlocked
        with self.assertRaises(FolderEvent):
            raise defaultRamUnlocked
        with self.assertRaises(SystemComponentUnlocked):
            raise defaultRamUnlocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultRamUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultRamUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultRamUnlocked
        with self.assertRaises(Event):
            raise defaultRamUnlocked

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
                RamUnlocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramUnlocked.to_dict()
        createdRamUnlocked = RamUnlocked.__init_from_dict__(validDict)
        assert isinstance(createdRamUnlocked, RamUnlocked)
        assert createdRamUnlocked == self.ramUnlocked
        assert createdRamUnlocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamUnlocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamUnlocked = RamUnlocked.__init_from_json__(self.ramUnlocked.to_json())
        assert isinstance(createdRamUnlocked, RamUnlocked)
        assert createdRamUnlocked == self.ramUnlocked

        with self.assertRaises(TypeError):
            RamUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamUnlocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamUnlocked = RamUnlocked.__init_from_bytes__(self.ramUnlocked.to_bytes())
        assert isinstance(createdRamUnlocked, RamUnlocked)
        assert createdRamUnlocked == self.ramUnlocked

        with self.assertRaises(TypeError):
            RamUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamUnlocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramUnlocked, attributeName, newValue)
            assert getattr(self.ramUnlocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramUnlocked, attributeName, badValue)
            assert getattr(self.ramUnlocked, attributeName) == newValue

            self.ramUnlocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramUnlocked, attributeName, newValue)
            self.ramUnlocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramUnlocked.check_attributes_conformity() == True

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
            value = getattr(self.ramUnlocked, attributeName)
            setattr(self.ramUnlocked, f"_{attributeName}", badValue)
            assert getattr(self.ramUnlocked, f"check_{attributeName}_conformity")() == False
            assert self.ramUnlocked.check_attributes_conformity() == False
            assert self.ramUnlocked.isConform == False
            assert str(self.ramUnlocked) == NOT_CONFORM_TEXT

            setattr(self.ramUnlocked, f"_{attributeName}", value)
            assert getattr(self.ramUnlocked, f"check_{attributeName}_conformity")() == True
            assert self.ramUnlocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramUnlocked.set_target_from_instance(source) == True
        assert self.ramUnlocked.targetId == 55
        assert self.ramUnlocked.targetClassUuid == source.uuid
        assert self.ramUnlocked.targetClassName == source.className
        assert self.ramUnlocked.targetClassId == 12
        assert self.ramUnlocked.targetClassCode == 0x120
        assert self.ramUnlocked.targetComponentName == source.componentName
        assert self.ramUnlocked.targetComponentType == source.componentType
        assert self.ramUnlocked.targetSystemId == source.systemId
        assert self.ramUnlocked.targetFolderPath == ""
        assert self.ramUnlocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUnlocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUnlocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramUnlocked.set_target_from_instance(badSource) == False
        assert self.ramUnlocked.targetId == 55

        source._componentName = 123
        assert self.ramUnlocked.set_target_from_instance(source) == False

        self.ramUnlocked.lock()
        assert self.ramUnlocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramUnlocked.set_target_from_component(source) == True
        assert self.ramUnlocked.targetId == 55
        assert self.ramUnlocked.targetClassUuid == source.uuid
        assert self.ramUnlocked.targetClassName == source.className
        assert self.ramUnlocked.targetClassId == 12
        assert self.ramUnlocked.targetClassCode == 0x120
        assert self.ramUnlocked.targetComponentName == source.componentName
        assert self.ramUnlocked.targetComponentType == source.componentType
        assert self.ramUnlocked.targetSystemId == source.systemId
        assert self.ramUnlocked.targetFolderPath == ""
        assert self.ramUnlocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramUnlocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramUnlocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramUnlocked.set_target_from_component(badSource) == False
        assert self.ramUnlocked.targetId == 55

        source._componentName = 123
        assert self.ramUnlocked.set_target_from_component(source) == False

        self.ramUnlocked.lock()
        assert self.ramUnlocked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramUnlocked.update({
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
        assert self.ramUnlocked.stateName == "isActive"
        assert self.ramUnlocked.oldState == "old"
        assert self.ramUnlocked.newState == "new"
        assert self.ramUnlocked.targetFolderPath == "data/new"
        assert self.ramUnlocked.targetFolderName == "new"
        assert self.ramUnlocked.targetFolderSize == 200
        assert self.ramUnlocked.targetFolderFileCount == 13
        assert self.ramUnlocked.targetStockageTotalMemory == 2000
        assert self.ramUnlocked.targetStockageAvailableMemory == 100
        assert self.ramUnlocked.targetStockageUsagePercentage == 95.5
        assert self.ramUnlocked.targetComponentName == "new component"
        assert self.ramUnlocked.targetComponentType == "soundCard"
        assert self.ramUnlocked.targetSystemId == 8
        assert self.ramUnlocked.targetId == 43
        assert self.ramUnlocked.targetClassUuid == "new-target-uuid"
        assert self.ramUnlocked.targetClassName == "NewTarget"
        assert self.ramUnlocked.targetClassId == 11
        assert self.ramUnlocked.targetClassCode == 257
        assert self.ramUnlocked.description == "updated"

        assert self.ramUnlocked.update({"unknownKey": 1}) == False
        assert self.ramUnlocked.update("not_a_dict") == False
        assert self.ramUnlocked.update({"readOnly": True}) == True
        assert self.ramUnlocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramUnlocked.to_dict()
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
        assert data["checksum"] == self.ramUnlocked.checksum
        assert "checksum" not in self.ramUnlocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamUnlocked(readOnly=False)
        assert target.from_dict(self.ramUnlocked.to_dict()) == True
        assert target == self.ramUnlocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramUnlocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramUnlocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramUnlocked)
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
        assert self.ramUnlocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramUnlocked.uuid == "restored-uuid"
        assert self.ramUnlocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramUnlocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramUnlocked.checksum
        assert self.ramUnlocked.restore_identity({}) == False
        assert self.ramUnlocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramUnlocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramUnlocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramUnlocked.clone()
            assert clone.uuid != self.ramUnlocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramUnlocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamUnlocked = self.build_ramUnlocked(readOnly=True)
        assert lockedRamUnlocked.unlock() == True
        assert lockedRamUnlocked.instanceVersion == 2
        assert lockedRamUnlocked.unlock() == False
        assert lockedRamUnlocked.instanceVersion == 2
