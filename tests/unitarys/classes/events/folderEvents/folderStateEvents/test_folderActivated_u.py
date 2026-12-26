"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderActivated import *

class Test_folderActivated_u(unittest.TestCase):
    """
        testing class of the FolderActivated

            attribute:
                folderActivated: class to test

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
        self.folderActivated = FolderActivated(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="folderActivated",
            event="folder activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderActivated, FolderActivated)
        assert isinstance(self.folderActivated, FolderStateChanged)
        assert isinstance(self.folderActivated, FolderStateEvent)
        assert isinstance(self.folderActivated, ClassStateEvent)
        assert isinstance(self.folderActivated, FolderEvent)
        assert isinstance(self.folderActivated, ClassEvent)
        assert isinstance(self.folderActivated, Event)
        assert isinstance(self.folderActivated, MainClass)
        assert isinstance(self.folderActivated, Exception)

        assert self.folderActivated.id == 1
        assert self.folderActivated.stateName == "isActive"
        assert self.folderActivated.oldState == "False"
        assert self.folderActivated.newState == "True"
        assert self.folderActivated.targetFolderPath == "data/reports"
        assert self.folderActivated.targetFolderName == "reports"
        assert self.folderActivated.targetFolderSize == 100
        assert self.folderActivated.targetFolderFileCount == 12
        assert self.folderActivated.targetId == 42
        assert self.folderActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.folderActivated.targetClassName == "TestTargetFolder"
        assert self.folderActivated.targetClassId == 10
        assert self.folderActivated.targetClassCode == 0x100
        assert self.folderActivated.eventType == "folderActivated"
        assert self.folderActivated.event == "folder activated"
        assert self.folderActivated.classType == "FolderActivated"
        assert self.folderActivated.className == "FolderActivated"
        assert self.folderActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderActivated = FolderActivated(readOnly=False)
        assert defaultFolderActivated.id == 0
        assert defaultFolderActivated.stateName == "isActive"
        assert defaultFolderActivated.oldState == "False"
        assert defaultFolderActivated.newState == "True"
        assert defaultFolderActivated.targetId == 0
        assert defaultFolderActivated.targetClassUuid == ""
        assert defaultFolderActivated.eventType == "folderStateEvent"
        assert defaultFolderActivated.event == "folder activated"
        assert defaultFolderActivated.classType == "FolderActivated"
        assert defaultFolderActivated.className == "FolderActivated"
        assert defaultFolderActivated.isConform == True

        with self.assertRaises(FolderActivated):
            raise defaultFolderActivated
        with self.assertRaises(FolderStateChanged):
            raise defaultFolderActivated
        with self.assertRaises(FolderStateEvent):
            raise defaultFolderActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultFolderActivated
        with self.assertRaises(FolderEvent):
            raise defaultFolderActivated
        with self.assertRaises(ClassEvent):
            raise defaultFolderActivated
        with self.assertRaises(Event):
            raise defaultFolderActivated

        with self.assertRaises(TypeError):
            FolderActivated(stateName=123)
        with self.assertRaises(TypeError):
            FolderActivated(oldState=123)
        with self.assertRaises(TypeError):
            FolderActivated(newState=123)
        with self.assertRaises(TypeError):
            FolderActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderActivated.to_dict()
        createdEvent = FolderActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderActivated)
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
        assert createdEvent.eventType == "folderActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderActivated.to_json()
        createdEvent = FolderActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderActivated)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.id == self.folderActivated.id
        assert createdEvent.stateName == self.folderActivated.stateName
        assert createdEvent.oldState == self.folderActivated.oldState
        assert createdEvent.newState == self.folderActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderActivated.to_bytes()
        createdEvent = FolderActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderActivated)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.id == self.folderActivated.id
        assert createdEvent.stateName == self.folderActivated.stateName
        assert createdEvent.oldState == self.folderActivated.oldState
        assert createdEvent.newState == self.folderActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderActivated.set_target_from_folder, self.folderActivated.set_target_from_instance):
            self.folderActivated.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderActivated.targetId == 55
            assert self.folderActivated.targetClassUuid == sourceFolder.uuid
            assert self.folderActivated.targetClassName == "CustomFolder"
            assert self.folderActivated.targetClassId == 12
            assert self.folderActivated.targetClassCode == 0x120
            assert self.folderActivated.targetFolderPath == sourceFolder.folderPath
            assert self.folderActivated.targetFolderName == sourceFolder.folderName
            assert self.folderActivated.targetFolderSize == sourceFolder.folderSize
            assert self.folderActivated.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderActivated.targetId == 55
            assert self.folderActivated.targetFolderSize == sourceFolder.folderSize

        self.folderActivated.lock()
        assert self.folderActivated.set_target_from_folder(sourceFolder) == False
        assert self.folderActivated.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderActivated.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderActivated.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderActivated.targetFolderPath == "data/updated"
        assert self.folderActivated.targetFolderName == "updated"
        assert self.folderActivated.targetFolderSize == 88
        assert self.folderActivated.targetFolderFileCount == 8
        assert self.folderActivated.targetId == 43
        assert self.folderActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderActivated(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="folder activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderActivated_identity",
            description="instance of folder activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder activated event_identity",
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
                FolderActivated.__init_from_dict__(instance.to_dict()),
                FolderActivated.__init_from_json__(instance.to_json()),
                FolderActivated.__init_from_bytes__(instance.to_bytes())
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
