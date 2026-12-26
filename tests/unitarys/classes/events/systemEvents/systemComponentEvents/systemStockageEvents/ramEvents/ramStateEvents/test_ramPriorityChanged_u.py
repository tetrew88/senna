"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramPriorityChanged import *

class Test_ramPriorityChanged_u(unittest.TestCase):
    """
        testing class of the RamPriorityChanged

            attribute:
                ramPriorityChanged: class to test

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

    def build_ramPriorityChanged(self, readOnly: bool = False):
        return RamPriorityChanged(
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
            eventType="ramPriorityChanged",
            event="ram priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamPriorityChanged",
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
            self.ramPriorityChanged = self.build_ramPriorityChanged()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramPriorityChanged, RamPriorityChanged)
        assert isinstance(self.ramPriorityChanged, RamStateChanged)
        assert isinstance(self.ramPriorityChanged, RamStateEvent)
        assert isinstance(self.ramPriorityChanged, RamEvent)
        assert isinstance(self.ramPriorityChanged, SystemStockagePriorityChanged)
        assert isinstance(self.ramPriorityChanged, SystemStockageStateChanged)
        assert isinstance(self.ramPriorityChanged, SystemStockageStateEvent)
        assert isinstance(self.ramPriorityChanged, SystemStockageEvent)
        assert isinstance(self.ramPriorityChanged, FolderPriorityChanged)
        assert isinstance(self.ramPriorityChanged, FolderStateChanged)
        assert isinstance(self.ramPriorityChanged, FolderStateEvent)
        assert isinstance(self.ramPriorityChanged, FolderEvent)
        assert isinstance(self.ramPriorityChanged, SystemComponentPriorityChanged)
        assert isinstance(self.ramPriorityChanged, SystemComponentStateChanged)
        assert isinstance(self.ramPriorityChanged, SystemComponentStateEvent)
        assert isinstance(self.ramPriorityChanged, SystemComponentEvent)
        assert isinstance(self.ramPriorityChanged, ClassStateEvent)
        assert isinstance(self.ramPriorityChanged, ClassEvent)
        assert isinstance(self.ramPriorityChanged, Event)
        assert isinstance(self.ramPriorityChanged, MainClass)
        assert isinstance(self.ramPriorityChanged, Exception)

        assert self.ramPriorityChanged.id == 1
        assert self.ramPriorityChanged.stateName == "readOnly"
        assert self.ramPriorityChanged.oldState == "False"
        assert self.ramPriorityChanged.newState == "True"
        assert self.ramPriorityChanged.targetFolderPath == "data/disk"
        assert self.ramPriorityChanged.targetFolderName == "disk"
        assert self.ramPriorityChanged.targetFolderSize == 100
        assert self.ramPriorityChanged.targetFolderFileCount == 12
        assert self.ramPriorityChanged.targetStockageTotalMemory == 1000
        assert self.ramPriorityChanged.targetStockageAvailableMemory == 750
        assert self.ramPriorityChanged.targetStockageUsagePercentage == 25.0
        assert self.ramPriorityChanged.targetComponentName == "test component"
        assert self.ramPriorityChanged.targetComponentType == "graphicCard"
        assert self.ramPriorityChanged.targetSystemId == 7
        assert self.ramPriorityChanged.targetId == 42
        assert self.ramPriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.ramPriorityChanged.targetClassName == "TestTarget"
        assert self.ramPriorityChanged.targetClassId == 10
        assert self.ramPriorityChanged.targetClassCode == 256
        assert self.ramPriorityChanged.eventType == "ramPriorityChanged"
        assert self.ramPriorityChanged.event == "ram priority changed"
        assert self.ramPriorityChanged.classType == "RamPriorityChanged"
        assert self.ramPriorityChanged.className == "RamPriorityChanged"
        assert self.ramPriorityChanged.isConform == True

    def test_creation(self):
        defaultRamPriorityChanged = RamPriorityChanged()
        assert defaultRamPriorityChanged.id == 0
        assert defaultRamPriorityChanged.readOnly == True
        assert defaultRamPriorityChanged.stateName == "priority"
        assert defaultRamPriorityChanged.oldState == "0"
        assert defaultRamPriorityChanged.newState == "1"
        assert defaultRamPriorityChanged.targetFolderPath == ""
        assert defaultRamPriorityChanged.targetFolderName == ""
        assert defaultRamPriorityChanged.targetFolderSize == -1
        assert defaultRamPriorityChanged.targetFolderFileCount == -1
        assert defaultRamPriorityChanged.targetStockageTotalMemory == -1
        assert defaultRamPriorityChanged.targetStockageAvailableMemory == -1
        assert defaultRamPriorityChanged.targetStockageUsagePercentage == -1.0
        assert defaultRamPriorityChanged.targetComponentName == ""
        assert defaultRamPriorityChanged.targetComponentType == ""
        assert defaultRamPriorityChanged.targetSystemId == 0
        assert defaultRamPriorityChanged.targetId == 0
        assert defaultRamPriorityChanged.targetClassUuid == ""
        assert defaultRamPriorityChanged.targetClassName == ""
        assert defaultRamPriorityChanged.targetClassId == 0
        assert defaultRamPriorityChanged.targetClassCode == 0
        assert defaultRamPriorityChanged.eventType == "ramStateEvent"
        assert defaultRamPriorityChanged.event == "ram priority changed"
        assert defaultRamPriorityChanged.eventCode == 0
        assert defaultRamPriorityChanged.eventLevel == 0
        assert defaultRamPriorityChanged.classType == "RamPriorityChanged"
        assert defaultRamPriorityChanged.className == "RamPriorityChanged"
        assert defaultRamPriorityChanged.isConform == True

        with self.assertRaises(RamPriorityChanged):
            raise defaultRamPriorityChanged
        with self.assertRaises(RamStateChanged):
            raise defaultRamPriorityChanged
        with self.assertRaises(RamStateEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(RamEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(SystemStockagePriorityChanged):
            raise defaultRamPriorityChanged
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultRamPriorityChanged
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(FolderPriorityChanged):
            raise defaultRamPriorityChanged
        with self.assertRaises(FolderStateChanged):
            raise defaultRamPriorityChanged
        with self.assertRaises(FolderStateEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(FolderEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(SystemComponentPriorityChanged):
            raise defaultRamPriorityChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultRamPriorityChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(ClassEvent):
            raise defaultRamPriorityChanged
        with self.assertRaises(Event):
            raise defaultRamPriorityChanged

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
                RamPriorityChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramPriorityChanged.to_dict()
        createdRamPriorityChanged = RamPriorityChanged.__init_from_dict__(validDict)
        assert isinstance(createdRamPriorityChanged, RamPriorityChanged)
        assert createdRamPriorityChanged == self.ramPriorityChanged
        assert createdRamPriorityChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamPriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamPriorityChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamPriorityChanged = RamPriorityChanged.__init_from_json__(self.ramPriorityChanged.to_json())
        assert isinstance(createdRamPriorityChanged, RamPriorityChanged)
        assert createdRamPriorityChanged == self.ramPriorityChanged

        with self.assertRaises(TypeError):
            RamPriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamPriorityChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamPriorityChanged = RamPriorityChanged.__init_from_bytes__(self.ramPriorityChanged.to_bytes())
        assert isinstance(createdRamPriorityChanged, RamPriorityChanged)
        assert createdRamPriorityChanged == self.ramPriorityChanged

        with self.assertRaises(TypeError):
            RamPriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamPriorityChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramPriorityChanged, attributeName, newValue)
            assert getattr(self.ramPriorityChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramPriorityChanged, attributeName, badValue)
            assert getattr(self.ramPriorityChanged, attributeName) == newValue

            self.ramPriorityChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramPriorityChanged, attributeName, newValue)
            self.ramPriorityChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramPriorityChanged.check_attributes_conformity() == True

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
            value = getattr(self.ramPriorityChanged, attributeName)
            setattr(self.ramPriorityChanged, f"_{attributeName}", badValue)
            assert getattr(self.ramPriorityChanged, f"check_{attributeName}_conformity")() == False
            assert self.ramPriorityChanged.check_attributes_conformity() == False
            assert self.ramPriorityChanged.isConform == False
            assert str(self.ramPriorityChanged) == NOT_CONFORM_TEXT

            setattr(self.ramPriorityChanged, f"_{attributeName}", value)
            assert getattr(self.ramPriorityChanged, f"check_{attributeName}_conformity")() == True
            assert self.ramPriorityChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramPriorityChanged.set_target_from_instance(source) == True
        assert self.ramPriorityChanged.targetId == 55
        assert self.ramPriorityChanged.targetClassUuid == source.uuid
        assert self.ramPriorityChanged.targetClassName == source.className
        assert self.ramPriorityChanged.targetClassId == 12
        assert self.ramPriorityChanged.targetClassCode == 0x120
        assert self.ramPriorityChanged.targetComponentName == source.componentName
        assert self.ramPriorityChanged.targetComponentType == source.componentType
        assert self.ramPriorityChanged.targetSystemId == source.systemId
        assert self.ramPriorityChanged.targetFolderPath == ""
        assert self.ramPriorityChanged.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramPriorityChanged.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramPriorityChanged.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramPriorityChanged.set_target_from_instance(badSource) == False
        assert self.ramPriorityChanged.targetId == 55

        source._componentName = 123
        assert self.ramPriorityChanged.set_target_from_instance(source) == False

        self.ramPriorityChanged.lock()
        assert self.ramPriorityChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramPriorityChanged.set_target_from_component(source) == True
        assert self.ramPriorityChanged.targetId == 55
        assert self.ramPriorityChanged.targetClassUuid == source.uuid
        assert self.ramPriorityChanged.targetClassName == source.className
        assert self.ramPriorityChanged.targetClassId == 12
        assert self.ramPriorityChanged.targetClassCode == 0x120
        assert self.ramPriorityChanged.targetComponentName == source.componentName
        assert self.ramPriorityChanged.targetComponentType == source.componentType
        assert self.ramPriorityChanged.targetSystemId == source.systemId
        assert self.ramPriorityChanged.targetFolderPath == ""
        assert self.ramPriorityChanged.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramPriorityChanged.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramPriorityChanged.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramPriorityChanged.set_target_from_component(badSource) == False
        assert self.ramPriorityChanged.targetId == 55

        source._componentName = 123
        assert self.ramPriorityChanged.set_target_from_component(source) == False

        self.ramPriorityChanged.lock()
        assert self.ramPriorityChanged.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramPriorityChanged.update({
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
        assert self.ramPriorityChanged.stateName == "isActive"
        assert self.ramPriorityChanged.oldState == "old"
        assert self.ramPriorityChanged.newState == "new"
        assert self.ramPriorityChanged.targetFolderPath == "data/new"
        assert self.ramPriorityChanged.targetFolderName == "new"
        assert self.ramPriorityChanged.targetFolderSize == 200
        assert self.ramPriorityChanged.targetFolderFileCount == 13
        assert self.ramPriorityChanged.targetStockageTotalMemory == 2000
        assert self.ramPriorityChanged.targetStockageAvailableMemory == 100
        assert self.ramPriorityChanged.targetStockageUsagePercentage == 95.5
        assert self.ramPriorityChanged.targetComponentName == "new component"
        assert self.ramPriorityChanged.targetComponentType == "soundCard"
        assert self.ramPriorityChanged.targetSystemId == 8
        assert self.ramPriorityChanged.targetId == 43
        assert self.ramPriorityChanged.targetClassUuid == "new-target-uuid"
        assert self.ramPriorityChanged.targetClassName == "NewTarget"
        assert self.ramPriorityChanged.targetClassId == 11
        assert self.ramPriorityChanged.targetClassCode == 257
        assert self.ramPriorityChanged.description == "updated"

        assert self.ramPriorityChanged.update({"unknownKey": 1}) == False
        assert self.ramPriorityChanged.update("not_a_dict") == False
        assert self.ramPriorityChanged.update({"readOnly": True}) == True
        assert self.ramPriorityChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramPriorityChanged.to_dict()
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
        assert data["checksum"] == self.ramPriorityChanged.checksum
        assert "checksum" not in self.ramPriorityChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamPriorityChanged(readOnly=False)
        assert target.from_dict(self.ramPriorityChanged.to_dict()) == True
        assert target == self.ramPriorityChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramPriorityChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramPriorityChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramPriorityChanged)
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
        assert self.ramPriorityChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramPriorityChanged.uuid == "restored-uuid"
        assert self.ramPriorityChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramPriorityChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramPriorityChanged.checksum
        assert self.ramPriorityChanged.restore_identity({}) == False
        assert self.ramPriorityChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramPriorityChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramPriorityChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramPriorityChanged.clone()
            assert clone.uuid != self.ramPriorityChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramPriorityChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamPriorityChanged = self.build_ramPriorityChanged(readOnly=True)
        assert lockedRamPriorityChanged.unlock() == True
        assert lockedRamPriorityChanged.instanceVersion == 2
        assert lockedRamPriorityChanged.unlock() == False
        assert lockedRamPriorityChanged.instanceVersion == 2
