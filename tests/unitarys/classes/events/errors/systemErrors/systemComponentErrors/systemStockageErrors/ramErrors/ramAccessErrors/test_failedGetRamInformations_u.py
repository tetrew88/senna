"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedGetRamInformations import *

class Test_failedGetRamInformations_u(unittest.TestCase):
    """
        testing class of the FailedGetRamInformations

            attribute:
                failedGetRamInformations: class to test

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

    def build_failedGetRamInformations(self, readOnly: bool = False):
        return FailedGetRamInformations(
            id=1,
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
            eventType="failedGetRamInformations",
            event="failed get ram informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetRamInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetRamInformations",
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
            self.failedGetRamInformations = self.build_failedGetRamInformations()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedGetRamInformations, FailedGetRamInformations)
        assert isinstance(self.failedGetRamInformations, RamAccessError)
        assert isinstance(self.failedGetRamInformations, RamError)
        assert isinstance(self.failedGetRamInformations, RamEvent)
        assert isinstance(self.failedGetRamInformations, FailedGetSystemStockageInformations)
        assert isinstance(self.failedGetRamInformations, SystemStockageAccessError)
        assert isinstance(self.failedGetRamInformations, SystemStockageError)
        assert isinstance(self.failedGetRamInformations, SystemStockageEvent)
        assert isinstance(self.failedGetRamInformations, FolderAccessError)
        assert isinstance(self.failedGetRamInformations, FolderError)
        assert isinstance(self.failedGetRamInformations, FolderEvent)
        assert isinstance(self.failedGetRamInformations, FailedGetSystemComponentInformations)
        assert isinstance(self.failedGetRamInformations, SystemComponentAccessError)
        assert isinstance(self.failedGetRamInformations, SystemComponentError)
        assert isinstance(self.failedGetRamInformations, SystemComponentEvent)
        assert isinstance(self.failedGetRamInformations, ClassAccessError)
        assert isinstance(self.failedGetRamInformations, ClassAccessEvent)
        assert isinstance(self.failedGetRamInformations, ClassError)
        assert isinstance(self.failedGetRamInformations, ClassEvent)
        assert isinstance(self.failedGetRamInformations, Error)
        assert isinstance(self.failedGetRamInformations, Event)
        assert isinstance(self.failedGetRamInformations, MainClass)
        assert isinstance(self.failedGetRamInformations, Exception)

        assert self.failedGetRamInformations.id == 1
        assert self.failedGetRamInformations.accessorName == "test user"
        assert self.failedGetRamInformations.accessType == "read"
        assert self.failedGetRamInformations.targetFolderPath == "data/disk"
        assert self.failedGetRamInformations.targetFolderName == "disk"
        assert self.failedGetRamInformations.targetFolderSize == 100
        assert self.failedGetRamInformations.targetFolderFileCount == 12
        assert self.failedGetRamInformations.targetStockageTotalMemory == 1000
        assert self.failedGetRamInformations.targetStockageAvailableMemory == 750
        assert self.failedGetRamInformations.targetStockageUsagePercentage == 25.0
        assert self.failedGetRamInformations.targetComponentName == "test component"
        assert self.failedGetRamInformations.targetComponentType == "graphicCard"
        assert self.failedGetRamInformations.targetSystemId == 7
        assert self.failedGetRamInformations.targetId == 42
        assert self.failedGetRamInformations.targetClassUuid == "test-target-uuid-1234"
        assert self.failedGetRamInformations.targetClassName == "TestTarget"
        assert self.failedGetRamInformations.targetClassId == 10
        assert self.failedGetRamInformations.targetClassCode == 256
        assert self.failedGetRamInformations.eventType == "failedGetRamInformations"
        assert self.failedGetRamInformations.event == "failed get ram informations"
        assert self.failedGetRamInformations.classType == "FailedGetRamInformations"
        assert self.failedGetRamInformations.className == "FailedGetRamInformations"
        assert self.failedGetRamInformations.isConform == True

    def test_creation(self):
        defaultFailedGetRamInformations = FailedGetRamInformations()
        assert defaultFailedGetRamInformations.id == 0
        assert defaultFailedGetRamInformations.readOnly == True
        assert defaultFailedGetRamInformations.accessorName == ""
        assert defaultFailedGetRamInformations.accessType == "inspect"
        assert defaultFailedGetRamInformations.targetFolderPath == ""
        assert defaultFailedGetRamInformations.targetFolderName == ""
        assert defaultFailedGetRamInformations.targetFolderSize == -1
        assert defaultFailedGetRamInformations.targetFolderFileCount == -1
        assert defaultFailedGetRamInformations.targetStockageTotalMemory == -1
        assert defaultFailedGetRamInformations.targetStockageAvailableMemory == -1
        assert defaultFailedGetRamInformations.targetStockageUsagePercentage == -1.0
        assert defaultFailedGetRamInformations.targetComponentName == ""
        assert defaultFailedGetRamInformations.targetComponentType == ""
        assert defaultFailedGetRamInformations.targetSystemId == 0
        assert defaultFailedGetRamInformations.targetId == 0
        assert defaultFailedGetRamInformations.targetClassUuid == ""
        assert defaultFailedGetRamInformations.targetClassName == ""
        assert defaultFailedGetRamInformations.targetClassId == 0
        assert defaultFailedGetRamInformations.targetClassCode == 0
        assert defaultFailedGetRamInformations.eventType == "ramAccessError"
        assert defaultFailedGetRamInformations.event == "failed get ram informations"
        assert defaultFailedGetRamInformations.eventCode == 500
        assert defaultFailedGetRamInformations.eventLevel == 2
        assert defaultFailedGetRamInformations.classType == "FailedGetRamInformations"
        assert defaultFailedGetRamInformations.className == "FailedGetRamInformations"
        assert defaultFailedGetRamInformations.isConform == True

        with self.assertRaises(FailedGetRamInformations):
            raise defaultFailedGetRamInformations
        with self.assertRaises(RamAccessError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(RamError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(RamEvent):
            raise defaultFailedGetRamInformations
        with self.assertRaises(FailedGetSystemStockageInformations):
            raise defaultFailedGetRamInformations
        with self.assertRaises(SystemStockageAccessError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(SystemStockageError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedGetRamInformations
        with self.assertRaises(FolderAccessError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(FolderError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(FolderEvent):
            raise defaultFailedGetRamInformations
        with self.assertRaises(FailedGetSystemComponentInformations):
            raise defaultFailedGetRamInformations
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(SystemComponentError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedGetRamInformations
        with self.assertRaises(ClassAccessError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedGetRamInformations
        with self.assertRaises(ClassError):
            raise defaultFailedGetRamInformations
        with self.assertRaises(ClassEvent):
            raise defaultFailedGetRamInformations
        with self.assertRaises(Error):
            raise defaultFailedGetRamInformations
        with self.assertRaises(Event):
            raise defaultFailedGetRamInformations

        for attributeName, badValue in [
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
                FailedGetRamInformations(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedGetRamInformations.to_dict()
        createdFailedGetRamInformations = FailedGetRamInformations.__init_from_dict__(validDict)
        assert isinstance(createdFailedGetRamInformations, FailedGetRamInformations)
        assert createdFailedGetRamInformations == self.failedGetRamInformations
        assert createdFailedGetRamInformations.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedGetRamInformations.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetRamInformations.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedGetRamInformations = FailedGetRamInformations.__init_from_json__(self.failedGetRamInformations.to_json())
        assert isinstance(createdFailedGetRamInformations, FailedGetRamInformations)
        assert createdFailedGetRamInformations == self.failedGetRamInformations

        with self.assertRaises(TypeError):
            FailedGetRamInformations.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetRamInformations.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedGetRamInformations = FailedGetRamInformations.__init_from_bytes__(self.failedGetRamInformations.to_bytes())
        assert isinstance(createdFailedGetRamInformations, FailedGetRamInformations)
        assert createdFailedGetRamInformations == self.failedGetRamInformations

        with self.assertRaises(TypeError):
            FailedGetRamInformations.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetRamInformations.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.failedGetRamInformations, attributeName, newValue)
            assert getattr(self.failedGetRamInformations, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetRamInformations, attributeName, badValue)
            assert getattr(self.failedGetRamInformations, attributeName) == newValue

            self.failedGetRamInformations.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedGetRamInformations, attributeName, newValue)
            self.failedGetRamInformations.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedGetRamInformations.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.failedGetRamInformations, attributeName)
            setattr(self.failedGetRamInformations, f"_{attributeName}", badValue)
            assert getattr(self.failedGetRamInformations, f"check_{attributeName}_conformity")() == False
            assert self.failedGetRamInformations.check_attributes_conformity() == False
            assert self.failedGetRamInformations.isConform == False
            assert str(self.failedGetRamInformations) == NOT_CONFORM_TEXT

            setattr(self.failedGetRamInformations, f"_{attributeName}", value)
            assert getattr(self.failedGetRamInformations, f"check_{attributeName}_conformity")() == True
            assert self.failedGetRamInformations.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedGetRamInformations.set_target_from_instance(source) == True
        assert self.failedGetRamInformations.targetId == 55
        assert self.failedGetRamInformations.targetClassUuid == source.uuid
        assert self.failedGetRamInformations.targetClassName == source.className
        assert self.failedGetRamInformations.targetClassId == 12
        assert self.failedGetRamInformations.targetClassCode == 0x120
        assert self.failedGetRamInformations.targetComponentName == source.componentName
        assert self.failedGetRamInformations.targetComponentType == source.componentType
        assert self.failedGetRamInformations.targetSystemId == source.systemId
        assert self.failedGetRamInformations.targetFolderPath == ""
        assert self.failedGetRamInformations.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedGetRamInformations.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedGetRamInformations.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedGetRamInformations.set_target_from_instance(badSource) == False
        assert self.failedGetRamInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetRamInformations.set_target_from_instance(source) == False

        self.failedGetRamInformations.lock()
        assert self.failedGetRamInformations.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedGetRamInformations.set_target_from_component(source) == True
        assert self.failedGetRamInformations.targetId == 55
        assert self.failedGetRamInformations.targetClassUuid == source.uuid
        assert self.failedGetRamInformations.targetClassName == source.className
        assert self.failedGetRamInformations.targetClassId == 12
        assert self.failedGetRamInformations.targetClassCode == 0x120
        assert self.failedGetRamInformations.targetComponentName == source.componentName
        assert self.failedGetRamInformations.targetComponentType == source.componentType
        assert self.failedGetRamInformations.targetSystemId == source.systemId
        assert self.failedGetRamInformations.targetFolderPath == ""
        assert self.failedGetRamInformations.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedGetRamInformations.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedGetRamInformations.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedGetRamInformations.set_target_from_component(badSource) == False
        assert self.failedGetRamInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetRamInformations.set_target_from_component(source) == False

        self.failedGetRamInformations.lock()
        assert self.failedGetRamInformations.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedGetRamInformations.update({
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
        assert self.failedGetRamInformations.accessorName == "new user"
        assert self.failedGetRamInformations.accessType == "write"
        assert self.failedGetRamInformations.targetFolderPath == "data/new"
        assert self.failedGetRamInformations.targetFolderName == "new"
        assert self.failedGetRamInformations.targetFolderSize == 200
        assert self.failedGetRamInformations.targetFolderFileCount == 13
        assert self.failedGetRamInformations.targetStockageTotalMemory == 2000
        assert self.failedGetRamInformations.targetStockageAvailableMemory == 100
        assert self.failedGetRamInformations.targetStockageUsagePercentage == 95.5
        assert self.failedGetRamInformations.targetComponentName == "new component"
        assert self.failedGetRamInformations.targetComponentType == "soundCard"
        assert self.failedGetRamInformations.targetSystemId == 8
        assert self.failedGetRamInformations.targetId == 43
        assert self.failedGetRamInformations.targetClassUuid == "new-target-uuid"
        assert self.failedGetRamInformations.targetClassName == "NewTarget"
        assert self.failedGetRamInformations.targetClassId == 11
        assert self.failedGetRamInformations.targetClassCode == 257
        assert self.failedGetRamInformations.description == "updated"

        assert self.failedGetRamInformations.update({"unknownKey": 1}) == False
        assert self.failedGetRamInformations.update("not_a_dict") == False
        assert self.failedGetRamInformations.update({"readOnly": True}) == True
        assert self.failedGetRamInformations.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedGetRamInformations.to_dict()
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
        assert data["checksum"] == self.failedGetRamInformations.checksum
        assert "checksum" not in self.failedGetRamInformations.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedGetRamInformations(readOnly=False)
        assert target.from_dict(self.failedGetRamInformations.to_dict()) == True
        assert target == self.failedGetRamInformations

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedGetRamInformations.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedGetRamInformations.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedGetRamInformations)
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
        assert self.failedGetRamInformations.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedGetRamInformations.uuid == "restored-uuid"
        assert self.failedGetRamInformations.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedGetRamInformations.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedGetRamInformations.checksum
        assert self.failedGetRamInformations.restore_identity({}) == False
        assert self.failedGetRamInformations.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedGetRamInformations.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedGetRamInformations.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedGetRamInformations.clone()
            assert clone.uuid != self.failedGetRamInformations.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedGetRamInformations.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedGetRamInformations = self.build_failedGetRamInformations(readOnly=True)
        assert lockedFailedGetRamInformations.unlock() == True
        assert lockedFailedGetRamInformations.instanceVersion == 2
        assert lockedFailedGetRamInformations.unlock() == False
        assert lockedFailedGetRamInformations.instanceVersion == 2
