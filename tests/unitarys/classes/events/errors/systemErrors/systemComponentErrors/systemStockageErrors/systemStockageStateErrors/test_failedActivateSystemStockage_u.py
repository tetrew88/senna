"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedActivateSystemStockage import *

class Test_failedActivateSystemStockage_u(unittest.TestCase):
    """
        testing class of the FailedActivateSystemStockage

            attribute:
                failedActivateSystemStockage: class to test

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

    def build_failedActivateSystemStockage(self, readOnly: bool = False):
        return FailedActivateSystemStockage(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="failedActivateSystemStockage",
            event="failed activate system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateSystemStockage",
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
            self.failedActivateSystemStockage = self.build_failedActivateSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedActivateSystemStockage, FailedActivateSystemStockage)
        assert isinstance(self.failedActivateSystemStockage, SystemStockageStateError)
        assert isinstance(self.failedActivateSystemStockage, SystemStockageError)
        assert isinstance(self.failedActivateSystemStockage, SystemStockageEvent)
        assert isinstance(self.failedActivateSystemStockage, FailedActivateFolder)
        assert isinstance(self.failedActivateSystemStockage, FolderStateError)
        assert isinstance(self.failedActivateSystemStockage, FolderError)
        assert isinstance(self.failedActivateSystemStockage, FolderEvent)
        assert isinstance(self.failedActivateSystemStockage, FailedActivateSystemComponent)
        assert isinstance(self.failedActivateSystemStockage, SystemComponentStateError)
        assert isinstance(self.failedActivateSystemStockage, SystemComponentError)
        assert isinstance(self.failedActivateSystemStockage, SystemComponentEvent)
        assert isinstance(self.failedActivateSystemStockage, ClassStateError)
        assert isinstance(self.failedActivateSystemStockage, ClassStateEvent)
        assert isinstance(self.failedActivateSystemStockage, ClassError)
        assert isinstance(self.failedActivateSystemStockage, ClassEvent)
        assert isinstance(self.failedActivateSystemStockage, Error)
        assert isinstance(self.failedActivateSystemStockage, Event)
        assert isinstance(self.failedActivateSystemStockage, MainClass)
        assert isinstance(self.failedActivateSystemStockage, Exception)

        assert self.failedActivateSystemStockage.id == 1
        assert self.failedActivateSystemStockage.stateName == "readOnly"
        assert self.failedActivateSystemStockage.oldState == "False"
        assert self.failedActivateSystemStockage.newState == "True"
        assert self.failedActivateSystemStockage.targetFolderPath == "data/disk"
        assert self.failedActivateSystemStockage.targetFolderName == "disk"
        assert self.failedActivateSystemStockage.targetFolderSize == 100
        assert self.failedActivateSystemStockage.targetFolderFileCount == 12
        assert self.failedActivateSystemStockage.targetStockageTotalMemory == 1000
        assert self.failedActivateSystemStockage.targetStockageAvailableMemory == 750
        assert self.failedActivateSystemStockage.targetStockageUsagePercentage == 25.0
        assert self.failedActivateSystemStockage.targetComponentName == "test component"
        assert self.failedActivateSystemStockage.targetComponentType == "graphicCard"
        assert self.failedActivateSystemStockage.targetSystemId == 7
        assert self.failedActivateSystemStockage.targetId == 42
        assert self.failedActivateSystemStockage.targetClassUuid == "test-target-uuid-1234"
        assert self.failedActivateSystemStockage.targetClassName == "TestTarget"
        assert self.failedActivateSystemStockage.targetClassId == 10
        assert self.failedActivateSystemStockage.targetClassCode == 256
        assert self.failedActivateSystemStockage.eventType == "failedActivateSystemStockage"
        assert self.failedActivateSystemStockage.event == "failed activate system stockage"
        assert self.failedActivateSystemStockage.classType == "FailedActivateSystemStockage"
        assert self.failedActivateSystemStockage.className == "FailedActivateSystemStockage"
        assert self.failedActivateSystemStockage.isConform == True

    def test_creation(self):
        defaultFailedActivateSystemStockage = FailedActivateSystemStockage()
        assert defaultFailedActivateSystemStockage.id == 0
        assert defaultFailedActivateSystemStockage.readOnly == True
        assert defaultFailedActivateSystemStockage.stateName == "isActive"
        assert defaultFailedActivateSystemStockage.oldState == "False"
        assert defaultFailedActivateSystemStockage.newState == "True"
        assert defaultFailedActivateSystemStockage.targetFolderPath == ""
        assert defaultFailedActivateSystemStockage.targetFolderName == ""
        assert defaultFailedActivateSystemStockage.targetFolderSize == -1
        assert defaultFailedActivateSystemStockage.targetFolderFileCount == -1
        assert defaultFailedActivateSystemStockage.targetStockageTotalMemory == -1
        assert defaultFailedActivateSystemStockage.targetStockageAvailableMemory == -1
        assert defaultFailedActivateSystemStockage.targetStockageUsagePercentage == -1.0
        assert defaultFailedActivateSystemStockage.targetComponentName == ""
        assert defaultFailedActivateSystemStockage.targetComponentType == ""
        assert defaultFailedActivateSystemStockage.targetSystemId == 0
        assert defaultFailedActivateSystemStockage.targetId == 0
        assert defaultFailedActivateSystemStockage.targetClassUuid == ""
        assert defaultFailedActivateSystemStockage.targetClassName == ""
        assert defaultFailedActivateSystemStockage.targetClassId == 0
        assert defaultFailedActivateSystemStockage.targetClassCode == 0
        assert defaultFailedActivateSystemStockage.eventType == "systemStockageStateError"
        assert defaultFailedActivateSystemStockage.event == "failed activate system stockage"
        assert defaultFailedActivateSystemStockage.eventCode == 500
        assert defaultFailedActivateSystemStockage.eventLevel == 2
        assert defaultFailedActivateSystemStockage.classType == "FailedActivateSystemStockage"
        assert defaultFailedActivateSystemStockage.className == "FailedActivateSystemStockage"
        assert defaultFailedActivateSystemStockage.isConform == True

        with self.assertRaises(FailedActivateSystemStockage):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(SystemStockageStateError):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(SystemStockageError):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(SystemStockageEvent):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(FailedActivateFolder):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(FolderStateError):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(FolderError):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(FolderEvent):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(FailedActivateSystemComponent):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(SystemComponentError):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(ClassStateError):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(ClassError):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(ClassEvent):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(Error):
            raise defaultFailedActivateSystemStockage
        with self.assertRaises(Event):
            raise defaultFailedActivateSystemStockage

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                FailedActivateSystemStockage(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedActivateSystemStockage.to_dict()
        createdFailedActivateSystemStockage = FailedActivateSystemStockage.__init_from_dict__(validDict)
        assert isinstance(createdFailedActivateSystemStockage, FailedActivateSystemStockage)
        assert createdFailedActivateSystemStockage == self.failedActivateSystemStockage
        assert createdFailedActivateSystemStockage.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedActivateSystemStockage.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateSystemStockage.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedActivateSystemStockage = FailedActivateSystemStockage.__init_from_json__(self.failedActivateSystemStockage.to_json())
        assert isinstance(createdFailedActivateSystemStockage, FailedActivateSystemStockage)
        assert createdFailedActivateSystemStockage == self.failedActivateSystemStockage

        with self.assertRaises(TypeError):
            FailedActivateSystemStockage.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateSystemStockage.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedActivateSystemStockage = FailedActivateSystemStockage.__init_from_bytes__(self.failedActivateSystemStockage.to_bytes())
        assert isinstance(createdFailedActivateSystemStockage, FailedActivateSystemStockage)
        assert createdFailedActivateSystemStockage == self.failedActivateSystemStockage

        with self.assertRaises(TypeError):
            FailedActivateSystemStockage.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateSystemStockage.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.failedActivateSystemStockage, attributeName, newValue)
            assert getattr(self.failedActivateSystemStockage, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateSystemStockage, attributeName, badValue)
            assert getattr(self.failedActivateSystemStockage, attributeName) == newValue

            self.failedActivateSystemStockage.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedActivateSystemStockage, attributeName, newValue)
            self.failedActivateSystemStockage.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedActivateSystemStockage.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.failedActivateSystemStockage, attributeName)
            setattr(self.failedActivateSystemStockage, f"_{attributeName}", badValue)
            assert getattr(self.failedActivateSystemStockage, f"check_{attributeName}_conformity")() == False
            assert self.failedActivateSystemStockage.check_attributes_conformity() == False
            assert self.failedActivateSystemStockage.isConform == False
            assert str(self.failedActivateSystemStockage) == NOT_CONFORM_TEXT

            setattr(self.failedActivateSystemStockage, f"_{attributeName}", value)
            assert getattr(self.failedActivateSystemStockage, f"check_{attributeName}_conformity")() == True
            assert self.failedActivateSystemStockage.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedActivateSystemStockage.set_target_from_instance(source) == True
        assert self.failedActivateSystemStockage.targetId == 55
        assert self.failedActivateSystemStockage.targetClassUuid == source.uuid
        assert self.failedActivateSystemStockage.targetClassName == source.className
        assert self.failedActivateSystemStockage.targetClassId == 12
        assert self.failedActivateSystemStockage.targetClassCode == 0x120
        assert self.failedActivateSystemStockage.targetComponentName == source.componentName
        assert self.failedActivateSystemStockage.targetComponentType == source.componentType
        assert self.failedActivateSystemStockage.targetSystemId == source.systemId
        assert self.failedActivateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedActivateSystemStockage.targetFolderName == source.folderName
        assert self.failedActivateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedActivateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedActivateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedActivateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedActivateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedActivateSystemStockage.set_target_from_instance(badSource) == False
        assert self.failedActivateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedActivateSystemStockage.set_target_from_instance(source) == False

        self.failedActivateSystemStockage.lock()
        assert self.failedActivateSystemStockage.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedActivateSystemStockage.set_target_from_component(source) == True
        assert self.failedActivateSystemStockage.targetId == 55
        assert self.failedActivateSystemStockage.targetClassUuid == source.uuid
        assert self.failedActivateSystemStockage.targetClassName == source.className
        assert self.failedActivateSystemStockage.targetClassId == 12
        assert self.failedActivateSystemStockage.targetClassCode == 0x120
        assert self.failedActivateSystemStockage.targetComponentName == source.componentName
        assert self.failedActivateSystemStockage.targetComponentType == source.componentType
        assert self.failedActivateSystemStockage.targetSystemId == source.systemId
        assert self.failedActivateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedActivateSystemStockage.targetFolderName == source.folderName
        assert self.failedActivateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedActivateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedActivateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedActivateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedActivateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedActivateSystemStockage.set_target_from_component(badSource) == False
        assert self.failedActivateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedActivateSystemStockage.set_target_from_component(source) == False

        self.failedActivateSystemStockage.lock()
        assert self.failedActivateSystemStockage.set_target_from_component(self.build_source()) == False

    def test_set_target_from_folder(self):
        source = self.build_source()
        assert self.failedActivateSystemStockage.set_target_from_folder(source) == True
        assert self.failedActivateSystemStockage.targetId == 55
        assert self.failedActivateSystemStockage.targetClassUuid == source.uuid
        assert self.failedActivateSystemStockage.targetClassName == source.className
        assert self.failedActivateSystemStockage.targetClassId == 12
        assert self.failedActivateSystemStockage.targetClassCode == 0x120
        assert self.failedActivateSystemStockage.targetComponentName == source.componentName
        assert self.failedActivateSystemStockage.targetComponentType == source.componentType
        assert self.failedActivateSystemStockage.targetSystemId == source.systemId
        assert self.failedActivateSystemStockage.targetFolderPath == source.folderPath
        assert self.failedActivateSystemStockage.targetFolderName == source.folderName
        assert self.failedActivateSystemStockage.targetFolderSize == source.folderSize
        assert self.failedActivateSystemStockage.targetFolderFileCount == source.folderFileCount
        assert self.failedActivateSystemStockage.targetStockageTotalMemory == source.stockageTotalMemory
        assert self.failedActivateSystemStockage.targetStockageAvailableMemory == source.stockageAvailableMemory
        assert self.failedActivateSystemStockage.targetStockageUsagePercentage == source.stockageUsagePercentage

        # only a system stockage can be the target
        for badSource in [Folder(), "not_a_system_stockage", None]:
            assert self.failedActivateSystemStockage.set_target_from_folder(badSource) == False
        assert self.failedActivateSystemStockage.targetId == 55

        source._componentName = 123
        assert self.failedActivateSystemStockage.set_target_from_folder(source) == False

        self.failedActivateSystemStockage.lock()
        assert self.failedActivateSystemStockage.set_target_from_folder(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedActivateSystemStockage.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.failedActivateSystemStockage.stateName == "isActive"
        assert self.failedActivateSystemStockage.oldState == "old"
        assert self.failedActivateSystemStockage.newState == "new"
        assert self.failedActivateSystemStockage.targetFolderPath == "data/new"
        assert self.failedActivateSystemStockage.targetFolderName == "new"
        assert self.failedActivateSystemStockage.targetFolderSize == 200
        assert self.failedActivateSystemStockage.targetFolderFileCount == 13
        assert self.failedActivateSystemStockage.targetStockageTotalMemory == 2000
        assert self.failedActivateSystemStockage.targetStockageAvailableMemory == 100
        assert self.failedActivateSystemStockage.targetStockageUsagePercentage == 95.5
        assert self.failedActivateSystemStockage.targetComponentName == "new component"
        assert self.failedActivateSystemStockage.targetComponentType == "soundCard"
        assert self.failedActivateSystemStockage.targetSystemId == 8
        assert self.failedActivateSystemStockage.targetId == 43
        assert self.failedActivateSystemStockage.targetClassUuid == "new-target-uuid"
        assert self.failedActivateSystemStockage.targetClassName == "NewTarget"
        assert self.failedActivateSystemStockage.targetClassId == 11
        assert self.failedActivateSystemStockage.targetClassCode == 257
        assert self.failedActivateSystemStockage.description == "updated"

        assert self.failedActivateSystemStockage.update({"unknownKey": 1}) == False
        assert self.failedActivateSystemStockage.update("not_a_dict") == False
        assert self.failedActivateSystemStockage.update({"readOnly": True}) == True
        assert self.failedActivateSystemStockage.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedActivateSystemStockage.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.failedActivateSystemStockage.checksum
        assert "checksum" not in self.failedActivateSystemStockage.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedActivateSystemStockage(readOnly=False)
        assert target.from_dict(self.failedActivateSystemStockage.to_dict()) == True
        assert target == self.failedActivateSystemStockage

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedActivateSystemStockage.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedActivateSystemStockage.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedActivateSystemStockage)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.failedActivateSystemStockage.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedActivateSystemStockage.uuid == "restored-uuid"
        assert self.failedActivateSystemStockage.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedActivateSystemStockage.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedActivateSystemStockage.checksum
        assert self.failedActivateSystemStockage.restore_identity({}) == False
        assert self.failedActivateSystemStockage.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedActivateSystemStockage.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedActivateSystemStockage.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedActivateSystemStockage.clone()
            assert clone.uuid != self.failedActivateSystemStockage.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedActivateSystemStockage.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedActivateSystemStockage = self.build_failedActivateSystemStockage(readOnly=True)
        assert lockedFailedActivateSystemStockage.unlock() == True
        assert lockedFailedActivateSystemStockage.instanceVersion == 2
        assert lockedFailedActivateSystemStockage.unlock() == False
        assert lockedFailedActivateSystemStockage.instanceVersion == 2
