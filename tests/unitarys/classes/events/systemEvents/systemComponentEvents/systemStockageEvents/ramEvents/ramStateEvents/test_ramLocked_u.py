"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramLocked import *

class Test_ramLocked_u(unittest.TestCase):
    """
        testing class of the RamLocked

            attribute:
                ramLocked: class to test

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

    def build_ramLocked(self, readOnly: bool = False):
        return RamLocked(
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
            eventType="ramLocked",
            event="ram locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamLocked",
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
            self.ramLocked = self.build_ramLocked()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramLocked, RamLocked)
        assert isinstance(self.ramLocked, RamStateChanged)
        assert isinstance(self.ramLocked, RamStateEvent)
        assert isinstance(self.ramLocked, RamEvent)
        assert isinstance(self.ramLocked, SystemStockageLocked)
        assert isinstance(self.ramLocked, SystemStockageStateChanged)
        assert isinstance(self.ramLocked, SystemStockageStateEvent)
        assert isinstance(self.ramLocked, SystemStockageEvent)
        assert isinstance(self.ramLocked, FolderLocked)
        assert isinstance(self.ramLocked, FolderStateChanged)
        assert isinstance(self.ramLocked, FolderStateEvent)
        assert isinstance(self.ramLocked, FolderEvent)
        assert isinstance(self.ramLocked, SystemComponentLocked)
        assert isinstance(self.ramLocked, SystemComponentStateChanged)
        assert isinstance(self.ramLocked, SystemComponentStateEvent)
        assert isinstance(self.ramLocked, SystemComponentEvent)
        assert isinstance(self.ramLocked, ClassStateEvent)
        assert isinstance(self.ramLocked, ClassEvent)
        assert isinstance(self.ramLocked, Event)
        assert isinstance(self.ramLocked, MainClass)
        assert isinstance(self.ramLocked, Exception)

        assert self.ramLocked.id == 1
        assert self.ramLocked.stateName == "readOnly"
        assert self.ramLocked.oldState == "False"
        assert self.ramLocked.newState == "True"
        assert self.ramLocked.targetFolderPath == "data/disk"
        assert self.ramLocked.targetFolderName == "disk"
        assert self.ramLocked.targetFolderSize == 100
        assert self.ramLocked.targetFolderFileCount == 12
        assert self.ramLocked.targetStockageTotalMemory == 1000
        assert self.ramLocked.targetStockageAvailableMemory == 750
        assert self.ramLocked.targetStockageUsagePercentage == 25.0
        assert self.ramLocked.targetComponentName == "test component"
        assert self.ramLocked.targetComponentType == "graphicCard"
        assert self.ramLocked.targetSystemId == 7
        assert self.ramLocked.targetId == 42
        assert self.ramLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.ramLocked.targetClassName == "TestTarget"
        assert self.ramLocked.targetClassId == 10
        assert self.ramLocked.targetClassCode == 256
        assert self.ramLocked.eventType == "ramLocked"
        assert self.ramLocked.event == "ram locked"
        assert self.ramLocked.classType == "RamLocked"
        assert self.ramLocked.className == "RamLocked"
        assert self.ramLocked.isConform == True

    def test_creation(self):
        defaultRamLocked = RamLocked()
        assert defaultRamLocked.id == 0
        assert defaultRamLocked.readOnly == True
        assert defaultRamLocked.stateName == "readOnly"
        assert defaultRamLocked.oldState == "False"
        assert defaultRamLocked.newState == "True"
        assert defaultRamLocked.targetFolderPath == ""
        assert defaultRamLocked.targetFolderName == ""
        assert defaultRamLocked.targetFolderSize == -1
        assert defaultRamLocked.targetFolderFileCount == -1
        assert defaultRamLocked.targetStockageTotalMemory == -1
        assert defaultRamLocked.targetStockageAvailableMemory == -1
        assert defaultRamLocked.targetStockageUsagePercentage == -1.0
        assert defaultRamLocked.targetComponentName == ""
        assert defaultRamLocked.targetComponentType == ""
        assert defaultRamLocked.targetSystemId == 0
        assert defaultRamLocked.targetId == 0
        assert defaultRamLocked.targetClassUuid == ""
        assert defaultRamLocked.targetClassName == ""
        assert defaultRamLocked.targetClassId == 0
        assert defaultRamLocked.targetClassCode == 0
        assert defaultRamLocked.eventType == "ramStateEvent"
        assert defaultRamLocked.event == "ram locked"
        assert defaultRamLocked.eventCode == 0
        assert defaultRamLocked.eventLevel == 0
        assert defaultRamLocked.classType == "RamLocked"
        assert defaultRamLocked.className == "RamLocked"
        assert defaultRamLocked.isConform == True

        with self.assertRaises(RamLocked):
            raise defaultRamLocked
        with self.assertRaises(RamStateChanged):
            raise defaultRamLocked
        with self.assertRaises(RamStateEvent):
            raise defaultRamLocked
        with self.assertRaises(RamEvent):
            raise defaultRamLocked
        with self.assertRaises(SystemStockageLocked):
            raise defaultRamLocked
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultRamLocked
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamLocked
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamLocked
        with self.assertRaises(FolderLocked):
            raise defaultRamLocked
        with self.assertRaises(FolderStateChanged):
            raise defaultRamLocked
        with self.assertRaises(FolderStateEvent):
            raise defaultRamLocked
        with self.assertRaises(FolderEvent):
            raise defaultRamLocked
        with self.assertRaises(SystemComponentLocked):
            raise defaultRamLocked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultRamLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamLocked
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultRamLocked
        with self.assertRaises(ClassEvent):
            raise defaultRamLocked
        with self.assertRaises(Event):
            raise defaultRamLocked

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
                RamLocked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramLocked.to_dict()
        createdRamLocked = RamLocked.__init_from_dict__(validDict)
        assert isinstance(createdRamLocked, RamLocked)
        assert createdRamLocked == self.ramLocked
        assert createdRamLocked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamLocked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamLocked = RamLocked.__init_from_json__(self.ramLocked.to_json())
        assert isinstance(createdRamLocked, RamLocked)
        assert createdRamLocked == self.ramLocked

        with self.assertRaises(TypeError):
            RamLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamLocked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamLocked = RamLocked.__init_from_bytes__(self.ramLocked.to_bytes())
        assert isinstance(createdRamLocked, RamLocked)
        assert createdRamLocked == self.ramLocked

        with self.assertRaises(TypeError):
            RamLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamLocked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramLocked, attributeName, newValue)
            assert getattr(self.ramLocked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramLocked, attributeName, badValue)
            assert getattr(self.ramLocked, attributeName) == newValue

            self.ramLocked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramLocked, attributeName, newValue)
            self.ramLocked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramLocked.check_attributes_conformity() == True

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
            value = getattr(self.ramLocked, attributeName)
            setattr(self.ramLocked, f"_{attributeName}", badValue)
            assert getattr(self.ramLocked, f"check_{attributeName}_conformity")() == False
            assert self.ramLocked.check_attributes_conformity() == False
            assert self.ramLocked.isConform == False
            assert str(self.ramLocked) == NOT_CONFORM_TEXT

            setattr(self.ramLocked, f"_{attributeName}", value)
            assert getattr(self.ramLocked, f"check_{attributeName}_conformity")() == True
            assert self.ramLocked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramLocked.set_target_from_instance(source) == True
        assert self.ramLocked.targetId == 55
        assert self.ramLocked.targetClassUuid == source.uuid
        assert self.ramLocked.targetClassName == source.className
        assert self.ramLocked.targetClassId == 12
        assert self.ramLocked.targetClassCode == 0x120
        assert self.ramLocked.targetComponentName == source.componentName
        assert self.ramLocked.targetComponentType == source.componentType
        assert self.ramLocked.targetSystemId == source.systemId
        assert self.ramLocked.targetFolderPath == ""
        assert self.ramLocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramLocked.set_target_from_instance(badSource) == False
        assert self.ramLocked.targetId == 55

        source._componentName = 123
        assert self.ramLocked.set_target_from_instance(source) == False

        self.ramLocked.lock()
        assert self.ramLocked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramLocked.set_target_from_component(source) == True
        assert self.ramLocked.targetId == 55
        assert self.ramLocked.targetClassUuid == source.uuid
        assert self.ramLocked.targetClassName == source.className
        assert self.ramLocked.targetClassId == 12
        assert self.ramLocked.targetClassCode == 0x120
        assert self.ramLocked.targetComponentName == source.componentName
        assert self.ramLocked.targetComponentType == source.componentType
        assert self.ramLocked.targetSystemId == source.systemId
        assert self.ramLocked.targetFolderPath == ""
        assert self.ramLocked.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramLocked.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramLocked.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramLocked.set_target_from_component(badSource) == False
        assert self.ramLocked.targetId == 55

        source._componentName = 123
        assert self.ramLocked.set_target_from_component(source) == False

        self.ramLocked.lock()
        assert self.ramLocked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramLocked.update({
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
        assert self.ramLocked.stateName == "isActive"
        assert self.ramLocked.oldState == "old"
        assert self.ramLocked.newState == "new"
        assert self.ramLocked.targetFolderPath == "data/new"
        assert self.ramLocked.targetFolderName == "new"
        assert self.ramLocked.targetFolderSize == 200
        assert self.ramLocked.targetFolderFileCount == 13
        assert self.ramLocked.targetStockageTotalMemory == 2000
        assert self.ramLocked.targetStockageAvailableMemory == 100
        assert self.ramLocked.targetStockageUsagePercentage == 95.5
        assert self.ramLocked.targetComponentName == "new component"
        assert self.ramLocked.targetComponentType == "soundCard"
        assert self.ramLocked.targetSystemId == 8
        assert self.ramLocked.targetId == 43
        assert self.ramLocked.targetClassUuid == "new-target-uuid"
        assert self.ramLocked.targetClassName == "NewTarget"
        assert self.ramLocked.targetClassId == 11
        assert self.ramLocked.targetClassCode == 257
        assert self.ramLocked.description == "updated"

        assert self.ramLocked.update({"unknownKey": 1}) == False
        assert self.ramLocked.update("not_a_dict") == False
        assert self.ramLocked.update({"readOnly": True}) == True
        assert self.ramLocked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramLocked.to_dict()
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
        assert data["checksum"] == self.ramLocked.checksum
        assert "checksum" not in self.ramLocked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamLocked(readOnly=False)
        assert target.from_dict(self.ramLocked.to_dict()) == True
        assert target == self.ramLocked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramLocked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramLocked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramLocked)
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
        assert self.ramLocked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramLocked.uuid == "restored-uuid"
        assert self.ramLocked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramLocked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramLocked.checksum
        assert self.ramLocked.restore_identity({}) == False
        assert self.ramLocked.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramLocked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramLocked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramLocked.clone()
            assert clone.uuid != self.ramLocked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramLocked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamLocked = self.build_ramLocked(readOnly=True)
        assert lockedRamLocked.unlock() == True
        assert lockedRamLocked.instanceVersion == 2
        assert lockedRamLocked.unlock() == False
        assert lockedRamLocked.instanceVersion == 2
