"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramModificationDenied import *

class Test_ramModificationDenied_u(unittest.TestCase):
    """
        testing class of the RamModificationDenied

            attribute:
                ramModificationDenied: class to test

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

    def build_ramModificationDenied(self, readOnly: bool = False):
        return RamModificationDenied(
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
            eventType="ramModificationDenied",
            event="ram modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamModificationDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamModificationDenied",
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
            self.ramModificationDenied = self.build_ramModificationDenied()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramModificationDenied, RamModificationDenied)
        assert isinstance(self.ramModificationDenied, RamStateEvent)
        assert isinstance(self.ramModificationDenied, RamEvent)
        assert isinstance(self.ramModificationDenied, SystemStockageModificationDenied)
        assert isinstance(self.ramModificationDenied, SystemStockageStateEvent)
        assert isinstance(self.ramModificationDenied, SystemStockageEvent)
        assert isinstance(self.ramModificationDenied, FolderModificationDenied)
        assert isinstance(self.ramModificationDenied, FolderStateEvent)
        assert isinstance(self.ramModificationDenied, FolderEvent)
        assert isinstance(self.ramModificationDenied, SystemComponentModificationDenied)
        assert isinstance(self.ramModificationDenied, SystemComponentStateEvent)
        assert isinstance(self.ramModificationDenied, SystemComponentEvent)
        assert isinstance(self.ramModificationDenied, ClassStateEvent)
        assert isinstance(self.ramModificationDenied, ClassEvent)
        assert isinstance(self.ramModificationDenied, Event)
        assert isinstance(self.ramModificationDenied, MainClass)
        assert isinstance(self.ramModificationDenied, Exception)

        assert self.ramModificationDenied.id == 1
        assert self.ramModificationDenied.stateName == "readOnly"
        assert self.ramModificationDenied.oldState == "False"
        assert self.ramModificationDenied.newState == "True"
        assert self.ramModificationDenied.targetFolderPath == "data/disk"
        assert self.ramModificationDenied.targetFolderName == "disk"
        assert self.ramModificationDenied.targetFolderSize == 100
        assert self.ramModificationDenied.targetFolderFileCount == 12
        assert self.ramModificationDenied.targetStockageTotalMemory == 1000
        assert self.ramModificationDenied.targetStockageAvailableMemory == 750
        assert self.ramModificationDenied.targetStockageUsagePercentage == 25.0
        assert self.ramModificationDenied.targetComponentName == "test component"
        assert self.ramModificationDenied.targetComponentType == "graphicCard"
        assert self.ramModificationDenied.targetSystemId == 7
        assert self.ramModificationDenied.targetId == 42
        assert self.ramModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.ramModificationDenied.targetClassName == "TestTarget"
        assert self.ramModificationDenied.targetClassId == 10
        assert self.ramModificationDenied.targetClassCode == 256
        assert self.ramModificationDenied.eventType == "ramModificationDenied"
        assert self.ramModificationDenied.event == "ram modification denied"
        assert self.ramModificationDenied.classType == "RamModificationDenied"
        assert self.ramModificationDenied.className == "RamModificationDenied"
        assert self.ramModificationDenied.isConform == True

    def test_creation(self):
        defaultRamModificationDenied = RamModificationDenied()
        assert defaultRamModificationDenied.id == 0
        assert defaultRamModificationDenied.readOnly == True
        assert defaultRamModificationDenied.stateName == "readOnly"
        assert defaultRamModificationDenied.oldState == "True"
        assert defaultRamModificationDenied.newState == "True"
        assert defaultRamModificationDenied.targetFolderPath == ""
        assert defaultRamModificationDenied.targetFolderName == ""
        assert defaultRamModificationDenied.targetFolderSize == -1
        assert defaultRamModificationDenied.targetFolderFileCount == -1
        assert defaultRamModificationDenied.targetStockageTotalMemory == -1
        assert defaultRamModificationDenied.targetStockageAvailableMemory == -1
        assert defaultRamModificationDenied.targetStockageUsagePercentage == -1.0
        assert defaultRamModificationDenied.targetComponentName == ""
        assert defaultRamModificationDenied.targetComponentType == ""
        assert defaultRamModificationDenied.targetSystemId == 0
        assert defaultRamModificationDenied.targetId == 0
        assert defaultRamModificationDenied.targetClassUuid == ""
        assert defaultRamModificationDenied.targetClassName == ""
        assert defaultRamModificationDenied.targetClassId == 0
        assert defaultRamModificationDenied.targetClassCode == 0
        assert defaultRamModificationDenied.eventType == "ramStateEvent"
        assert defaultRamModificationDenied.event == "ram modification denied"
        assert defaultRamModificationDenied.eventCode == 0
        assert defaultRamModificationDenied.eventLevel == 2
        assert defaultRamModificationDenied.classType == "RamModificationDenied"
        assert defaultRamModificationDenied.className == "RamModificationDenied"
        assert defaultRamModificationDenied.isConform == True

        with self.assertRaises(RamModificationDenied):
            raise defaultRamModificationDenied
        with self.assertRaises(RamStateEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(RamEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(SystemStockageModificationDenied):
            raise defaultRamModificationDenied
        with self.assertRaises(SystemStockageStateEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(FolderModificationDenied):
            raise defaultRamModificationDenied
        with self.assertRaises(FolderStateEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(FolderEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(SystemComponentModificationDenied):
            raise defaultRamModificationDenied
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(ClassStateEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(ClassEvent):
            raise defaultRamModificationDenied
        with self.assertRaises(Event):
            raise defaultRamModificationDenied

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
                RamModificationDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramModificationDenied.to_dict()
        createdRamModificationDenied = RamModificationDenied.__init_from_dict__(validDict)
        assert isinstance(createdRamModificationDenied, RamModificationDenied)
        assert createdRamModificationDenied == self.ramModificationDenied
        assert createdRamModificationDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamModificationDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamModificationDenied = RamModificationDenied.__init_from_json__(self.ramModificationDenied.to_json())
        assert isinstance(createdRamModificationDenied, RamModificationDenied)
        assert createdRamModificationDenied == self.ramModificationDenied

        with self.assertRaises(TypeError):
            RamModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamModificationDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamModificationDenied = RamModificationDenied.__init_from_bytes__(self.ramModificationDenied.to_bytes())
        assert isinstance(createdRamModificationDenied, RamModificationDenied)
        assert createdRamModificationDenied == self.ramModificationDenied

        with self.assertRaises(TypeError):
            RamModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamModificationDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramModificationDenied, attributeName, newValue)
            assert getattr(self.ramModificationDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramModificationDenied, attributeName, badValue)
            assert getattr(self.ramModificationDenied, attributeName) == newValue

            self.ramModificationDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramModificationDenied, attributeName, newValue)
            self.ramModificationDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramModificationDenied.check_attributes_conformity() == True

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
            value = getattr(self.ramModificationDenied, attributeName)
            setattr(self.ramModificationDenied, f"_{attributeName}", badValue)
            assert getattr(self.ramModificationDenied, f"check_{attributeName}_conformity")() == False
            assert self.ramModificationDenied.check_attributes_conformity() == False
            assert self.ramModificationDenied.isConform == False
            assert str(self.ramModificationDenied) == NOT_CONFORM_TEXT

            setattr(self.ramModificationDenied, f"_{attributeName}", value)
            assert getattr(self.ramModificationDenied, f"check_{attributeName}_conformity")() == True
            assert self.ramModificationDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramModificationDenied.set_target_from_instance(source) == True
        assert self.ramModificationDenied.targetId == 55
        assert self.ramModificationDenied.targetClassUuid == source.uuid
        assert self.ramModificationDenied.targetClassName == source.className
        assert self.ramModificationDenied.targetClassId == 12
        assert self.ramModificationDenied.targetClassCode == 0x120
        assert self.ramModificationDenied.targetComponentName == source.componentName
        assert self.ramModificationDenied.targetComponentType == source.componentType
        assert self.ramModificationDenied.targetSystemId == source.systemId
        assert self.ramModificationDenied.targetFolderPath == ""
        assert self.ramModificationDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramModificationDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramModificationDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramModificationDenied.set_target_from_instance(badSource) == False
        assert self.ramModificationDenied.targetId == 55

        source._componentName = 123
        assert self.ramModificationDenied.set_target_from_instance(source) == False

        self.ramModificationDenied.lock()
        assert self.ramModificationDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramModificationDenied.set_target_from_component(source) == True
        assert self.ramModificationDenied.targetId == 55
        assert self.ramModificationDenied.targetClassUuid == source.uuid
        assert self.ramModificationDenied.targetClassName == source.className
        assert self.ramModificationDenied.targetClassId == 12
        assert self.ramModificationDenied.targetClassCode == 0x120
        assert self.ramModificationDenied.targetComponentName == source.componentName
        assert self.ramModificationDenied.targetComponentType == source.componentType
        assert self.ramModificationDenied.targetSystemId == source.systemId
        assert self.ramModificationDenied.targetFolderPath == ""
        assert self.ramModificationDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramModificationDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramModificationDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramModificationDenied.set_target_from_component(badSource) == False
        assert self.ramModificationDenied.targetId == 55

        source._componentName = 123
        assert self.ramModificationDenied.set_target_from_component(source) == False

        self.ramModificationDenied.lock()
        assert self.ramModificationDenied.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramModificationDenied.update({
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
        assert self.ramModificationDenied.stateName == "isActive"
        assert self.ramModificationDenied.oldState == "old"
        assert self.ramModificationDenied.newState == "new"
        assert self.ramModificationDenied.targetFolderPath == "data/new"
        assert self.ramModificationDenied.targetFolderName == "new"
        assert self.ramModificationDenied.targetFolderSize == 200
        assert self.ramModificationDenied.targetFolderFileCount == 13
        assert self.ramModificationDenied.targetStockageTotalMemory == 2000
        assert self.ramModificationDenied.targetStockageAvailableMemory == 100
        assert self.ramModificationDenied.targetStockageUsagePercentage == 95.5
        assert self.ramModificationDenied.targetComponentName == "new component"
        assert self.ramModificationDenied.targetComponentType == "soundCard"
        assert self.ramModificationDenied.targetSystemId == 8
        assert self.ramModificationDenied.targetId == 43
        assert self.ramModificationDenied.targetClassUuid == "new-target-uuid"
        assert self.ramModificationDenied.targetClassName == "NewTarget"
        assert self.ramModificationDenied.targetClassId == 11
        assert self.ramModificationDenied.targetClassCode == 257
        assert self.ramModificationDenied.description == "updated"

        assert self.ramModificationDenied.update({"unknownKey": 1}) == False
        assert self.ramModificationDenied.update("not_a_dict") == False
        assert self.ramModificationDenied.update({"readOnly": True}) == True
        assert self.ramModificationDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramModificationDenied.to_dict()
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
        assert data["checksum"] == self.ramModificationDenied.checksum
        assert "checksum" not in self.ramModificationDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamModificationDenied(readOnly=False)
        assert target.from_dict(self.ramModificationDenied.to_dict()) == True
        assert target == self.ramModificationDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramModificationDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramModificationDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramModificationDenied)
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
        assert self.ramModificationDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramModificationDenied.uuid == "restored-uuid"
        assert self.ramModificationDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramModificationDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramModificationDenied.checksum
        assert self.ramModificationDenied.restore_identity({}) == False
        assert self.ramModificationDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramModificationDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramModificationDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramModificationDenied.clone()
            assert clone.uuid != self.ramModificationDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramModificationDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamModificationDenied = self.build_ramModificationDenied(readOnly=True)
        assert lockedRamModificationDenied.unlock() == True
        assert lockedRamModificationDenied.instanceVersion == 2
        assert lockedRamModificationDenied.unlock() == False
        assert lockedRamModificationDenied.instanceVersion == 2
