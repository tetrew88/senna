"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.failedSerializeSystemStockage import *

class Test_failedSerializeSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedSerializeSystemStockage

            attribute:
                failedSerializeSystemStockage: class to test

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
                set_target_from_folder
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedSerializeSystemStockage(self, readOnly: bool = False):
        return FailedSerializeSystemStockage(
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
            eventType="failedSerializeSystemStockage",
            event="failed serialize system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeSystemStockage",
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
            self.failedSerializeSystemStockage = self.build_failedSerializeSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSerializeSystemStockage, FailedSerializeSystemStockage)
        assert isinstance(self.failedSerializeSystemStockage, SystemStockageSerializationError)
        assert isinstance(self.failedSerializeSystemStockage, SystemStockageError)
        assert isinstance(self.failedSerializeSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedSerializeSystemStockage, FailedSerializeFolder)
        assert isinstance(self.failedSerializeSystemStockage, FolderSerializationError)
        assert isinstance(self.failedSerializeSystemStockage, FolderError)
        assert isinstance(self.failedSerializeSystemStockage, FolderEvent)
        assert isinstance(self.failedSerializeSystemStockage, FailedSerializeSystemComponent)
        assert isinstance(self.failedSerializeSystemStockage, SystemComponentSerializationError)
        assert isinstance(self.failedSerializeSystemStockage, SystemComponentError)
        assert isinstance(self.failedSerializeSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedSerializeSystemStockage, ClassSerializationError)
        assert isinstance(self.failedSerializeSystemStockage, ClassSerializationEvent)
        assert isinstance(self.failedSerializeSystemStockage, ClassError)
        assert isinstance(self.failedSerializeSystemStockage, ClassEvent)
        assert isinstance(self.failedSerializeSystemStockage, Error)
        assert isinstance(self.failedSerializeSystemStockage, Event)
        assert isinstance(self.failedSerializeSystemStockage, MainClass)
        assert isinstance(self.failedSerializeSystemStockage, Exception)

        assert self.failedSerializeSystemStockage.id == 1
        assert self.failedSerializeSystemStockage.serializationFormat == "json"
        assert self.failedSerializeSystemStockage.targetFolderPath == "data/disk"
        assert self.failedSerializeSystemStockage.targetFolderName == "disk"
        assert self.failedSerializeSystemStockage.targetFolderSize == 100
        assert self.failedSerializeSystemStockage.targetFolderFileCount == 12
        assert self.failedSerializeSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedSerializeSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedSerializeSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedSerializeSystemStockage.targetComponentName == "test component"
        assert self.failedSerializeSystemStockage.targetComponentType == "graphicCard"
        assert self.failedSerializeSystemStockage.targetSystemId == 7
        assert self.failedSerializeSystemStockage.targetId == 42
        assert self.failedSerializeSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSerializeSystemStockage.targetClassName == "TestTarget"
        assert self.failedSerializeSystemStockage.targetClassId == 10
        assert self.failedSerializeSystemStockage.targetClassCode == 256
        assert self.failedSerializeSystemStockage.eventType == "failedSerializeSystemStockage"
        assert self.failedSerializeSystemStockage.event == "failed serialize system stockage"
        assert self.failedSerializeSystemStockage.classType == "FailedSerializeSystemStockage"
        assert self.failedSerializeSystemStockage.className == "FailedSerializeSystemStockage"
        assert self.failedSerializeSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedSerializeSystemStockage = FailedSerializeSystemStockage()
        assert defaultFailedSerializeSystemStockage.id == 0
        assert defaultFailedSerializeSystemStockage.readOnly == True
        assert defaultFailedSerializeSystemStockage.serializationFormat == "json"
        assert defaultFailedSerializeSystemStockage.targetFolderPath == ""
        assert defaultFailedSerializeSystemStockage.targetFolderName == ""
        assert defaultFailedSerializeSystemStockage.targetFolderSize == -1
        assert defaultFailedSerializeSystemStockage.targetFolderFileCount == -1
        assert defaultFailedSerializeSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedSerializeSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedSerializeSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedSerializeSystemStockage.targetComponentName == ""
        assert defaultFailedSerializeSystemStockage.targetComponentType == ""
        assert defaultFailedSerializeSystemStockage.targetSystemId == 0
        assert defaultFailedSerializeSystemStockage.targetId == 0
        assert defaultFailedSerializeSystemStockage.targetClassUuid == ""
        assert defaultFailedSerializeSystemStockage.targetClassName == ""
        assert defaultFailedSerializeSystemStockage.targetClassId == 0
        assert defaultFailedSerializeSystemStockage.targetClassCode == 0
        assert defaultFailedSerializeSystemStockage.eventType == "systemStockageSerializationError"
        assert defaultFailedSerializeSystemStockage.event == "failed serialize system stockage"
        assert defaultFailedSerializeSystemStockage.eventCode == 500
        assert defaultFailedSerializeSystemStockage.eventLevel == 2
        assert defaultFailedSerializeSystemStockage.classType == "FailedSerializeSystemStockage"
        assert defaultFailedSerializeSystemStockage.className == "FailedSerializeSystemStockage"
        assert defaultFailedSerializeSystemStockage.isConform == True

        with self.assertRaises(FailedSerializeSystemStockage):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(SystemStockageSerializationError):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(FailedSerializeFolder):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(FolderSerializationError):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(FailedSerializeSystemComponent):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedSerializeSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedSerializeSystemStockage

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
                FailedSerializeSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSerializeSystemStockage.to_dict()
        createdFailedSerializeSystemStockage = FailedSerializeSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedSerializeSystemStockage, FailedSerializeSystemStockage)
        assert createdFailedSerializeSystemStockage == self.failedSerializeSystemStockage
        assert createdFailedSerializeSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSerializeSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSerializeSystemStockage = FailedSerializeSystemStockage.__init_from_json__(self.failedSerializeSystemStockage.to_json())
        assert isinstance(createdFailedSerializeSystemStockage, FailedSerializeSystemStockage)
        assert createdFailedSerializeSystemStockage == self.failedSerializeSystemStockage

        with self.assertRaises(TypeError):
            FailedSerializeSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSerializeSystemStockage = FailedSerializeSystemStockage.__init_from_bytes__(self.failedSerializeSystemStockage.to_bytes())
        assert isinstance(createdFailedSerializeSystemStockage, FailedSerializeSystemStockage)
        assert createdFailedSerializeSystemStockage == self.failedSerializeSystemStockage

        with self.assertRaises(TypeError):
            FailedSerializeSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSerializeSystemStockage, attributeName, newValue)
            assert getattr(self.failedSerializeSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeSystemStockage, attributeName, badValue)
            assert getattr(self.failedSerializeSystemStockage, attributeName) == newValue

            self.failedSerializeSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSerializeSystemStockage, attributeName, newValue)
            self.failedSerializeSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSerializeSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedSerializeSystemStockage, attributeName)
            setattr(self.failedSerializeSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedSerializeSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedSerializeSystemStockage.check_attributes_conformity() == False
            assert self.failedSerializeSystemStockage.isConform == False
            assert str(self.failedSerializeSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedSerializeSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedSerializeSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedSerializeSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSerializeSystemStockage.set_target_from_instance(source) == True
        assert self.failedSerializeSystemStockage.targetId == 55
        assert self.failedSerializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedSerializeSystemStockage.targetClassName == source.className
        assert self.failedSerializeSystemStockage.targetClassId == 12
        assert self.failedSerializeSystemStockage.targetClassCode == 0x120
        assert self.failedSerializeSystemStockage.targetComponentName == source.componentName
        assert self.failedSerializeSystemStockage.targetComponentType == source.componentType
        assert self.failedSerializeSystemStockage.targetSystemId == source.systemId
        assert self.failedSerializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedSerializeSystemStockage.targetFolderName == source.folderName
        assert self.failedSerializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedSerializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedSerializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSerializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSerializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedSerializeSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedSerializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedSerializeSystemStockage.set_target_from_instance(source) == False

        self.failedSerializeSystemStockage.lock()
        assert self.failedSerializeSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSerializeSystemStockage.set_target_from_component(source) == True
        assert self.failedSerializeSystemStockage.targetId == 55
        assert self.failedSerializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedSerializeSystemStockage.targetClassName == source.className
        assert self.failedSerializeSystemStockage.targetClassId == 12
        assert self.failedSerializeSystemStockage.targetClassCode == 0x120
        assert self.failedSerializeSystemStockage.targetComponentName == source.componentName
        assert self.failedSerializeSystemStockage.targetComponentType == source.componentType
        assert self.failedSerializeSystemStockage.targetSystemId == source.systemId
        assert self.failedSerializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedSerializeSystemStockage.targetFolderName == source.folderName
        assert self.failedSerializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedSerializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedSerializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSerializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSerializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedSerializeSystemStockage.set_target_from_component(badSource) == False
        assert self.failedSerializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedSerializeSystemStockage.set_target_from_component(source) == False

        self.failedSerializeSystemStockage.lock()
        assert self.failedSerializeSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedSerializeSystemStockage.set_target_from_folder(source) == True
        assert self.failedSerializeSystemStockage.targetId == 55
        assert self.failedSerializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedSerializeSystemStockage.targetClassName == source.className
        assert self.failedSerializeSystemStockage.targetClassId == 12
        assert self.failedSerializeSystemStockage.targetClassCode == 0x120
        assert self.failedSerializeSystemStockage.targetComponentName == source.componentName
        assert self.failedSerializeSystemStockage.targetComponentType == source.componentType
        assert self.failedSerializeSystemStockage.targetSystemId == source.systemId
        assert self.failedSerializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedSerializeSystemStockage.targetFolderName == source.folderName
        assert self.failedSerializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedSerializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedSerializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedSerializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedSerializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedSerializeSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedSerializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedSerializeSystemStockage.set_target_from_folder(source) == False

        self.failedSerializeSystemStockage.lock()
        assert self.failedSerializeSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSerializeSystemStockage.update({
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
        assert self.failedSerializeSystemStockage.serializationFormat == "bytes"
        assert self.failedSerializeSystemStockage.targetFolderPath == "data/new"
        assert self.failedSerializeSystemStockage.targetFolderName == "new"
        assert self.failedSerializeSystemStockage.targetFolderSize == 200
        assert self.failedSerializeSystemStockage.targetFolderFileCount == 13
        assert self.failedSerializeSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedSerializeSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedSerializeSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedSerializeSystemStockage.targetComponentName == "new component"
        assert self.failedSerializeSystemStockage.targetComponentType == "soundCard"
        assert self.failedSerializeSystemStockage.targetSystemId == 8
        assert self.failedSerializeSystemStockage.targetId == 43
        assert self.failedSerializeSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedSerializeSystemStockage.targetClassName == "NewTarget"
        assert self.failedSerializeSystemStockage.targetClassId == 11
        assert self.failedSerializeSystemStockage.targetClassCode == 257
        assert self.failedSerializeSystemStockage.description == "updated"

        assert self.failedSerializeSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedSerializeSystemStockage.update("not_a_dict") == False
        assert self.failedSerializeSystemStockage.update({"readOnly": True}) == True
        assert self.failedSerializeSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSerializeSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedSerializeSystemStockage.checksum
        assert "checksum" not in self.failedSerializeSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSerializeSystemStockage(readOnly=False)
        assert target.from_dict(self.failedSerializeSystemStockage.to_dict()) == True
        assert target == self.failedSerializeSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSerializeSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSerializeSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSerializeSystemStockage)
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
        assert self.failedSerializeSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSerializeSystemStockage.uuid == "restored-uuid"
        assert self.failedSerializeSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSerializeSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSerializeSystemStockage.checksum
        assert self.failedSerializeSystemStockage.restore_identity({}) == False
        assert self.failedSerializeSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSerializeSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSerializeSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSerializeSystemStockage.clone()
            assert clone.uuid != self.failedSerializeSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSerializeSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSerializeSystemStockage = self.build_failedSerializeSystemStockage(readOnly=True)
        assert lockedFailedSerializeSystemStockage.unlock() == True
        assert lockedFailedSerializeSystemStockage.instanceVersion == 2
        assert lockedFailedSerializeSystemStockage.unlock() == False
        assert lockedFailedSerializeSystemStockage.instanceVersion == 2
