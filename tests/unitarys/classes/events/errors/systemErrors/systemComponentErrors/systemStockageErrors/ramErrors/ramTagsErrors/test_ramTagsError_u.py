"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.ramTagsError import *

class Test_ramTagsError_u(unittest.TestCase):
    """
        testing class of the RamTagsError

            attribute:
                ramTagsError: class to test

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

    def build_ramTagsError(self, readOnly: bool = False):
        return RamTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="ramTagsError",
            event="ram tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTagsError",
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
            self.ramTagsError = self.build_ramTagsError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramTagsError, RamTagsError)
        assert isinstance(self.ramTagsError, RamError)
        assert isinstance(self.ramTagsError, RamEvent)
        assert isinstance(self.ramTagsError, SystemStockageTagsError)
        assert isinstance(self.ramTagsError, SystemStockageError)
        assert isinstance(self.ramTagsError, SystemStockageEvent)
        assert isinstance(self.ramTagsError, FolderTagsError)
        assert isinstance(self.ramTagsError, FolderError)
        assert isinstance(self.ramTagsError, FolderEvent)
        assert isinstance(self.ramTagsError, SystemComponentTagsError)
        assert isinstance(self.ramTagsError, SystemComponentError)
        assert isinstance(self.ramTagsError, SystemComponentEvent)
        assert isinstance(self.ramTagsError, ClassTagsError)
        assert isinstance(self.ramTagsError, ClassTagsEvent)
        assert isinstance(self.ramTagsError, ClassError)
        assert isinstance(self.ramTagsError, ClassEvent)
        assert isinstance(self.ramTagsError, Error)
        assert isinstance(self.ramTagsError, Event)
        assert isinstance(self.ramTagsError, MainClass)
        assert isinstance(self.ramTagsError, Exception)

        assert self.ramTagsError.id == 1
        assert self.ramTagsError.tagAction == "added"
        assert self.ramTagsError.targetTag == "office"
        assert self.ramTagsError.targetFolderPath == "data/disk"
        assert self.ramTagsError.targetFolderName == "disk"
        assert self.ramTagsError.targetFolderSize == 100
        assert self.ramTagsError.targetFolderFileCount == 12
        assert self.ramTagsError.targetStockageTotalMemory == 1000
        assert self.ramTagsError.targetStockageAvailableMemory == 750
        assert self.ramTagsError.targetStockageUsagePercentage == 25.0
        assert self.ramTagsError.targetComponentName == "test component"
        assert self.ramTagsError.targetComponentType == "graphicCard"
        assert self.ramTagsError.targetSystemId == 7
        assert self.ramTagsError.targetId == 42
        assert self.ramTagsError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramTagsError.targetClassName == "TestTarget"
        assert self.ramTagsError.targetClassId == 10
        assert self.ramTagsError.targetClassCode == 256
        assert self.ramTagsError.eventType == "ramTagsError"
        assert self.ramTagsError.event == "ram tags error"
        assert self.ramTagsError.classType == "RamTagsError"
        assert self.ramTagsError.className == "RamTagsError"
        assert self.ramTagsError.isConform == True

    def test_creation(self):
        defaultRamTagsError = RamTagsError()
        assert defaultRamTagsError.id == 0
        assert defaultRamTagsError.readOnly == True
        assert defaultRamTagsError.tagAction == ""
        assert defaultRamTagsError.targetTag == ""
        assert defaultRamTagsError.targetFolderPath == ""
        assert defaultRamTagsError.targetFolderName == ""
        assert defaultRamTagsError.targetFolderSize == -1
        assert defaultRamTagsError.targetFolderFileCount == -1
        assert defaultRamTagsError.targetStockageTotalMemory == -1
        assert defaultRamTagsError.targetStockageAvailableMemory == -1
        assert defaultRamTagsError.targetStockageUsagePercentage == -1.0
        assert defaultRamTagsError.targetComponentName == ""
        assert defaultRamTagsError.targetComponentType == ""
        assert defaultRamTagsError.targetSystemId == 0
        assert defaultRamTagsError.targetId == 0
        assert defaultRamTagsError.targetClassUuid == ""
        assert defaultRamTagsError.targetClassName == ""
        assert defaultRamTagsError.targetClassId == 0
        assert defaultRamTagsError.targetClassCode == 0
        assert defaultRamTagsError.eventType == "ramTagsError"
        assert defaultRamTagsError.event == "ram tags error"
        assert defaultRamTagsError.eventCode == 500
        assert defaultRamTagsError.eventLevel == 2
        assert defaultRamTagsError.classType == "RamTagsError"
        assert defaultRamTagsError.className == "RamTagsError"
        assert defaultRamTagsError.isConform == True

        with self.assertRaises(RamTagsError):
            raise defaultRamTagsError
        with self.assertRaises(RamError):
            raise defaultRamTagsError
        with self.assertRaises(RamEvent):
            raise defaultRamTagsError
        with self.assertRaises(SystemStockageTagsError):
            raise defaultRamTagsError
        with self.assertRaises(SystemStockageError):
            raise defaultRamTagsError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamTagsError
        with self.assertRaises(FolderTagsError):
            raise defaultRamTagsError
        with self.assertRaises(FolderError):
            raise defaultRamTagsError
        with self.assertRaises(FolderEvent):
            raise defaultRamTagsError
        with self.assertRaises(SystemComponentTagsError):
            raise defaultRamTagsError
        with self.assertRaises(SystemComponentError):
            raise defaultRamTagsError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamTagsError
        with self.assertRaises(ClassTagsError):
            raise defaultRamTagsError
        with self.assertRaises(ClassTagsEvent):
            raise defaultRamTagsError
        with self.assertRaises(ClassError):
            raise defaultRamTagsError
        with self.assertRaises(ClassEvent):
            raise defaultRamTagsError
        with self.assertRaises(Error):
            raise defaultRamTagsError
        with self.assertRaises(Event):
            raise defaultRamTagsError

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
                RamTagsError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramTagsError.to_dict()
        createdRamTagsError = RamTagsError.__init_from_dict__(validDict)
        assert isinstance(createdRamTagsError, RamTagsError)
        assert createdRamTagsError == self.ramTagsError
        assert createdRamTagsError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamTagsError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamTagsError = RamTagsError.__init_from_json__(self.ramTagsError.to_json())
        assert isinstance(createdRamTagsError, RamTagsError)
        assert createdRamTagsError == self.ramTagsError

        with self.assertRaises(TypeError):
            RamTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamTagsError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamTagsError = RamTagsError.__init_from_bytes__(self.ramTagsError.to_bytes())
        assert isinstance(createdRamTagsError, RamTagsError)
        assert createdRamTagsError == self.ramTagsError

        with self.assertRaises(TypeError):
            RamTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamTagsError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("tagAction", "removed", 123),
            ("targetTag", "home", 123),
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
            setattr(self.ramTagsError, attributeName, newValue)
            assert getattr(self.ramTagsError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramTagsError, attributeName, badValue)
            assert getattr(self.ramTagsError, attributeName) == newValue

            self.ramTagsError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramTagsError, attributeName, newValue)
            self.ramTagsError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramTagsError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("tagAction", 123),
            ("targetTag", 123),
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
            value = getattr(self.ramTagsError, attributeName)
            setattr(self.ramTagsError, f"_{attributeName}", badValue)
            assert getattr(self.ramTagsError, f"check_{attributeName}_conformity")() == False
            assert self.ramTagsError.check_attributes_conformity() == False
            assert self.ramTagsError.isConform == False
            assert str(self.ramTagsError) == NOT_CONFORM_TEXT

            setattr(self.ramTagsError, f"_{attributeName}", value)
            assert getattr(self.ramTagsError, f"check_{attributeName}_conformity")() == True
            assert self.ramTagsError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramTagsError.set_target_from_instance(source) == True
        assert self.ramTagsError.targetId == 55
        assert self.ramTagsError.targetClassUuid == source.uuid
        assert self.ramTagsError.targetClassName == source.className
        assert self.ramTagsError.targetClassId == 12
        assert self.ramTagsError.targetClassCode == 0x120
        assert self.ramTagsError.targetComponentName == source.componentName
        assert self.ramTagsError.targetComponentType == source.componentType
        assert self.ramTagsError.targetSystemId == source.systemId
        assert self.ramTagsError.targetFolderPath == ""
        assert self.ramTagsError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagsError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagsError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagsError.set_target_from_instance(badSource) == False
        assert self.ramTagsError.targetId == 55

        source._componentName = 123
        assert self.ramTagsError.set_target_from_instance(source) == False

        self.ramTagsError.lock()
        assert self.ramTagsError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramTagsError.set_target_from_component(source) == True
        assert self.ramTagsError.targetId == 55
        assert self.ramTagsError.targetClassUuid == source.uuid
        assert self.ramTagsError.targetClassName == source.className
        assert self.ramTagsError.targetClassId == 12
        assert self.ramTagsError.targetClassCode == 0x120
        assert self.ramTagsError.targetComponentName == source.componentName
        assert self.ramTagsError.targetComponentType == source.componentType
        assert self.ramTagsError.targetSystemId == source.systemId
        assert self.ramTagsError.targetFolderPath == ""
        assert self.ramTagsError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramTagsError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramTagsError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramTagsError.set_target_from_component(badSource) == False
        assert self.ramTagsError.targetId == 55

        source._componentName = 123
        assert self.ramTagsError.set_target_from_component(source) == False

        self.ramTagsError.lock()
        assert self.ramTagsError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramTagsError.update({
            "tagAction": "removed",
            "targetTag": "home",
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
        assert self.ramTagsError.tagAction == "removed"
        assert self.ramTagsError.targetTag == "home"
        assert self.ramTagsError.targetFolderPath == "data/new"
        assert self.ramTagsError.targetFolderName == "new"
        assert self.ramTagsError.targetFolderSize == 200
        assert self.ramTagsError.targetFolderFileCount == 13
        assert self.ramTagsError.targetStockageTotalMemory == 2000
        assert self.ramTagsError.targetStockageAvailableMemory == 100
        assert self.ramTagsError.targetStockageUsagePercentage == 95.5
        assert self.ramTagsError.targetComponentName == "new component"
        assert self.ramTagsError.targetComponentType == "soundCard"
        assert self.ramTagsError.targetSystemId == 8
        assert self.ramTagsError.targetId == 43
        assert self.ramTagsError.targetClassUuid == "new-target-uuid"
        assert self.ramTagsError.targetClassName == "NewTarget"
        assert self.ramTagsError.targetClassId == 11
        assert self.ramTagsError.targetClassCode == 257
        assert self.ramTagsError.description == "updated"

        assert self.ramTagsError.update({"unknownKey": 1}) == False
        assert self.ramTagsError.update("not_a_dict") == False
        assert self.ramTagsError.update({"readOnly": True}) == True
        assert self.ramTagsError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramTagsError.to_dict()
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "office"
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
        assert data["checksum"] == self.ramTagsError.checksum
        assert "checksum" not in self.ramTagsError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamTagsError(readOnly=False)
        assert target.from_dict(self.ramTagsError.to_dict()) == True
        assert target == self.ramTagsError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramTagsError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramTagsError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramTagsError)
        assert "tagAction: added" in text
        assert "targetTag: office" in text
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
        assert self.ramTagsError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramTagsError.uuid == "restored-uuid"
        assert self.ramTagsError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramTagsError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramTagsError.checksum
        assert self.ramTagsError.restore_identity({}) == False
        assert self.ramTagsError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramTagsError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramTagsError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramTagsError.clone()
            assert clone.uuid != self.ramTagsError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramTagsError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamTagsError = self.build_ramTagsError(readOnly=True)
        assert lockedRamTagsError.unlock() == True
        assert lockedRamTagsError.instanceVersion == 2
        assert lockedRamTagsError.unlock() == False
        assert lockedRamTagsError.instanceVersion == 2
