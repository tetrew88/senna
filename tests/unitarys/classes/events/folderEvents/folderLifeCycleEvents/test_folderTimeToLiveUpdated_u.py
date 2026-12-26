"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveUpdated import *

class Test_folderTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the FolderTimeToLiveUpdated

            attribute:
                folderTimeToLiveUpdated: class to test

            test list:
                class conformity
                creation

                properties:
                    oldTimeToLive
                    newTimeToLive

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_oldTimeToLive_conformity
                        check_newTimeToLive_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderTimeToLiveUpdated = FolderTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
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
            eventType="folderLifeCycleEvent",
            event="folder time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderTimeToLiveUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderTimeToLiveUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderTimeToLiveUpdated, FolderTimeToLiveUpdated)
        assert isinstance(self.folderTimeToLiveUpdated, FolderLifeCycleEvent)
        assert isinstance(self.folderTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.folderTimeToLiveUpdated, FolderEvent)
        assert isinstance(self.folderTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.folderTimeToLiveUpdated, Event)
        assert isinstance(self.folderTimeToLiveUpdated, MainClass)
        assert isinstance(self.folderTimeToLiveUpdated, Exception)

        assert self.folderTimeToLiveUpdated.id == 1
        assert self.folderTimeToLiveUpdated.oldTimeToLive == 60
        assert self.folderTimeToLiveUpdated.newTimeToLive == 300
        assert self.folderTimeToLiveUpdated.targetFolderPath == "data/reports"
        assert self.folderTimeToLiveUpdated.targetFolderName == "reports"
        assert self.folderTimeToLiveUpdated.targetFolderSize == 100
        assert self.folderTimeToLiveUpdated.targetFolderFileCount == 12
        assert self.folderTimeToLiveUpdated.targetId == 42
        assert self.folderTimeToLiveUpdated.eventType == "folderLifeCycleEvent"
        assert self.folderTimeToLiveUpdated.classType == "FolderTimeToLiveUpdated"
        assert self.folderTimeToLiveUpdated.className == "FolderTimeToLiveUpdated"
        assert self.folderTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderLifeCycleEvent"
        assert defaultEvt.event == "folder time to live updated"
        assert defaultEvt.classType == "FolderTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            FolderTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            FolderTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderTimeToLiveUpdated.to_dict()
        createdEvent = FolderTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderTimeToLiveUpdated)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderTimeToLiveUpdated.to_json()
        createdEvent = FolderTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderTimeToLiveUpdated.to_bytes()
        createdEvent = FolderTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.folderTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.folderTimeToLiveUpdated.oldTimeToLive = 120
        assert self.folderTimeToLiveUpdated.oldTimeToLive == 120

        self.folderTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderTimeToLiveUpdated.oldTimeToLive = 240
        self.folderTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.folderTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.folderTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.folderTimeToLiveUpdated.newTimeToLive = 600
        assert self.folderTimeToLiveUpdated.newTimeToLive == 600

        self.folderTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderTimeToLiveUpdated.newTimeToLive = 900
        self.folderTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.folderTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.folderTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.folderTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.folderTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.folderTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.folderTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.folderTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FolderLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.folderTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.folderTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderTimeToLiveUpdated.update(updateData) == True
        assert self.folderTimeToLiveUpdated.id == 99
        assert self.folderTimeToLiveUpdated.oldTimeToLive == 100
        assert self.folderTimeToLiveUpdated.newTimeToLive == 500
        assert self.folderTimeToLiveUpdated.targetId == 88

        assert self.folderTimeToLiveUpdated.update(False) == False
        assert self.folderTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.folderTimeToLiveUpdated._readOnly = True
        assert self.folderTimeToLiveUpdated.update(updateData) == False
        self.folderTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.folderTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.folderTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.folderTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.folderTimeToLiveUpdated.from_dict(data) == True
        assert self.folderTimeToLiveUpdated.oldTimeToLive == 180
        assert self.folderTimeToLiveUpdated.newTimeToLive == 720

        assert self.folderTimeToLiveUpdated.from_dict(False) == False
        assert self.folderTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.folderTimeToLiveUpdated._readOnly = True
        assert self.folderTimeToLiveUpdated.from_dict(data) == False
        self.folderTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.folderTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.folderTimeToLiveUpdated) == "class not conform"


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

        for setTarget in (self.folderTimeToLiveUpdated.set_target_from_folder, self.folderTimeToLiveUpdated.set_target_from_instance):
            self.folderTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderTimeToLiveUpdated.targetId == 55
            assert self.folderTimeToLiveUpdated.targetClassUuid == sourceFolder.uuid
            assert self.folderTimeToLiveUpdated.targetClassName == "CustomFolder"
            assert self.folderTimeToLiveUpdated.targetClassId == 12
            assert self.folderTimeToLiveUpdated.targetClassCode == 0x120
            assert self.folderTimeToLiveUpdated.targetFolderPath == sourceFolder.folderPath
            assert self.folderTimeToLiveUpdated.targetFolderName == sourceFolder.folderName
            assert self.folderTimeToLiveUpdated.targetFolderSize == sourceFolder.folderSize
            assert self.folderTimeToLiveUpdated.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderTimeToLiveUpdated.targetId == 55
            assert self.folderTimeToLiveUpdated.targetFolderSize == sourceFolder.folderSize

        self.folderTimeToLiveUpdated.lock()
        assert self.folderTimeToLiveUpdated.set_target_from_folder(sourceFolder) == False
        assert self.folderTimeToLiveUpdated.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderTimeToLiveUpdated.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderTimeToLiveUpdated.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderTimeToLiveUpdated.targetFolderPath == "data/updated"
        assert self.folderTimeToLiveUpdated.targetFolderName == "updated"
        assert self.folderTimeToLiveUpdated.targetFolderSize == 88
        assert self.folderTimeToLiveUpdated.targetFolderFileCount == 8
        assert self.folderTimeToLiveUpdated.targetId == 43
        assert self.folderTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            eventType="folderLifeCycleEvent_identity",
            event="folder time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderTimeToLiveUpdated_identity",
            description="instance of folder time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder time to live updated event_identity",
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
                FolderTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                FolderTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                FolderTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
