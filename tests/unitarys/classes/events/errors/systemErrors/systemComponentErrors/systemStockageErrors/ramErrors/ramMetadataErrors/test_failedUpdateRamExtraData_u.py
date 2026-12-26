"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamExtraData import *

class Test_failedUpdateRamExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateRamExtraData

            attribute:
                failedUpdateRamExtraData: class to test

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

    def build_failedUpdateRamExtraData(self, readOnly: bool = False):
        return FailedUpdateRamExtraData(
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
            eventType="failedUpdateRamExtraData",
            event="failed update ram extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateRamExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateRamExtraData",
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
            self.failedUpdateRamExtraData = self.build_failedUpdateRamExtraData()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateRamExtraData, FailedUpdateRamExtraData)
        assert isinstance(self.failedUpdateRamExtraData, RamMetadataError)
        assert isinstance(self.failedUpdateRamExtraData, RamError)
        assert isinstance(self.failedUpdateRamExtraData, RamEvent)
        assert isinstance(self.failedUpdateRamExtraData, FailedUpdateSystemStockageExtraData)
        assert isinstance(self.failedUpdateRamExtraData, SystemStockageMetadataError)
        assert isinstance(self.failedUpdateRamExtraData, SystemStockageError)
        assert isinstance(self.failedUpdateRamExtraData, SystemStockageEvent)
        assert isinstance(self.failedUpdateRamExtraData, FailedUpdateFolderExtraData)
        assert isinstance(self.failedUpdateRamExtraData, FolderMetadataError)
        assert isinstance(self.failedUpdateRamExtraData, FolderError)
        assert isinstance(self.failedUpdateRamExtraData, FolderEvent)
        assert isinstance(self.failedUpdateRamExtraData, FailedUpdateSystemComponentExtraData)
        assert isinstance(self.failedUpdateRamExtraData, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateRamExtraData, SystemComponentError)
        assert isinstance(self.failedUpdateRamExtraData, SystemComponentEvent)
        assert isinstance(self.failedUpdateRamExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateRamExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateRamExtraData, ClassError)
        assert isinstance(self.failedUpdateRamExtraData, ClassEvent)
        assert isinstance(self.failedUpdateRamExtraData, Error)
        assert isinstance(self.failedUpdateRamExtraData, Event)
        assert isinstance(self.failedUpdateRamExtraData, MainClass)
        assert isinstance(self.failedUpdateRamExtraData, Exception)

        assert self.failedUpdateRamExtraData.id == 1
        assert self.failedUpdateRamExtraData.metadataField == "description"
        assert self.failedUpdateRamExtraData.modifiedKeys == ["description"]
        assert self.failedUpdateRamExtraData.targetFolderPath == "data/disk"
        assert self.failedUpdateRamExtraData.targetFolderName == "disk"
        assert self.failedUpdateRamExtraData.targetFolderSize == 100
        assert self.failedUpdateRamExtraData.targetFolderFileCount == 12
        assert self.failedUpdateRamExtraData.targetStockageTotalMemory == 1000
        assert self.failedUpdateRamExtraData.targetStockageAvailableMemory == 750
        assert self.failedUpdateRamExtraData.targetStockageUsagePercentage == 25.0
        assert self.failedUpdateRamExtraData.targetComponentName == "test component"
        assert self.failedUpdateRamExtraData.targetComponentType == "graphicCard"
        assert self.failedUpdateRamExtraData.targetSystemId == 7
        assert self.failedUpdateRamExtraData.targetId == 42
        assert self.failedUpdateRamExtraData.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateRamExtraData.targetClassName == "TestTarget"
        assert self.failedUpdateRamExtraData.targetClassId == 10
        assert self.failedUpdateRamExtraData.targetClassCode == 256
        assert self.failedUpdateRamExtraData.eventType == "failedUpdateRamExtraData"
        assert self.failedUpdateRamExtraData.event == "failed update ram extra data"
        assert self.failedUpdateRamExtraData.classType == "FailedUpdateRamExtraData"
        assert self.failedUpdateRamExtraData.className == "FailedUpdateRamExtraData"
        assert self.failedUpdateRamExtraData.isConform == True

    def test_creation(self):
        defaultFailedUpdateRamExtraData = FailedUpdateRamExtraData()
        assert defaultFailedUpdateRamExtraData.id == 0
        assert defaultFailedUpdateRamExtraData.readOnly == True
        assert defaultFailedUpdateRamExtraData.metadataField == "extraData"
        assert defaultFailedUpdateRamExtraData.modifiedKeys == []
        assert defaultFailedUpdateRamExtraData.targetFolderPath == ""
        assert defaultFailedUpdateRamExtraData.targetFolderName == ""
        assert defaultFailedUpdateRamExtraData.targetFolderSize == -1
        assert defaultFailedUpdateRamExtraData.targetFolderFileCount == -1
        assert defaultFailedUpdateRamExtraData.targetStockageTotalMemory == -1
        assert defaultFailedUpdateRamExtraData.targetStockageAvailableMemory == -1
        assert defaultFailedUpdateRamExtraData.targetStockageUsagePercentage == -1.0
        assert defaultFailedUpdateRamExtraData.targetComponentName == ""
        assert defaultFailedUpdateRamExtraData.targetComponentType == ""
        assert defaultFailedUpdateRamExtraData.targetSystemId == 0
        assert defaultFailedUpdateRamExtraData.targetId == 0
        assert defaultFailedUpdateRamExtraData.targetClassUuid == ""
        assert defaultFailedUpdateRamExtraData.targetClassName == ""
        assert defaultFailedUpdateRamExtraData.targetClassId == 0
        assert defaultFailedUpdateRamExtraData.targetClassCode == 0
        assert defaultFailedUpdateRamExtraData.eventType == "ramMetadataError"
        assert defaultFailedUpdateRamExtraData.event == "failed update ram extra data"
        assert defaultFailedUpdateRamExtraData.eventCode == 500
        assert defaultFailedUpdateRamExtraData.eventLevel == 2
        assert defaultFailedUpdateRamExtraData.classType == "FailedUpdateRamExtraData"
        assert defaultFailedUpdateRamExtraData.className == "FailedUpdateRamExtraData"
        assert defaultFailedUpdateRamExtraData.isConform == True

        with self.assertRaises(FailedUpdateRamExtraData):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(RamMetadataError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(RamError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(RamEvent):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(FailedUpdateSystemStockageExtraData):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(SystemStockageMetadataError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(SystemStockageError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(FailedUpdateFolderExtraData):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(FolderMetadataError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(FolderError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(FolderEvent):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(Error):
            raise defaultFailedUpdateRamExtraData
        with self.assertRaises(Event):
            raise defaultFailedUpdateRamExtraData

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
                FailedUpdateRamExtraData(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateRamExtraData.to_dict()
        createdFailedUpdateRamExtraData = FailedUpdateRamExtraData.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateRamExtraData, FailedUpdateRamExtraData)
        assert createdFailedUpdateRamExtraData == self.failedUpdateRamExtraData
        assert createdFailedUpdateRamExtraData.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateRamExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamExtraData.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateRamExtraData = FailedUpdateRamExtraData.__init_from_json__(self.failedUpdateRamExtraData.to_json())
        assert isinstance(createdFailedUpdateRamExtraData, FailedUpdateRamExtraData)
        assert createdFailedUpdateRamExtraData == self.failedUpdateRamExtraData

        with self.assertRaises(TypeError):
            FailedUpdateRamExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamExtraData.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateRamExtraData = FailedUpdateRamExtraData.__init_from_bytes__(self.failedUpdateRamExtraData.to_bytes())
        assert isinstance(createdFailedUpdateRamExtraData, FailedUpdateRamExtraData)
        assert createdFailedUpdateRamExtraData == self.failedUpdateRamExtraData

        with self.assertRaises(TypeError):
            FailedUpdateRamExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateRamExtraData.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateRamExtraData, attributeName, newValue)
            assert getattr(self.failedUpdateRamExtraData, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateRamExtraData, attributeName, badValue)
            assert getattr(self.failedUpdateRamExtraData, attributeName) == newValue

            self.failedUpdateRamExtraData.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateRamExtraData, attributeName, newValue)
            self.failedUpdateRamExtraData.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateRamExtraData.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateRamExtraData, attributeName)
            setattr(self.failedUpdateRamExtraData, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateRamExtraData, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateRamExtraData.check_attributes_conformity() == False
            assert self.failedUpdateRamExtraData.isConform == False
            assert str(self.failedUpdateRamExtraData) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateRamExtraData, f"_{attributeName}", value)
            assert getattr(self.failedUpdateRamExtraData, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateRamExtraData.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateRamExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateRamExtraData.targetId == 55
        assert self.failedUpdateRamExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateRamExtraData.targetClassName == source.className
        assert self.failedUpdateRamExtraData.targetClassId == 12
        assert self.failedUpdateRamExtraData.targetClassCode == 0x120
        assert self.failedUpdateRamExtraData.targetComponentName == source.componentName
        assert self.failedUpdateRamExtraData.targetComponentType == source.componentType
        assert self.failedUpdateRamExtraData.targetSystemId == source.systemId
        assert self.failedUpdateRamExtraData.targetFolderPath == ""
        assert self.failedUpdateRamExtraData.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamExtraData.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamExtraData.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamExtraData.set_target_from_instance(badSource) == False
        assert self.failedUpdateRamExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamExtraData.set_target_from_instance(source) == False

        self.failedUpdateRamExtraData.lock()
        assert self.failedUpdateRamExtraData.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateRamExtraData.set_target_from_component(source) == True
        assert self.failedUpdateRamExtraData.targetId == 55
        assert self.failedUpdateRamExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateRamExtraData.targetClassName == source.className
        assert self.failedUpdateRamExtraData.targetClassId == 12
        assert self.failedUpdateRamExtraData.targetClassCode == 0x120
        assert self.failedUpdateRamExtraData.targetComponentName == source.componentName
        assert self.failedUpdateRamExtraData.targetComponentType == source.componentType
        assert self.failedUpdateRamExtraData.targetSystemId == source.systemId
        assert self.failedUpdateRamExtraData.targetFolderPath == ""
        assert self.failedUpdateRamExtraData.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedUpdateRamExtraData.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedUpdateRamExtraData.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedUpdateRamExtraData.set_target_from_component(badSource) == False
        assert self.failedUpdateRamExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateRamExtraData.set_target_from_component(source) == False

        self.failedUpdateRamExtraData.lock()
        assert self.failedUpdateRamExtraData.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateRamExtraData.update({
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
        assert self.failedUpdateRamExtraData.metadataField == "tags"
        assert self.failedUpdateRamExtraData.modifiedKeys == ["tags"]
        assert self.failedUpdateRamExtraData.targetFolderPath == "data/new"
        assert self.failedUpdateRamExtraData.targetFolderName == "new"
        assert self.failedUpdateRamExtraData.targetFolderSize == 200
        assert self.failedUpdateRamExtraData.targetFolderFileCount == 13
        assert self.failedUpdateRamExtraData.targetStockageTotalMemory == 2000
        assert self.failedUpdateRamExtraData.targetStockageAvailableMemory == 100
        assert self.failedUpdateRamExtraData.targetStockageUsagePercentage == 95.5
        assert self.failedUpdateRamExtraData.targetComponentName == "new component"
        assert self.failedUpdateRamExtraData.targetComponentType == "soundCard"
        assert self.failedUpdateRamExtraData.targetSystemId == 8
        assert self.failedUpdateRamExtraData.targetId == 43
        assert self.failedUpdateRamExtraData.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateRamExtraData.targetClassName == "NewTarget"
        assert self.failedUpdateRamExtraData.targetClassId == 11
        assert self.failedUpdateRamExtraData.targetClassCode == 257
        assert self.failedUpdateRamExtraData.description == "updated"

        assert self.failedUpdateRamExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateRamExtraData.update("not_a_dict") == False
        assert self.failedUpdateRamExtraData.update({"readOnly": True}) == True
        assert self.failedUpdateRamExtraData.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateRamExtraData.to_dict()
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
        assert data["checksum"] == self.failedUpdateRamExtraData.checksum
        assert "checksum" not in self.failedUpdateRamExtraData.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateRamExtraData(readOnly=False)
        assert target.from_dict(self.failedUpdateRamExtraData.to_dict()) == True
        assert target == self.failedUpdateRamExtraData

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateRamExtraData.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateRamExtraData.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateRamExtraData)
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
        assert self.failedUpdateRamExtraData.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateRamExtraData.uuid == "restored-uuid"
        assert self.failedUpdateRamExtraData.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateRamExtraData.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateRamExtraData.checksum
        assert self.failedUpdateRamExtraData.restore_identity({}) == False
        assert self.failedUpdateRamExtraData.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateRamExtraData.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateRamExtraData.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateRamExtraData.clone()
            assert clone.uuid != self.failedUpdateRamExtraData.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateRamExtraData.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateRamExtraData = self.build_failedUpdateRamExtraData(readOnly=True)
        assert lockedFailedUpdateRamExtraData.unlock() == True
        assert lockedFailedUpdateRamExtraData.instanceVersion == 2
        assert lockedFailedUpdateRamExtraData.unlock() == False
        assert lockedFailedUpdateRamExtraData.instanceVersion == 2
