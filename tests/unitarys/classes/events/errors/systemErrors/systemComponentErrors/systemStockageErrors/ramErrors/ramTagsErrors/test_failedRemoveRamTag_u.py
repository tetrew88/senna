"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedRemoveRamTag import *

class Test_failedRemoveRamTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveRamTag

            attribute:
                failedRemoveRamTag: class to test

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

    def build_failedRemoveRamTag(self, readOnly: bool = False):
        return FailedRemoveRamTag(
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
            eventType="failedRemoveRamTag",
            event="failed remove ram tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveRamTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveRamTag",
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
            self.failedRemoveRamTag = self.build_failedRemoveRamTag()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRemoveRamTag, FailedRemoveRamTag)
        assert isinstance(self.failedRemoveRamTag, RamTagsError)
        assert isinstance(self.failedRemoveRamTag, RamError)
        assert isinstance(self.failedRemoveRamTag, RamEvent)
        assert isinstance(self.failedRemoveRamTag, FailedRemoveSystemStockageTag)
        assert isinstance(self.failedRemoveRamTag, SystemStockageTagsError)
        assert isinstance(self.failedRemoveRamTag, SystemStockageError)
        assert isinstance(self.failedRemoveRamTag, SystemStockageEvent)
        assert isinstance(self.failedRemoveRamTag, FailedRemoveFolderTag)
        assert isinstance(self.failedRemoveRamTag, FolderTagsError)
        assert isinstance(self.failedRemoveRamTag, FolderError)
        assert isinstance(self.failedRemoveRamTag, FolderEvent)
        assert isinstance(self.failedRemoveRamTag, FailedRemoveSystemComponentTag)
        assert isinstance(self.failedRemoveRamTag, SystemComponentTagsError)
        assert isinstance(self.failedRemoveRamTag, SystemComponentError)
        assert isinstance(self.failedRemoveRamTag, SystemComponentEvent)
        assert isinstance(self.failedRemoveRamTag, ClassTagsError)
        assert isinstance(self.failedRemoveRamTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveRamTag, ClassError)
        assert isinstance(self.failedRemoveRamTag, ClassEvent)
        assert isinstance(self.failedRemoveRamTag, Error)
        assert isinstance(self.failedRemoveRamTag, Event)
        assert isinstance(self.failedRemoveRamTag, MainClass)
        assert isinstance(self.failedRemoveRamTag, Exception)

        assert self.failedRemoveRamTag.id == 1
        assert self.failedRemoveRamTag.targetTag == "office"
        assert self.failedRemoveRamTag.tagAction == "added"
        assert self.failedRemoveRamTag.targetFolderPath == "data/disk"
        assert self.failedRemoveRamTag.targetFolderName == "disk"
        assert self.failedRemoveRamTag.targetFolderSize == 100
        assert self.failedRemoveRamTag.targetFolderFileCount == 12
        assert self.failedRemoveRamTag.targetStockageTotalMemory == 1000
        assert self.failedRemoveRamTag.targetStockageAvailableMemory == 750
        assert self.failedRemoveRamTag.targetStockageUsagePercentage == 25.0
        assert self.failedRemoveRamTag.targetComponentName == "test component"
        assert self.failedRemoveRamTag.targetComponentType == "graphicCard"
        assert self.failedRemoveRamTag.targetSystemId == 7
        assert self.failedRemoveRamTag.targetId == 42
        assert self.failedRemoveRamTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRemoveRamTag.targetClassName == "TestTarget"
        assert self.failedRemoveRamTag.targetClassId == 10
        assert self.failedRemoveRamTag.targetClassCode == 256
        assert self.failedRemoveRamTag.eventType == "failedRemoveRamTag"
        assert self.failedRemoveRamTag.event == "failed remove ram tag"
        assert self.failedRemoveRamTag.classType == "FailedRemoveRamTag"
        assert self.failedRemoveRamTag.className == "FailedRemoveRamTag"
        assert self.failedRemoveRamTag.isConform == True

    def test_creation(self):
        defaultFailedRemoveRamTag = FailedRemoveRamTag()
        assert defaultFailedRemoveRamTag.id == 0
        assert defaultFailedRemoveRamTag.readOnly == True
        assert defaultFailedRemoveRamTag.targetTag == ""
        assert defaultFailedRemoveRamTag.tagAction == "remove"
        assert defaultFailedRemoveRamTag.targetFolderPath == ""
        assert defaultFailedRemoveRamTag.targetFolderName == ""
        assert defaultFailedRemoveRamTag.targetFolderSize == -1
        assert defaultFailedRemoveRamTag.targetFolderFileCount == -1
        assert defaultFailedRemoveRamTag.targetStockageTotalMemory == -1
        assert defaultFailedRemoveRamTag.targetStockageAvailableMemory == -1
        assert defaultFailedRemoveRamTag.targetStockageUsagePercentage == -1.0
        assert defaultFailedRemoveRamTag.targetComponentName == ""
        assert defaultFailedRemoveRamTag.targetComponentType == ""
        assert defaultFailedRemoveRamTag.targetSystemId == 0
        assert defaultFailedRemoveRamTag.targetId == 0
        assert defaultFailedRemoveRamTag.targetClassUuid == ""
        assert defaultFailedRemoveRamTag.targetClassName == ""
        assert defaultFailedRemoveRamTag.targetClassId == 0
        assert defaultFailedRemoveRamTag.targetClassCode == 0
        assert defaultFailedRemoveRamTag.eventType == "ramTagsError"
        assert defaultFailedRemoveRamTag.event == "failed remove ram tag"
        assert defaultFailedRemoveRamTag.eventCode == 500
        assert defaultFailedRemoveRamTag.eventLevel == 2
        assert defaultFailedRemoveRamTag.classType == "FailedRemoveRamTag"
        assert defaultFailedRemoveRamTag.className == "FailedRemoveRamTag"
        assert defaultFailedRemoveRamTag.isConform == True

        with self.assertRaises(FailedRemoveRamTag):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(RamTagsError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(RamError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(RamEvent):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(FailedRemoveSystemStockageTag):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(SystemStockageTagsError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(SystemStockageError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(FailedRemoveFolderTag):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(FolderTagsError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(FolderError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(FolderEvent):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(FailedRemoveSystemComponentTag):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(ClassError):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(Error):
            raise defaultFailedRemoveRamTag
        with self.assertRaises(Event):
            raise defaultFailedRemoveRamTag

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
                FailedRemoveRamTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRemoveRamTag.to_dict()
        createdFailedRemoveRamTag = FailedRemoveRamTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedRemoveRamTag, FailedRemoveRamTag)
        assert createdFailedRemoveRamTag == self.failedRemoveRamTag
        assert createdFailedRemoveRamTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRemoveRamTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveRamTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRemoveRamTag = FailedRemoveRamTag.__init_from_json__(self.failedRemoveRamTag.to_json())
        assert isinstance(createdFailedRemoveRamTag, FailedRemoveRamTag)
        assert createdFailedRemoveRamTag == self.failedRemoveRamTag

        with self.assertRaises(TypeError):
            FailedRemoveRamTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveRamTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRemoveRamTag = FailedRemoveRamTag.__init_from_bytes__(self.failedRemoveRamTag.to_bytes())
        assert isinstance(createdFailedRemoveRamTag, FailedRemoveRamTag)
        assert createdFailedRemoveRamTag == self.failedRemoveRamTag

        with self.assertRaises(TypeError):
            FailedRemoveRamTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveRamTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRemoveRamTag, attributeName, newValue)
            assert getattr(self.failedRemoveRamTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveRamTag, attributeName, badValue)
            assert getattr(self.failedRemoveRamTag, attributeName) == newValue

            self.failedRemoveRamTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRemoveRamTag, attributeName, newValue)
            self.failedRemoveRamTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRemoveRamTag.check_attributes_conformity() == True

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
            value = getattr(self.failedRemoveRamTag, attributeName)
            setattr(self.failedRemoveRamTag, f"_{attributeName}", badValue)
            assert getattr(self.failedRemoveRamTag, f"check_{attributeName}_conformity")() == False
            assert self.failedRemoveRamTag.check_attributes_conformity() == False
            assert self.failedRemoveRamTag.isConform == False
            assert str(self.failedRemoveRamTag) == NOT_CONFORM_TEXT

            setattr(self.failedRemoveRamTag, f"_{attributeName}", value)
            assert getattr(self.failedRemoveRamTag, f"check_{attributeName}_conformity")() == True
            assert self.failedRemoveRamTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRemoveRamTag.set_target_from_instance(source) == True
        assert self.failedRemoveRamTag.targetId == 55
        assert self.failedRemoveRamTag.targetClassUuid == source.uuid
        assert self.failedRemoveRamTag.targetClassName == source.className
        assert self.failedRemoveRamTag.targetClassId == 12
        assert self.failedRemoveRamTag.targetClassCode == 0x120
        assert self.failedRemoveRamTag.targetComponentName == source.componentName
        assert self.failedRemoveRamTag.targetComponentType == source.componentType
        assert self.failedRemoveRamTag.targetSystemId == source.systemId
        assert self.failedRemoveRamTag.targetFolderPath == ""
        assert self.failedRemoveRamTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRemoveRamTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRemoveRamTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedRemoveRamTag.set_target_from_instance(badSource) == False
        assert self.failedRemoveRamTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveRamTag.set_target_from_instance(source) == False

        self.failedRemoveRamTag.lock()
        assert self.failedRemoveRamTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRemoveRamTag.set_target_from_component(source) == True
        assert self.failedRemoveRamTag.targetId == 55
        assert self.failedRemoveRamTag.targetClassUuid == source.uuid
        assert self.failedRemoveRamTag.targetClassName == source.className
        assert self.failedRemoveRamTag.targetClassId == 12
        assert self.failedRemoveRamTag.targetClassCode == 0x120
        assert self.failedRemoveRamTag.targetComponentName == source.componentName
        assert self.failedRemoveRamTag.targetComponentType == source.componentType
        assert self.failedRemoveRamTag.targetSystemId == source.systemId
        assert self.failedRemoveRamTag.targetFolderPath == ""
        assert self.failedRemoveRamTag.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedRemoveRamTag.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedRemoveRamTag.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedRemoveRamTag.set_target_from_component(badSource) == False
        assert self.failedRemoveRamTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveRamTag.set_target_from_component(source) == False

        self.failedRemoveRamTag.lock()
        assert self.failedRemoveRamTag.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRemoveRamTag.update({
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
        assert self.failedRemoveRamTag.targetTag == "home"
        assert self.failedRemoveRamTag.tagAction == "removed"
        assert self.failedRemoveRamTag.targetFolderPath == "data/new"
        assert self.failedRemoveRamTag.targetFolderName == "new"
        assert self.failedRemoveRamTag.targetFolderSize == 200
        assert self.failedRemoveRamTag.targetFolderFileCount == 13
        assert self.failedRemoveRamTag.targetStockageTotalMemory == 2000
        assert self.failedRemoveRamTag.targetStockageAvailableMemory == 100
        assert self.failedRemoveRamTag.targetStockageUsagePercentage == 95.5
        assert self.failedRemoveRamTag.targetComponentName == "new component"
        assert self.failedRemoveRamTag.targetComponentType == "soundCard"
        assert self.failedRemoveRamTag.targetSystemId == 8
        assert self.failedRemoveRamTag.targetId == 43
        assert self.failedRemoveRamTag.targetClassUuid == "new-target-uuid"
        assert self.failedRemoveRamTag.targetClassName == "NewTarget"
        assert self.failedRemoveRamTag.targetClassId == 11
        assert self.failedRemoveRamTag.targetClassCode == 257
        assert self.failedRemoveRamTag.description == "updated"

        assert self.failedRemoveRamTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveRamTag.update("not_a_dict") == False
        assert self.failedRemoveRamTag.update({"readOnly": True}) == True
        assert self.failedRemoveRamTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRemoveRamTag.to_dict()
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
        assert data["checksum"] == self.failedRemoveRamTag.checksum
        assert "checksum" not in self.failedRemoveRamTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRemoveRamTag(readOnly=False)
        assert target.from_dict(self.failedRemoveRamTag.to_dict()) == True
        assert target == self.failedRemoveRamTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRemoveRamTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRemoveRamTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRemoveRamTag)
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
        assert self.failedRemoveRamTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRemoveRamTag.uuid == "restored-uuid"
        assert self.failedRemoveRamTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRemoveRamTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRemoveRamTag.checksum
        assert self.failedRemoveRamTag.restore_identity({}) == False
        assert self.failedRemoveRamTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRemoveRamTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRemoveRamTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRemoveRamTag.clone()
            assert clone.uuid != self.failedRemoveRamTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRemoveRamTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRemoveRamTag = self.build_failedRemoveRamTag(readOnly=True)
        assert lockedFailedRemoveRamTag.unlock() == True
        assert lockedFailedRemoveRamTag.instanceVersion == 2
        assert lockedFailedRemoveRamTag.unlock() == False
        assert lockedFailedRemoveRamTag.instanceVersion == 2
