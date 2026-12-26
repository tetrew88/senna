"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.failedSerializeRam import *

class Test_failedSerializeRam_u(unittest.TestCase):
    """
        testing class of the FailedSerializeRam

            attribute:
                failedSerializeRam: class to test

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

    def build_failedSerializeRam(self, readOnly: bool = False):
        return FailedSerializeRam(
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
            eventType="failedSerializeRam",
            event="failed serialize ram",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeRam",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeRam",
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
            self.failedSerializeRam = self.build_failedSerializeRam()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSerializeRam, FailedSerializeRam)
        assert isinstance(self.failedSerializeRam, RamSerializationError)
        assert isinstance(self.failedSerializeRam, RamError)
        assert isinstance(self.failedSerializeRam, RamEvent)
        assert isinstance(self.failedSerializeRam, FailedSerializeSystemStockage)
        assert isinstance(self.failedSerializeRam, SystemStockageSerializationError)
        assert isinstance(self.failedSerializeRam, SystemStockageError)
        assert isinstance(self.failedSerializeRam, SystemStockageEvent)
        assert isinstance(self.failedSerializeRam, FailedSerializeFolder)
        assert isinstance(self.failedSerializeRam, FolderSerializationError)
        assert isinstance(self.failedSerializeRam, FolderError)
        assert isinstance(self.failedSerializeRam, FolderEvent)
        assert isinstance(self.failedSerializeRam, FailedSerializeSystemComponent)
        assert isinstance(self.failedSerializeRam, SystemComponentSerializationError)
        assert isinstance(self.failedSerializeRam, SystemComponentError)
        assert isinstance(self.failedSerializeRam, SystemComponentEvent)
        assert isinstance(self.failedSerializeRam, ClassSerializationError)
        assert isinstance(self.failedSerializeRam, ClassSerializationEvent)
        assert isinstance(self.failedSerializeRam, ClassError)
        assert isinstance(self.failedSerializeRam, ClassEvent)
        assert isinstance(self.failedSerializeRam, Error)
        assert isinstance(self.failedSerializeRam, Event)
        assert isinstance(self.failedSerializeRam, MainClass)
        assert isinstance(self.failedSerializeRam, Exception)

        assert self.failedSerializeRam.id == 1
        assert self.failedSerializeRam.serializationFormat == "json"
        assert self.failedSerializeRam.targetFolderPath == "data/disk"
        assert self.failedSerializeRam.targetFolderName == "disk"
        assert self.failedSerializeRam.targetFolderSize == 100
        assert self.failedSerializeRam.targetFolderFileCount == 12
        assert self.failedSerializeRam.targetStockageTotalMemory == 1000
        assert self.failedSerializeRam.targetStockageAvailableMemory == 750
        assert self.failedSerializeRam.targetStockageUsagePercentage == 25.0
        assert self.failedSerializeRam.targetComponentName == "test component"
        assert self.failedSerializeRam.targetComponentType == "graphicCard"
        assert self.failedSerializeRam.targetSystemId == 7
        assert self.failedSerializeRam.targetId == 42
        assert self.failedSerializeRam.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSerializeRam.targetClassName == "TestTarget"
        assert self.failedSerializeRam.targetClassId == 10
        assert self.failedSerializeRam.targetClassCode == 256
        assert self.failedSerializeRam.eventType == "failedSerializeRam"
        assert self.failedSerializeRam.event == "failed serialize ram"
        assert self.failedSerializeRam.classType == "FailedSerializeRam"
        assert self.failedSerializeRam.className == "FailedSerializeRam"
        assert self.failedSerializeRam.isConform == True

    def test_creation(self):
        defaultFailedSerializeRam = FailedSerializeRam()
        assert defaultFailedSerializeRam.id == 0
        assert defaultFailedSerializeRam.readOnly == True
        assert defaultFailedSerializeRam.serializationFormat == "json"
        assert defaultFailedSerializeRam.targetFolderPath == ""
        assert defaultFailedSerializeRam.targetFolderName == ""
        assert defaultFailedSerializeRam.targetFolderSize == -1
        assert defaultFailedSerializeRam.targetFolderFileCount == -1
        assert defaultFailedSerializeRam.targetStockageTotalMemory == -1
        assert defaultFailedSerializeRam.targetStockageAvailableMemory == -1
        assert defaultFailedSerializeRam.targetStockageUsagePercentage == -1.0
        assert defaultFailedSerializeRam.targetComponentName == ""
        assert defaultFailedSerializeRam.targetComponentType == ""
        assert defaultFailedSerializeRam.targetSystemId == 0
        assert defaultFailedSerializeRam.targetId == 0
        assert defaultFailedSerializeRam.targetClassUuid == ""
        assert defaultFailedSerializeRam.targetClassName == ""
        assert defaultFailedSerializeRam.targetClassId == 0
        assert defaultFailedSerializeRam.targetClassCode == 0
        assert defaultFailedSerializeRam.eventType == "ramSerializationError"
        assert defaultFailedSerializeRam.event == "failed serialize ram"
        assert defaultFailedSerializeRam.eventCode == 500
        assert defaultFailedSerializeRam.eventLevel == 2
        assert defaultFailedSerializeRam.classType == "FailedSerializeRam"
        assert defaultFailedSerializeRam.className == "FailedSerializeRam"
        assert defaultFailedSerializeRam.isConform == True

        with self.assertRaises(FailedSerializeRam):
            raise defaultFailedSerializeRam
        with self.assertRaises(RamSerializationError):
            raise defaultFailedSerializeRam
        with self.assertRaises(RamError):
            raise defaultFailedSerializeRam
        with self.assertRaises(RamEvent):
            raise defaultFailedSerializeRam
        with self.assertRaises(FailedSerializeSystemStockage):
            raise defaultFailedSerializeRam
        with self.assertRaises(SystemStockageSerializationError):
            raise defaultFailedSerializeRam
        with self.assertRaises(SystemStockageError):
            raise defaultFailedSerializeRam
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedSerializeRam
        with self.assertRaises(FailedSerializeFolder):
            raise defaultFailedSerializeRam
        with self.assertRaises(FolderSerializationError):
            raise defaultFailedSerializeRam
        with self.assertRaises(FolderError):
            raise defaultFailedSerializeRam
        with self.assertRaises(FolderEvent):
            raise defaultFailedSerializeRam
        with self.assertRaises(FailedSerializeSystemComponent):
            raise defaultFailedSerializeRam
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedSerializeRam
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSerializeRam
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSerializeRam
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedSerializeRam
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedSerializeRam
        with self.assertRaises(ClassError):
            raise defaultFailedSerializeRam
        with self.assertRaises(ClassEvent):
            raise defaultFailedSerializeRam
        with self.assertRaises(Error):
            raise defaultFailedSerializeRam
        with self.assertRaises(Event):
            raise defaultFailedSerializeRam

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
                FailedSerializeRam(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSerializeRam.to_dict()
        createdFailedSerializeRam = FailedSerializeRam.__init_from_dict__(validDict)
        assert isinstance(createdFailedSerializeRam, FailedSerializeRam)
        assert createdFailedSerializeRam == self.failedSerializeRam
        assert createdFailedSerializeRam.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSerializeRam.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeRam.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSerializeRam = FailedSerializeRam.__init_from_json__(self.failedSerializeRam.to_json())
        assert isinstance(createdFailedSerializeRam, FailedSerializeRam)
        assert createdFailedSerializeRam == self.failedSerializeRam

        with self.assertRaises(TypeError):
            FailedSerializeRam.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeRam.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSerializeRam = FailedSerializeRam.__init_from_bytes__(self.failedSerializeRam.to_bytes())
        assert isinstance(createdFailedSerializeRam, FailedSerializeRam)
        assert createdFailedSerializeRam == self.failedSerializeRam

        with self.assertRaises(TypeError):
            FailedSerializeRam.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeRam.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSerializeRam, attributeName, newValue)
            assert getattr(self.failedSerializeRam, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeRam, attributeName, badValue)
            assert getattr(self.failedSerializeRam, attributeName) == newValue

            self.failedSerializeRam.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSerializeRam, attributeName, newValue)
            self.failedSerializeRam.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSerializeRam.check_attributes_conformity() == True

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
            value = getattr(self.failedSerializeRam, attributeName)
            setattr(self.failedSerializeRam, f"_{attributeName}", badValue)
            assert getattr(self.failedSerializeRam, f"check_{attributeName}_conformity")() == False
            assert self.failedSerializeRam.check_attributes_conformity() == False
            assert self.failedSerializeRam.isConform == False
            assert str(self.failedSerializeRam) == NOT_CONFORM_TEXT

            setattr(self.failedSerializeRam, f"_{attributeName}", value)
            assert getattr(self.failedSerializeRam, f"check_{attributeName}_conformity")() == True
            assert self.failedSerializeRam.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSerializeRam.set_target_from_instance(source) == True
        assert self.failedSerializeRam.targetId == 55
        assert self.failedSerializeRam.targetClassUuid == source.uuid
        assert self.failedSerializeRam.targetClassName == source.className
        assert self.failedSerializeRam.targetClassId == 12
        assert self.failedSerializeRam.targetClassCode == 0x120
        assert self.failedSerializeRam.targetComponentName == source.componentName
        assert self.failedSerializeRam.targetComponentType == source.componentType
        assert self.failedSerializeRam.targetSystemId == source.systemId
        assert self.failedSerializeRam.targetFolderPath == ""
        assert self.failedSerializeRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSerializeRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSerializeRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedSerializeRam.set_target_from_instance(badSource) == False
        assert self.failedSerializeRam.targetId == 55

        source._componentName = 123
        assert self.failedSerializeRam.set_target_from_instance(source) == False

        self.failedSerializeRam.lock()
        assert self.failedSerializeRam.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSerializeRam.set_target_from_component(source) == True
        assert self.failedSerializeRam.targetId == 55
        assert self.failedSerializeRam.targetClassUuid == source.uuid
        assert self.failedSerializeRam.targetClassName == source.className
        assert self.failedSerializeRam.targetClassId == 12
        assert self.failedSerializeRam.targetClassCode == 0x120
        assert self.failedSerializeRam.targetComponentName == source.componentName
        assert self.failedSerializeRam.targetComponentType == source.componentType
        assert self.failedSerializeRam.targetSystemId == source.systemId
        assert self.failedSerializeRam.targetFolderPath == ""
        assert self.failedSerializeRam.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSerializeRam.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSerializeRam.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedSerializeRam.set_target_from_component(badSource) == False
        assert self.failedSerializeRam.targetId == 55

        source._componentName = 123
        assert self.failedSerializeRam.set_target_from_component(source) == False

        self.failedSerializeRam.lock()
        assert self.failedSerializeRam.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSerializeRam.update({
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
        assert self.failedSerializeRam.serializationFormat == "bytes"
        assert self.failedSerializeRam.targetFolderPath == "data/new"
        assert self.failedSerializeRam.targetFolderName == "new"
        assert self.failedSerializeRam.targetFolderSize == 200
        assert self.failedSerializeRam.targetFolderFileCount == 13
        assert self.failedSerializeRam.targetStockageTotalMemory == 2000
        assert self.failedSerializeRam.targetStockageAvailableMemory == 100
        assert self.failedSerializeRam.targetStockageUsagePercentage == 95.5
        assert self.failedSerializeRam.targetComponentName == "new component"
        assert self.failedSerializeRam.targetComponentType == "soundCard"
        assert self.failedSerializeRam.targetSystemId == 8
        assert self.failedSerializeRam.targetId == 43
        assert self.failedSerializeRam.targetClassUuid == "new-target-uuid"
        assert self.failedSerializeRam.targetClassName == "NewTarget"
        assert self.failedSerializeRam.targetClassId == 11
        assert self.failedSerializeRam.targetClassCode == 257
        assert self.failedSerializeRam.description == "updated"

        assert self.failedSerializeRam.update({"unknownKey": 1}) == False
        assert self.failedSerializeRam.update("not_a_dict") == False
        assert self.failedSerializeRam.update({"readOnly": True}) == True
        assert self.failedSerializeRam.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSerializeRam.to_dict()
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
        assert data["checksum"] == self.failedSerializeRam.checksum
        assert "checksum" not in self.failedSerializeRam.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSerializeRam(readOnly=False)
        assert target.from_dict(self.failedSerializeRam.to_dict()) == True
        assert target == self.failedSerializeRam

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSerializeRam.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSerializeRam.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSerializeRam)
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
        assert self.failedSerializeRam.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSerializeRam.uuid == "restored-uuid"
        assert self.failedSerializeRam.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSerializeRam.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSerializeRam.checksum
        assert self.failedSerializeRam.restore_identity({}) == False
        assert self.failedSerializeRam.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSerializeRam.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSerializeRam.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSerializeRam.clone()
            assert clone.uuid != self.failedSerializeRam.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSerializeRam.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSerializeRam = self.build_failedSerializeRam(readOnly=True)
        assert lockedFailedSerializeRam.unlock() == True
        assert lockedFailedSerializeRam.instanceVersion == 2
        assert lockedFailedSerializeRam.unlock() == False
        assert lockedFailedSerializeRam.instanceVersion == 2
