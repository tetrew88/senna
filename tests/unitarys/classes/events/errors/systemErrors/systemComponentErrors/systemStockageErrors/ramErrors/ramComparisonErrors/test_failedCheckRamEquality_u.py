"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.failedCheckRamEquality import *

class Test_failedCheckRamEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckRamEquality

            attribute:
                failedCheckRamEquality: class to test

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

    def build_failedCheckRamEquality(self, readOnly: bool = False):
        return FailedCheckRamEquality(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="failedCheckRamEquality",
            event="failed check ram equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckRamEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckRamEquality",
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
            self.failedCheckRamEquality = self.build_failedCheckRamEquality()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckRamEquality, FailedCheckRamEquality)
        assert isinstance(self.failedCheckRamEquality, RamComparisonError)
        assert isinstance(self.failedCheckRamEquality, RamError)
        assert isinstance(self.failedCheckRamEquality, RamEvent)
        assert isinstance(self.failedCheckRamEquality, FailedCheckSystemStockageEquality)
        assert isinstance(self.failedCheckRamEquality, SystemStockageComparisonError)
        assert isinstance(self.failedCheckRamEquality, SystemStockageError)
        assert isinstance(self.failedCheckRamEquality, SystemStockageEvent)
        assert isinstance(self.failedCheckRamEquality, FailedCheckFolderEquality)
        assert isinstance(self.failedCheckRamEquality, FolderComparisonError)
        assert isinstance(self.failedCheckRamEquality, FolderError)
        assert isinstance(self.failedCheckRamEquality, FolderEvent)
        assert isinstance(self.failedCheckRamEquality, FailedCheckSystemComponentEquality)
        assert isinstance(self.failedCheckRamEquality, SystemComponentComparisonError)
        assert isinstance(self.failedCheckRamEquality, SystemComponentError)
        assert isinstance(self.failedCheckRamEquality, SystemComponentEvent)
        assert isinstance(self.failedCheckRamEquality, ClassComparisonError)
        assert isinstance(self.failedCheckRamEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckRamEquality, ClassError)
        assert isinstance(self.failedCheckRamEquality, ClassEvent)
        assert isinstance(self.failedCheckRamEquality, Error)
        assert isinstance(self.failedCheckRamEquality, Event)
        assert isinstance(self.failedCheckRamEquality, MainClass)
        assert isinstance(self.failedCheckRamEquality, Exception)

        assert self.failedCheckRamEquality.id == 1
        assert self.failedCheckRamEquality.comparedId == 50
        assert self.failedCheckRamEquality.comparedClassUuid == "test-compared-uuid"
        assert self.failedCheckRamEquality.comparedClassName == "TestCompared"
        assert self.failedCheckRamEquality.comparedClassId == 14
        assert self.failedCheckRamEquality.comparedClassCode == 320
        assert self.failedCheckRamEquality.targetFolderPath == "data/disk"
        assert self.failedCheckRamEquality.targetFolderName == "disk"
        assert self.failedCheckRamEquality.targetFolderSize == 100
        assert self.failedCheckRamEquality.targetFolderFileCount == 12
        assert self.failedCheckRamEquality.targetStockageTotalMemory == 1000
        assert self.failedCheckRamEquality.targetStockageAvailableMemory == 750
        assert self.failedCheckRamEquality.targetStockageUsagePercentage == 25.0
        assert self.failedCheckRamEquality.targetComponentName == "test component"
        assert self.failedCheckRamEquality.targetComponentType == "graphicCard"
        assert self.failedCheckRamEquality.targetSystemId == 7
        assert self.failedCheckRamEquality.targetId == 42
        assert self.failedCheckRamEquality.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckRamEquality.targetClassName == "TestTarget"
        assert self.failedCheckRamEquality.targetClassId == 10
        assert self.failedCheckRamEquality.targetClassCode == 256
        assert self.failedCheckRamEquality.eventType == "failedCheckRamEquality"
        assert self.failedCheckRamEquality.event == "failed check ram equality"
        assert self.failedCheckRamEquality.classType == "FailedCheckRamEquality"
        assert self.failedCheckRamEquality.className == "FailedCheckRamEquality"
        assert self.failedCheckRamEquality.isConform == True

    def test_creation(self):
        defaultFailedCheckRamEquality = FailedCheckRamEquality()
        assert defaultFailedCheckRamEquality.id == 0
        assert defaultFailedCheckRamEquality.readOnly == True
        assert defaultFailedCheckRamEquality.comparedId == 0
        assert defaultFailedCheckRamEquality.comparedClassUuid == ""
        assert defaultFailedCheckRamEquality.comparedClassName == ""
        assert defaultFailedCheckRamEquality.comparedClassId == 0
        assert defaultFailedCheckRamEquality.comparedClassCode == 0
        assert defaultFailedCheckRamEquality.targetFolderPath == ""
        assert defaultFailedCheckRamEquality.targetFolderName == ""
        assert defaultFailedCheckRamEquality.targetFolderSize == -1
        assert defaultFailedCheckRamEquality.targetFolderFileCount == -1
        assert defaultFailedCheckRamEquality.targetStockageTotalMemory == -1
        assert defaultFailedCheckRamEquality.targetStockageAvailableMemory == -1
        assert defaultFailedCheckRamEquality.targetStockageUsagePercentage == -1.0
        assert defaultFailedCheckRamEquality.targetComponentName == ""
        assert defaultFailedCheckRamEquality.targetComponentType == ""
        assert defaultFailedCheckRamEquality.targetSystemId == 0
        assert defaultFailedCheckRamEquality.targetId == 0
        assert defaultFailedCheckRamEquality.targetClassUuid == ""
        assert defaultFailedCheckRamEquality.targetClassName == ""
        assert defaultFailedCheckRamEquality.targetClassId == 0
        assert defaultFailedCheckRamEquality.targetClassCode == 0
        assert defaultFailedCheckRamEquality.eventType == "ramComparisonError"
        assert defaultFailedCheckRamEquality.event == "failed check ram equality"
        assert defaultFailedCheckRamEquality.eventCode == 500
        assert defaultFailedCheckRamEquality.eventLevel == 2
        assert defaultFailedCheckRamEquality.classType == "FailedCheckRamEquality"
        assert defaultFailedCheckRamEquality.className == "FailedCheckRamEquality"
        assert defaultFailedCheckRamEquality.isConform == True

        with self.assertRaises(FailedCheckRamEquality):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(RamComparisonError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(RamError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(RamEvent):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(FailedCheckSystemStockageEquality):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(SystemStockageComparisonError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(SystemStockageError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(FailedCheckFolderEquality):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(FolderComparisonError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(FolderError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(FolderEvent):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(FailedCheckSystemComponentEquality):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(ClassComparisonError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(ClassComparisonEvent):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(ClassError):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(Error):
            raise defaultFailedCheckRamEquality
        with self.assertRaises(Event):
            raise defaultFailedCheckRamEquality

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                FailedCheckRamEquality(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckRamEquality.to_dict()
        createdFailedCheckRamEquality = FailedCheckRamEquality.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckRamEquality, FailedCheckRamEquality)
        assert createdFailedCheckRamEquality == self.failedCheckRamEquality
        assert createdFailedCheckRamEquality.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckRamEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamEquality.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckRamEquality = FailedCheckRamEquality.__init_from_json__(self.failedCheckRamEquality.to_json())
        assert isinstance(createdFailedCheckRamEquality, FailedCheckRamEquality)
        assert createdFailedCheckRamEquality == self.failedCheckRamEquality

        with self.assertRaises(TypeError):
            FailedCheckRamEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamEquality.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckRamEquality = FailedCheckRamEquality.__init_from_bytes__(self.failedCheckRamEquality.to_bytes())
        assert isinstance(createdFailedCheckRamEquality, FailedCheckRamEquality)
        assert createdFailedCheckRamEquality == self.failedCheckRamEquality

        with self.assertRaises(TypeError):
            FailedCheckRamEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckRamEquality.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.failedCheckRamEquality, attributeName, newValue)
            assert getattr(self.failedCheckRamEquality, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckRamEquality, attributeName, badValue)
            assert getattr(self.failedCheckRamEquality, attributeName) == newValue

            self.failedCheckRamEquality.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckRamEquality, attributeName, newValue)
            self.failedCheckRamEquality.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckRamEquality.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.failedCheckRamEquality, attributeName)
            setattr(self.failedCheckRamEquality, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckRamEquality, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckRamEquality.check_attributes_conformity() == False
            assert self.failedCheckRamEquality.isConform == False
            assert str(self.failedCheckRamEquality) == NOT_CONFORM_TEXT

            setattr(self.failedCheckRamEquality, f"_{attributeName}", value)
            assert getattr(self.failedCheckRamEquality, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckRamEquality.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckRamEquality.set_target_from_instance(source) == True
        assert self.failedCheckRamEquality.targetId == 55
        assert self.failedCheckRamEquality.targetClassUuid == source.uuid
        assert self.failedCheckRamEquality.targetClassName == source.className
        assert self.failedCheckRamEquality.targetClassId == 12
        assert self.failedCheckRamEquality.targetClassCode == 0x120
        assert self.failedCheckRamEquality.targetComponentName == source.componentName
        assert self.failedCheckRamEquality.targetComponentType == source.componentType
        assert self.failedCheckRamEquality.targetSystemId == source.systemId
        assert self.failedCheckRamEquality.targetFolderPath == ""
        assert self.failedCheckRamEquality.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamEquality.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamEquality.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCheckRamEquality.set_target_from_instance(badSource) == False
        assert self.failedCheckRamEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckRamEquality.set_target_from_instance(source) == False

        self.failedCheckRamEquality.lock()
        assert self.failedCheckRamEquality.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckRamEquality.set_target_from_component(source) == True
        assert self.failedCheckRamEquality.targetId == 55
        assert self.failedCheckRamEquality.targetClassUuid == source.uuid
        assert self.failedCheckRamEquality.targetClassName == source.className
        assert self.failedCheckRamEquality.targetClassId == 12
        assert self.failedCheckRamEquality.targetClassCode == 0x120
        assert self.failedCheckRamEquality.targetComponentName == source.componentName
        assert self.failedCheckRamEquality.targetComponentType == source.componentType
        assert self.failedCheckRamEquality.targetSystemId == source.systemId
        assert self.failedCheckRamEquality.targetFolderPath == ""
        assert self.failedCheckRamEquality.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedCheckRamEquality.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedCheckRamEquality.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.failedCheckRamEquality.set_target_from_component(badSource) == False
        assert self.failedCheckRamEquality.targetId == 55

        source._componentName = 123
        assert self.failedCheckRamEquality.set_target_from_component(source) == False

        self.failedCheckRamEquality.lock()
        assert self.failedCheckRamEquality.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckRamEquality.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.failedCheckRamEquality.comparedId == 51
        assert self.failedCheckRamEquality.comparedClassUuid == "new-compared-uuid"
        assert self.failedCheckRamEquality.comparedClassName == "NewCompared"
        assert self.failedCheckRamEquality.comparedClassId == 15
        assert self.failedCheckRamEquality.comparedClassCode == 321
        assert self.failedCheckRamEquality.targetFolderPath == "data/new"
        assert self.failedCheckRamEquality.targetFolderName == "new"
        assert self.failedCheckRamEquality.targetFolderSize == 200
        assert self.failedCheckRamEquality.targetFolderFileCount == 13
        assert self.failedCheckRamEquality.targetStockageTotalMemory == 2000
        assert self.failedCheckRamEquality.targetStockageAvailableMemory == 100
        assert self.failedCheckRamEquality.targetStockageUsagePercentage == 95.5
        assert self.failedCheckRamEquality.targetComponentName == "new component"
        assert self.failedCheckRamEquality.targetComponentType == "soundCard"
        assert self.failedCheckRamEquality.targetSystemId == 8
        assert self.failedCheckRamEquality.targetId == 43
        assert self.failedCheckRamEquality.targetClassUuid == "new-target-uuid"
        assert self.failedCheckRamEquality.targetClassName == "NewTarget"
        assert self.failedCheckRamEquality.targetClassId == 11
        assert self.failedCheckRamEquality.targetClassCode == 257
        assert self.failedCheckRamEquality.description == "updated"

        assert self.failedCheckRamEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckRamEquality.update("not_a_dict") == False
        assert self.failedCheckRamEquality.update({"readOnly": True}) == True
        assert self.failedCheckRamEquality.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckRamEquality.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.failedCheckRamEquality.checksum
        assert "checksum" not in self.failedCheckRamEquality.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckRamEquality(readOnly=False)
        assert target.from_dict(self.failedCheckRamEquality.to_dict()) == True
        assert target == self.failedCheckRamEquality

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckRamEquality.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckRamEquality.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckRamEquality)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.failedCheckRamEquality.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckRamEquality.uuid == "restored-uuid"
        assert self.failedCheckRamEquality.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckRamEquality.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckRamEquality.checksum
        assert self.failedCheckRamEquality.restore_identity({}) == False
        assert self.failedCheckRamEquality.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckRamEquality.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckRamEquality.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckRamEquality.clone()
            assert clone.uuid != self.failedCheckRamEquality.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckRamEquality.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckRamEquality = self.build_failedCheckRamEquality(readOnly=True)
        assert lockedFailedCheckRamEquality.unlock() == True
        assert lockedFailedCheckRamEquality.instanceVersion == 2
        assert lockedFailedCheckRamEquality.unlock() == False
        assert lockedFailedCheckRamEquality.instanceVersion == 2
