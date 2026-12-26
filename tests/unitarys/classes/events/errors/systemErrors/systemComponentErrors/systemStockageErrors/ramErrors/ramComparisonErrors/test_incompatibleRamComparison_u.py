"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.incompatibleRamComparison import *

class Test_incompatibleRamComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleRamComparison

            attribute:
                incompatibleRamComparison: class to test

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

    def build_incompatibleRamComparison(self, readOnly: bool = False):
        return IncompatibleRamComparison(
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
            eventType="incompatibleRamComparison",
            event="incompatible ram comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleRamComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleRamComparison",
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
            self.incompatibleRamComparison = self.build_incompatibleRamComparison()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.incompatibleRamComparison, IncompatibleRamComparison)
        assert isinstance(self.incompatibleRamComparison, RamComparisonError)
        assert isinstance(self.incompatibleRamComparison, RamError)
        assert isinstance(self.incompatibleRamComparison, RamEvent)
        assert isinstance(self.incompatibleRamComparison, IncompatibleSystemStockageComparison)
        assert isinstance(self.incompatibleRamComparison, SystemStockageComparisonError)
        assert isinstance(self.incompatibleRamComparison, SystemStockageError)
        assert isinstance(self.incompatibleRamComparison, SystemStockageEvent)
        assert isinstance(self.incompatibleRamComparison, IncompatibleFolderComparison)
        assert isinstance(self.incompatibleRamComparison, FolderComparisonError)
        assert isinstance(self.incompatibleRamComparison, FolderError)
        assert isinstance(self.incompatibleRamComparison, FolderEvent)
        assert isinstance(self.incompatibleRamComparison, IncompatibleSystemComponentComparison)
        assert isinstance(self.incompatibleRamComparison, SystemComponentComparisonError)
        assert isinstance(self.incompatibleRamComparison, SystemComponentError)
        assert isinstance(self.incompatibleRamComparison, SystemComponentEvent)
        assert isinstance(self.incompatibleRamComparison, ClassComparisonError)
        assert isinstance(self.incompatibleRamComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleRamComparison, ClassError)
        assert isinstance(self.incompatibleRamComparison, ClassEvent)
        assert isinstance(self.incompatibleRamComparison, Error)
        assert isinstance(self.incompatibleRamComparison, Event)
        assert isinstance(self.incompatibleRamComparison, MainClass)
        assert isinstance(self.incompatibleRamComparison, Exception)

        assert self.incompatibleRamComparison.id == 1
        assert self.incompatibleRamComparison.comparedId == 50
        assert self.incompatibleRamComparison.comparedClassUuid == "test-compared-uuid"
        assert self.incompatibleRamComparison.comparedClassName == "TestCompared"
        assert self.incompatibleRamComparison.comparedClassId == 14
        assert self.incompatibleRamComparison.comparedClassCode == 320
        assert self.incompatibleRamComparison.targetFolderPath == "data/disk"
        assert self.incompatibleRamComparison.targetFolderName == "disk"
        assert self.incompatibleRamComparison.targetFolderSize == 100
        assert self.incompatibleRamComparison.targetFolderFileCount == 12
        assert self.incompatibleRamComparison.targetStockageTotalMemory == 1000
        assert self.incompatibleRamComparison.targetStockageAvailableMemory == 750
        assert self.incompatibleRamComparison.targetStockageUsagePercentage == 25.0
        assert self.incompatibleRamComparison.targetComponentName == "test component"
        assert self.incompatibleRamComparison.targetComponentType == "graphicCard"
        assert self.incompatibleRamComparison.targetSystemId == 7
        assert self.incompatibleRamComparison.targetId == 42
        assert self.incompatibleRamComparison.targetClassUuid == "test-target-uuid-1234"
        assert self.incompatibleRamComparison.targetClassName == "TestTarget"
        assert self.incompatibleRamComparison.targetClassId == 10
        assert self.incompatibleRamComparison.targetClassCode == 256
        assert self.incompatibleRamComparison.eventType == "incompatibleRamComparison"
        assert self.incompatibleRamComparison.event == "incompatible ram comparison"
        assert self.incompatibleRamComparison.classType == "IncompatibleRamComparison"
        assert self.incompatibleRamComparison.className == "IncompatibleRamComparison"
        assert self.incompatibleRamComparison.isConform == True

    def test_creation(self):
        defaultIncompatibleRamComparison = IncompatibleRamComparison()
        assert defaultIncompatibleRamComparison.id == 0
        assert defaultIncompatibleRamComparison.readOnly == True
        assert defaultIncompatibleRamComparison.comparedId == 0
        assert defaultIncompatibleRamComparison.comparedClassUuid == ""
        assert defaultIncompatibleRamComparison.comparedClassName == ""
        assert defaultIncompatibleRamComparison.comparedClassId == 0
        assert defaultIncompatibleRamComparison.comparedClassCode == 0
        assert defaultIncompatibleRamComparison.targetFolderPath == ""
        assert defaultIncompatibleRamComparison.targetFolderName == ""
        assert defaultIncompatibleRamComparison.targetFolderSize == -1
        assert defaultIncompatibleRamComparison.targetFolderFileCount == -1
        assert defaultIncompatibleRamComparison.targetStockageTotalMemory == -1
        assert defaultIncompatibleRamComparison.targetStockageAvailableMemory == -1
        assert defaultIncompatibleRamComparison.targetStockageUsagePercentage == -1.0
        assert defaultIncompatibleRamComparison.targetComponentName == ""
        assert defaultIncompatibleRamComparison.targetComponentType == ""
        assert defaultIncompatibleRamComparison.targetSystemId == 0
        assert defaultIncompatibleRamComparison.targetId == 0
        assert defaultIncompatibleRamComparison.targetClassUuid == ""
        assert defaultIncompatibleRamComparison.targetClassName == ""
        assert defaultIncompatibleRamComparison.targetClassId == 0
        assert defaultIncompatibleRamComparison.targetClassCode == 0
        assert defaultIncompatibleRamComparison.eventType == "ramComparisonError"
        assert defaultIncompatibleRamComparison.event == "incompatible ram comparison"
        assert defaultIncompatibleRamComparison.eventCode == 422
        assert defaultIncompatibleRamComparison.eventLevel == 2
        assert defaultIncompatibleRamComparison.classType == "IncompatibleRamComparison"
        assert defaultIncompatibleRamComparison.className == "IncompatibleRamComparison"
        assert defaultIncompatibleRamComparison.isConform == True

        with self.assertRaises(IncompatibleRamComparison):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(RamComparisonError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(RamError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(RamEvent):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(IncompatibleSystemStockageComparison):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(SystemStockageComparisonError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(SystemStockageError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(SystemStockageEvent):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(IncompatibleFolderComparison):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(FolderComparisonError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(FolderError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(FolderEvent):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(IncompatibleSystemComponentComparison):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(SystemComponentError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(SystemComponentEvent):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(ClassComparisonError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(ClassComparisonEvent):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(ClassError):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(ClassEvent):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(Error):
            raise defaultIncompatibleRamComparison
        with self.assertRaises(Event):
            raise defaultIncompatibleRamComparison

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
                IncompatibleRamComparison(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.incompatibleRamComparison.to_dict()
        createdIncompatibleRamComparison = IncompatibleRamComparison.__init_from_dict__(validDict)
        assert isinstance(createdIncompatibleRamComparison, IncompatibleRamComparison)
        assert createdIncompatibleRamComparison == self.incompatibleRamComparison
        assert createdIncompatibleRamComparison.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            IncompatibleRamComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleRamComparison.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdIncompatibleRamComparison = IncompatibleRamComparison.__init_from_json__(self.incompatibleRamComparison.to_json())
        assert isinstance(createdIncompatibleRamComparison, IncompatibleRamComparison)
        assert createdIncompatibleRamComparison == self.incompatibleRamComparison

        with self.assertRaises(TypeError):
            IncompatibleRamComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleRamComparison.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdIncompatibleRamComparison = IncompatibleRamComparison.__init_from_bytes__(self.incompatibleRamComparison.to_bytes())
        assert isinstance(createdIncompatibleRamComparison, IncompatibleRamComparison)
        assert createdIncompatibleRamComparison == self.incompatibleRamComparison

        with self.assertRaises(TypeError):
            IncompatibleRamComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleRamComparison.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.incompatibleRamComparison, attributeName, newValue)
            assert getattr(self.incompatibleRamComparison, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.incompatibleRamComparison, attributeName, badValue)
            assert getattr(self.incompatibleRamComparison, attributeName) == newValue

            self.incompatibleRamComparison.lock()
            with self.assertRaises(PermissionError):
                setattr(self.incompatibleRamComparison, attributeName, newValue)
            self.incompatibleRamComparison.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.incompatibleRamComparison.check_attributes_conformity() == True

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
            value = getattr(self.incompatibleRamComparison, attributeName)
            setattr(self.incompatibleRamComparison, f"_{attributeName}", badValue)
            assert getattr(self.incompatibleRamComparison, f"check_{attributeName}_conformity")() == False
            assert self.incompatibleRamComparison.check_attributes_conformity() == False
            assert self.incompatibleRamComparison.isConform == False
            assert str(self.incompatibleRamComparison) == NOT_CONFORM_TEXT

            setattr(self.incompatibleRamComparison, f"_{attributeName}", value)
            assert getattr(self.incompatibleRamComparison, f"check_{attributeName}_conformity")() == True
            assert self.incompatibleRamComparison.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.incompatibleRamComparison.set_target_from_instance(source) == True
        assert self.incompatibleRamComparison.targetId == 55
        assert self.incompatibleRamComparison.targetClassUuid == source.uuid
        assert self.incompatibleRamComparison.targetClassName == source.className
        assert self.incompatibleRamComparison.targetClassId == 12
        assert self.incompatibleRamComparison.targetClassCode == 0x120
        assert self.incompatibleRamComparison.targetComponentName == source.componentName
        assert self.incompatibleRamComparison.targetComponentType == source.componentType
        assert self.incompatibleRamComparison.targetSystemId == source.systemId
        assert self.incompatibleRamComparison.targetFolderPath == ""
        assert self.incompatibleRamComparison.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.incompatibleRamComparison.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.incompatibleRamComparison.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.incompatibleRamComparison.set_target_from_instance(badSource) == False
        assert self.incompatibleRamComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleRamComparison.set_target_from_instance(source) == False

        self.incompatibleRamComparison.lock()
        assert self.incompatibleRamComparison.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.incompatibleRamComparison.set_target_from_component(source) == True
        assert self.incompatibleRamComparison.targetId == 55
        assert self.incompatibleRamComparison.targetClassUuid == source.uuid
        assert self.incompatibleRamComparison.targetClassName == source.className
        assert self.incompatibleRamComparison.targetClassId == 12
        assert self.incompatibleRamComparison.targetClassCode == 0x120
        assert self.incompatibleRamComparison.targetComponentName == source.componentName
        assert self.incompatibleRamComparison.targetComponentType == source.componentType
        assert self.incompatibleRamComparison.targetSystemId == source.systemId
        assert self.incompatibleRamComparison.targetFolderPath == ""
        assert self.incompatibleRamComparison.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.incompatibleRamComparison.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.incompatibleRamComparison.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a ram can be the target
        for badSource in [SystemStockage(), "not_a_ram", None]:
            assert self.incompatibleRamComparison.set_target_from_component(badSource) == False
        assert self.incompatibleRamComparison.targetId == 55

        source._componentName = 123
        assert self.incompatibleRamComparison.set_target_from_component(source) == False

        self.incompatibleRamComparison.lock()
        assert self.incompatibleRamComparison.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.incompatibleRamComparison.update({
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
        assert self.incompatibleRamComparison.comparedId == 51
        assert self.incompatibleRamComparison.comparedClassUuid == "new-compared-uuid"
        assert self.incompatibleRamComparison.comparedClassName == "NewCompared"
        assert self.incompatibleRamComparison.comparedClassId == 15
        assert self.incompatibleRamComparison.comparedClassCode == 321
        assert self.incompatibleRamComparison.targetFolderPath == "data/new"
        assert self.incompatibleRamComparison.targetFolderName == "new"
        assert self.incompatibleRamComparison.targetFolderSize == 200
        assert self.incompatibleRamComparison.targetFolderFileCount == 13
        assert self.incompatibleRamComparison.targetStockageTotalMemory == 2000
        assert self.incompatibleRamComparison.targetStockageAvailableMemory == 100
        assert self.incompatibleRamComparison.targetStockageUsagePercentage == 95.5
        assert self.incompatibleRamComparison.targetComponentName == "new component"
        assert self.incompatibleRamComparison.targetComponentType == "soundCard"
        assert self.incompatibleRamComparison.targetSystemId == 8
        assert self.incompatibleRamComparison.targetId == 43
        assert self.incompatibleRamComparison.targetClassUuid == "new-target-uuid"
        assert self.incompatibleRamComparison.targetClassName == "NewTarget"
        assert self.incompatibleRamComparison.targetClassId == 11
        assert self.incompatibleRamComparison.targetClassCode == 257
        assert self.incompatibleRamComparison.description == "updated"

        assert self.incompatibleRamComparison.update({"unknownKey": 1}) == False
        assert self.incompatibleRamComparison.update("not_a_dict") == False
        assert self.incompatibleRamComparison.update({"readOnly": True}) == True
        assert self.incompatibleRamComparison.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.incompatibleRamComparison.to_dict()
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
        assert data["checksum"] == self.incompatibleRamComparison.checksum
        assert "checksum" not in self.incompatibleRamComparison.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = IncompatibleRamComparison(readOnly=False)
        assert target.from_dict(self.incompatibleRamComparison.to_dict()) == True
        assert target == self.incompatibleRamComparison

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.incompatibleRamComparison.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.incompatibleRamComparison.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.incompatibleRamComparison)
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
        assert self.incompatibleRamComparison.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.incompatibleRamComparison.uuid == "restored-uuid"
        assert self.incompatibleRamComparison.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.incompatibleRamComparison.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.incompatibleRamComparison.checksum
        assert self.incompatibleRamComparison.restore_identity({}) == False
        assert self.incompatibleRamComparison.checksum == checksum

        with self.assertRaises(TypeError):
            self.incompatibleRamComparison.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.incompatibleRamComparison.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.incompatibleRamComparison.clone()
            assert clone.uuid != self.incompatibleRamComparison.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.incompatibleRamComparison.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedIncompatibleRamComparison = self.build_incompatibleRamComparison(readOnly=True)
        assert lockedIncompatibleRamComparison.unlock() == True
        assert lockedIncompatibleRamComparison.instanceVersion == 2
        assert lockedIncompatibleRamComparison.unlock() == False
        assert lockedIncompatibleRamComparison.instanceVersion == 2
