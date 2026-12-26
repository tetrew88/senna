"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamIdentity import *

class Test_failedUpdateRamIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateRamIdentity

            attribute:
                failedUpdateRamIdentity: class to test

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

    def build_failedUpdateRamIdentity(self, readOnly: bool = False):
        return FailedUpdateRamIdentity(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="failedUpdateRamIdentity",
            event="failed update ram identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamIdentity",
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
            self.failedUpdateRamIdentity = self.build_failedUpdateRamIdentity()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateRamIdentity, FailedUpdateRamIdentity)
        assert isinstance(self.failedUpdateRamIdentity, RamMetadataError)
        assert isinstance(self.failedUpdateRamIdentity, RamError)
        assert isinstance(self.failedUpdateRamIdentity, RamEvent)
        assert isinstance(self.failedUpdateRamIdentity, FailedUpdateSystemStockageIdentity)
        assert isinstance(self.failedUpdateRamIdentity, SystemStockageMetadataError)
        assert isinstance(self.failedUpdateRamIdentity, SystemStockageError)
        assert isinstance(self.failedUpdateRamIdentity, SystemStockageEvent)
        assert isinstance(self.failedUpdateRamIdentity, FailedUpdateFolderIdentity)
        assert isinstance(self.failedUpdateRamIdentity, FolderMetadataError)
        assert isinstance(self.failedUpdateRamIdentity, FolderError)
        assert isinstance(self.failedUpdateRamIdentity, FolderEvent)
        assert isinstance(self.failedUpdateRamIdentity, FailedUpdateSystemComponentIdentity)
        assert isinstance(self.failedUpdateRamIdentity, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateRamIdentity, SystemComponentError)
        assert isinstance(self.failedUpdateRamIdentity, SystemComponentEvent)
        assert isinstance(self.failedUpdateRamIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateRamIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateRamIdentity, ClassError)
        assert isinstance(self.failedUpdateRamIdentity, ClassEvent)
        assert isinstance(self.failedUpdateRamIdentity, Error)
        assert isinstance(self.failedUpdateRamIdentity, Event)
        assert isinstance(self.failedUpdateRamIdentity, MainClass)
        assert isinstance(self.failedUpdateRamIdentity, Exception)

        assert self.failedUpdateRamIdentity.id == 1
        assert self.failedUpdateRamIdentity.metadataField == "description"
        assert self.failedUpdateRamIdentity.modifiedKeys == ["description"]
        assert self.failedUpdateRamIdentity.targetFolderPath == "data/disk"
        assert self.failedUpdateRamIdentity.targetFolderName == "disk"
        assert self.failedUpdateRamIdentity.targetFolderSize == 100
        assert self.failedUpdateRamIdentity.targetFolderFileCount == 12
        assert self.failedUpdateRamIdentity.targetStockageTotalMemory == 1000
        assert self.failedUpdateRamIdentity.targetStockageAvailableMemory == 750
        assert self.failedUpdateRamIdentity.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateRamIdentity.targetComponentName == "test component"
        assert self.failedUpdateRamIdentity.targetComponentType == "graphicCard"
        assert self.failedUpdateRamIdentity.targetSystemId == 7
        assert self.failedUpdateRamIdentity.targetId == 42
        assert self.failedUpdateRamIdentity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateRamIdentity.targetClassName == "TestTarget"
        assert self.failedUpdateRamIdentity.targetClassId == 10
        assert self.failedUpdateRamIdentity.targetClassCode == 256
        assert self.failedUpdateRamIdentity.eventType == "failedUpdateRamIdentity"
        assert self.failedUpdateRamIdentity.event == "failed update ram identity"
        assert self.failedUpdateRamIdentity.classType == "FailedUpdateRamIdentity"
        assert self.failedUpdateRamIdentity.className == "FailedUpdateRamIdentity"
        assert self.failedUpdateRamIdentity.isConform == True

    def test_creation(self):
        defaultFailedUpdateRamIdentity = FailedUpdateRamIdentity()
        assert defaultFailedUpdateRamIdentity.id == 0
        assert defaultFailedUpdateRamIdentity.readOnly == True
        assert defaultFailedUpdateRamIdentity.metadataField == "identity"
        assert defaultFailedUpdateRamIdentity.modifiedKeys == []
        assert defaultFailedUpdateRamIdentity.targetFolderPath == ""
        assert defaultFailedUpdateRamIdentity.targetFolderName == ""
        assert defaultFailedUpdateRamIdentity.targetFolderSize == -1
        assert defaultFailedUpdateRamIdentity.targetFolderFileCount == -1
        assert defaultFailedUpdateRamIdentity.targetStockageTotalMemory == -1
        assert defaultFailedUpdateRamIdentity.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateRamIdentity.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateRamIdentity.targetComponentName == ""
        assert defaultFailedUpdateRamIdentity.targetComponentType == ""
        assert defaultFailedUpdateRamIdentity.targetSystemId == 0
        assert defaultFailedUpdateRamIdentity.targetId == 0
        assert defaultFailedUpdateRamIdentity.targetClassUuid == ""
        assert defaultFailedUpdateRamIdentity.targetClassName == ""
        assert defaultFailedUpdateRamIdentity.targetClassId == 0
        assert defaultFailedUpdateRamIdentity.targetClassCode == 0
        assert defaultFailedUpdateRamIdentity.eventType == "ramMetadataError"
        assert defaultFailedUpdateRamIdentity.event == "failed update ram identity"
        assert defaultFailedUpdateRamIdentity.eventCode == 500
        assert defaultFailedUpdateRamIdentity.eventLevel == 2
        assert defaultFailedUpdateRamIdentity.classType == "FailedUpdateRamIdentity"
        assert defaultFailedUpdateRamIdentity.className == "FailedUpdateRamIdentity"
        assert defaultFailedUpdateRamIdentity.isConform == True

        with self.assertRaises(FailedUpdateRamIdentity):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(RamMetadataError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(RamError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(RamEvent):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(FailedUpdateSystemStockageIdentity):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(SystemStockageMetadataError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(FailedUpdateFolderIdentity):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(FolderMetadataError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(Error):
            raise defaultFailedUpdateRamIdentity
        with self.assertRaises(Event):
            raise defaultFailedUpdateRamIdentity

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                FailedUpdateRamIdentity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateRamIdentity.to_dict()
        createdFailedUpdateRamIdentity = FailedUpdateRamIdentity.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateRamIdentity, FailedUpdateRamIdentity)
        assert createdFailedUpdateRamIdentity == self.failedUpdateRamIdentity
        assert createdFailedUpdateRamIdentity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateRamIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamIdentity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateRamIdentity = FailedUpdateRamIdentity.__init_from_json__(self.failedUpdateRamIdentity.to_json())
        assert isinstance(createdFailedUpdateRamIdentity, FailedUpdateRamIdentity)
        assert createdFailedUpdateRamIdentity == self.failedUpdateRamIdentity

        with self.assertRaises(TypeError):
            FailedUpdateRamIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamIdentity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateRamIdentity = FailedUpdateRamIdentity.__init_from_bytes__(self.failedUpdateRamIdentity.to_bytes())
        assert isinstance(createdFailedUpdateRamIdentity, FailedUpdateRamIdentity)
        assert createdFailedUpdateRamIdentity == self.failedUpdateRamIdentity

        with self.assertRaises(TypeError):
            FailedUpdateRamIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamIdentity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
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
            setattr(self.failedUpdateRamIdentity, attributeName, newValue)
            assert getattr(self.failedUpdateRamIdentity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateRamIdentity, attributeName, badValue)
            assert getattr(self.failedUpdateRamIdentity, attributeName) == newValue

            self.failedUpdateRamIdentity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateRamIdentity, attributeName, newValue)
            self.failedUpdateRamIdentity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateRamIdentity.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
            value = getattr(self.failedUpdateRamIdentity, attributeName)
            setattr(self.failedUpdateRamIdentity, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateRamIdentity, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateRamIdentity.check_attributes_conformity() == False
            assert self.failedUpdateRamIdentity.isConform == False
            assert str(self.failedUpdateRamIdentity) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateRamIdentity, f"_{attributeName}", value)
            assert getattr(self.failedUpdateRamIdentity, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateRamIdentity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateRamIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateRamIdentity.targetId == 55
        assert self.failedUpdateRamIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateRamIdentity.targetClassName == source.className
        assert self.failedUpdateRamIdentity.targetClassId == 12
        assert self.failedUpdateRamIdentity.targetClassCode == 0x120
        assert self.failedUpdateRamIdentity.targetComponentName == source.componentName
        assert self.failedUpdateRamIdentity.targetComponentType == source.componentType
        assert self.failedUpdateRamIdentity.targetSystemId == source.systemId
        assert self.failedUpdateRamIdentity.targetFolderPath == ""
        assert self.failedUpdateRamIdentity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamIdentity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamIdentity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamIdentity.set_target_from_instance(badSource) == False
        assert self.failedUpdateRamIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamIdentity.set_target_from_instance(source) == False

        self.failedUpdateRamIdentity.lock()
        assert self.failedUpdateRamIdentity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateRamIdentity.set_target_from_component(source) == True
        assert self.failedUpdateRamIdentity.targetId == 55
        assert self.failedUpdateRamIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateRamIdentity.targetClassName == source.className
        assert self.failedUpdateRamIdentity.targetClassId == 12
        assert self.failedUpdateRamIdentity.targetClassCode == 0x120
        assert self.failedUpdateRamIdentity.targetComponentName == source.componentName
        assert self.failedUpdateRamIdentity.targetComponentType == source.componentType
        assert self.failedUpdateRamIdentity.targetSystemId == source.systemId
        assert self.failedUpdateRamIdentity.targetFolderPath == ""
        assert self.failedUpdateRamIdentity.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamIdentity.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamIdentity.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamIdentity.set_target_from_component(badSource) == False
        assert self.failedUpdateRamIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamIdentity.set_target_from_component(source) == False

        self.failedUpdateRamIdentity.lock()
        assert self.failedUpdateRamIdentity.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateRamIdentity.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.failedUpdateRamIdentity.metadataField == "tags"
        assert self.failedUpdateRamIdentity.modifiedKeys == ["tags"]
        assert self.failedUpdateRamIdentity.targetFolderPath == "data/new"
        assert self.failedUpdateRamIdentity.targetFolderName == "new"
        assert self.failedUpdateRamIdentity.targetFolderSize == 200
        assert self.failedUpdateRamIdentity.targetFolderFileCount == 13
        assert self.failedUpdateRamIdentity.targetStockageTotalMemory == 2000
        assert self.failedUpdateRamIdentity.targetStockageAvailableMemory == 100
        assert self.failedUpdateRamIdentity.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateRamIdentity.targetComponentName == "new component"
        assert self.failedUpdateRamIdentity.targetComponentType == "soundCard"
        assert self.failedUpdateRamIdentity.targetSystemId == 8
        assert self.failedUpdateRamIdentity.targetId == 43
        assert self.failedUpdateRamIdentity.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateRamIdentity.targetClassName == "NewTarget"
        assert self.failedUpdateRamIdentity.targetClassId == 11
        assert self.failedUpdateRamIdentity.targetClassCode == 257
        assert self.failedUpdateRamIdentity.description == "updated"

        assert self.failedUpdateRamIdentity.update({"unknownKey": 1}) == False
        assert self.failedUpdateRamIdentity.update("not_a_dict") == False
        assert self.failedUpdateRamIdentity.update({"readOnly": True}) == True
        assert self.failedUpdateRamIdentity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateRamIdentity.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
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
        assert data["checksum"] == self.failedUpdateRamIdentity.checksum
        assert "checksum" not in self.failedUpdateRamIdentity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateRamIdentity(readOnly=False)
        assert target.from_dict(self.failedUpdateRamIdentity.to_dict()) == True
        assert target == self.failedUpdateRamIdentity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateRamIdentity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateRamIdentity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateRamIdentity)
        assert "metadataField: description" in text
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
        assert self.failedUpdateRamIdentity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateRamIdentity.uuid == "restored-uuid"
        assert self.failedUpdateRamIdentity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateRamIdentity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateRamIdentity.checksum
        assert self.failedUpdateRamIdentity.restore_identity({}) == False
        assert self.failedUpdateRamIdentity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateRamIdentity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateRamIdentity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateRamIdentity.clone()
            assert clone.uuid != self.failedUpdateRamIdentity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateRamIdentity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateRamIdentity = self.build_failedUpdateRamIdentity(readOnly=True)
        assert lockedFailedUpdateRamIdentity.unlock() == True
        assert lockedFailedUpdateRamIdentity.instanceVersion == 2
        assert lockedFailedUpdateRamIdentity.unlock() == False
        assert lockedFailedUpdateRamIdentity.instanceVersion == 2
