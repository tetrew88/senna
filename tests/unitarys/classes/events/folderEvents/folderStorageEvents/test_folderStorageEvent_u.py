"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderStorageEvent import *

class Test_folderStorageEvent_u(unittest.TestCase):
    """
        testing class of the FolderStorageEvent

            attribute:
                folderStorageEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    storageName
                    storageAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_storageName_conformity
                        check_storageAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderStorageEvent = FolderStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderStorageEvent",
            event="folder storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderStorageEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderStorageEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderStorageEvent, FolderStorageEvent)
        assert isinstance(self.folderStorageEvent, ClassStorageEvent)
        assert isinstance(self.folderStorageEvent, FolderEvent)
        assert isinstance(self.folderStorageEvent, ClassEvent)
        assert isinstance(self.folderStorageEvent, Event)
        assert isinstance(self.folderStorageEvent, MainClass)
        assert isinstance(self.folderStorageEvent, Exception)

        assert self.folderStorageEvent.id == 1
        assert self.folderStorageEvent.storageName == "memory_registry"
        assert self.folderStorageEvent.storageAction == "register"
        assert self.folderStorageEvent.targetFolderPath == "data/reports"
        assert self.folderStorageEvent.targetFolderName == "reports"
        assert self.folderStorageEvent.targetFolderSize == 100
        assert self.folderStorageEvent.targetFolderFileCount == 12
        assert self.folderStorageEvent.targetId == 42
        assert self.folderStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderStorageEvent.eventType == "folderStorageEvent"
        assert self.folderStorageEvent.classType == "FolderStorageEvent"
        assert self.folderStorageEvent.className == "FolderStorageEvent"
        assert self.folderStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FolderStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "folderStorageEvent"
        assert defaultEvent.event == "folder storage event"
        assert defaultEvent.classType == "FolderStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FolderStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(FolderEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FolderStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            FolderStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            FolderStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderStorageEvent.to_dict()
        createdEvent = FolderStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderStorageEvent.to_json()
        createdEvent = FolderStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderStorageEvent)
        assert createdEvent.storageName == self.folderStorageEvent.storageName
        assert createdEvent.storageAction == self.folderStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderStorageEvent.to_bytes()
        createdEvent = FolderStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderStorageEvent)
        assert createdEvent.storageName == self.folderStorageEvent.storageName
        assert createdEvent.storageAction == self.folderStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.folderStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.folderStorageEvent.storageName = "sqlite_db"
        assert self.folderStorageEvent.storageName == "sqlite_db"

        self.folderStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderStorageEvent.storageName = "blocked"
        self.folderStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.folderStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.folderStorageEvent.storageAction = "save"
        assert self.folderStorageEvent.storageAction == "save"

        self.folderStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderStorageEvent.storageAction = "blocked"
        self.folderStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.folderStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.folderStorageEvent, "_storageName", new=123):
            assert self.folderStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.folderStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.folderStorageEvent, "_storageAction", new=123):
            assert self.folderStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderStorageEvent.check_attributes_conformity() == False

        with patch.object(self.folderStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.folderStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderStorageEvent.update(updateData) == True
        assert self.folderStorageEvent.id == 99
        assert self.folderStorageEvent.storageName == "redis_cache"
        assert self.folderStorageEvent.storageAction == "load"
        assert self.folderStorageEvent.targetId == 88

        assert self.folderStorageEvent.update(False) == False
        assert self.folderStorageEvent.update({"unknownOnly": 123}) == False

        self.folderStorageEvent._readOnly = True
        assert self.folderStorageEvent.update(updateData) == False
        self.folderStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.folderStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderStorageEvent, 'check_conformity', return_value=False):
            assert self.folderStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.folderStorageEvent.to_dict()
        data["storageName"] = "folder_store"
        data["storageAction"] = "save"
        assert self.folderStorageEvent.from_dict(data) == True
        assert self.folderStorageEvent.storageName == "folder_store"
        assert self.folderStorageEvent.storageAction == "save"

        assert self.folderStorageEvent.from_dict(False) == False
        assert self.folderStorageEvent.from_dict({"bad": "dict"}) == False

        self.folderStorageEvent._readOnly = True
        assert self.folderStorageEvent.from_dict(data) == False
        self.folderStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.folderStorageEvent, 'check_conformity', return_value=False):
            assert str(self.folderStorageEvent) == "class not conform"


    """target folder tests"""
    def test_set_target_from_folder(self):
        sourceFolder = Folder(
            id=55,
            className="CustomFolder",
            classId=12,
            classCode=0x120,
            folderPath=str(Path(__file__).parent),
            includeContent=True
        )
        assert sourceFolder.folderExists == True

        for setTarget in (self.folderStorageEvent.set_target_from_folder, self.folderStorageEvent.set_target_from_instance):
            self.folderStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderStorageEvent.targetId == 55
            assert self.folderStorageEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderStorageEvent.targetClassName == "CustomFolder"
            assert self.folderStorageEvent.targetClassId == 12
            assert self.folderStorageEvent.targetClassCode == 0x120
            assert self.folderStorageEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderStorageEvent.targetFolderName == sourceFolder.folderName
            assert self.folderStorageEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderStorageEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderStorageEvent.targetId == 55
            assert self.folderStorageEvent.targetFolderSize == sourceFolder.folderSize

        self.folderStorageEvent.lock()
        assert self.folderStorageEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderStorageEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderStorageEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderStorageEvent.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderStorageEvent.targetFolderPath == "data/updated"
        assert self.folderStorageEvent.targetFolderName == "updated"
        assert self.folderStorageEvent.targetFolderSize == 88
        assert self.folderStorageEvent.targetFolderFileCount == 8
        assert self.folderStorageEvent.targetId == 43
        assert self.folderStorageEvent.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderStorageEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderStorageEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderStorageEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderStorageEvent(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderStorageEvent, attrName, new=badValue):
                assert self.folderStorageEvent.check_attributes_conformity() == False
                assert self.folderStorageEvent.to_dict() == {}
                assert str(self.folderStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderStorageEvent.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderStorageEvent)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderStorageEvent(
            storageName="_identity",
            storageAction="_identity",
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderStorageEvent_identity",
            event="folder storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderStorageEvent_identity",
            description="instance of folder storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder storage event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                FolderStorageEvent.__init_from_dict__(instance.to_dict()),
                FolderStorageEvent.__init_from_json__(instance.to_json()),
                FolderStorageEvent.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
