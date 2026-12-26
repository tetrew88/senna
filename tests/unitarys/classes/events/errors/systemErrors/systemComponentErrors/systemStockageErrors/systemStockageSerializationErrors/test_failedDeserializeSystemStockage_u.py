"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageSerializationErrors.failedDeserializeSystemStockage import *

class Test_failedDeserializeSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeSystemStockage

            attribute:
                failedDeserializeSystemStockage: class to test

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

    def build_failedDeserializeSystemStockage(self, readOnly: bool = False):
        return FailedDeserializeSystemStockage(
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
            eventType="failedDeserializeSystemStockage",
            event="failed deserialize system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeSystemStockage",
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
            self.failedDeserializeSystemStockage = self.build_failedDeserializeSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeSystemStockage, FailedDeserializeSystemStockage)
        assert isinstance(self.failedDeserializeSystemStockage, SystemStockageSerializationError)
        assert isinstance(self.failedDeserializeSystemStockage, SystemStockageError)
        assert isinstance(self.failedDeserializeSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedDeserializeSystemStockage, FailedDeserializeFolder)
        assert isinstance(self.failedDeserializeSystemStockage, FolderSerializationError)
        assert isinstance(self.failedDeserializeSystemStockage, FolderError)
        assert isinstance(self.failedDeserializeSystemStockage, FolderEvent)
        assert isinstance(self.failedDeserializeSystemStockage, FailedDeserializeSystemComponent)
        assert isinstance(self.failedDeserializeSystemStockage, SystemComponentSerializationError)
        assert isinstance(self.failedDeserializeSystemStockage, SystemComponentError)
        assert isinstance(self.failedDeserializeSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedDeserializeSystemStockage, ClassSerializationError)
        assert isinstance(self.failedDeserializeSystemStockage, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeSystemStockage, ClassError)
        assert isinstance(self.failedDeserializeSystemStockage, ClassEvent)
        assert isinstance(self.failedDeserializeSystemStockage, Error)
        assert isinstance(self.failedDeserializeSystemStockage, Event)
        assert isinstance(self.failedDeserializeSystemStockage, MainClass)
        assert isinstance(self.failedDeserializeSystemStockage, Exception)

        assert self.failedDeserializeSystemStockage.id == 1
        assert self.failedDeserializeSystemStockage.serializationFormat == "json"
        assert self.failedDeserializeSystemStockage.targetFolderPath == "data/disk"
        assert self.failedDeserializeSystemStockage.targetFolderName == "disk"
        assert self.failedDeserializeSystemStockage.targetFolderSize == 100
        assert self.failedDeserializeSystemStockage.targetFolderFileCount == 12
        assert self.failedDeserializeSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedDeserializeSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedDeserializeSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedDeserializeSystemStockage.targetComponentName == "test component"
        assert self.failedDeserializeSystemStockage.targetComponentType == "graphicCard"
        assert self.failedDeserializeSystemStockage.targetSystemId == 7
        assert self.failedDeserializeSystemStockage.targetId == 42
        assert self.failedDeserializeSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDeserializeSystemStockage.targetClassName == "TestTarget"
        assert self.failedDeserializeSystemStockage.targetClassId == 10
        assert self.failedDeserializeSystemStockage.targetClassCode == 256
        assert self.failedDeserializeSystemStockage.eventType == "failedDeserializeSystemStockage"
        assert self.failedDeserializeSystemStockage.event == "failed deserialize system stockage"
        assert self.failedDeserializeSystemStockage.classType == "FailedDeserializeSystemStockage"
        assert self.failedDeserializeSystemStockage.className == "FailedDeserializeSystemStockage"
        assert self.failedDeserializeSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedDeserializeSystemStockage = FailedDeserializeSystemStockage()
        assert defaultFailedDeserializeSystemStockage.id == 0
        assert defaultFailedDeserializeSystemStockage.readOnly == True
        assert defaultFailedDeserializeSystemStockage.serializationFormat == "json"
        assert defaultFailedDeserializeSystemStockage.targetFolderPath == ""
        assert defaultFailedDeserializeSystemStockage.targetFolderName == ""
        assert defaultFailedDeserializeSystemStockage.targetFolderSize == -1
        assert defaultFailedDeserializeSystemStockage.targetFolderFileCount == -1
        assert defaultFailedDeserializeSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedDeserializeSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedDeserializeSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedDeserializeSystemStockage.targetComponentName == ""
        assert defaultFailedDeserializeSystemStockage.targetComponentType == ""
        assert defaultFailedDeserializeSystemStockage.targetSystemId == 0
        assert defaultFailedDeserializeSystemStockage.targetId == 0
        assert defaultFailedDeserializeSystemStockage.targetClassUuid == ""
        assert defaultFailedDeserializeSystemStockage.targetClassName == ""
        assert defaultFailedDeserializeSystemStockage.targetClassId == 0
        assert defaultFailedDeserializeSystemStockage.targetClassCode == 0
        assert defaultFailedDeserializeSystemStockage.eventType == "systemStockageSerializationError"
        assert defaultFailedDeserializeSystemStockage.event == "failed deserialize system stockage"
        assert defaultFailedDeserializeSystemStockage.eventCode == 422
        assert defaultFailedDeserializeSystemStockage.eventLevel == 2
        assert defaultFailedDeserializeSystemStockage.classType == "FailedDeserializeSystemStockage"
        assert defaultFailedDeserializeSystemStockage.className == "FailedDeserializeSystemStockage"
        assert defaultFailedDeserializeSystemStockage.isConform == True

        with self.assertRaises(FailedDeserializeSystemStockage):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(SystemStockageSerializationError):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(FailedDeserializeFolder):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(FolderSerializationError):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(FailedDeserializeSystemComponent):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedDeserializeSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedDeserializeSystemStockage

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
                FailedDeserializeSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeSystemStockage.to_dict()
        createdFailedDeserializeSystemStockage = FailedDeserializeSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedDeserializeSystemStockage, FailedDeserializeSystemStockage)
        assert createdFailedDeserializeSystemStockage == self.failedDeserializeSystemStockage
        assert createdFailedDeserializeSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDeserializeSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDeserializeSystemStockage = FailedDeserializeSystemStockage.__init_from_json__(self.failedDeserializeSystemStockage.to_json())
        assert isinstance(createdFailedDeserializeSystemStockage, FailedDeserializeSystemStockage)
        assert createdFailedDeserializeSystemStockage == self.failedDeserializeSystemStockage

        with self.assertRaises(TypeError):
            FailedDeserializeSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDeserializeSystemStockage = FailedDeserializeSystemStockage.__init_from_bytes__(self.failedDeserializeSystemStockage.to_bytes())
        assert isinstance(createdFailedDeserializeSystemStockage, FailedDeserializeSystemStockage)
        assert createdFailedDeserializeSystemStockage == self.failedDeserializeSystemStockage

        with self.assertRaises(TypeError):
            FailedDeserializeSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedDeserializeSystemStockage, attributeName, newValue)
            assert getattr(self.failedDeserializeSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeSystemStockage, attributeName, badValue)
            assert getattr(self.failedDeserializeSystemStockage, attributeName) == newValue

            self.failedDeserializeSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDeserializeSystemStockage, attributeName, newValue)
            self.failedDeserializeSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDeserializeSystemStockage.check_attributes_conformity() == True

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
            value = getattr(self.failedDeserializeSystemStockage, attributeName)
            setattr(self.failedDeserializeSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedDeserializeSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedDeserializeSystemStockage.check_attributes_conformity() == False
            assert self.failedDeserializeSystemStockage.isConform == False
            assert str(self.failedDeserializeSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedDeserializeSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedDeserializeSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedDeserializeSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDeserializeSystemStockage.set_target_from_instance(source) == True
        assert self.failedDeserializeSystemStockage.targetId == 55
        assert self.failedDeserializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedDeserializeSystemStockage.targetClassName == source.className
        assert self.failedDeserializeSystemStockage.targetClassId == 12
        assert self.failedDeserializeSystemStockage.targetClassCode == 0x120
        assert self.failedDeserializeSystemStockage.targetComponentName == source.componentName
        assert self.failedDeserializeSystemStockage.targetComponentType == source.componentType
        assert self.failedDeserializeSystemStockage.targetSystemId == source.systemId
        assert self.failedDeserializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedDeserializeSystemStockage.targetFolderName == source.folderName
        assert self.failedDeserializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedDeserializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedDeserializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDeserializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDeserializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedDeserializeSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedDeserializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeSystemStockage.set_target_from_instance(source) == False

        self.failedDeserializeSystemStockage.lock()
        assert self.failedDeserializeSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDeserializeSystemStockage.set_target_from_component(source) == True
        assert self.failedDeserializeSystemStockage.targetId == 55
        assert self.failedDeserializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedDeserializeSystemStockage.targetClassName == source.className
        assert self.failedDeserializeSystemStockage.targetClassId == 12
        assert self.failedDeserializeSystemStockage.targetClassCode == 0x120
        assert self.failedDeserializeSystemStockage.targetComponentName == source.componentName
        assert self.failedDeserializeSystemStockage.targetComponentType == source.componentType
        assert self.failedDeserializeSystemStockage.targetSystemId == source.systemId
        assert self.failedDeserializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedDeserializeSystemStockage.targetFolderName == source.folderName
        assert self.failedDeserializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedDeserializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedDeserializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDeserializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDeserializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedDeserializeSystemStockage.set_target_from_component(badSource) == False
        assert self.failedDeserializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeSystemStockage.set_target_from_component(source) == False

        self.failedDeserializeSystemStockage.lock()
        assert self.failedDeserializeSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedDeserializeSystemStockage.set_target_from_folder(source) == True
        assert self.failedDeserializeSystemStockage.targetId == 55
        assert self.failedDeserializeSystemStockage.targetClassUuid == source.uuid
        assert self.failedDeserializeSystemStockage.targetClassName == source.className
        assert self.failedDeserializeSystemStockage.targetClassId == 12
        assert self.failedDeserializeSystemStockage.targetClassCode == 0x120
        assert self.failedDeserializeSystemStockage.targetComponentName == source.componentName
        assert self.failedDeserializeSystemStockage.targetComponentType == source.componentType
        assert self.failedDeserializeSystemStockage.targetSystemId == source.systemId
        assert self.failedDeserializeSystemStockage.targetFolderPath == source.folderPath
        assert self.failedDeserializeSystemStockage.targetFolderName == source.folderName
        assert self.failedDeserializeSystemStockage.targetFolderSize == source.folderSize
        assert self.failedDeserializeSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedDeserializeSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedDeserializeSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedDeserializeSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedDeserializeSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedDeserializeSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeSystemStockage.set_target_from_folder(source) == False

        self.failedDeserializeSystemStockage.lock()
        assert self.failedDeserializeSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDeserializeSystemStockage.update({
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
        assert self.failedDeserializeSystemStockage.serializationFormat == "bytes"
        assert self.failedDeserializeSystemStockage.targetFolderPath == "data/new"
        assert self.failedDeserializeSystemStockage.targetFolderName == "new"
        assert self.failedDeserializeSystemStockage.targetFolderSize == 200
        assert self.failedDeserializeSystemStockage.targetFolderFileCount == 13
        assert self.failedDeserializeSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedDeserializeSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedDeserializeSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedDeserializeSystemStockage.targetComponentName == "new component"
        assert self.failedDeserializeSystemStockage.targetComponentType == "soundCard"
        assert self.failedDeserializeSystemStockage.targetSystemId == 8
        assert self.failedDeserializeSystemStockage.targetId == 43
        assert self.failedDeserializeSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedDeserializeSystemStockage.targetClassName == "NewTarget"
        assert self.failedDeserializeSystemStockage.targetClassId == 11
        assert self.failedDeserializeSystemStockage.targetClassCode == 257
        assert self.failedDeserializeSystemStockage.description == "updated"

        assert self.failedDeserializeSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedDeserializeSystemStockage.update("not_a_dict") == False
        assert self.failedDeserializeSystemStockage.update({"readOnly": True}) == True
        assert self.failedDeserializeSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDeserializeSystemStockage.to_dict()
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
        assert data["checksum"] == self.failedDeserializeSystemStockage.checksum
        assert "checksum" not in self.failedDeserializeSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDeserializeSystemStockage(readOnly=False)
        assert target.from_dict(self.failedDeserializeSystemStockage.to_dict()) == True
        assert target == self.failedDeserializeSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDeserializeSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDeserializeSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDeserializeSystemStockage)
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
        assert self.failedDeserializeSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDeserializeSystemStockage.uuid == "restored-uuid"
        assert self.failedDeserializeSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDeserializeSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDeserializeSystemStockage.checksum
        assert self.failedDeserializeSystemStockage.restore_identity({}) == False
        assert self.failedDeserializeSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDeserializeSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDeserializeSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDeserializeSystemStockage.clone()
            assert clone.uuid != self.failedDeserializeSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDeserializeSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDeserializeSystemStockage = self.build_failedDeserializeSystemStockage(readOnly=True)
        assert lockedFailedDeserializeSystemStockage.unlock() == True
        assert lockedFailedDeserializeSystemStockage.instanceVersion == 2
        assert lockedFailedDeserializeSystemStockage.unlock() == False
        assert lockedFailedDeserializeSystemStockage.instanceVersion == 2
