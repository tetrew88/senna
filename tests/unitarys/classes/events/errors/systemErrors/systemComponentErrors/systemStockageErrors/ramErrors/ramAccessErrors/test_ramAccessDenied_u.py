"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessDenied import *

class Test_ramAccessDenied_u(unittest.TestCase):
    """
        testing class of the RamAccessDenied

            attribute:
                ramAccessDenied: class to test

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

    def build_ramAccessDenied(self, readOnly: bool = False):
        return RamAccessDenied(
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
            eventType="ramAccessDenied",
            event="ram access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamAccessDenied",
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
            self.ramAccessDenied = self.build_ramAccessDenied()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramAccessDenied, RamAccessDenied)
        assert isinstance(self.ramAccessDenied, RamAccessError)
        assert isinstance(self.ramAccessDenied, RamError)
        assert isinstance(self.ramAccessDenied, RamEvent)
        assert isinstance(self.ramAccessDenied, SystemStockageAccessDenied)
        assert isinstance(self.ramAccessDenied, SystemStockageAccessError)
        assert isinstance(self.ramAccessDenied, SystemStockageError)
        assert isinstance(self.ramAccessDenied, SystemStockageEvent)
        assert isinstance(self.ramAccessDenied, FolderAccessDenied)
        assert isinstance(self.ramAccessDenied, FolderAccessError)
        assert isinstance(self.ramAccessDenied, FolderError)
        assert isinstance(self.ramAccessDenied, FolderEvent)
        assert isinstance(self.ramAccessDenied, SystemComponentAccessDenied)
        assert isinstance(self.ramAccessDenied, SystemComponentAccessError)
        assert isinstance(self.ramAccessDenied, SystemComponentError)
        assert isinstance(self.ramAccessDenied, SystemComponentEvent)
        assert isinstance(self.ramAccessDenied, ClassAccessError)
        assert isinstance(self.ramAccessDenied, ClassAccessEvent)
        assert isinstance(self.ramAccessDenied, ClassError)
        assert isinstance(self.ramAccessDenied, ClassEvent)
        assert isinstance(self.ramAccessDenied, Error)
        assert isinstance(self.ramAccessDenied, Event)
        assert isinstance(self.ramAccessDenied, MainClass)
        assert isinstance(self.ramAccessDenied, Exception)

        assert self.ramAccessDenied.id == 1
        assert self.ramAccessDenied.accessorName == "test user"
        assert self.ramAccessDenied.accessType == "read"
        assert self.ramAccessDenied.targetFolderPath == "data/disk"
        assert self.ramAccessDenied.targetFolderName == "disk"
        assert self.ramAccessDenied.targetFolderSize == 100
        assert self.ramAccessDenied.targetFolderFileCount == 12
        assert self.ramAccessDenied.targetStockageTotalMemory == 1000
        assert self.ramAccessDenied.targetStockageAvailableMemory == 750
        assert self.ramAccessDenied.targetStockageUsagePercentage == 25.0
        assert self.ramAccessDenied.targetComponentName == "test component"
        assert self.ramAccessDenied.targetComponentType == "graphicCard"
        assert self.ramAccessDenied.targetSystemId == 7
        assert self.ramAccessDenied.targetId == 42
        assert self.ramAccessDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.ramAccessDenied.targetClassName == "TestTarget"
        assert self.ramAccessDenied.targetClassId == 10
        assert self.ramAccessDenied.targetClassCode == 256
        assert self.ramAccessDenied.eventType == "ramAccessDenied"
        assert self.ramAccessDenied.event == "ram access denied"
        assert self.ramAccessDenied.classType == "RamAccessDenied"
        assert self.ramAccessDenied.className == "RamAccessDenied"
        assert self.ramAccessDenied.isConform == True

    def test_creation(self):
        defaultRamAccessDenied = RamAccessDenied()
        assert defaultRamAccessDenied.id == 0
        assert defaultRamAccessDenied.readOnly == True
        assert defaultRamAccessDenied.accessorName == ""
        assert defaultRamAccessDenied.accessType == "read"
        assert defaultRamAccessDenied.targetFolderPath == ""
        assert defaultRamAccessDenied.targetFolderName == ""
        assert defaultRamAccessDenied.targetFolderSize == -1
        assert defaultRamAccessDenied.targetFolderFileCount == -1
        assert defaultRamAccessDenied.targetStockageTotalMemory == -1
        assert defaultRamAccessDenied.targetStockageAvailableMemory == -1
        assert defaultRamAccessDenied.targetStockageUsagePercentage == -1.0
        assert defaultRamAccessDenied.targetComponentName == ""
        assert defaultRamAccessDenied.targetComponentType == ""
        assert defaultRamAccessDenied.targetSystemId == 0
        assert defaultRamAccessDenied.targetId == 0
        assert defaultRamAccessDenied.targetClassUuid == ""
        assert defaultRamAccessDenied.targetClassName == ""
        assert defaultRamAccessDenied.targetClassId == 0
        assert defaultRamAccessDenied.targetClassCode == 0
        assert defaultRamAccessDenied.eventType == "ramAccessError"
        assert defaultRamAccessDenied.event == "ram access denied"
        assert defaultRamAccessDenied.eventCode == 403
        assert defaultRamAccessDenied.eventLevel == 3
        assert defaultRamAccessDenied.classType == "RamAccessDenied"
        assert defaultRamAccessDenied.className == "RamAccessDenied"
        assert defaultRamAccessDenied.isConform == True

        with self.assertRaises(RamAccessDenied):
            raise defaultRamAccessDenied
        with self.assertRaises(RamAccessError):
            raise defaultRamAccessDenied
        with self.assertRaises(RamError):
            raise defaultRamAccessDenied
        with self.assertRaises(RamEvent):
            raise defaultRamAccessDenied
        with self.assertRaises(SystemStockageAccessDenied):
            raise defaultRamAccessDenied
        with self.assertRaises(SystemStockageAccessError):
            raise defaultRamAccessDenied
        with self.assertRaises(SystemStockageError):
            raise defaultRamAccessDenied
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamAccessDenied
        with self.assertRaises(FolderAccessDenied):
            raise defaultRamAccessDenied
        with self.assertRaises(FolderAccessError):
            raise defaultRamAccessDenied
        with self.assertRaises(FolderError):
            raise defaultRamAccessDenied
        with self.assertRaises(FolderEvent):
            raise defaultRamAccessDenied
        with self.assertRaises(SystemComponentAccessDenied):
            raise defaultRamAccessDenied
        with self.assertRaises(SystemComponentAccessError):
            raise defaultRamAccessDenied
        with self.assertRaises(SystemComponentError):
            raise defaultRamAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamAccessDenied
        with self.assertRaises(ClassAccessError):
            raise defaultRamAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise defaultRamAccessDenied
        with self.assertRaises(ClassError):
            raise defaultRamAccessDenied
        with self.assertRaises(ClassEvent):
            raise defaultRamAccessDenied
        with self.assertRaises(Error):
            raise defaultRamAccessDenied
        with self.assertRaises(Event):
            raise defaultRamAccessDenied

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
                RamAccessDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramAccessDenied.to_dict()
        createdRamAccessDenied = RamAccessDenied.__init_from_dict__(validDict)
        assert isinstance(createdRamAccessDenied, RamAccessDenied)
        assert createdRamAccessDenied == self.ramAccessDenied
        assert createdRamAccessDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamAccessDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamAccessDenied = RamAccessDenied.__init_from_json__(self.ramAccessDenied.to_json())
        assert isinstance(createdRamAccessDenied, RamAccessDenied)
        assert createdRamAccessDenied == self.ramAccessDenied

        with self.assertRaises(TypeError):
            RamAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamAccessDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamAccessDenied = RamAccessDenied.__init_from_bytes__(self.ramAccessDenied.to_bytes())
        assert isinstance(createdRamAccessDenied, RamAccessDenied)
        assert createdRamAccessDenied == self.ramAccessDenied

        with self.assertRaises(TypeError):
            RamAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamAccessDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.ramAccessDenied, attributeName, newValue)
            assert getattr(self.ramAccessDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramAccessDenied, attributeName, badValue)
            assert getattr(self.ramAccessDenied, attributeName) == newValue

            self.ramAccessDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramAccessDenied, attributeName, newValue)
            self.ramAccessDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramAccessDenied.check_attributes_conformity() == True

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
            value = getattr(self.ramAccessDenied, attributeName)
            setattr(self.ramAccessDenied, f"_{attributeName}", badValue)
            assert getattr(self.ramAccessDenied, f"check_{attributeName}_conformity")() == False
            assert self.ramAccessDenied.check_attributes_conformity() == False
            assert self.ramAccessDenied.isConform == False
            assert str(self.ramAccessDenied) == NOT_CONFORM_TEXT

            setattr(self.ramAccessDenied, f"_{attributeName}", value)
            assert getattr(self.ramAccessDenied, f"check_{attributeName}_conformity")() == True
            assert self.ramAccessDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramAccessDenied.set_target_from_instance(source) == True
        assert self.ramAccessDenied.targetId == 55
        assert self.ramAccessDenied.targetClassUuid == source.uuid
        assert self.ramAccessDenied.targetClassName == source.className
        assert self.ramAccessDenied.targetClassId == 12
        assert self.ramAccessDenied.targetClassCode == 0x120
        assert self.ramAccessDenied.targetComponentName == source.componentName
        assert self.ramAccessDenied.targetComponentType == source.componentType
        assert self.ramAccessDenied.targetSystemId == source.systemId
        assert self.ramAccessDenied.targetFolderPath == ""
        assert self.ramAccessDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAccessDenied.set_target_from_instance(badSource) == False
        assert self.ramAccessDenied.targetId == 55

        source._componentName = 123
        assert self.ramAccessDenied.set_target_from_instance(source) == False

        self.ramAccessDenied.lock()
        assert self.ramAccessDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramAccessDenied.set_target_from_component(source) == True
        assert self.ramAccessDenied.targetId == 55
        assert self.ramAccessDenied.targetClassUuid == source.uuid
        assert self.ramAccessDenied.targetClassName == source.className
        assert self.ramAccessDenied.targetClassId == 12
        assert self.ramAccessDenied.targetClassCode == 0x120
        assert self.ramAccessDenied.targetComponentName == source.componentName
        assert self.ramAccessDenied.targetComponentType == source.componentType
        assert self.ramAccessDenied.targetSystemId == source.systemId
        assert self.ramAccessDenied.targetFolderPath == ""
        assert self.ramAccessDenied.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramAccessDenied.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramAccessDenied.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramAccessDenied.set_target_from_component(badSource) == False
        assert self.ramAccessDenied.targetId == 55

        source._componentName = 123
        assert self.ramAccessDenied.set_target_from_component(source) == False

        self.ramAccessDenied.lock()
        assert self.ramAccessDenied.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramAccessDenied.update({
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
        assert self.ramAccessDenied.accessorName == "new user"
        assert self.ramAccessDenied.accessType == "write"
        assert self.ramAccessDenied.targetFolderPath == "data/new"
        assert self.ramAccessDenied.targetFolderName == "new"
        assert self.ramAccessDenied.targetFolderSize == 200
        assert self.ramAccessDenied.targetFolderFileCount == 13
        assert self.ramAccessDenied.targetStockageTotalMemory == 2000
        assert self.ramAccessDenied.targetStockageAvailableMemory == 100
        assert self.ramAccessDenied.targetStockageUsagePercentage == 95.5
        assert self.ramAccessDenied.targetComponentName == "new component"
        assert self.ramAccessDenied.targetComponentType == "soundCard"
        assert self.ramAccessDenied.targetSystemId == 8
        assert self.ramAccessDenied.targetId == 43
        assert self.ramAccessDenied.targetClassUuid == "new-target-uuid"
        assert self.ramAccessDenied.targetClassName == "NewTarget"
        assert self.ramAccessDenied.targetClassId == 11
        assert self.ramAccessDenied.targetClassCode == 257
        assert self.ramAccessDenied.description == "updated"

        assert self.ramAccessDenied.update({"unknownKey": 1}) == False
        assert self.ramAccessDenied.update("not_a_dict") == False
        assert self.ramAccessDenied.update({"readOnly": True}) == True
        assert self.ramAccessDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramAccessDenied.to_dict()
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
        assert data["checksum"] == self.ramAccessDenied.checksum
        assert "checksum" not in self.ramAccessDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamAccessDenied(readOnly=False)
        assert target.from_dict(self.ramAccessDenied.to_dict()) == True
        assert target == self.ramAccessDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramAccessDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramAccessDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramAccessDenied)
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
        assert self.ramAccessDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramAccessDenied.uuid == "restored-uuid"
        assert self.ramAccessDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramAccessDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramAccessDenied.checksum
        assert self.ramAccessDenied.restore_identity({}) == False
        assert self.ramAccessDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramAccessDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramAccessDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramAccessDenied.clone()
            assert clone.uuid != self.ramAccessDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramAccessDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamAccessDenied = self.build_ramAccessDenied(readOnly=True)
        assert lockedRamAccessDenied.unlock() == True
        assert lockedRamAccessDenied.instanceVersion == 2
        assert lockedRamAccessDenied.unlock() == False
        assert lockedRamAccessDenied.instanceVersion == 2
