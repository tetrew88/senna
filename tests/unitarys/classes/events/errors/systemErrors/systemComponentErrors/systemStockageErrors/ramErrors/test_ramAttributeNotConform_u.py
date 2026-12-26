"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAttributeNotConform import *

class Test_ramAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the RamAttributeNotConform

            attribute:
                ramAttributeNotConform: class to test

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

    def build_ramAttributeNotConform(self, readOnly: bool = False):
        return RamAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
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
            eventType="ramAttributeNotConform",
            event="ram attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAttributeNotConform",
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
            self.ramAttributeNotConform = self.build_ramAttributeNotConform()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramAttributeNotConform, RamAttributeNotConform)
        assert isinstance(self.ramAttributeNotConform, RamError)
        assert isinstance(self.ramAttributeNotConform, RamEvent)
        assert isinstance(self.ramAttributeNotConform, SystemStockageAttributeNotConform)
        assert isinstance(self.ramAttributeNotConform, SystemStockageError)
        assert isinstance(self.ramAttributeNotConform, SystemStockageEvent)
        assert isinstance(self.ramAttributeNotConform, FolderAttributeNotConform)
        assert isinstance(self.ramAttributeNotConform, FolderError)
        assert isinstance(self.ramAttributeNotConform, FolderEvent)
        assert isinstance(self.ramAttributeNotConform, SystemComponentAttributeNotConform)
        assert isinstance(self.ramAttributeNotConform, SystemComponentError)
        assert isinstance(self.ramAttributeNotConform, SystemComponentEvent)
        assert isinstance(self.ramAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.ramAttributeNotConform, ClassError)
        assert isinstance(self.ramAttributeNotConform, ClassEvent)
        assert isinstance(self.ramAttributeNotConform, Error)
        assert isinstance(self.ramAttributeNotConform, Event)
        assert isinstance(self.ramAttributeNotConform, MainClass)
        assert isinstance(self.ramAttributeNotConform, Exception)

        assert self.ramAttributeNotConform.id == 1
        assert self.ramAttributeNotConform.attributeName == "description"
        assert self.ramAttributeNotConform.expectedType == "str"
        assert self.ramAttributeNotConform.targetFolderPath == "data/disk"
        assert self.ramAttributeNotConform.targetFolderName == "disk"
        assert self.ramAttributeNotConform.targetFolderSize == 100
        assert self.ramAttributeNotConform.targetFolderFileCount == 12
        assert self.ramAttributeNotConform.targetStockageTotalMemory == 1000
        assert self.ramAttributeNotConform.targetStockageAvailableMemory == 750
        assert self.ramAttributeNotConform.targetStockageUsagePercentage == 25.0
        assert self.ramAttributeNotConform.targetComponentName == "test component"
        assert self.ramAttributeNotConform.targetComponentType == "graphicCard"
        assert self.ramAttributeNotConform.targetSystemId == 7
        assert self.ramAttributeNotConform.targetId == 42
        assert self.ramAttributeNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.ramAttributeNotConform.targetClassName == "TestTarget"
        assert self.ramAttributeNotConform.targetClassId == 10
        assert self.ramAttributeNotConform.targetClassCode == 256
        assert self.ramAttributeNotConform.eventType == "ramAttributeNotConform"
        assert self.ramAttributeNotConform.event == "ram attribute not conform"
        assert self.ramAttributeNotConform.classType == "RamAttributeNotConform"
        assert self.ramAttributeNotConform.className == "RamAttributeNotConform"
        assert self.ramAttributeNotConform.isConform == True

    def test_creation(self):
        defaultRamAttributeNotConform = RamAttributeNotConform()
        assert defaultRamAttributeNotConform.id == 0
        assert defaultRamAttributeNotConform.readOnly == True
        assert defaultRamAttributeNotConform.attributeName == ""
        assert defaultRamAttributeNotConform.expectedType == ""
        assert defaultRamAttributeNotConform.targetFolderPath == ""
        assert defaultRamAttributeNotConform.targetFolderName == ""
        assert defaultRamAttributeNotConform.targetFolderSize == -1
        assert defaultRamAttributeNotConform.targetFolderFileCount == -1
        assert defaultRamAttributeNotConform.targetStockageTotalMemory == -1
        assert defaultRamAttributeNotConform.targetStockageAvailableMemory == -1
        assert defaultRamAttributeNotConform.targetStockageUsagePercentage == -1.0
        assert defaultRamAttributeNotConform.targetComponentName == ""
        assert defaultRamAttributeNotConform.targetComponentType == ""
        assert defaultRamAttributeNotConform.targetSystemId == 0
        assert defaultRamAttributeNotConform.targetId == 0
        assert defaultRamAttributeNotConform.targetClassUuid == ""
        assert defaultRamAttributeNotConform.targetClassName == ""
        assert defaultRamAttributeNotConform.targetClassId == 0
        assert defaultRamAttributeNotConform.targetClassCode == 0
        assert defaultRamAttributeNotConform.eventType == "ramError"
        assert defaultRamAttributeNotConform.event == "ram attribute not conform"
        assert defaultRamAttributeNotConform.eventCode == 422
        assert defaultRamAttributeNotConform.eventLevel == 2
        assert defaultRamAttributeNotConform.classType == "RamAttributeNotConform"
        assert defaultRamAttributeNotConform.className == "RamAttributeNotConform"
        assert defaultRamAttributeNotConform.isConform == True

        with self.assertRaises(RamAttributeNotConform):
            raise defaultRamAttributeNotConform
        with self.assertRaises(RamError):
            raise defaultRamAttributeNotConform
        with self.assertRaises(RamEvent):
            raise defaultRamAttributeNotConform
        with self.assertRaises(SystemStockageAttributeNotConform):
            raise defaultRamAttributeNotConform
        with self.assertRaises(SystemStockageError):
            raise defaultRamAttributeNotConform
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamAttributeNotConform
        with self.assertRaises(FolderAttributeNotConform):
            raise defaultRamAttributeNotConform
        with self.assertRaises(FolderError):
            raise defaultRamAttributeNotConform
        with self.assertRaises(FolderEvent):
            raise defaultRamAttributeNotConform
        with self.assertRaises(SystemComponentAttributeNotConform):
            raise defaultRamAttributeNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultRamAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultRamAttributeNotConform
        with self.assertRaises(ClassError):
            raise defaultRamAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise defaultRamAttributeNotConform
        with self.assertRaises(Error):
            raise defaultRamAttributeNotConform
        with self.assertRaises(Event):
            raise defaultRamAttributeNotConform

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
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
                RamAttributeNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramAttributeNotConform.to_dict()
        createdRamAttributeNotConform = RamAttributeNotConform.__init_from_dict__(validDict)
        assert isinstance(createdRamAttributeNotConform, RamAttributeNotConform)
        assert createdRamAttributeNotConform == self.ramAttributeNotConform
        assert createdRamAttributeNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamAttributeNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamAttributeNotConform = RamAttributeNotConform.__init_from_json__(self.ramAttributeNotConform.to_json())
        assert isinstance(createdRamAttributeNotConform, RamAttributeNotConform)
        assert createdRamAttributeNotConform == self.ramAttributeNotConform

        with self.assertRaises(TypeError):
            RamAttributeNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamAttributeNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamAttributeNotConform = RamAttributeNotConform.__init_from_bytes__(self.ramAttributeNotConform.to_bytes())
        assert isinstance(createdRamAttributeNotConform, RamAttributeNotConform)
        assert createdRamAttributeNotConform == self.ramAttributeNotConform

        with self.assertRaises(TypeError):
            RamAttributeNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamAttributeNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("attributeName", "tags", 123),
            ("expectedType", "list", 123),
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
            setattr(self.ramAttributeNotConform, attributeName, newValue)
            assert getattr(self.ramAttributeNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramAttributeNotConform, attributeName, badValue)
            assert getattr(self.ramAttributeNotConform, attributeName) == newValue

            self.ramAttributeNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramAttributeNotConform, attributeName, newValue)
            self.ramAttributeNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramAttributeNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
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
            value = getattr(self.ramAttributeNotConform, attributeName)
            setattr(self.ramAttributeNotConform, f"_{attributeName}", badValue)
            assert getattr(self.ramAttributeNotConform, f"check_{attributeName}_conformity")() == False
            assert self.ramAttributeNotConform.check_attributes_conformity() == False
            assert self.ramAttributeNotConform.isConform == False
            assert str(self.ramAttributeNotConform) == NOT_CONFORM_TEXT

            setattr(self.ramAttributeNotConform, f"_{attributeName}", value)
            assert getattr(self.ramAttributeNotConform, f"check_{attributeName}_conformity")() == True
            assert self.ramAttributeNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramAttributeNotConform.set_target_from_instance(source) == True
        assert self.ramAttributeNotConform.targetId == 55
        assert self.ramAttributeNotConform.targetClassUuid == source.uuid
        assert self.ramAttributeNotConform.targetClassName == source.className
        assert self.ramAttributeNotConform.targetClassId == 12
        assert self.ramAttributeNotConform.targetClassCode == 0x120
        assert self.ramAttributeNotConform.targetComponentName == source.componentName
        assert self.ramAttributeNotConform.targetComponentType == source.componentType
        assert self.ramAttributeNotConform.targetSystemId == source.systemId
        assert self.ramAttributeNotConform.targetFolderPath == ""
        assert self.ramAttributeNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAttributeNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAttributeNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAttributeNotConform.set_target_from_instance(badSource) == False
        assert self.ramAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.ramAttributeNotConform.set_target_from_instance(source) == False

        self.ramAttributeNotConform.lock()
        assert self.ramAttributeNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramAttributeNotConform.set_target_from_component(source) == True
        assert self.ramAttributeNotConform.targetId == 55
        assert self.ramAttributeNotConform.targetClassUuid == source.uuid
        assert self.ramAttributeNotConform.targetClassName == source.className
        assert self.ramAttributeNotConform.targetClassId == 12
        assert self.ramAttributeNotConform.targetClassCode == 0x120
        assert self.ramAttributeNotConform.targetComponentName == source.componentName
        assert self.ramAttributeNotConform.targetComponentType == source.componentType
        assert self.ramAttributeNotConform.targetSystemId == source.systemId
        assert self.ramAttributeNotConform.targetFolderPath == ""
        assert self.ramAttributeNotConform.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAttributeNotConform.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAttributeNotConform.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAttributeNotConform.set_target_from_component(badSource) == False
        assert self.ramAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.ramAttributeNotConform.set_target_from_component(source) == False

        self.ramAttributeNotConform.lock()
        assert self.ramAttributeNotConform.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramAttributeNotConform.update({
            "attributeName": "tags",
            "expectedType": "list",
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
        assert self.ramAttributeNotConform.attributeName == "tags"
        assert self.ramAttributeNotConform.expectedType == "list"
        assert self.ramAttributeNotConform.targetFolderPath == "data/new"
        assert self.ramAttributeNotConform.targetFolderName == "new"
        assert self.ramAttributeNotConform.targetFolderSize == 200
        assert self.ramAttributeNotConform.targetFolderFileCount == 13
        assert self.ramAttributeNotConform.targetStockageTotalMemory == 2000
        assert self.ramAttributeNotConform.targetStockageAvailableMemory == 100
        assert self.ramAttributeNotConform.targetStockageUsagePercentage == 95.5
        assert self.ramAttributeNotConform.targetComponentName == "new component"
        assert self.ramAttributeNotConform.targetComponentType == "soundCard"
        assert self.ramAttributeNotConform.targetSystemId == 8
        assert self.ramAttributeNotConform.targetId == 43
        assert self.ramAttributeNotConform.targetClassUuid == "new-target-uuid"
        assert self.ramAttributeNotConform.targetClassName == "NewTarget"
        assert self.ramAttributeNotConform.targetClassId == 11
        assert self.ramAttributeNotConform.targetClassCode == 257
        assert self.ramAttributeNotConform.description == "updated"

        assert self.ramAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.ramAttributeNotConform.update("not_a_dict") == False
        assert self.ramAttributeNotConform.update({"readOnly": True}) == True
        assert self.ramAttributeNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramAttributeNotConform.to_dict()
        assert data["attributeName"] == "description"
        assert data["expectedType"] == "str"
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
        assert data["checksum"] == self.ramAttributeNotConform.checksum
        assert "checksum" not in self.ramAttributeNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamAttributeNotConform(readOnly=False)
        assert target.from_dict(self.ramAttributeNotConform.to_dict()) == True
        assert target == self.ramAttributeNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramAttributeNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramAttributeNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramAttributeNotConform)
        assert "attributeName: description" in text
        assert "expectedType: str" in text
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
        assert self.ramAttributeNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramAttributeNotConform.uuid == "restored-uuid"
        assert self.ramAttributeNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramAttributeNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramAttributeNotConform.checksum
        assert self.ramAttributeNotConform.restore_identity({}) == False
        assert self.ramAttributeNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramAttributeNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramAttributeNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramAttributeNotConform.clone()
            assert clone.uuid != self.ramAttributeNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramAttributeNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamAttributeNotConform = self.build_ramAttributeNotConform(readOnly=True)
        assert lockedRamAttributeNotConform.unlock() == True
        assert lockedRamAttributeNotConform.instanceVersion == 2
        assert lockedRamAttributeNotConform.unlock() == False
        assert lockedRamAttributeNotConform.instanceVersion == 2
