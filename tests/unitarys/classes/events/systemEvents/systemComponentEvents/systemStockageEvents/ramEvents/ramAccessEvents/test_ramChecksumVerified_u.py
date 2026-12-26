"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramChecksumVerified import *

class Test_ramChecksumVerified_u(unittest.TestCase):
    """
        testing class of the RamChecksumVerified

            attribute:
                ramChecksumVerified: class to test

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
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_ramChecksumVerified(self, readOnly: bool = False):
        return RamChecksumVerified(
            id=1,
            isValid=False,
            accessorName="test user",
            accessType="read",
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
            eventType="ramChecksumVerified",
            event="ram checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamChecksumVerified",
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
            self.ramChecksumVerified = self.build_ramChecksumVerified()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramChecksumVerified, RamChecksumVerified)
        assert isinstance(self.ramChecksumVerified, RamAccessEvent)
        assert isinstance(self.ramChecksumVerified, RamEvent)
        assert isinstance(self.ramChecksumVerified, SystemStockageChecksumVerified)
        assert isinstance(self.ramChecksumVerified, SystemStockageAccessEvent)
        assert isinstance(self.ramChecksumVerified, SystemStockageEvent)
        assert isinstance(self.ramChecksumVerified, FolderChecksumVerified)
        assert isinstance(self.ramChecksumVerified, FolderAccessEvent)
        assert isinstance(self.ramChecksumVerified, FolderEvent)
        assert isinstance(self.ramChecksumVerified, SystemComponentChecksumVerified)
        assert isinstance(self.ramChecksumVerified, SystemComponentAccessEvent)
        assert isinstance(self.ramChecksumVerified, SystemComponentEvent)
        assert isinstance(self.ramChecksumVerified, ClassAccessEvent)
        assert isinstance(self.ramChecksumVerified, ClassEvent)
        assert isinstance(self.ramChecksumVerified, Event)
        assert isinstance(self.ramChecksumVerified, MainClass)
        assert isinstance(self.ramChecksumVerified, Exception)

        assert self.ramChecksumVerified.id == 1
        assert self.ramChecksumVerified.isValid == False
        assert self.ramChecksumVerified.accessorName == "test user"
        assert self.ramChecksumVerified.accessType == "read"
        assert self.ramChecksumVerified.targetFolderPath == "data/disk"
        assert self.ramChecksumVerified.targetFolderName == "disk"
        assert self.ramChecksumVerified.targetFolderSize == 100
        assert self.ramChecksumVerified.targetFolderFileCount == 12
        assert self.ramChecksumVerified.targetStockageTotalMemory == 1000
        assert self.ramChecksumVerified.targetStockageAvailableMemory == 750
        assert self.ramChecksumVerified.targetStockageUsagePercentage == 25.0
        assert self.ramChecksumVerified.targetComponentName == "test component"
        assert self.ramChecksumVerified.targetComponentType == "graphicCard"
        assert self.ramChecksumVerified.targetSystemId == 7
        assert self.ramChecksumVerified.targetId == 42
        assert self.ramChecksumVerified.targetClassUuid == "test-target-uuid-1234"
        assert self.ramChecksumVerified.targetClassName == "TestTarget"
        assert self.ramChecksumVerified.targetClassId == 10
        assert self.ramChecksumVerified.targetClassCode == 256
        assert self.ramChecksumVerified.eventType == "ramChecksumVerified"
        assert self.ramChecksumVerified.event == "ram checksum verified"
        assert self.ramChecksumVerified.classType == "RamChecksumVerified"
        assert self.ramChecksumVerified.className == "RamChecksumVerified"
        assert self.ramChecksumVerified.isConform == True

    def test_creation(self):
        defaultRamChecksumVerified = RamChecksumVerified()
        assert defaultRamChecksumVerified.id == 0
        assert defaultRamChecksumVerified.readOnly == True
        assert defaultRamChecksumVerified.isValid == True
        assert defaultRamChecksumVerified.accessorName == ""
        assert defaultRamChecksumVerified.accessType == "verify"
        assert defaultRamChecksumVerified.targetFolderPath == ""
        assert defaultRamChecksumVerified.targetFolderName == ""
        assert defaultRamChecksumVerified.targetFolderSize == -1
        assert defaultRamChecksumVerified.targetFolderFileCount == -1
        assert defaultRamChecksumVerified.targetStockageTotalMemory == -1
        assert defaultRamChecksumVerified.targetStockageAvailableMemory == -1
        assert defaultRamChecksumVerified.targetStockageUsagePercentage == -1.0
        assert defaultRamChecksumVerified.targetComponentName == ""
        assert defaultRamChecksumVerified.targetComponentType == ""
        assert defaultRamChecksumVerified.targetSystemId == 0
        assert defaultRamChecksumVerified.targetId == 0
        assert defaultRamChecksumVerified.targetClassUuid == ""
        assert defaultRamChecksumVerified.targetClassName == ""
        assert defaultRamChecksumVerified.targetClassId == 0
        assert defaultRamChecksumVerified.targetClassCode == 0
        assert defaultRamChecksumVerified.eventType == "ramAccessEvent"
        assert defaultRamChecksumVerified.event == "ram checksum verified"
        assert defaultRamChecksumVerified.eventCode == 0
        assert defaultRamChecksumVerified.eventLevel == 0
        assert defaultRamChecksumVerified.classType == "RamChecksumVerified"
        assert defaultRamChecksumVerified.className == "RamChecksumVerified"
        assert defaultRamChecksumVerified.isConform == True

        with self.assertRaises(RamChecksumVerified):
            raise defaultRamChecksumVerified
        with self.assertRaises(RamAccessEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(RamEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(SystemStockageChecksumVerified):
            raise defaultRamChecksumVerified
        with self.assertRaises(SystemStockageAccessEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(FolderChecksumVerified):
            raise defaultRamChecksumVerified
        with self.assertRaises(FolderAccessEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(FolderEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(SystemComponentChecksumVerified):
            raise defaultRamChecksumVerified
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(ClassEvent):
            raise defaultRamChecksumVerified
        with self.assertRaises(Event):
            raise defaultRamChecksumVerified

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
            ("accessorName", 123),
            ("accessType", 123),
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
                RamChecksumVerified(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramChecksumVerified.to_dict()
        createdRamChecksumVerified = RamChecksumVerified.__init_from_dict__(validDict)
        assert isinstance(createdRamChecksumVerified, RamChecksumVerified)
        assert createdRamChecksumVerified == self.ramChecksumVerified
        assert createdRamChecksumVerified.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamChecksumVerified.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamChecksumVerified = RamChecksumVerified.__init_from_json__(self.ramChecksumVerified.to_json())
        assert isinstance(createdRamChecksumVerified, RamChecksumVerified)
        assert createdRamChecksumVerified == self.ramChecksumVerified

        with self.assertRaises(TypeError):
            RamChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamChecksumVerified.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamChecksumVerified = RamChecksumVerified.__init_from_bytes__(self.ramChecksumVerified.to_bytes())
        assert isinstance(createdRamChecksumVerified, RamChecksumVerified)
        assert createdRamChecksumVerified == self.ramChecksumVerified

        with self.assertRaises(TypeError):
            RamChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamChecksumVerified.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isValid", True, "bad_bool"),
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.ramChecksumVerified, attributeName, newValue)
            assert getattr(self.ramChecksumVerified, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramChecksumVerified, attributeName, badValue)
            assert getattr(self.ramChecksumVerified, attributeName) == newValue

            self.ramChecksumVerified.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramChecksumVerified, attributeName, newValue)
            self.ramChecksumVerified.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramChecksumVerified.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.ramChecksumVerified, attributeName)
            setattr(self.ramChecksumVerified, f"_{attributeName}", badValue)
            assert getattr(self.ramChecksumVerified, f"check_{attributeName}_conformity")() == False
            assert self.ramChecksumVerified.check_attributes_conformity() == False
            assert self.ramChecksumVerified.isConform == False
            assert str(self.ramChecksumVerified) == NOT_CONFORM_TEXT

            setattr(self.ramChecksumVerified, f"_{attributeName}", value)
            assert getattr(self.ramChecksumVerified, f"check_{attributeName}_conformity")() == True
            assert self.ramChecksumVerified.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramChecksumVerified.set_target_from_instance(source) == True
        assert self.ramChecksumVerified.targetId == 55
        assert self.ramChecksumVerified.targetClassUuid == source.uuid
        assert self.ramChecksumVerified.targetClassName == source.className
        assert self.ramChecksumVerified.targetClassId == 12
        assert self.ramChecksumVerified.targetClassCode == 0x120
        assert self.ramChecksumVerified.targetComponentName == source.componentName
        assert self.ramChecksumVerified.targetComponentType == source.componentType
        assert self.ramChecksumVerified.targetSystemId == source.systemId
        assert self.ramChecksumVerified.targetFolderPath == ""
        assert self.ramChecksumVerified.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramChecksumVerified.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramChecksumVerified.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramChecksumVerified.set_target_from_instance(badSource) == False
        assert self.ramChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.ramChecksumVerified.set_target_from_instance(source) == False

        self.ramChecksumVerified.lock()
        assert self.ramChecksumVerified.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramChecksumVerified.set_target_from_component(source) == True
        assert self.ramChecksumVerified.targetId == 55
        assert self.ramChecksumVerified.targetClassUuid == source.uuid
        assert self.ramChecksumVerified.targetClassName == source.className
        assert self.ramChecksumVerified.targetClassId == 12
        assert self.ramChecksumVerified.targetClassCode == 0x120
        assert self.ramChecksumVerified.targetComponentName == source.componentName
        assert self.ramChecksumVerified.targetComponentType == source.componentType
        assert self.ramChecksumVerified.targetSystemId == source.systemId
        assert self.ramChecksumVerified.targetFolderPath == ""
        assert self.ramChecksumVerified.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramChecksumVerified.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramChecksumVerified.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramChecksumVerified.set_target_from_component(badSource) == False
        assert self.ramChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.ramChecksumVerified.set_target_from_component(source) == False

        self.ramChecksumVerified.lock()
        assert self.ramChecksumVerified.set_target_from_component(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.ramChecksumVerified.verify_instance_checksum(source, source.checksum) == True
        assert self.ramChecksumVerified.isValid == True
        assert self.ramChecksumVerified.targetId == 55
        assert self.ramChecksumVerified.verify_instance_checksum(source, "bad checksum") == True
        assert self.ramChecksumVerified.isValid == False
        assert self.ramChecksumVerified.verify_instance_checksum(source, 123) == False
        assert self.ramChecksumVerified.verify_instance_checksum(SystemStockage(), "bad checksum") == False

        source._componentName = 123
        assert self.ramChecksumVerified.verify_instance_checksum(source, "bad checksum") == False

        self.ramChecksumVerified.lock()
        assert self.ramChecksumVerified.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.ramChecksumVerified.update({
            "isValid": True,
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.ramChecksumVerified.isValid == True
        assert self.ramChecksumVerified.accessorName == "new user"
        assert self.ramChecksumVerified.accessType == "write"
        assert self.ramChecksumVerified.targetFolderPath == "data/new"
        assert self.ramChecksumVerified.targetFolderName == "new"
        assert self.ramChecksumVerified.targetFolderSize == 200
        assert self.ramChecksumVerified.targetFolderFileCount == 13
        assert self.ramChecksumVerified.targetStockageTotalMemory == 2000
        assert self.ramChecksumVerified.targetStockageAvailableMemory == 100
        assert self.ramChecksumVerified.targetStockageUsagePercentage == 95.5
        assert self.ramChecksumVerified.targetComponentName == "new component"
        assert self.ramChecksumVerified.targetComponentType == "soundCard"
        assert self.ramChecksumVerified.targetSystemId == 8
        assert self.ramChecksumVerified.targetId == 43
        assert self.ramChecksumVerified.targetClassUuid == "new-target-uuid"
        assert self.ramChecksumVerified.targetClassName == "NewTarget"
        assert self.ramChecksumVerified.targetClassId == 11
        assert self.ramChecksumVerified.targetClassCode == 257
        assert self.ramChecksumVerified.description == "updated"

        assert self.ramChecksumVerified.update({"unknownKey": 1}) == False
        assert self.ramChecksumVerified.update("not_a_dict") == False
        assert self.ramChecksumVerified.update({"readOnly": True}) == True
        assert self.ramChecksumVerified.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramChecksumVerified.to_dict()
        assert data["isValid"] == False
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.ramChecksumVerified.checksum
        assert "checksum" not in self.ramChecksumVerified.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamChecksumVerified(readOnly=False)
        assert target.from_dict(self.ramChecksumVerified.to_dict()) == True
        assert target == self.ramChecksumVerified

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramChecksumVerified.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramChecksumVerified.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramChecksumVerified)
        assert "isValid: False" in text
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.ramChecksumVerified.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramChecksumVerified.uuid == "restored-uuid"
        assert self.ramChecksumVerified.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramChecksumVerified.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramChecksumVerified.checksum
        assert self.ramChecksumVerified.restore_identity({}) == False
        assert self.ramChecksumVerified.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramChecksumVerified.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramChecksumVerified.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramChecksumVerified.clone()
            assert clone.uuid != self.ramChecksumVerified.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramChecksumVerified.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamChecksumVerified = self.build_ramChecksumVerified(readOnly=True)
        assert lockedRamChecksumVerified.unlock() == True
        assert lockedRamChecksumVerified.instanceVersion == 2
        assert lockedRamChecksumVerified.unlock() == False
        assert lockedRamChecksumVerified.instanceVersion == 2
