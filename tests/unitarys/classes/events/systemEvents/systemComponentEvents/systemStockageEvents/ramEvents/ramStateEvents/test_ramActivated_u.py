"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramActivated import *

class Test_ramActivated_u(unittest.TestCase):
    """
        testing class of the RamActivated

            attribute:
                ramActivated: class to test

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

    def build_ramActivated(self, readOnly: bool = False):
        return RamActivated(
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
            eventType="ramActivated",
            event="ram activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamActivated",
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
            self.ramActivated = self.build_ramActivated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramActivated, RamActivated)
        assert isinstance(self.ramActivated, RamStateChanged)
        assert isinstance(self.ramActivated, RamStateEvent)
        assert isinstance(self.ramActivated, RamEvent)
        assert isinstance(self.ramActivated, SystemStockageActivated)
        assert isinstance(self.ramActivated, SystemStockageStateChanged)
        assert isinstance(self.ramActivated, SystemStockageStateEvent)
        assert isinstance(self.ramActivated, SystemStockageEvent)
        assert isinstance(self.ramActivated, FolderActivated)
        assert isinstance(self.ramActivated, FolderStateChanged)
        assert isinstance(self.ramActivated, FolderStateEvent)
        assert isinstance(self.ramActivated, FolderEvent)
        assert isinstance(self.ramActivated, SystemComponentActivated)
        assert isinstance(self.ramActivated, SystemComponentStateChanged)
        assert isinstance(self.ramActivated, SystemComponentStateEvent)
        assert isinstance(self.ramActivated, SystemComponentEvent)
        assert isinstance(self.ramActivated, ClassStateEvent)
        assert isinstance(self.ramActivated, ClassEvent)
        assert isinstance(self.ramActivated, Event)
        assert isinstance(self.ramActivated, MainClass)
        assert isinstance(self.ramActivated, Exception)

        assert self.ramActivated.id == 1
        assert self.ramActivated.stateName == "readOnly"
        assert self.ramActivated.oldState == "False"
        assert self.ramActivated.newState == "True"
        assert self.ramActivated.targetFolderPath == "data/disk"
        assert self.ramActivated.targetFolderName == "disk"
        assert self.ramActivated.targetFolderSize == 100
        assert self.ramActivated.targetFolderFileCount == 12
        assert self.ramActivated.targetStockageTotalMemory == 1000
        assert self.ramActivated.targetStockageAvailableMemory == 750
        assert self.ramActivated.targetStockageUsagePercentage == 25.0
        assert self.ramActivated.targetComponentName == "test component"
        assert self.ramActivated.targetComponentType == "graphicCard"
        assert self.ramActivated.targetSystemId == 7
        assert self.ramActivated.targetId == 42
        assert self.ramActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.ramActivated.targetClassName == "TestTarget"
        assert self.ramActivated.targetClassId == 10
        assert self.ramActivated.targetClassCode == 256
        assert self.ramActivated.eventType == "ramActivated"
        assert self.ramActivated.event == "ram activated"
        assert self.ramActivated.classType == "RamActivated"
        assert self.ramActivated.className == "RamActivated"
        assert self.ramActivated.isConform == True

    def test_creation(self):
        defaultRamActivated = RamActivated()
        assert defaultRamActivated.id == 0
        assert defaultRamActivated.readOnly == True
        assert defaultRamActivated.stateName == "isActive"
        assert defaultRamActivated.oldState == "False"
        assert defaultRamActivated.newState == "True"
        assert defaultRamActivated.targetFolderPath == ""
        assert defaultRamActivated.targetFolderName == ""
        assert defaultRamActivated.targetFolderSize == -1
        assert defaultRamActivated.targetFolderFileCount == -1
        assert defaultRamActivated.targetStockageTotalMemory == -1
        assert defaultRamActivated.targetStockageAvailableMemory == -1
        assert defaultRamActivated.targetStockageUsagePercentage == -1.0
        assert defaultRamActivated.targetComponentName == ""
        assert defaultRamActivated.targetComponentType == ""
        assert defaultRamActivated.targetSystemId == 0
        assert defaultRamActivated.targetId == 0
        assert defaultRamActivated.targetClassUuid == ""
        assert defaultRamActivated.targetClassName == ""
        assert defaultRamActivated.targetClassId == 0
        assert defaultRamActivated.targetClassCode == 0
        assert defaultRamActivated.eventType == "ramStateEvent"
        assert defaultRamActivated.event == "ram activated"
        assert defaultRamActivated.eventCode == 0
        assert defaultRamActivated.eventLevel == 0
        assert defaultRamActivated.classType == "RamActivated"
        assert defaultRamActivated.className == "RamActivated"
        assert defaultRamActivated.isConform == True

        with self.assertRaises(RamActivated):
            raise defaultRamActivated
        with self.assertRaises(RamStateChanged):
            raise defaultRamActivated
        with self.assertRaises(RamStateEvent):
            raise defaultRamActivated
        with self.assertRaises(RamEvent):
            raise defaultRamActivated
        with self.assertRaises(SystemStockageActivated):
            raise defaultRamActivated
        with self.assertRaises(SystemStockageStateChanged):
            raise defaultRamActivated
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamActivated
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamActivated
        with self.assertRaises(FolderActivated):
            raise defaultRamActivated
        with self.assertRaises(FolderStateChanged):
            raise defaultRamActivated
        with self.assertRaises(FolderStateEvent):
            raise defaultRamActivated
        with self.assertRaises(FolderEvent):
            raise defaultRamActivated
        with self.assertRaises(SystemComponentActivated):
            raise defaultRamActivated
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultRamActivated
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamActivated
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultRamActivated
        with self.assertRaises(ClassEvent):
            raise defaultRamActivated
        with self.assertRaises(Event):
            raise defaultRamActivated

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
                RamActivated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramActivated.to_dict()
        createdRamActivated = RamActivated.__init_from_dict__(validDict)
        assert isinstance(createdRamActivated, RamActivated)
        assert createdRamActivated == self.ramActivated
        assert createdRamActivated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamActivated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamActivated = RamActivated.__init_from_json__(self.ramActivated.to_json())
        assert isinstance(createdRamActivated, RamActivated)
        assert createdRamActivated == self.ramActivated

        with self.assertRaises(TypeError):
            RamActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamActivated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamActivated = RamActivated.__init_from_bytes__(self.ramActivated.to_bytes())
        assert isinstance(createdRamActivated, RamActivated)
        assert createdRamActivated == self.ramActivated

        with self.assertRaises(TypeError):
            RamActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamActivated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramActivated, attributeName, newValue)
            assert getattr(self.ramActivated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramActivated, attributeName, badValue)
            assert getattr(self.ramActivated, attributeName) == newValue

            self.ramActivated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramActivated, attributeName, newValue)
            self.ramActivated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramActivated.check_attributes_conformity() == True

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
            value = getattr(self.ramActivated, attributeName)
            setattr(self.ramActivated, f"_{attributeName}", badValue)
            assert getattr(self.ramActivated, f"check_{attributeName}_conformity")() == False
            assert self.ramActivated.check_attributes_conformity() == False
            assert self.ramActivated.isConform == False
            assert str(self.ramActivated) == NOT_CONFORM_TEXT

            setattr(self.ramActivated, f"_{attributeName}", value)
            assert getattr(self.ramActivated, f"check_{attributeName}_conformity")() == True
            assert self.ramActivated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramActivated.set_target_from_instance(source) == True
        assert self.ramActivated.targetId == 55
        assert self.ramActivated.targetClassUuid == source.uuid
        assert self.ramActivated.targetClassName == source.className
        assert self.ramActivated.targetClassId == 12
        assert self.ramActivated.targetClassCode == 0x120
        assert self.ramActivated.targetComponentName == source.componentName
        assert self.ramActivated.targetComponentType == source.componentType
        assert self.ramActivated.targetSystemId == source.systemId
        assert self.ramActivated.targetFolderPath == ""
        assert self.ramActivated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramActivated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramActivated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramActivated.set_target_from_instance(badSource) == False
        assert self.ramActivated.targetId == 55

        source._componentName = 123
        assert self.ramActivated.set_target_from_instance(source) == False

        self.ramActivated.lock()
        assert self.ramActivated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramActivated.set_target_from_component(source) == True
        assert self.ramActivated.targetId == 55
        assert self.ramActivated.targetClassUuid == source.uuid
        assert self.ramActivated.targetClassName == source.className
        assert self.ramActivated.targetClassId == 12
        assert self.ramActivated.targetClassCode == 0x120
        assert self.ramActivated.targetComponentName == source.componentName
        assert self.ramActivated.targetComponentType == source.componentType
        assert self.ramActivated.targetSystemId == source.systemId
        assert self.ramActivated.targetFolderPath == ""
        assert self.ramActivated.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramActivated.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramActivated.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramActivated.set_target_from_component(badSource) == False
        assert self.ramActivated.targetId == 55

        source._componentName = 123
        assert self.ramActivated.set_target_from_component(source) == False

        self.ramActivated.lock()
        assert self.ramActivated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramActivated.update({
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
        assert self.ramActivated.stateName == "isActive"
        assert self.ramActivated.oldState == "old"
        assert self.ramActivated.newState == "new"
        assert self.ramActivated.targetFolderPath == "data/new"
        assert self.ramActivated.targetFolderName == "new"
        assert self.ramActivated.targetFolderSize == 200
        assert self.ramActivated.targetFolderFileCount == 13
        assert self.ramActivated.targetStockageTotalMemory == 2000
        assert self.ramActivated.targetStockageAvailableMemory == 100
        assert self.ramActivated.targetStockageUsagePercentage == 95.5
        assert self.ramActivated.targetComponentName == "new component"
        assert self.ramActivated.targetComponentType == "soundCard"
        assert self.ramActivated.targetSystemId == 8
        assert self.ramActivated.targetId == 43
        assert self.ramActivated.targetClassUuid == "new-target-uuid"
        assert self.ramActivated.targetClassName == "NewTarget"
        assert self.ramActivated.targetClassId == 11
        assert self.ramActivated.targetClassCode == 257
        assert self.ramActivated.description == "updated"

        assert self.ramActivated.update({"unknownKey": 1}) == False
        assert self.ramActivated.update("not_a_dict") == False
        assert self.ramActivated.update({"readOnly": True}) == True
        assert self.ramActivated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramActivated.to_dict()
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
        assert data["checksum"] == self.ramActivated.checksum
        assert "checksum" not in self.ramActivated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamActivated(readOnly=False)
        assert target.from_dict(self.ramActivated.to_dict()) == True
        assert target == self.ramActivated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramActivated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramActivated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramActivated)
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
        assert self.ramActivated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramActivated.uuid == "restored-uuid"
        assert self.ramActivated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramActivated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramActivated.checksum
        assert self.ramActivated.restore_identity({}) == False
        assert self.ramActivated.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramActivated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramActivated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramActivated.clone()
            assert clone.uuid != self.ramActivated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramActivated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamActivated = self.build_ramActivated(readOnly=True)
        assert lockedRamActivated.unlock() == True
        assert lockedRamActivated.instanceVersion == 2
        assert lockedRamActivated.unlock() == False
        assert lockedRamActivated.instanceVersion == 2
