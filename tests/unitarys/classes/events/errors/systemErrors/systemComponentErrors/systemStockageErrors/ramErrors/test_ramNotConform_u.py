"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramNotConform import *

class Test_ramNotConform_u(unittest.TestCase):
    """
        testing class of the RamNotConform

            attribute:
                ramNotConform: class to test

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

    def build_ramNotConform(self, readOnly: bool = False):
        return RamNotConform(
            id=1,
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
            eventType="ramNotConform",
            event="ram not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamNotConform",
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
            self.ramNotConform = self.build_ramNotConform()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramNotConform, RamNotConform)
        assert isinstance(self.ramNotConform, RamError)
        assert isinstance(self.ramNotConform, RamEvent)
        assert isinstance(self.ramNotConform, SystemStockageNotConform)
        assert isinstance(self.ramNotConform, SystemStockageError)
        assert isinstance(self.ramNotConform, SystemStockageEvent)
        assert isinstance(self.ramNotConform, FolderNotConform)
        assert isinstance(self.ramNotConform, FolderError)
        assert isinstance(self.ramNotConform, FolderEvent)
        assert isinstance(self.ramNotConform, SystemComponentNotConform)
        assert isinstance(self.ramNotConform, SystemComponentError)
        assert isinstance(self.ramNotConform, SystemComponentEvent)
        assert isinstance(self.ramNotConform, ClassNotConform)
        assert isinstance(self.ramNotConform, ClassError)
        assert isinstance(self.ramNotConform, ClassEvent)
        assert isinstance(self.ramNotConform, Error)
        assert isinstance(self.ramNotConform, Event)
        assert isinstance(self.ramNotConform, MainClass)
        assert isinstance(self.ramNotConform, Exception)

        assert self.ramNotConform.id == 1
        assert self.ramNotConform.targetFolderPath == "data/disk"
        assert self.ramNotConform.targetFolderName == "disk"
        assert self.ramNotConform.targetFolderSize == 100
        assert self.ramNotConform.targetFolderFileCount == 12
        assert self.ramNotConform.targetStockageTotalMemory == 1000
        assert self.ramNotConform.targetStockageAvailableMemory == 750
        assert self.ramNotConform.targetStockageUsagePercentage == 25.0
        assert self.ramNotConform.targetComponentName == "test component"
        assert self.ramNotConform.targetComponentType == "graphicCard"
        assert self.ramNotConform.targetSystemId == 7
        assert self.ramNotConform.targetId == 42
        assert self.ramNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.ramNotConform.targetClassName == "TestTarget"
        assert self.ramNotConform.targetClassId == 10
        assert self.ramNotConform.targetClassCode == 256
        assert self.ramNotConform.eventType == "ramNotConform"
        assert self.ramNotConform.event == "ram not conform"
        assert self.ramNotConform.classType == "RamNotConform"
        assert self.ramNotConform.className == "RamNotConform"
        assert self.ramNotConform.isConform == True

    def test_creation(self):
        defaultRamNotConform = RamNotConform()
        assert defaultRamNotConform.id == 0
        assert defaultRamNotConform.readOnly == True
        assert defaultRamNotConform.targetFolderPath == ""
        assert defaultRamNotConform.targetFolderName == ""
        assert defaultRamNotConform.targetFolderSize == -1
        assert defaultRamNotConform.targetFolderFileCount == -1
        assert defaultRamNotConform.targetStockageTotalMemory == -1
        assert defaultRamNotConform.targetStockageAvailableMemory == -1
        assert defaultRamNotConform.targetStockageUsagePercentage == -1.0
        assert defaultRamNotConform.targetComponentName == ""
        assert defaultRamNotConform.targetComponentType == ""
        assert defaultRamNotConform.targetSystemId == 0
        assert defaultRamNotConform.targetId == 0
        assert defaultRamNotConform.targetClassUuid == ""
        assert defaultRamNotConform.targetClassName == ""
        assert defaultRamNotConform.targetClassId == 0
        assert defaultRamNotConform.targetClassCode == 0
        assert defaultRamNotConform.eventType == "ramError"
        assert defaultRamNotConform.event == "ram not conform"
        assert defaultRamNotConform.eventCode == 422
        assert defaultRamNotConform.eventLevel == 3
        assert defaultRamNotConform.classType == "RamNotConform"
        assert defaultRamNotConform.className == "RamNotConform"
        assert defaultRamNotConform.isConform == True

        with self.assertRaises(RamNotConform):
            raise defaultRamNotConform
        with self.assertRaises(RamError):
            raise defaultRamNotConform
        with self.assertRaises(RamEvent):
            raise defaultRamNotConform
        with self.assertRaises(SystemStockageNotConform):
            raise defaultRamNotConform
        with self.assertRaises(SystemStockageError):
            raise defaultRamNotConform
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamNotConform
        with self.assertRaises(FolderNotConform):
            raise defaultRamNotConform
        with self.assertRaises(FolderError):
            raise defaultRamNotConform
        with self.assertRaises(FolderEvent):
            raise defaultRamNotConform
        with self.assertRaises(SystemComponentNotConform):
            raise defaultRamNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultRamNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamNotConform
        with self.assertRaises(ClassNotConform):
            raise defaultRamNotConform
        with self.assertRaises(ClassError):
            raise defaultRamNotConform
        with self.assertRaises(ClassEvent):
            raise defaultRamNotConform
        with self.assertRaises(Error):
            raise defaultRamNotConform
        with self.assertRaises(Event):
            raise defaultRamNotConform

        for attributeName, badValue in [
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
                RamNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramNotConform.to_dict()
        createdRamNotConform = RamNotConform.__init_from_dict__(validDict)
        assert isinstance(createdRamNotConform, RamNotConform)
        assert createdRamNotConform == self.ramNotConform
        assert createdRamNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamNotConform = RamNotConform.__init_from_json__(self.ramNotConform.to_json())
        assert isinstance(createdRamNotConform, RamNotConform)
        assert createdRamNotConform == self.ramNotConform

        with self.assertRaises(TypeError):
            RamNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamNotConform = RamNotConform.__init_from_bytes__(self.ramNotConform.to_bytes())
        assert isinstance(createdRamNotConform, RamNotConform)
        assert createdRamNotConform == self.ramNotConform

        with self.assertRaises(TypeError):
            RamNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.ramNotConform, attributeName, newValue)
            assert getattr(self.ramNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramNotConform, attributeName, badValue)
            assert getattr(self.ramNotConform, attributeName) == newValue

            self.ramNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramNotConform, attributeName, newValue)
            self.ramNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.ramNotConform, attributeName)
            setattr(self.ramNotConform, f"_{attributeName}", badValue)
            assert getattr(self.ramNotConform, f"check_{attributeName}_conformity")() == False
            assert self.ramNotConform.check_attributes_conformity() == False
            assert self.ramNotConform.isConform == False
            assert str(self.ramNotConform) == NOT_CONFORM_TEXT

            setattr(self.ramNotConform, f"_{attributeName}", value)
            assert getattr(self.ramNotConform, f"check_{attributeName}_conformity")() == True
            assert self.ramNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramNotConform.set_target_from_instance(source) == True
        assert self.ramNotConform.targetId == 55
        assert self.ramNotConform.targetClassUuid == source.uuid
        assert self.ramNotConform.targetClassName == source.className
        assert self.ramNotConform.targetClassId == 12
        assert self.ramNotConform.targetClassCode == 0x120
        assert self.ramNotConform.targetComponentName == source.componentName
        assert self.ramNotConform.targetComponentType == source.componentType
        assert self.ramNotConform.targetSystemId == source.systemId
        assert self.ramNotConform.targetFolderPath == ""
        assert self.ramNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramNotConform.set_target_from_instance(badSource) == False
        assert self.ramNotConform.targetId == 55

        source._componentName = 123
        assert self.ramNotConform.set_target_from_instance(source) == False

        self.ramNotConform.lock()
        assert self.ramNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramNotConform.set_target_from_component(source) == True
        assert self.ramNotConform.targetId == 55
        assert self.ramNotConform.targetClassUuid == source.uuid
        assert self.ramNotConform.targetClassName == source.className
        assert self.ramNotConform.targetClassId == 12
        assert self.ramNotConform.targetClassCode == 0x120
        assert self.ramNotConform.targetComponentName == source.componentName
        assert self.ramNotConform.targetComponentType == source.componentType
        assert self.ramNotConform.targetSystemId == source.systemId
        assert self.ramNotConform.targetFolderPath == ""
        assert self.ramNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramNotConform.set_target_from_component(badSource) == False
        assert self.ramNotConform.targetId == 55

        source._componentName = 123
        assert self.ramNotConform.set_target_from_component(source) == False

        self.ramNotConform.lock()
        assert self.ramNotConform.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramNotConform.update({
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
        assert self.ramNotConform.targetFolderPath == "data/new"
        assert self.ramNotConform.targetFolderName == "new"
        assert self.ramNotConform.targetFolderSize == 200
        assert self.ramNotConform.targetFolderFileCount == 13
        assert self.ramNotConform.targetStockageTotalMemory == 2000
        assert self.ramNotConform.targetStockageAvailableMemory == 100
        assert self.ramNotConform.targetStockageUsagePercentage == 95.5
        assert self.ramNotConform.targetComponentName == "new component"
        assert self.ramNotConform.targetComponentType == "soundCard"
        assert self.ramNotConform.targetSystemId == 8
        assert self.ramNotConform.targetId == 43
        assert self.ramNotConform.targetClassUuid == "new-target-uuid"
        assert self.ramNotConform.targetClassName == "NewTarget"
        assert self.ramNotConform.targetClassId == 11
        assert self.ramNotConform.targetClassCode == 257
        assert self.ramNotConform.description == "updated"

        assert self.ramNotConform.update({"unknownKey": 1}) == False
        assert self.ramNotConform.update("not_a_dict") == False
        assert self.ramNotConform.update({"readOnly": True}) == True
        assert self.ramNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramNotConform.to_dict()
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
        assert data["checksum"] == self.ramNotConform.checksum
        assert "checksum" not in self.ramNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamNotConform(readOnly=False)
        assert target.from_dict(self.ramNotConform.to_dict()) == True
        assert target == self.ramNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramNotConform)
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
        assert self.ramNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramNotConform.uuid == "restored-uuid"
        assert self.ramNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramNotConform.checksum
        assert self.ramNotConform.restore_identity({}) == False
        assert self.ramNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramNotConform.clone()
            assert clone.uuid != self.ramNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamNotConform = self.build_ramNotConform(readOnly=True)
        assert lockedRamNotConform.unlock() == True
        assert lockedRamNotConform.instanceVersion == 2
        assert lockedRamNotConform.unlock() == False
        assert lockedRamNotConform.instanceVersion == 2
