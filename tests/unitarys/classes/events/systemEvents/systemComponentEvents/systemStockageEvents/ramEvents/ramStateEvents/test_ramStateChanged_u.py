"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramStateChanged import *

class Test_ramStateChanged_u(unittest.TestCase):
    """
        testing class of the RamStateChanged

            attribute:
                ramStateChanged: class to test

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

    def build_ramStateChanged(self, readOnly: bool = False):
        return RamStateChanged(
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
            eventType="ramStateChanged",
            event="ram state changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamStateChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamStateChanged",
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
            self.ramStateChanged = self.build_ramStateChanged()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramStateChanged, RamStateChanged)
        assert isinstance(self.ramStateChanged, RamStateEvent)
        assert isinstance(self.ramStateChanged, RamEvent)
        assert isinstance(self.ramStateChanged, SystemStockageStateChanged)
        assert isinstance(self.ramStateChanged, SystemStockageStateEvent)
        assert isinstance(self.ramStateChanged, SystemStockageEvent)
        assert isinstance(self.ramStateChanged, FolderStateChanged)
        assert isinstance(self.ramStateChanged, FolderStateEvent)
        assert isinstance(self.ramStateChanged, FolderEvent)
        assert isinstance(self.ramStateChanged, SystemComponentStateChanged)
        assert isinstance(self.ramStateChanged, SystemComponentStateEvent)
        assert isinstance(self.ramStateChanged, SystemComponentEvent)
        assert isinstance(self.ramStateChanged, ClassStateEvent)
        assert isinstance(self.ramStateChanged, ClassEvent)
        assert isinstance(self.ramStateChanged, Event)
        assert isinstance(self.ramStateChanged, MainClass)
        assert isinstance(self.ramStateChanged, Exception)

        assert self.ramStateChanged.id == 1
        assert self.ramStateChanged.stateName == "readOnly"
        assert self.ramStateChanged.oldState == "False"
        assert self.ramStateChanged.newState == "True"
        assert self.ramStateChanged.targetFolderPath == "data/disk"
        assert self.ramStateChanged.targetFolderName == "disk"
        assert self.ramStateChanged.targetFolderSize == 100
        assert self.ramStateChanged.targetFolderFileCount == 12
        assert self.ramStateChanged.targetStockageTotalMemory == 1000
        assert self.ramStateChanged.targetStockageAvailableMemory == 750
        assert self.ramStateChanged.targetStockageUsagePercentage == 25.0
        assert self.ramStateChanged.targetComponentName == "test component"
        assert self.ramStateChanged.targetComponentType == "graphicCard"
        assert self.ramStateChanged.targetSystemId == 7
        assert self.ramStateChanged.targetId == 42
        assert self.ramStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.ramStateChanged.targetClassName == "TestTarget"
        assert self.ramStateChanged.targetClassId == 10
        assert self.ramStateChanged.targetClassCode == 256
        assert self.ramStateChanged.eventType == "ramStateChanged"
        assert self.ramStateChanged.event == "ram state changed"
        assert self.ramStateChanged.classType == "RamStateChanged"
        assert self.ramStateChanged.className == "RamStateChanged"
        assert self.ramStateChanged.isConform == True

    def test_creation(self):
        defaultRamStateChanged = RamStateChanged()
        assert defaultRamStateChanged.id == 0
        assert defaultRamStateChanged.readOnly == True
        assert defaultRamStateChanged.stateName == ""
        assert defaultRamStateChanged.oldState == ""
        assert defaultRamStateChanged.newState == ""
        assert defaultRamStateChanged.targetFolderPath == ""
        assert defaultRamStateChanged.targetFolderName == ""
        assert defaultRamStateChanged.targetFolderSize == -1
        assert defaultRamStateChanged.targetFolderFileCount == -1
        assert defaultRamStateChanged.targetStockageTotalMemory == -1
        assert defaultRamStateChanged.targetStockageAvailableMemory == -1
        assert defaultRamStateChanged.targetStockageUsagePercentage == -1.0
        assert defaultRamStateChanged.targetComponentName == ""
        assert defaultRamStateChanged.targetComponentType == ""
        assert defaultRamStateChanged.targetSystemId == 0
        assert defaultRamStateChanged.targetId == 0
        assert defaultRamStateChanged.targetClassUuid == ""
        assert defaultRamStateChanged.targetClassName == ""
        assert defaultRamStateChanged.targetClassId == 0
        assert defaultRamStateChanged.targetClassCode == 0
        assert defaultRamStateChanged.eventType == "ramStateEvent"
        assert defaultRamStateChanged.event == "ram state changed"
        assert defaultRamStateChanged.eventCode == 0
        assert defaultRamStateChanged.eventLevel == 0
        assert defaultRamStateChanged.classType == "RamStateChanged"
        assert defaultRamStateChanged.className == "RamStateChanged"
        assert defaultRamStateChanged.isConform == True

        with self.assertRaises(RamStateChanged):
            raise defaultRamStateChanged
        with self.assertRaises(RamStateEvent):
            raise defaultRamStateChanged
        with self.assertRaises(RamEvent):
            raise defaultRamStateChanged
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultRamStateChanged
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamStateChanged
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamStateChanged
        with self.assertRaises(FolderStateChanged):
            raise defaultRamStateChanged
        with self.assertRaises(FolderStateEvent):
            raise defaultRamStateChanged
        with self.assertRaises(FolderEvent):
            raise defaultRamStateChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultRamStateChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamStateChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultRamStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultRamStateChanged
        with self.assertRaises(Event):
            raise defaultRamStateChanged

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
                RamStateChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramStateChanged.to_dict()
        createdRamStateChanged = RamStateChanged.__init_from_dict__(validDict)
        assert isinstance(createdRamStateChanged, RamStateChanged)
        assert createdRamStateChanged == self.ramStateChanged
        assert createdRamStateChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamStateChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamStateChanged = RamStateChanged.__init_from_json__(self.ramStateChanged.to_json())
        assert isinstance(createdRamStateChanged, RamStateChanged)
        assert createdRamStateChanged == self.ramStateChanged

        with self.assertRaises(TypeError):
            RamStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamStateChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamStateChanged = RamStateChanged.__init_from_bytes__(self.ramStateChanged.to_bytes())
        assert isinstance(createdRamStateChanged, RamStateChanged)
        assert createdRamStateChanged == self.ramStateChanged

        with self.assertRaises(TypeError):
            RamStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamStateChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramStateChanged, attributeName, newValue)
            assert getattr(self.ramStateChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramStateChanged, attributeName, badValue)
            assert getattr(self.ramStateChanged, attributeName) == newValue

            self.ramStateChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramStateChanged, attributeName, newValue)
            self.ramStateChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramStateChanged.check_attributes_conformity() == True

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
            value = getattr(self.ramStateChanged, attributeName)
            setattr(self.ramStateChanged, f"_{attributeName}", badValue)
            assert getattr(self.ramStateChanged, f"check_{attributeName}_conformity")() == False
            assert self.ramStateChanged.check_attributes_conformity() == False
            assert self.ramStateChanged.isConform == False
            assert str(self.ramStateChanged) == NOT_CONFORM_TEXT

            setattr(self.ramStateChanged, f"_{attributeName}", value)
            assert getattr(self.ramStateChanged, f"check_{attributeName}_conformity")() == True
            assert self.ramStateChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramStateChanged.set_target_from_instance(source) == True
        assert self.ramStateChanged.targetId == 55
        assert self.ramStateChanged.targetClassUuid == source.uuid
        assert self.ramStateChanged.targetClassName == source.className
        assert self.ramStateChanged.targetClassId == 12
        assert self.ramStateChanged.targetClassCode == 0x120
        assert self.ramStateChanged.targetComponentName == source.componentName
        assert self.ramStateChanged.targetComponentType == source.componentType
        assert self.ramStateChanged.targetSystemId == source.systemId
        assert self.ramStateChanged.targetFolderPath == ""
        assert self.ramStateChanged.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStateChanged.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStateChanged.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStateChanged.set_target_from_instance(badSource) == False
        assert self.ramStateChanged.targetId == 55

        source._componentName = 123
        assert self.ramStateChanged.set_target_from_instance(source) == False

        self.ramStateChanged.lock()
        assert self.ramStateChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramStateChanged.set_target_from_component(source) == True
        assert self.ramStateChanged.targetId == 55
        assert self.ramStateChanged.targetClassUuid == source.uuid
        assert self.ramStateChanged.targetClassName == source.className
        assert self.ramStateChanged.targetClassId == 12
        assert self.ramStateChanged.targetClassCode == 0x120
        assert self.ramStateChanged.targetComponentName == source.componentName
        assert self.ramStateChanged.targetComponentType == source.componentType
        assert self.ramStateChanged.targetSystemId == source.systemId
        assert self.ramStateChanged.targetFolderPath == ""
        assert self.ramStateChanged.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramStateChanged.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramStateChanged.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramStateChanged.set_target_from_component(badSource) == False
        assert self.ramStateChanged.targetId == 55

        source._componentName = 123
        assert self.ramStateChanged.set_target_from_component(source) == False

        self.ramStateChanged.lock()
        assert self.ramStateChanged.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramStateChanged.update({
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
        assert self.ramStateChanged.stateName == "isActive"
        assert self.ramStateChanged.oldState == "old"
        assert self.ramStateChanged.newState == "new"
        assert self.ramStateChanged.targetFolderPath == "data/new"
        assert self.ramStateChanged.targetFolderName == "new"
        assert self.ramStateChanged.targetFolderSize == 200
        assert self.ramStateChanged.targetFolderFileCount == 13
        assert self.ramStateChanged.targetStockageTotalMemory == 2000
        assert self.ramStateChanged.targetStockageAvailableMemory == 100
        assert self.ramStateChanged.targetStockageUsagePercentage == 95.5
        assert self.ramStateChanged.targetComponentName == "new component"
        assert self.ramStateChanged.targetComponentType == "soundCard"
        assert self.ramStateChanged.targetSystemId == 8
        assert self.ramStateChanged.targetId == 43
        assert self.ramStateChanged.targetClassUuid == "new-target-uuid"
        assert self.ramStateChanged.targetClassName == "NewTarget"
        assert self.ramStateChanged.targetClassId == 11
        assert self.ramStateChanged.targetClassCode == 257
        assert self.ramStateChanged.description == "updated"

        assert self.ramStateChanged.update({"unknownKey": 1}) == False
        assert self.ramStateChanged.update("not_a_dict") == False
        assert self.ramStateChanged.update({"readOnly": True}) == True
        assert self.ramStateChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramStateChanged.to_dict()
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
        assert data["checksum"] == self.ramStateChanged.checksum
        assert "checksum" not in self.ramStateChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamStateChanged(readOnly=False)
        assert target.from_dict(self.ramStateChanged.to_dict()) == True
        assert target == self.ramStateChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramStateChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramStateChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramStateChanged)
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
        assert self.ramStateChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramStateChanged.uuid == "restored-uuid"
        assert self.ramStateChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramStateChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramStateChanged.checksum
        assert self.ramStateChanged.restore_identity({}) == False
        assert self.ramStateChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramStateChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramStateChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramStateChanged.clone()
            assert clone.uuid != self.ramStateChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramStateChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamStateChanged = self.build_ramStateChanged(readOnly=True)
        assert lockedRamStateChanged.unlock() == True
        assert lockedRamStateChanged.instanceVersion == 2
        assert lockedRamStateChanged.unlock() == False
        assert lockedRamStateChanged.instanceVersion == 2
