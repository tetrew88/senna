"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.ramSerializationError import *

class Test_ramSerializationError_u(unittest.TestCase):
    """
        testing class of the RamSerializationError

            attribute:
                ramSerializationError: class to test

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

    def build_ramSerializationError(self, readOnly: bool = False):
        return RamSerializationError(
            id=1,
            serializationFormat="json",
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
            eventType="ramSerializationError",
            event="ram serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamSerializationError",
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
            self.ramSerializationError = self.build_ramSerializationError()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.ramSerializationError, RamSerializationError)
        assert isinstance(self.ramSerializationError, RamError)
        assert isinstance(self.ramSerializationError, RamEvent)
        assert isinstance(self.ramSerializationError, SystemStockageSerializationError)
        assert isinstance(self.ramSerializationError, SystemStockageError)
        assert isinstance(self.ramSerializationError, SystemStockageEvent)
        assert isinstance(self.ramSerializationError, FolderSerializationError)
        assert isinstance(self.ramSerializationError, FolderError)
        assert isinstance(self.ramSerializationError, FolderEvent)
        assert isinstance(self.ramSerializationError, SystemComponentSerializationError)
        assert isinstance(self.ramSerializationError, SystemComponentError)
        assert isinstance(self.ramSerializationError, SystemComponentEvent)
        assert isinstance(self.ramSerializationError, ClassSerializationError)
        assert isinstance(self.ramSerializationError, ClassSerializationEvent)
        assert isinstance(self.ramSerializationError, ClassError)
        assert isinstance(self.ramSerializationError, ClassEvent)
        assert isinstance(self.ramSerializationError, Error)
        assert isinstance(self.ramSerializationError, Event)
        assert isinstance(self.ramSerializationError, MainClass)
        assert isinstance(self.ramSerializationError, Exception)

        assert self.ramSerializationError.id == 1
        assert self.ramSerializationError.serializationFormat == "json"
        assert self.ramSerializationError.targetFolderPath == "data/disk"
        assert self.ramSerializationError.targetFolderName == "disk"
        assert self.ramSerializationError.targetFolderSize == 100
        assert self.ramSerializationError.targetFolderFileCount == 12
        assert self.ramSerializationError.targetStockageTotalMemory == 1000
        assert self.ramSerializationError.targetStockageAvailableMemory == 750
        assert self.ramSerializationError.targetStockageUsagePercentage == 25.0
        assert self.ramSerializationError.targetComponentName == "test component"
        assert self.ramSerializationError.targetComponentType == "graphicCard"
        assert self.ramSerializationError.targetSystemId == 7
        assert self.ramSerializationError.targetId == 42
        assert self.ramSerializationError.targetClassUuid == "test-target-uuid-1234"
        assert self.ramSerializationError.targetClassName == "TestTarget"
        assert self.ramSerializationError.targetClassId == 10
        assert self.ramSerializationError.targetClassCode == 256
        assert self.ramSerializationError.eventType == "ramSerializationError"
        assert self.ramSerializationError.event == "ram serialization error"
        assert self.ramSerializationError.classType == "RamSerializationError"
        assert self.ramSerializationError.className == "RamSerializationError"
        assert self.ramSerializationError.isConform == True

    def test_creation(self):
        defaultRamSerializationError = RamSerializationError()
        assert defaultRamSerializationError.id == 0
        assert defaultRamSerializationError.readOnly == True
        assert defaultRamSerializationError.serializationFormat == "json"
        assert defaultRamSerializationError.targetFolderPath == ""
        assert defaultRamSerializationError.targetFolderName == ""
        assert defaultRamSerializationError.targetFolderSize == -1
        assert defaultRamSerializationError.targetFolderFileCount == -1
        assert defaultRamSerializationError.targetStockageTotalMemory == -1
        assert defaultRamSerializationError.targetStockageAvailableMemory == -1
        assert defaultRamSerializationError.targetStockageUsagePercentage == -1.0
        assert defaultRamSerializationError.targetComponentName == ""
        assert defaultRamSerializationError.targetComponentType == ""
        assert defaultRamSerializationError.targetSystemId == 0
        assert defaultRamSerializationError.targetId == 0
        assert defaultRamSerializationError.targetClassUuid == ""
        assert defaultRamSerializationError.targetClassName == ""
        assert defaultRamSerializationError.targetClassId == 0
        assert defaultRamSerializationError.targetClassCode == 0
        assert defaultRamSerializationError.eventType == "ramSerializationError"
        assert defaultRamSerializationError.event == "ram serialization error"
        assert defaultRamSerializationError.eventCode == 500
        assert defaultRamSerializationError.eventLevel == 2
        assert defaultRamSerializationError.classType == "RamSerializationError"
        assert defaultRamSerializationError.className == "RamSerializationError"
        assert defaultRamSerializationError.isConform == True

        with self.assertRaises(RamSerializationError):
            raise defaultRamSerializationError
        with self.assertRaises(RamError):
            raise defaultRamSerializationError
        with self.assertRaises(RamEvent):
            raise defaultRamSerializationError
        with self.assertRaises(SystemStockageSerializationError):
            raise defaultRamSerializationError
        with self.assertRaises(SystemStockageError):
            raise defaultRamSerializationError
        with self.assertRaises(SystemStockageEvent):
            raise defaultRamSerializationError
        with self.assertRaises(FolderSerializationError):
            raise defaultRamSerializationError
        with self.assertRaises(FolderError):
            raise defaultRamSerializationError
        with self.assertRaises(FolderEvent):
            raise defaultRamSerializationError
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultRamSerializationError
        with self.assertRaises(SystemComponentError):
            raise defaultRamSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise defaultRamSerializationError
        with self.assertRaises(ClassSerializationError):
            raise defaultRamSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise defaultRamSerializationError
        with self.assertRaises(ClassError):
            raise defaultRamSerializationError
        with self.assertRaises(ClassEvent):
            raise defaultRamSerializationError
        with self.assertRaises(Error):
            raise defaultRamSerializationError
        with self.assertRaises(Event):
            raise defaultRamSerializationError

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                RamSerializationError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.ramSerializationError.to_dict()
        createdRamSerializationError = RamSerializationError.__init_from_dict__(validDict)
        assert isinstance(createdRamSerializationError, RamSerializationError)
        assert createdRamSerializationError == self.ramSerializationError
        assert createdRamSerializationError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            RamSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamSerializationError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdRamSerializationError = RamSerializationError.__init_from_json__(self.ramSerializationError.to_json())
        assert isinstance(createdRamSerializationError, RamSerializationError)
        assert createdRamSerializationError == self.ramSerializationError

        with self.assertRaises(TypeError):
            RamSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamSerializationError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdRamSerializationError = RamSerializationError.__init_from_bytes__(self.ramSerializationError.to_bytes())
        assert isinstance(createdRamSerializationError, RamSerializationError)
        assert createdRamSerializationError == self.ramSerializationError

        with self.assertRaises(TypeError):
            RamSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamSerializationError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.ramSerializationError, attributeName, newValue)
            assert getattr(self.ramSerializationError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.ramSerializationError, attributeName, badValue)
            assert getattr(self.ramSerializationError, attributeName) == newValue

            self.ramSerializationError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.ramSerializationError, attributeName, newValue)
            self.ramSerializationError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.ramSerializationError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.ramSerializationError, attributeName)
            setattr(self.ramSerializationError, f"_{attributeName}", badValue)
            assert getattr(self.ramSerializationError, f"check_{attributeName}_conformity")() == False
            assert self.ramSerializationError.check_attributes_conformity() == False
            assert self.ramSerializationError.isConform == False
            assert str(self.ramSerializationError) == NOT_CONFORM_TEXT

            setattr(self.ramSerializationError, f"_{attributeName}", value)
            assert getattr(self.ramSerializationError, f"check_{attributeName}_conformity")() == True
            assert self.ramSerializationError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.ramSerializationError.set_target_from_instance(source) == True
        assert self.ramSerializationError.targetId == 55
        assert self.ramSerializationError.targetClassUuid == source.uuid
        assert self.ramSerializationError.targetClassName == source.className
        assert self.ramSerializationError.targetClassId == 12
        assert self.ramSerializationError.targetClassCode == 0x120
        assert self.ramSerializationError.targetComponentName == source.componentName
        assert self.ramSerializationError.targetComponentType == source.componentType
        assert self.ramSerializationError.targetSystemId == source.systemId
        assert self.ramSerializationError.targetFolderPath == ""
        assert self.ramSerializationError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerializationError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerializationError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSerializationError.set_target_from_instance(badSource) == False
        assert self.ramSerializationError.targetId == 55

        source._componentName = 123
        assert self.ramSerializationError.set_target_from_instance(source) == False

        self.ramSerializationError.lock()
        assert self.ramSerializationError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.ramSerializationError.set_target_from_component(source) == True
        assert self.ramSerializationError.targetId == 55
        assert self.ramSerializationError.targetClassUuid == source.uuid
        assert self.ramSerializationError.targetClassName == source.className
        assert self.ramSerializationError.targetClassId == 12
        assert self.ramSerializationError.targetClassCode == 0x120
        assert self.ramSerializationError.targetComponentName == source.componentName
        assert self.ramSerializationError.targetComponentType == source.componentType
        assert self.ramSerializationError.targetSystemId == source.systemId
        assert self.ramSerializationError.targetFolderPath == ""
        assert self.ramSerializationError.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.ramSerializationError.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.ramSerializationError.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.ramSerializationError.set_target_from_component(badSource) == False
        assert self.ramSerializationError.targetId == 55

        source._componentName = 123
        assert self.ramSerializationError.set_target_from_component(source) == False

        self.ramSerializationError.lock()
        assert self.ramSerializationError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.ramSerializationError.update({
            "serializationFormat": "bytes",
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
        assert self.ramSerializationError.serializationFormat == "bytes"
        assert self.ramSerializationError.targetFolderPath == "data/new"
        assert self.ramSerializationError.targetFolderName == "new"
        assert self.ramSerializationError.targetFolderSize == 200
        assert self.ramSerializationError.targetFolderFileCount == 13
        assert self.ramSerializationError.targetStockageTotalMemory == 2000
        assert self.ramSerializationError.targetStockageAvailableMemory == 100
        assert self.ramSerializationError.targetStockageUsagePercentage == 95.5
        assert self.ramSerializationError.targetComponentName == "new component"
        assert self.ramSerializationError.targetComponentType == "soundCard"
        assert self.ramSerializationError.targetSystemId == 8
        assert self.ramSerializationError.targetId == 43
        assert self.ramSerializationError.targetClassUuid == "new-target-uuid"
        assert self.ramSerializationError.targetClassName == "NewTarget"
        assert self.ramSerializationError.targetClassId == 11
        assert self.ramSerializationError.targetClassCode == 257
        assert self.ramSerializationError.description == "updated"

        assert self.ramSerializationError.update({"unknownKey": 1}) == False
        assert self.ramSerializationError.update("not_a_dict") == False
        assert self.ramSerializationError.update({"readOnly": True}) == True
        assert self.ramSerializationError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.ramSerializationError.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.ramSerializationError.checksum
        assert "checksum" not in self.ramSerializationError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = RamSerializationError(readOnly=False)
        assert target.from_dict(self.ramSerializationError.to_dict()) == True
        assert target == self.ramSerializationError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.ramSerializationError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.ramSerializationError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.ramSerializationError)
        assert "serializationFormat: json" in text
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
        assert self.ramSerializationError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.ramSerializationError.uuid == "restored-uuid"
        assert self.ramSerializationError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.ramSerializationError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.ramSerializationError.checksum
        assert self.ramSerializationError.restore_identity({}) == False
        assert self.ramSerializationError.checksum == checksum

        with self.assertRaises(TypeError):
            self.ramSerializationError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.ramSerializationError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.ramSerializationError.clone()
            assert clone.uuid != self.ramSerializationError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.ramSerializationError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedRamSerializationError = self.build_ramSerializationError(readOnly=True)
        assert lockedRamSerializationError.unlock() == True
        assert lockedRamSerializationError.instanceVersion == 2
        assert lockedRamSerializationError.unlock() == False
        assert lockedRamSerializationError.instanceVersion == 2
