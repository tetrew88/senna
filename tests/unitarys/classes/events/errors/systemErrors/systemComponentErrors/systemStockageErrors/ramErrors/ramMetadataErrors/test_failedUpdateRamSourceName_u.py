"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamSourceName import *

class Test_failedUpdateRamSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateRamSourceName

            attribute:
                failedUpdateRamSourceName: class to test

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

    def build_failedUpdateRamSourceName(self, readOnly: bool = False):
        return FailedUpdateRamSourceName(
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
            eventType="failedUpdateRamSourceName",
            event="failed update ram source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamSourceName",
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
            self.failedUpdateRamSourceName = self.build_failedUpdateRamSourceName()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateRamSourceName, FailedUpdateRamSourceName)
        assert isinstance(self.failedUpdateRamSourceName, RamMetadataError)
        assert isinstance(self.failedUpdateRamSourceName, RamError)
        assert isinstance(self.failedUpdateRamSourceName, RamEvent)
        assert isinstance(self.failedUpdateRamSourceName, FailedUpdateSystemStockageSourceName)
        assert isinstance(self.failedUpdateRamSourceName, SystemStockageMetadataError)
        assert isinstance(self.failedUpdateRamSourceName, SystemStockageError)
        assert isinstance(self.failedUpdateRamSourceName, SystemStockageEvent)
        assert isinstance(self.failedUpdateRamSourceName, FailedUpdateFolderSourceName)
        assert isinstance(self.failedUpdateRamSourceName, FolderMetadataError)
        assert isinstance(self.failedUpdateRamSourceName, FolderError)
        assert isinstance(self.failedUpdateRamSourceName, FolderEvent)
        assert isinstance(self.failedUpdateRamSourceName, FailedUpdateSystemComponentSourceName)
        assert isinstance(self.failedUpdateRamSourceName, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateRamSourceName, SystemComponentError)
        assert isinstance(self.failedUpdateRamSourceName, SystemComponentEvent)
        assert isinstance(self.failedUpdateRamSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateRamSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateRamSourceName, ClassError)
        assert isinstance(self.failedUpdateRamSourceName, ClassEvent)
        assert isinstance(self.failedUpdateRamSourceName, Error)
        assert isinstance(self.failedUpdateRamSourceName, Event)
        assert isinstance(self.failedUpdateRamSourceName, MainClass)
        assert isinstance(self.failedUpdateRamSourceName, Exception)

        assert self.failedUpdateRamSourceName.id == 1
        assert self.failedUpdateRamSourceName.metadataField == "description"
        assert self.failedUpdateRamSourceName.modifiedKeys == ["description"]
        assert self.failedUpdateRamSourceName.targetFolderPath == "data/disk"
        assert self.failedUpdateRamSourceName.targetFolderName == "disk"
        assert self.failedUpdateRamSourceName.targetFolderSize == 100
        assert self.failedUpdateRamSourceName.targetFolderFileCount == 12
        assert self.failedUpdateRamSourceName.targetStockageTotalMemory == 1000
        assert self.failedUpdateRamSourceName.targetStockageAvailableMemory == 750
        assert self.failedUpdateRamSourceName.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateRamSourceName.targetComponentName == "test component"
        assert self.failedUpdateRamSourceName.targetComponentType == "graphicCard"
        assert self.failedUpdateRamSourceName.targetSystemId == 7
        assert self.failedUpdateRamSourceName.targetId == 42
        assert self.failedUpdateRamSourceName.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateRamSourceName.targetClassName == "TestTarget"
        assert self.failedUpdateRamSourceName.targetClassId == 10
        assert self.failedUpdateRamSourceName.targetClassCode == 256
        assert self.failedUpdateRamSourceName.eventType == "failedUpdateRamSourceName"
        assert self.failedUpdateRamSourceName.event == "failed update ram source name"
        assert self.failedUpdateRamSourceName.classType == "FailedUpdateRamSourceName"
        assert self.failedUpdateRamSourceName.className == "FailedUpdateRamSourceName"
        assert self.failedUpdateRamSourceName.isConform == True

    def test_creation(self):
        defaultFailedUpdateRamSourceName = FailedUpdateRamSourceName()
        assert defaultFailedUpdateRamSourceName.id == 0
        assert defaultFailedUpdateRamSourceName.readOnly == True
        assert defaultFailedUpdateRamSourceName.metadataField == "sourceName"
        assert defaultFailedUpdateRamSourceName.modifiedKeys == ["sourceName"]
        assert defaultFailedUpdateRamSourceName.targetFolderPath == ""
        assert defaultFailedUpdateRamSourceName.targetFolderName == ""
        assert defaultFailedUpdateRamSourceName.targetFolderSize == -1
        assert defaultFailedUpdateRamSourceName.targetFolderFileCount == -1
        assert defaultFailedUpdateRamSourceName.targetStockageTotalMemory == -1
        assert defaultFailedUpdateRamSourceName.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateRamSourceName.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateRamSourceName.targetComponentName == ""
        assert defaultFailedUpdateRamSourceName.targetComponentType == ""
        assert defaultFailedUpdateRamSourceName.targetSystemId == 0
        assert defaultFailedUpdateRamSourceName.targetId == 0
        assert defaultFailedUpdateRamSourceName.targetClassUuid == ""
        assert defaultFailedUpdateRamSourceName.targetClassName == ""
        assert defaultFailedUpdateRamSourceName.targetClassId == 0
        assert defaultFailedUpdateRamSourceName.targetClassCode == 0
        assert defaultFailedUpdateRamSourceName.eventType == "ramMetadataError"
        assert defaultFailedUpdateRamSourceName.event == "failed update ram source name"
        assert defaultFailedUpdateRamSourceName.eventCode == 500
        assert defaultFailedUpdateRamSourceName.eventLevel == 2
        assert defaultFailedUpdateRamSourceName.classType == "FailedUpdateRamSourceName"
        assert defaultFailedUpdateRamSourceName.className == "FailedUpdateRamSourceName"
        assert defaultFailedUpdateRamSourceName.isConform == True

        with self.assertRaises(FailedUpdateRamSourceName):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(RamMetadataError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(RamError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(RamEvent):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(FailedUpdateSystemStockageSourceName):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(SystemStockageMetadataError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(FailedUpdateFolderSourceName):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(FolderMetadataError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(Error):
            raise defaultFailedUpdateRamSourceName
        with self.assertRaises(Event):
            raise defaultFailedUpdateRamSourceName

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
                FailedUpdateRamSourceName(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateRamSourceName.to_dict()
        createdFailedUpdateRamSourceName = FailedUpdateRamSourceName.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateRamSourceName, FailedUpdateRamSourceName)
        assert createdFailedUpdateRamSourceName == self.failedUpdateRamSourceName
        assert createdFailedUpdateRamSourceName.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateRamSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamSourceName.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateRamSourceName = FailedUpdateRamSourceName.__init_from_json__(self.failedUpdateRamSourceName.to_json())
        assert isinstance(createdFailedUpdateRamSourceName, FailedUpdateRamSourceName)
        assert createdFailedUpdateRamSourceName == self.failedUpdateRamSourceName

        with self.assertRaises(TypeError):
            FailedUpdateRamSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamSourceName.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateRamSourceName = FailedUpdateRamSourceName.__init_from_bytes__(self.failedUpdateRamSourceName.to_bytes())
        assert isinstance(createdFailedUpdateRamSourceName, FailedUpdateRamSourceName)
        assert createdFailedUpdateRamSourceName == self.failedUpdateRamSourceName

        with self.assertRaises(TypeError):
            FailedUpdateRamSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamSourceName.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateRamSourceName, attributeName, newValue)
            assert getattr(self.failedUpdateRamSourceName, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateRamSourceName, attributeName, badValue)
            assert getattr(self.failedUpdateRamSourceName, attributeName) == newValue

            self.failedUpdateRamSourceName.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateRamSourceName, attributeName, newValue)
            self.failedUpdateRamSourceName.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateRamSourceName.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateRamSourceName, attributeName)
            setattr(self.failedUpdateRamSourceName, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateRamSourceName, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateRamSourceName.check_attributes_conformity() == False
            assert self.failedUpdateRamSourceName.isConform == False
            assert str(self.failedUpdateRamSourceName) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateRamSourceName, f"_{attributeName}", value)
            assert getattr(self.failedUpdateRamSourceName, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateRamSourceName.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateRamSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateRamSourceName.targetId == 55
        assert self.failedUpdateRamSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateRamSourceName.targetClassName == source.className
        assert self.failedUpdateRamSourceName.targetClassId == 12
        assert self.failedUpdateRamSourceName.targetClassCode == 0x120
        assert self.failedUpdateRamSourceName.targetComponentName == source.componentName
        assert self.failedUpdateRamSourceName.targetComponentType == source.componentType
        assert self.failedUpdateRamSourceName.targetSystemId == source.systemId
        assert self.failedUpdateRamSourceName.targetFolderPath == ""
        assert self.failedUpdateRamSourceName.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamSourceName.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamSourceName.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamSourceName.set_target_from_instance(badSource) == False
        assert self.failedUpdateRamSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamSourceName.set_target_from_instance(source) == False

        self.failedUpdateRamSourceName.lock()
        assert self.failedUpdateRamSourceName.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateRamSourceName.set_target_from_component(source) == True
        assert self.failedUpdateRamSourceName.targetId == 55
        assert self.failedUpdateRamSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateRamSourceName.targetClassName == source.className
        assert self.failedUpdateRamSourceName.targetClassId == 12
        assert self.failedUpdateRamSourceName.targetClassCode == 0x120
        assert self.failedUpdateRamSourceName.targetComponentName == source.componentName
        assert self.failedUpdateRamSourceName.targetComponentType == source.componentType
        assert self.failedUpdateRamSourceName.targetSystemId == source.systemId
        assert self.failedUpdateRamSourceName.targetFolderPath == ""
        assert self.failedUpdateRamSourceName.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamSourceName.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamSourceName.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamSourceName.set_target_from_component(badSource) == False
        assert self.failedUpdateRamSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamSourceName.set_target_from_component(source) == False

        self.failedUpdateRamSourceName.lock()
        assert self.failedUpdateRamSourceName.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateRamSourceName.update({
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
        assert self.failedUpdateRamSourceName.metadataField == "tags"
        assert self.failedUpdateRamSourceName.modifiedKeys == ["tags"]
        assert self.failedUpdateRamSourceName.targetFolderPath == "data/new"
        assert self.failedUpdateRamSourceName.targetFolderName == "new"
        assert self.failedUpdateRamSourceName.targetFolderSize == 200
        assert self.failedUpdateRamSourceName.targetFolderFileCount == 13
        assert self.failedUpdateRamSourceName.targetStockageTotalMemory == 2000
        assert self.failedUpdateRamSourceName.targetStockageAvailableMemory == 100
        assert self.failedUpdateRamSourceName.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateRamSourceName.targetComponentName == "new component"
        assert self.failedUpdateRamSourceName.targetComponentType == "soundCard"
        assert self.failedUpdateRamSourceName.targetSystemId == 8
        assert self.failedUpdateRamSourceName.targetId == 43
        assert self.failedUpdateRamSourceName.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateRamSourceName.targetClassName == "NewTarget"
        assert self.failedUpdateRamSourceName.targetClassId == 11
        assert self.failedUpdateRamSourceName.targetClassCode == 257
        assert self.failedUpdateRamSourceName.description == "updated"

        assert self.failedUpdateRamSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateRamSourceName.update("not_a_dict") == False
        assert self.failedUpdateRamSourceName.update({"readOnly": True}) == True
        assert self.failedUpdateRamSourceName.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateRamSourceName.to_dict()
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
        assert data["checksum"] == self.failedUpdateRamSourceName.checksum
        assert "checksum" not in self.failedUpdateRamSourceName.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateRamSourceName(readOnly=False)
        assert target.from_dict(self.failedUpdateRamSourceName.to_dict()) == True
        assert target == self.failedUpdateRamSourceName

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateRamSourceName.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateRamSourceName.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateRamSourceName)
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
        assert self.failedUpdateRamSourceName.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateRamSourceName.uuid == "restored-uuid"
        assert self.failedUpdateRamSourceName.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateRamSourceName.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateRamSourceName.checksum
        assert self.failedUpdateRamSourceName.restore_identity({}) == False
        assert self.failedUpdateRamSourceName.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateRamSourceName.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateRamSourceName.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateRamSourceName.clone()
            assert clone.uuid != self.failedUpdateRamSourceName.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateRamSourceName.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateRamSourceName = self.build_failedUpdateRamSourceName(readOnly=True)
        assert lockedFailedUpdateRamSourceName.unlock() == True
        assert lockedFailedUpdateRamSourceName.instanceVersion == 2
        assert lockedFailedUpdateRamSourceName.unlock() == False
        assert lockedFailedUpdateRamSourceName.instanceVersion == 2
