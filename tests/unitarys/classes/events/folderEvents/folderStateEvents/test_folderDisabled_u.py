"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderDisabled import *

class Test_folderDisabled_u(unittest.TestCase):
    """
        testing class of the FolderDisabled

            attribute:
                folderDisabled: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderDisabled = FolderDisabled(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            eventType="folderDisabled",
            event="folder disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderDisabled",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderDisabledTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderDisabled, FolderDisabled)
        assert isinstance(self.folderDisabled, FolderStateChanged)
        assert isinstance(self.folderDisabled, FolderStateEvent)
        assert isinstance(self.folderDisabled, ClassStateEvent)
        assert isinstance(self.folderDisabled, FolderEvent)
        assert isinstance(self.folderDisabled, ClassEvent)
        assert isinstance(self.folderDisabled, Event)
        assert isinstance(self.folderDisabled, MainClass)
        assert isinstance(self.folderDisabled, Exception)

        assert self.folderDisabled.id == 1
        assert self.folderDisabled.stateName == "isActive"
        assert self.folderDisabled.oldState == "True"
        assert self.folderDisabled.newState == "False"
        assert self.folderDisabled.targetFolderPath == "data/reports"
        assert self.folderDisabled.targetFolderName == "reports"
        assert self.folderDisabled.targetFolderSize == 100
        assert self.folderDisabled.targetFolderFileCount == 12
        assert self.folderDisabled.targetId == 42
        assert self.folderDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.folderDisabled.targetClassName == "TestTargetFolder"
        assert self.folderDisabled.targetClassId == 10
        assert self.folderDisabled.targetClassCode == 0x100
        assert self.folderDisabled.eventType == "folderDisabled"
        assert self.folderDisabled.event == "folder disabled"
        assert self.folderDisabled.classType == "FolderDisabled"
        assert self.folderDisabled.className == "FolderDisabled"
        assert self.folderDisabled.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderDisabled = FolderDisabled(readOnly=False)
        assert defaultFolderDisabled.id == 0
        assert defaultFolderDisabled.stateName == "isActive"
        assert defaultFolderDisabled.oldState == "True"
        assert defaultFolderDisabled.newState == "False"
        assert defaultFolderDisabled.targetId == 0
        assert defaultFolderDisabled.targetClassUuid == ""
        assert defaultFolderDisabled.eventType == "folderStateEvent"
        assert defaultFolderDisabled.event == "folder disabled"
        assert defaultFolderDisabled.classType == "FolderDisabled"
        assert defaultFolderDisabled.className == "FolderDisabled"
        assert defaultFolderDisabled.isConform == True

        with self.assertRaises(FolderDisabled):
            raise defaultFolderDisabled
        with self.assertRaises(FolderStateChanged):
            raise defaultFolderDisabled
        with self.assertRaises(FolderStateEvent):
            raise defaultFolderDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultFolderDisabled
        with self.assertRaises(FolderEvent):
            raise defaultFolderDisabled
        with self.assertRaises(ClassEvent):
            raise defaultFolderDisabled
        with self.assertRaises(Event):
            raise defaultFolderDisabled

        with self.assertRaises(TypeError):
            FolderDisabled(stateName=123)
        with self.assertRaises(TypeError):
            FolderDisabled(oldState=123)
        with self.assertRaises(TypeError):
            FolderDisabled(newState=123)
        with self.assertRaises(TypeError):
            FolderDisabled(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderDisabled.to_dict()
        createdEvent = FolderDisabled.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderDisabled)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "folderDisabled"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderDisabled.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderDisabled.to_json()
        createdEvent = FolderDisabled.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderDisabled)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.id == self.folderDisabled.id
        assert createdEvent.stateName == self.folderDisabled.stateName
        assert createdEvent.oldState == self.folderDisabled.oldState
        assert createdEvent.newState == self.folderDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderDisabled.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderDisabled.to_bytes()
        createdEvent = FolderDisabled.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderDisabled)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.id == self.folderDisabled.id
        assert createdEvent.stateName == self.folderDisabled.stateName
        assert createdEvent.oldState == self.folderDisabled.oldState
        assert createdEvent.newState == self.folderDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderDisabled.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderDisabled.set_target_from_folder, self.folderDisabled.set_target_from_instance):
            self.folderDisabled.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderDisabled.targetId == 55
            assert self.folderDisabled.targetClassUuid == sourceFolder.uuid
            assert self.folderDisabled.targetClassName == "CustomFolder"
            assert self.folderDisabled.targetClassId == 12
            assert self.folderDisabled.targetClassCode == 0x120
            assert self.folderDisabled.targetFolderPath == sourceFolder.folderPath
            assert self.folderDisabled.targetFolderName == sourceFolder.folderName
            assert self.folderDisabled.targetFolderSize == sourceFolder.folderSize
            assert self.folderDisabled.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderDisabled.targetId == 55
            assert self.folderDisabled.targetFolderSize == sourceFolder.folderSize

        self.folderDisabled.lock()
        assert self.folderDisabled.set_target_from_folder(sourceFolder) == False
        assert self.folderDisabled.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderDisabled.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderDisabled.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderDisabled.targetFolderPath == "data/updated"
        assert self.folderDisabled.targetFolderName == "updated"
        assert self.folderDisabled.targetFolderSize == 88
        assert self.folderDisabled.targetFolderFileCount == 8
        assert self.folderDisabled.targetId == 43
        assert self.folderDisabled.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderDisabled(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            eventType="folderStateEvent_identity",
            event="folder disabled_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderDisabled_identity",
            description="instance of folder disabled event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderDisabled_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder disabled event_identity",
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
                FolderDisabled.__init_from_dict__(instance.to_dict()),
                FolderDisabled.__init_from_json__(instance.to_json()),
                FolderDisabled.__init_from_bytes__(instance.to_bytes())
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
