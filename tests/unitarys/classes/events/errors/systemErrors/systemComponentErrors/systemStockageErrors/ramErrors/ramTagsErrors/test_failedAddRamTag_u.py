"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedAddRamTag import *

class Test_failedAddRamTag_u(unittest.TestCase):
    """
        testing class of the FailedAddRamTag

            attribute:
                failedAddRamTag: class to test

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

    def build_failedAddRamTag(self, readOnly: bool = False):
        return FailedAddRamTag(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="failedAddRamTag",
            event="failed add ram tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddRamTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddRamTag",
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
            self.failedAddRamTag = self.build_failedAddRamTag()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedAddRamTag, FailedAddRamTag)
        assert isinstance(self.failedAddRamTag, RamTagsError)
        assert isinstance(self.failedAddRamTag, RamError)
        assert isinstance(self.failedAddRamTag, RamEvent)
        assert isinstance(self.failedAddRamTag, FailedAddSystemStockageTag)
        assert isinstance(self.failedAddRamTag, SystemStockageTagsError)
        assert isinstance(self.failedAddRamTag, SystemStockageError)
        assert isinstance(self.failedAddRamTag, SystemStockageEvent)
        assert isinstance(self.failedAddRamTag, FailedAddFolderTag)
        assert isinstance(self.failedAddRamTag, FolderTagsError)
        assert isinstance(self.failedAddRamTag, FolderError)
        assert isinstance(self.failedAddRamTag, FolderEvent)
        assert isinstance(self.failedAddRamTag, FailedAddSystemComponentTag)
        assert isinstance(self.failedAddRamTag, SystemComponentTagsError)
        assert isinstance(self.failedAddRamTag, SystemComponentError)
        assert isinstance(self.failedAddRamTag, SystemComponentEvent)
        assert isinstance(self.failedAddRamTag, ClassTagsError)
        assert isinstance(self.failedAddRamTag, ClassTagsEvent)
        assert isinstance(self.failedAddRamTag, ClassError)
        assert isinstance(self.failedAddRamTag, ClassEvent)
        assert isinstance(self.failedAddRamTag, Error)
        assert isinstance(self.failedAddRamTag, Event)
        assert isinstance(self.failedAddRamTag, MainClass)
        assert isinstance(self.failedAddRamTag, Exception)

        assert self.failedAddRamTag.id == 1
        assert self.failedAddRamTag.targetTag == "office"
        assert self.failedAddRamTag.tagAction == "added"
        assert self.failedAddRamTag.targetFolderPath == "data/disk"
        assert self.failedAddRamTag.targetFolderName == "disk"
        assert self.failedAddRamTag.targetFolderSize == 100
        assert self.failedAddRamTag.targetFolderFileCount == 12
        assert self.failedAddRamTag.targetStockageTotalMemory == 1000
        assert self.failedAddRamTag.targetStockageAvailableMemory == 750
        assert self.failedAddRamTag.targetStockageUsagePercentage == 25.0
        assert self.failedAddRamTag.targetComponentName == "test component"
        assert self.failedAddRamTag.targetComponentType == "graphicCard"
        assert self.failedAddRamTag.targetSystemId == 7
        assert self.failedAddRamTag.targetId == 42
        assert self.failedAddRamTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedAddRamTag.targetClassName == "TestTarget"
        assert self.failedAddRamTag.targetClassId == 10
        assert self.failedAddRamTag.targetClassCode == 256
        assert self.failedAddRamTag.eventType == "failedAddRamTag"
        assert self.failedAddRamTag.event == "failed add ram tag"
        assert self.failedAddRamTag.classType == "FailedAddRamTag"
        assert self.failedAddRamTag.className == "FailedAddRamTag"
        assert self.failedAddRamTag.isConform == True

    def test_creation(self):
        defaultFailedAddRamTag = FailedAddRamTag()
        assert defaultFailedAddRamTag.id == 0
        assert defaultFailedAddRamTag.readOnly == True
        assert defaultFailedAddRamTag.targetTag == ""
        assert defaultFailedAddRamTag.tagAction == "add"
        assert defaultFailedAddRamTag.targetFolderPath == ""
        assert defaultFailedAddRamTag.targetFolderName == ""
        assert defaultFailedAddRamTag.targetFolderSize == -1
        assert defaultFailedAddRamTag.targetFolderFileCount == -1
        assert defaultFailedAddRamTag.targetStockageTotalMemory == -1
        assert defaultFailedAddRamTag.targetStockageAvailableMemory == -1
        assert defaultFailedAddRamTag.targetStockageUsagePercentage == -1.0
        assert defaultFailedAddRamTag.targetComponentName == ""
        assert defaultFailedAddRamTag.targetComponentType == ""
        assert defaultFailedAddRamTag.targetSystemId == 0
        assert defaultFailedAddRamTag.targetId == 0
        assert defaultFailedAddRamTag.targetClassUuid == ""
        assert defaultFailedAddRamTag.targetClassName == ""
        assert defaultFailedAddRamTag.targetClassId == 0
        assert defaultFailedAddRamTag.targetClassCode == 0
        assert defaultFailedAddRamTag.eventType == "ramTagsError"
        assert defaultFailedAddRamTag.event == "failed add ram tag"
        assert defaultFailedAddRamTag.eventCode == 500
        assert defaultFailedAddRamTag.eventLevel == 2
        assert defaultFailedAddRamTag.classType == "FailedAddRamTag"
        assert defaultFailedAddRamTag.className == "FailedAddRamTag"
        assert defaultFailedAddRamTag.isConform == True

        with self.assertRaises(FailedAddRamTag):
            raise defaultFailedAddRamTag
        with self.assertRaises(RamTagsError):
            raise defaultFailedAddRamTag
        with self.assertRaises(RamError):
            raise defaultFailedAddRamTag
        with self.assertRaises(RamEvent):
            raise defaultFailedAddRamTag
        with self.assertRaises(FailedAddSystemStockageTag):
            raise defaultFailedAddRamTag
        with self.assertRaises(SystemStockageTagsError):
            raise defaultFailedAddRamTag
        with self.assertRaises(SystemStockageError):
            raise defaultFailedAddRamTag
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedAddRamTag
        with self.assertRaises(FailedAddFolderTag):
            raise defaultFailedAddRamTag
        with self.assertRaises(FolderTagsError):
            raise defaultFailedAddRamTag
        with self.assertRaises(FolderError):
            raise defaultFailedAddRamTag
        with self.assertRaises(FolderEvent):
            raise defaultFailedAddRamTag
        with self.assertRaises(FailedAddSystemComponentTag):
            raise defaultFailedAddRamTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedAddRamTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedAddRamTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedAddRamTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedAddRamTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedAddRamTag
        with self.assertRaises(ClassError):
            raise defaultFailedAddRamTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedAddRamTag
        with self.assertRaises(Error):
            raise defaultFailedAddRamTag
        with self.assertRaises(Event):
            raise defaultFailedAddRamTag

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                FailedAddRamTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedAddRamTag.to_dict()
        createdFailedAddRamTag = FailedAddRamTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedAddRamTag, FailedAddRamTag)
        assert createdFailedAddRamTag == self.failedAddRamTag
        assert createdFailedAddRamTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedAddRamTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddRamTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedAddRamTag = FailedAddRamTag.__init_from_json__(self.failedAddRamTag.to_json())
        assert isinstance(createdFailedAddRamTag, FailedAddRamTag)
        assert createdFailedAddRamTag == self.failedAddRamTag

        with self.assertRaises(TypeError):
            FailedAddRamTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddRamTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedAddRamTag = FailedAddRamTag.__init_from_bytes__(self.failedAddRamTag.to_bytes())
        assert isinstance(createdFailedAddRamTag, FailedAddRamTag)
        assert createdFailedAddRamTag == self.failedAddRamTag

        with self.assertRaises(TypeError):
            FailedAddRamTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddRamTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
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
            setattr(self.failedAddRamTag, attributeName, newValue)
            assert getattr(self.failedAddRamTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddRamTag, attributeName, badValue)
            assert getattr(self.failedAddRamTag, attributeName) == newValue

            self.failedAddRamTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedAddRamTag, attributeName, newValue)
            self.failedAddRamTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedAddRamTag.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
            value = getattr(self.failedAddRamTag, attributeName)
            setattr(self.failedAddRamTag, f"_{attributeName}", badValue)
            assert getattr(self.failedAddRamTag, f"check_{attributeName}_conformity")() == False
            assert self.failedAddRamTag.check_attributes_conformity() == False
            assert self.failedAddRamTag.isConform == False
            assert str(self.failedAddRamTag) == NOT_CONFORM_TEXT

            setattr(self.failedAddRamTag, f"_{attributeName}", value)
            assert getattr(self.failedAddRamTag, f"check_{attributeName}_conformity")() == True
            assert self.failedAddRamTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedAddRamTag.set_target_from_instance(source) == True
        assert self.failedAddRamTag.targetId == 55
        assert self.failedAddRamTag.targetClassUuid == source.uuid
        assert self.failedAddRamTag.targetClassName == source.className
        assert self.failedAddRamTag.targetClassId == 12
        assert self.failedAddRamTag.targetClassCode == 0x120
        assert self.failedAddRamTag.targetComponentName == source.componentName
        assert self.failedAddRamTag.targetComponentType == source.componentType
        assert self.failedAddRamTag.targetSystemId == source.systemId
        assert self.failedAddRamTag.targetFolderPath == ""
        assert self.failedAddRamTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedAddRamTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedAddRamTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedAddRamTag.set_target_from_instance(badSource) == False
        assert self.failedAddRamTag.targetId == 55

        source._componentName = 123
        assert self.failedAddRamTag.set_target_from_instance(source) == False

        self.failedAddRamTag.lock()
        assert self.failedAddRamTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedAddRamTag.set_target_from_component(source) == True
        assert self.failedAddRamTag.targetId == 55
        assert self.failedAddRamTag.targetClassUuid == source.uuid
        assert self.failedAddRamTag.targetClassName == source.className
        assert self.failedAddRamTag.targetClassId == 12
        assert self.failedAddRamTag.targetClassCode == 0x120
        assert self.failedAddRamTag.targetComponentName == source.componentName
        assert self.failedAddRamTag.targetComponentType == source.componentType
        assert self.failedAddRamTag.targetSystemId == source.systemId
        assert self.failedAddRamTag.targetFolderPath == ""
        assert self.failedAddRamTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedAddRamTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedAddRamTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedAddRamTag.set_target_from_component(badSource) == False
        assert self.failedAddRamTag.targetId == 55

        source._componentName = 123
        assert self.failedAddRamTag.set_target_from_component(source) == False

        self.failedAddRamTag.lock()
        assert self.failedAddRamTag.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedAddRamTag.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.failedAddRamTag.targetTag == "home"
        assert self.failedAddRamTag.tagAction == "removed"
        assert self.failedAddRamTag.targetFolderPath == "data/new"
        assert self.failedAddRamTag.targetFolderName == "new"
        assert self.failedAddRamTag.targetFolderSize == 200
        assert self.failedAddRamTag.targetFolderFileCount == 13
        assert self.failedAddRamTag.targetStockageTotalMemory == 2000
        assert self.failedAddRamTag.targetStockageAvailableMemory == 100
        assert self.failedAddRamTag.targetStockageUsagePercentage == 95.5
        assert self.failedAddRamTag.targetComponentName == "new component"
        assert self.failedAddRamTag.targetComponentType == "soundCard"
        assert self.failedAddRamTag.targetSystemId == 8
        assert self.failedAddRamTag.targetId == 43
        assert self.failedAddRamTag.targetClassUuid == "new-target-uuid"
        assert self.failedAddRamTag.targetClassName == "NewTarget"
        assert self.failedAddRamTag.targetClassId == 11
        assert self.failedAddRamTag.targetClassCode == 257
        assert self.failedAddRamTag.description == "updated"

        assert self.failedAddRamTag.update({"unknownKey": 1}) == False
        assert self.failedAddRamTag.update("not_a_dict") == False
        assert self.failedAddRamTag.update({"readOnly": True}) == True
        assert self.failedAddRamTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedAddRamTag.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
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
        assert data["checksum"] == self.failedAddRamTag.checksum
        assert "checksum" not in self.failedAddRamTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedAddRamTag(readOnly=False)
        assert target.from_dict(self.failedAddRamTag.to_dict()) == True
        assert target == self.failedAddRamTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedAddRamTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedAddRamTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedAddRamTag)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.failedAddRamTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedAddRamTag.uuid == "restored-uuid"
        assert self.failedAddRamTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedAddRamTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedAddRamTag.checksum
        assert self.failedAddRamTag.restore_identity({}) == False
        assert self.failedAddRamTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedAddRamTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedAddRamTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedAddRamTag.clone()
            assert clone.uuid != self.failedAddRamTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedAddRamTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedAddRamTag = self.build_failedAddRamTag(readOnly=True)
        assert lockedFailedAddRamTag.unlock() == True
        assert lockedFailedAddRamTag.instanceVersion == 2
        assert lockedFailedAddRamTag.unlock() == False
        assert lockedFailedAddRamTag.instanceVersion == 2
