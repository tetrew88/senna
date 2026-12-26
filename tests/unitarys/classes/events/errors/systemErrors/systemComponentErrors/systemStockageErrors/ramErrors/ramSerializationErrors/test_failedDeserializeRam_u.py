"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.failedDeserializeRam import *

class Test_failedDeserializeRam_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeRam

            attribute:
                failedDeserializeRam: class to test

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

    def build_failedDeserializeRam(self, readOnly: bool = False):
        return FailedDeserializeRam(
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
            eventType="failedDeserializeRam",
            event="failed deserialize ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeRam",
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
            self.failedDeserializeRam = self.build_failedDeserializeRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeRam, FailedDeserializeRam)
        assert isinstance(self.failedDeserializeRam, RamSerializationError)
        assert isinstance(self.failedDeserializeRam, RamError)
        assert isinstance(self.failedDeserializeRam, RamEvent)
        assert isinstance(self.failedDeserializeRam, FailedDeserializeSystemStockage)
        assert isinstance(self.failedDeserializeRam, SystemStockageSerializationError)
        assert isinstance(self.failedDeserializeRam, SystemStockageError)
        assert isinstance(self.failedDeserializeRam, SystemStockageEvent)
        assert isinstance(self.failedDeserializeRam, FailedDeserializeFolder)
        assert isinstance(self.failedDeserializeRam, FolderSerializationError)
        assert isinstance(self.failedDeserializeRam, FolderError)
        assert isinstance(self.failedDeserializeRam, FolderEvent)
        assert isinstance(self.failedDeserializeRam, FailedDeserializeSystemComponent)
        assert isinstance(self.failedDeserializeRam, SystemComponentSerializationError)
        assert isinstance(self.failedDeserializeRam, SystemComponentError)
        assert isinstance(self.failedDeserializeRam, SystemComponentEvent)
        assert isinstance(self.failedDeserializeRam, ClassSerializationError)
        assert isinstance(self.failedDeserializeRam, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeRam, ClassError)
        assert isinstance(self.failedDeserializeRam, ClassEvent)
        assert isinstance(self.failedDeserializeRam, Error)
        assert isinstance(self.failedDeserializeRam, Event)
        assert isinstance(self.failedDeserializeRam, MainClass)
        assert isinstance(self.failedDeserializeRam, Exception)

        assert self.failedDeserializeRam.id == 1
        assert self.failedDeserializeRam.serializationFormat == "json"
        assert self.failedDeserializeRam.targetFolderPath == "data/disk"
        assert self.failedDeserializeRam.targetFolderName == "disk"
        assert self.failedDeserializeRam.targetFolderSize == 100
        assert self.failedDeserializeRam.targetFolderFileCount == 12
        assert self.failedDeserializeRam.targetStockageTotalMemory == 1000
        assert self.failedDeserializeRam.targetStockageAvailableMemory == 750
        assert self.failedDeserializeRam.targetStockageUsagePercentage == 25.0
        assert self.failedDeserializeRam.targetComponentName == "test component"
        assert self.failedDeserializeRam.targetComponentType == "graphicCard"
        assert self.failedDeserializeRam.targetSystemId == 7
        assert self.failedDeserializeRam.targetId == 42
        assert self.failedDeserializeRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDeserializeRam.targetClassName == "TestTarget"
        assert self.failedDeserializeRam.targetClassId == 10
        assert self.failedDeserializeRam.targetClassCode == 256
        assert self.failedDeserializeRam.eventType == "failedDeserializeRam"
        assert self.failedDeserializeRam.event == "failed deserialize ram"
        assert self.failedDeserializeRam.classType == "FailedDeserializeRam"
        assert self.failedDeserializeRam.className == "FailedDeserializeRam"
        assert self.failedDeserializeRam.isConform == True

    def test_creation(self):
        defaultFailedDeserializeRam = FailedDeserializeRam()
        assert defaultFailedDeserializeRam.id == 0
        assert defaultFailedDeserializeRam.readOnly == True
        assert defaultFailedDeserializeRam.serializationFormat == "json"
        assert defaultFailedDeserializeRam.targetFolderPath == ""
        assert defaultFailedDeserializeRam.targetFolderName == ""
        assert defaultFailedDeserializeRam.targetFolderSize == -1
        assert defaultFailedDeserializeRam.targetFolderFileCount == -1
        assert defaultFailedDeserializeRam.targetStockageTotalMemory == -1
        assert defaultFailedDeserializeRam.targetStockageAvailableMemory == -1
        assert defaultFailedDeserializeRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedDeserializeRam.targetComponentName == ""
        assert defaultFailedDeserializeRam.targetComponentType == ""
        assert defaultFailedDeserializeRam.targetSystemId == 0
        assert defaultFailedDeserializeRam.targetId == 0
        assert defaultFailedDeserializeRam.targetClassUuid == ""
        assert defaultFailedDeserializeRam.targetClassName == ""
        assert defaultFailedDeserializeRam.targetClassId == 0
        assert defaultFailedDeserializeRam.targetClassCode == 0
        assert defaultFailedDeserializeRam.eventType == "ramSerializationError"
        assert defaultFailedDeserializeRam.event == "failed deserialize ram"
        assert defaultFailedDeserializeRam.eventCode == 422
        assert defaultFailedDeserializeRam.eventLevel == 2
        assert defaultFailedDeserializeRam.classType == "FailedDeserializeRam"
        assert defaultFailedDeserializeRam.className == "FailedDeserializeRam"
        assert defaultFailedDeserializeRam.isConform == True

        with self.assertRaises(FailedDeserializeRam):
            raise defaultFailedDeserializeRam
        with self.assertRaises(RamSerializationError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(RamError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(RamEvent):
            raise defaultFailedDeserializeRam
        with self.assertRaises(FailedDeserializeSystemStockage):
            raise defaultFailedDeserializeRam
        with self.assertRaises(SystemStockageSerializationError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedDeserializeRam
        with self.assertRaises(FailedDeserializeFolder):
            raise defaultFailedDeserializeRam
        with self.assertRaises(FolderSerializationError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(FolderError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedDeserializeRam
        with self.assertRaises(FailedDeserializeSystemComponent):
            raise defaultFailedDeserializeRam
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDeserializeRam
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedDeserializeRam
        with self.assertRaises(ClassError):
            raise defaultFailedDeserializeRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedDeserializeRam
        with self.assertRaises(Error):
            raise defaultFailedDeserializeRam
        with self.assertRaises(Event):
            raise defaultFailedDeserializeRam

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
                FailedDeserializeRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeRam.to_dict()
        createdFailedDeserializeRam = FailedDeserializeRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedDeserializeRam, FailedDeserializeRam)
        assert createdFailedDeserializeRam == self.failedDeserializeRam
        assert createdFailedDeserializeRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDeserializeRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDeserializeRam = FailedDeserializeRam.__init_from_json__(self.failedDeserializeRam.to_json())
        assert isinstance(createdFailedDeserializeRam, FailedDeserializeRam)
        assert createdFailedDeserializeRam == self.failedDeserializeRam

        with self.assertRaises(TypeError):
            FailedDeserializeRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDeserializeRam = FailedDeserializeRam.__init_from_bytes__(self.failedDeserializeRam.to_bytes())
        assert isinstance(createdFailedDeserializeRam, FailedDeserializeRam)
        assert createdFailedDeserializeRam == self.failedDeserializeRam

        with self.assertRaises(TypeError):
            FailedDeserializeRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedDeserializeRam, attributeName, newValue)
            assert getattr(self.failedDeserializeRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeRam, attributeName, badValue)
            assert getattr(self.failedDeserializeRam, attributeName) == newValue

            self.failedDeserializeRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDeserializeRam, attributeName, newValue)
            self.failedDeserializeRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDeserializeRam.check_attributes_conformity() == True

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
            value = getattr(self.failedDeserializeRam, attributeName)
            setattr(self.failedDeserializeRam, f"_{attributeName}", badValue)
            assert getattr(self.failedDeserializeRam, f"check_{attributeName}_conformity")() == False
            assert self.failedDeserializeRam.check_attributes_conformity() == False
            assert self.failedDeserializeRam.isConform == False
            assert str(self.failedDeserializeRam) == NOT_CONFORM_TEXT

            setattr(self.failedDeserializeRam, f"_{attributeName}", value)
            assert getattr(self.failedDeserializeRam, f"check_{attributeName}_conformity")() == True
            assert self.failedDeserializeRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDeserializeRam.set_target_from_instance(source) == True
        assert self.failedDeserializeRam.targetId == 55
        assert self.failedDeserializeRam.targetClassUuid == source.uuid
        assert self.failedDeserializeRam.targetClassName == source.className
        assert self.failedDeserializeRam.targetClassId == 12
        assert self.failedDeserializeRam.targetClassCode == 0x120
        assert self.failedDeserializeRam.targetComponentName == source.componentName
        assert self.failedDeserializeRam.targetComponentType == source.componentType
        assert self.failedDeserializeRam.targetSystemId == source.systemId
        assert self.failedDeserializeRam.targetFolderPath == ""
        assert self.failedDeserializeRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDeserializeRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDeserializeRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedDeserializeRam.set_target_from_instance(badSource) == False
        assert self.failedDeserializeRam.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeRam.set_target_from_instance(source) == False

        self.failedDeserializeRam.lock()
        assert self.failedDeserializeRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDeserializeRam.set_target_from_component(source) == True
        assert self.failedDeserializeRam.targetId == 55
        assert self.failedDeserializeRam.targetClassUuid == source.uuid
        assert self.failedDeserializeRam.targetClassName == source.className
        assert self.failedDeserializeRam.targetClassId == 12
        assert self.failedDeserializeRam.targetClassCode == 0x120
        assert self.failedDeserializeRam.targetComponentName == source.componentName
        assert self.failedDeserializeRam.targetComponentType == source.componentType
        assert self.failedDeserializeRam.targetSystemId == source.systemId
        assert self.failedDeserializeRam.targetFolderPath == ""
        assert self.failedDeserializeRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDeserializeRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDeserializeRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedDeserializeRam.set_target_from_component(badSource) == False
        assert self.failedDeserializeRam.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeRam.set_target_from_component(source) == False

        self.failedDeserializeRam.lock()
        assert self.failedDeserializeRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDeserializeRam.update({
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
        assert self.failedDeserializeRam.serializationFormat == "bytes"
        assert self.failedDeserializeRam.targetFolderPath == "data/new"
        assert self.failedDeserializeRam.targetFolderName == "new"
        assert self.failedDeserializeRam.targetFolderSize == 200
        assert self.failedDeserializeRam.targetFolderFileCount == 13
        assert self.failedDeserializeRam.targetStockageTotalMemory == 2000
        assert self.failedDeserializeRam.targetStockageAvailableMemory == 100
        assert self.failedDeserializeRam.targetStockageUsagePercentage == 95.5
        assert self.failedDeserializeRam.targetComponentName == "new component"
        assert self.failedDeserializeRam.targetComponentType == "soundCard"
        assert self.failedDeserializeRam.targetSystemId == 8
        assert self.failedDeserializeRam.targetId == 43
        assert self.failedDeserializeRam.targetClassUuid == "new-target-uuid"
        assert self.failedDeserializeRam.targetClassName == "NewTarget"
        assert self.failedDeserializeRam.targetClassId == 11
        assert self.failedDeserializeRam.targetClassCode == 257
        assert self.failedDeserializeRam.description == "updated"

        assert self.failedDeserializeRam.update({"unknownKey": 1}) == False
        assert self.failedDeserializeRam.update("not_a_dict") == False
        assert self.failedDeserializeRam.update({"readOnly": True}) == True
        assert self.failedDeserializeRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDeserializeRam.to_dict()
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
        assert data["checksum"] == self.failedDeserializeRam.checksum
        assert "checksum" not in self.failedDeserializeRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDeserializeRam(readOnly=False)
        assert target.from_dict(self.failedDeserializeRam.to_dict()) == True
        assert target == self.failedDeserializeRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDeserializeRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDeserializeRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDeserializeRam)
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
        assert self.failedDeserializeRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDeserializeRam.uuid == "restored-uuid"
        assert self.failedDeserializeRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDeserializeRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDeserializeRam.checksum
        assert self.failedDeserializeRam.restore_identity({}) == False
        assert self.failedDeserializeRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDeserializeRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDeserializeRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDeserializeRam.clone()
            assert clone.uuid != self.failedDeserializeRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDeserializeRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDeserializeRam = self.build_failedDeserializeRam(readOnly=True)
        assert lockedFailedDeserializeRam.unlock() == True
        assert lockedFailedDeserializeRam.instanceVersion == 2
        assert lockedFailedDeserializeRam.unlock() == False
        assert lockedFailedDeserializeRam.instanceVersion == 2
