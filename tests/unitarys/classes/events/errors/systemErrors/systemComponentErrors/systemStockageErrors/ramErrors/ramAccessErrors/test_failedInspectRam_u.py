"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedInspectRam import *

class Test_failedInspectRam_u(unittest.TestCase):
    """
        testing class of the FailedInspectRam

            attribute:
                failedInspectRam: class to test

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

    def build_failedInspectRam(self, readOnly: bool = False):
        return FailedInspectRam(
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
            eventType="failedInspectRam",
            event="failed inspect ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectRam",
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
            self.failedInspectRam = self.build_failedInspectRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInspectRam, FailedInspectRam)
        assert isinstance(self.failedInspectRam, RamAccessError)
        assert isinstance(self.failedInspectRam, RamError)
        assert isinstance(self.failedInspectRam, RamEvent)
        assert isinstance(self.failedInspectRam, FailedInspectSystemStockage)
        assert isinstance(self.failedInspectRam, SystemStockageAccessError)
        assert isinstance(self.failedInspectRam, SystemStockageError)
        assert isinstance(self.failedInspectRam, SystemStockageEvent)
        assert isinstance(self.failedInspectRam, FailedInspectFolder)
        assert isinstance(self.failedInspectRam, FolderAccessError)
        assert isinstance(self.failedInspectRam, FolderError)
        assert isinstance(self.failedInspectRam, FolderEvent)
        assert isinstance(self.failedInspectRam, FailedInspectSystemComponent)
        assert isinstance(self.failedInspectRam, SystemComponentAccessError)
        assert isinstance(self.failedInspectRam, SystemComponentError)
        assert isinstance(self.failedInspectRam, SystemComponentEvent)
        assert isinstance(self.failedInspectRam, ClassAccessError)
        assert isinstance(self.failedInspectRam, ClassAccessEvent)
        assert isinstance(self.failedInspectRam, ClassError)
        assert isinstance(self.failedInspectRam, ClassEvent)
        assert isinstance(self.failedInspectRam, Error)
        assert isinstance(self.failedInspectRam, Event)
        assert isinstance(self.failedInspectRam, MainClass)
        assert isinstance(self.failedInspectRam, Exception)

        assert self.failedInspectRam.id == 1
        assert self.failedInspectRam.accessorName == "test user"
        assert self.failedInspectRam.accessType == "read"
        assert self.failedInspectRam.targetFolderPath == "data/disk"
        assert self.failedInspectRam.targetFolderName == "disk"
        assert self.failedInspectRam.targetFolderSize == 100
        assert self.failedInspectRam.targetFolderFileCount == 12
        assert self.failedInspectRam.targetStockageTotalMemory == 1000
        assert self.failedInspectRam.targetStockageAvailableMemory == 750
        assert self.failedInspectRam.targetStockageUsagePercentage == 25.0
        assert self.failedInspectRam.targetComponentName == "test component"
        assert self.failedInspectRam.targetComponentType == "graphicCard"
        assert self.failedInspectRam.targetSystemId == 7
        assert self.failedInspectRam.targetId == 42
        assert self.failedInspectRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInspectRam.targetClassName == "TestTarget"
        assert self.failedInspectRam.targetClassId == 10
        assert self.failedInspectRam.targetClassCode == 256
        assert self.failedInspectRam.eventType == "failedInspectRam"
        assert self.failedInspectRam.event == "failed inspect ram"
        assert self.failedInspectRam.classType == "FailedInspectRam"
        assert self.failedInspectRam.className == "FailedInspectRam"
        assert self.failedInspectRam.isConform == True

    def test_creation(self):
        defaultFailedInspectRam = FailedInspectRam()
        assert defaultFailedInspectRam.id == 0
        assert defaultFailedInspectRam.readOnly == True
        assert defaultFailedInspectRam.accessorName == ""
        assert defaultFailedInspectRam.accessType == "inspect"
        assert defaultFailedInspectRam.targetFolderPath == ""
        assert defaultFailedInspectRam.targetFolderName == ""
        assert defaultFailedInspectRam.targetFolderSize == -1
        assert defaultFailedInspectRam.targetFolderFileCount == -1
        assert defaultFailedInspectRam.targetStockageTotalMemory == -1
        assert defaultFailedInspectRam.targetStockageAvailableMemory == -1
        assert defaultFailedInspectRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedInspectRam.targetComponentName == ""
        assert defaultFailedInspectRam.targetComponentType == ""
        assert defaultFailedInspectRam.targetSystemId == 0
        assert defaultFailedInspectRam.targetId == 0
        assert defaultFailedInspectRam.targetClassUuid == ""
        assert defaultFailedInspectRam.targetClassName == ""
        assert defaultFailedInspectRam.targetClassId == 0
        assert defaultFailedInspectRam.targetClassCode == 0
        assert defaultFailedInspectRam.eventType == "ramAccessError"
        assert defaultFailedInspectRam.event == "failed inspect ram"
        assert defaultFailedInspectRam.eventCode == 500
        assert defaultFailedInspectRam.eventLevel == 2
        assert defaultFailedInspectRam.classType == "FailedInspectRam"
        assert defaultFailedInspectRam.className == "FailedInspectRam"
        assert defaultFailedInspectRam.isConform == True

        with self.assertRaises(FailedInspectRam):
            raise defaultFailedInspectRam
        with self.assertRaises(RamAccessError):
            raise defaultFailedInspectRam
        with self.assertRaises(RamError):
            raise defaultFailedInspectRam
        with self.assertRaises(RamEvent):
            raise defaultFailedInspectRam
        with self.assertRaises(FailedInspectSystemStockage):
            raise defaultFailedInspectRam
        with self.assertRaises(SystemStockageAccessError):
            raise defaultFailedInspectRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedInspectRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedInspectRam
        with self.assertRaises(FailedInspectFolder):
            raise defaultFailedInspectRam
        with self.assertRaises(FolderAccessError):
            raise defaultFailedInspectRam
        with self.assertRaises(FolderError):
            raise defaultFailedInspectRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedInspectRam
        with self.assertRaises(FailedInspectSystemComponent):
            raise defaultFailedInspectRam
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedInspectRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInspectRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInspectRam
        with self.assertRaises(ClassAccessError):
            raise defaultFailedInspectRam
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedInspectRam
        with self.assertRaises(ClassError):
            raise defaultFailedInspectRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedInspectRam
        with self.assertRaises(Error):
            raise defaultFailedInspectRam
        with self.assertRaises(Event):
            raise defaultFailedInspectRam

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
                FailedInspectRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInspectRam.to_dict()
        createdFailedInspectRam = FailedInspectRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedInspectRam, FailedInspectRam)
        assert createdFailedInspectRam == self.failedInspectRam
        assert createdFailedInspectRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInspectRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInspectRam = FailedInspectRam.__init_from_json__(self.failedInspectRam.to_json())
        assert isinstance(createdFailedInspectRam, FailedInspectRam)
        assert createdFailedInspectRam == self.failedInspectRam

        with self.assertRaises(TypeError):
            FailedInspectRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInspectRam = FailedInspectRam.__init_from_bytes__(self.failedInspectRam.to_bytes())
        assert isinstance(createdFailedInspectRam, FailedInspectRam)
        assert createdFailedInspectRam == self.failedInspectRam

        with self.assertRaises(TypeError):
            FailedInspectRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInspectRam, attributeName, newValue)
            assert getattr(self.failedInspectRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInspectRam, attributeName, badValue)
            assert getattr(self.failedInspectRam, attributeName) == newValue

            self.failedInspectRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInspectRam, attributeName, newValue)
            self.failedInspectRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInspectRam.check_attributes_conformity() == True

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
            value = getattr(self.failedInspectRam, attributeName)
            setattr(self.failedInspectRam, f"_{attributeName}", badValue)
            assert getattr(self.failedInspectRam, f"check_{attributeName}_conformity")() == False
            assert self.failedInspectRam.check_attributes_conformity() == False
            assert self.failedInspectRam.isConform == False
            assert str(self.failedInspectRam) == NOT_CONFORM_TEXT

            setattr(self.failedInspectRam, f"_{attributeName}", value)
            assert getattr(self.failedInspectRam, f"check_{attributeName}_conformity")() == True
            assert self.failedInspectRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInspectRam.set_target_from_instance(source) == True
        assert self.failedInspectRam.targetId == 55
        assert self.failedInspectRam.targetClassUuid == source.uuid
        assert self.failedInspectRam.targetClassName == source.className
        assert self.failedInspectRam.targetClassId == 12
        assert self.failedInspectRam.targetClassCode == 0x120
        assert self.failedInspectRam.targetComponentName == source.componentName
        assert self.failedInspectRam.targetComponentType == source.componentType
        assert self.failedInspectRam.targetSystemId == source.systemId
        assert self.failedInspectRam.targetFolderPath == ""
        assert self.failedInspectRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInspectRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInspectRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedInspectRam.set_target_from_instance(badSource) == False
        assert self.failedInspectRam.targetId == 55

        source._componentName = 123
        assert self.failedInspectRam.set_target_from_instance(source) == False

        self.failedInspectRam.lock()
        assert self.failedInspectRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInspectRam.set_target_from_component(source) == True
        assert self.failedInspectRam.targetId == 55
        assert self.failedInspectRam.targetClassUuid == source.uuid
        assert self.failedInspectRam.targetClassName == source.className
        assert self.failedInspectRam.targetClassId == 12
        assert self.failedInspectRam.targetClassCode == 0x120
        assert self.failedInspectRam.targetComponentName == source.componentName
        assert self.failedInspectRam.targetComponentType == source.componentType
        assert self.failedInspectRam.targetSystemId == source.systemId
        assert self.failedInspectRam.targetFolderPath == ""
        assert self.failedInspectRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedInspectRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedInspectRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedInspectRam.set_target_from_component(badSource) == False
        assert self.failedInspectRam.targetId == 55

        source._componentName = 123
        assert self.failedInspectRam.set_target_from_component(source) == False

        self.failedInspectRam.lock()
        assert self.failedInspectRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInspectRam.update({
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
        assert self.failedInspectRam.accessorName == "new user"
        assert self.failedInspectRam.accessType == "write"
        assert self.failedInspectRam.targetFolderPath == "data/new"
        assert self.failedInspectRam.targetFolderName == "new"
        assert self.failedInspectRam.targetFolderSize == 200
        assert self.failedInspectRam.targetFolderFileCount == 13
        assert self.failedInspectRam.targetStockageTotalMemory == 2000
        assert self.failedInspectRam.targetStockageAvailableMemory == 100
        assert self.failedInspectRam.targetStockageUsagePercentage == 95.5
        assert self.failedInspectRam.targetComponentName == "new component"
        assert self.failedInspectRam.targetComponentType == "soundCard"
        assert self.failedInspectRam.targetSystemId == 8
        assert self.failedInspectRam.targetId == 43
        assert self.failedInspectRam.targetClassUuid == "new-target-uuid"
        assert self.failedInspectRam.targetClassName == "NewTarget"
        assert self.failedInspectRam.targetClassId == 11
        assert self.failedInspectRam.targetClassCode == 257
        assert self.failedInspectRam.description == "updated"

        assert self.failedInspectRam.update({"unknownKey": 1}) == False
        assert self.failedInspectRam.update("not_a_dict") == False
        assert self.failedInspectRam.update({"readOnly": True}) == True
        assert self.failedInspectRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInspectRam.to_dict()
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
        assert data["checksum"] == self.failedInspectRam.checksum
        assert "checksum" not in self.failedInspectRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInspectRam(readOnly=False)
        assert target.from_dict(self.failedInspectRam.to_dict()) == True
        assert target == self.failedInspectRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInspectRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInspectRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInspectRam)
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
        assert self.failedInspectRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInspectRam.uuid == "restored-uuid"
        assert self.failedInspectRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInspectRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInspectRam.checksum
        assert self.failedInspectRam.restore_identity({}) == False
        assert self.failedInspectRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInspectRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInspectRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInspectRam.clone()
            assert clone.uuid != self.failedInspectRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInspectRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInspectRam = self.build_failedInspectRam(readOnly=True)
        assert lockedFailedInspectRam.unlock() == True
        assert lockedFailedInspectRam.instanceVersion == 2
        assert lockedFailedInspectRam.unlock() == False
        assert lockedFailedInspectRam.instanceVersion == 2
