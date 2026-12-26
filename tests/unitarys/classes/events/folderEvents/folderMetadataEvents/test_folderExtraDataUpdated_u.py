"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderExtraDataUpdated import *

class Test_folderExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the FolderExtraDataUpdated

            attribute:
                folderExtraDataUpdated: class to test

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
        self.folderExtraDataUpdated = FolderExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="folderMetadataEvent",
            event="folder extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderExtraDataUpdated, FolderExtraDataUpdated)
        assert isinstance(self.folderExtraDataUpdated, FolderMetadataEvent)
        assert isinstance(self.folderExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.folderExtraDataUpdated, FolderEvent)
        assert isinstance(self.folderExtraDataUpdated, ClassEvent)
        assert isinstance(self.folderExtraDataUpdated, Event)
        assert isinstance(self.folderExtraDataUpdated, MainClass)
        assert isinstance(self.folderExtraDataUpdated, Exception)

        assert self.folderExtraDataUpdated.id == 1
        assert self.folderExtraDataUpdated.metadataField == "extraData"
        assert self.folderExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.folderExtraDataUpdated.targetFolderPath == "data/reports"
        assert self.folderExtraDataUpdated.targetFolderName == "reports"
        assert self.folderExtraDataUpdated.targetFolderSize == 100
        assert self.folderExtraDataUpdated.targetFolderFileCount == 12
        assert self.folderExtraDataUpdated.targetId == 42
        assert self.folderExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.folderExtraDataUpdated.targetClassName == "TestTargetFolder"
        assert self.folderExtraDataUpdated.targetClassId == 10
        assert self.folderExtraDataUpdated.targetClassCode == 0x100
        assert self.folderExtraDataUpdated.eventType == "folderMetadataEvent"
        assert self.folderExtraDataUpdated.event == "folder extra data updated"
        assert self.folderExtraDataUpdated.classType == "FolderExtraDataUpdated"
        assert self.folderExtraDataUpdated.className == "FolderExtraDataUpdated"
        assert self.folderExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "folderMetadataEvent"
        assert defaultEvt.event == "folder extra data updated"
        assert defaultEvt.classType == "FolderExtraDataUpdated"
        assert defaultEvt.className == "FolderExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderExtraDataUpdated):
            raise defaultEvt
        with self.assertRaises(FolderMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            FolderExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FolderExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderExtraDataUpdated.to_dict()
        createdEvent = FolderExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderExtraDataUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "folderMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderExtraDataUpdated.to_json()
        createdEvent = FolderExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderExtraDataUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.id == self.folderExtraDataUpdated.id
        assert createdEvent.metadataField == self.folderExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.folderExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderExtraDataUpdated.to_bytes()
        createdEvent = FolderExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderExtraDataUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.id == self.folderExtraDataUpdated.id
        assert createdEvent.metadataField == self.folderExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.folderExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderExtraDataUpdated.set_target_from_folder, self.folderExtraDataUpdated.set_target_from_instance):
            self.folderExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderExtraDataUpdated.targetId == 55
            assert self.folderExtraDataUpdated.targetClassUuid == sourceFolder.uuid
            assert self.folderExtraDataUpdated.targetClassName == "CustomFolder"
            assert self.folderExtraDataUpdated.targetClassId == 12
            assert self.folderExtraDataUpdated.targetClassCode == 0x120
            assert self.folderExtraDataUpdated.targetFolderPath == sourceFolder.folderPath
            assert self.folderExtraDataUpdated.targetFolderName == sourceFolder.folderName
            assert self.folderExtraDataUpdated.targetFolderSize == sourceFolder.folderSize
            assert self.folderExtraDataUpdated.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderExtraDataUpdated.targetId == 55
            assert self.folderExtraDataUpdated.targetFolderSize == sourceFolder.folderSize

        self.folderExtraDataUpdated.lock()
        assert self.folderExtraDataUpdated.set_target_from_folder(sourceFolder) == False
        assert self.folderExtraDataUpdated.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderExtraDataUpdated.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderExtraDataUpdated.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderExtraDataUpdated.targetFolderPath == "data/updated"
        assert self.folderExtraDataUpdated.targetFolderName == "updated"
        assert self.folderExtraDataUpdated.targetFolderSize == 88
        assert self.folderExtraDataUpdated.targetFolderFileCount == 8
        assert self.folderExtraDataUpdated.targetId == 43
        assert self.folderExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            eventType="folderMetadataEvent_identity",
            event="folder extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderExtraDataUpdated_identity",
            description="instance of folder extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder extra data updated event_identity",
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
                FolderExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                FolderExtraDataUpdated.__init_from_json__(instance.to_json()),
                FolderExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
