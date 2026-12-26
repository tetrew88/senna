"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderIdentityUpdated import *

class Test_folderIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the FolderIdentityUpdated

            attribute:
                folderIdentityUpdated: class to test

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
        self.folderIdentityUpdated = FolderIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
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
            event="folder identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderIdentityUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderIdentityUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderIdentityUpdated, FolderIdentityUpdated)
        assert isinstance(self.folderIdentityUpdated, FolderMetadataEvent)
        assert isinstance(self.folderIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.folderIdentityUpdated, FolderEvent)
        assert isinstance(self.folderIdentityUpdated, ClassEvent)
        assert isinstance(self.folderIdentityUpdated, Event)
        assert isinstance(self.folderIdentityUpdated, MainClass)
        assert isinstance(self.folderIdentityUpdated, Exception)

        assert self.folderIdentityUpdated.id == 1
        assert self.folderIdentityUpdated.metadataField == "identity"
        assert self.folderIdentityUpdated.modifiedKeys == ["className", "classCode"]
        assert self.folderIdentityUpdated.targetFolderPath == "data/reports"
        assert self.folderIdentityUpdated.targetFolderName == "reports"
        assert self.folderIdentityUpdated.targetFolderSize == 100
        assert self.folderIdentityUpdated.targetFolderFileCount == 12
        assert self.folderIdentityUpdated.targetId == 42
        assert self.folderIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.folderIdentityUpdated.eventType == "folderMetadataEvent"
        assert self.folderIdentityUpdated.event == "folder identity updated"
        assert self.folderIdentityUpdated.classType == "FolderIdentityUpdated"
        assert self.folderIdentityUpdated.className == "FolderIdentityUpdated"
        assert self.folderIdentityUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderIdentityUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "identity"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderMetadataEvent"
        assert defaultEvt.event == "folder identity updated"
        assert defaultEvt.classType == "FolderIdentityUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderIdentityUpdated):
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
            FolderIdentityUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            FolderIdentityUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FolderIdentityUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderIdentityUpdated.to_dict()
        createdEvent = FolderIdentityUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderIdentityUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderIdentityUpdated.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderIdentityUpdated.to_json()
        createdEvent = FolderIdentityUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderIdentityUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderIdentityUpdated.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderIdentityUpdated.to_bytes()
        createdEvent = FolderIdentityUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderIdentityUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderIdentityUpdated.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderIdentityUpdated.set_target_from_folder, self.folderIdentityUpdated.set_target_from_instance):
            self.folderIdentityUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderIdentityUpdated.targetId == 55
            assert self.folderIdentityUpdated.targetClassUuid == sourceFolder.uuid
            assert self.folderIdentityUpdated.targetClassName == "CustomFolder"
            assert self.folderIdentityUpdated.targetClassId == 12
            assert self.folderIdentityUpdated.targetClassCode == 0x120
            assert self.folderIdentityUpdated.targetFolderPath == sourceFolder.folderPath
            assert self.folderIdentityUpdated.targetFolderName == sourceFolder.folderName
            assert self.folderIdentityUpdated.targetFolderSize == sourceFolder.folderSize
            assert self.folderIdentityUpdated.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderIdentityUpdated.targetId == 55
            assert self.folderIdentityUpdated.targetFolderSize == sourceFolder.folderSize

        self.folderIdentityUpdated.lock()
        assert self.folderIdentityUpdated.set_target_from_folder(sourceFolder) == False
        assert self.folderIdentityUpdated.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderIdentityUpdated.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderIdentityUpdated.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderIdentityUpdated.targetFolderPath == "data/updated"
        assert self.folderIdentityUpdated.targetFolderName == "updated"
        assert self.folderIdentityUpdated.targetFolderSize == 88
        assert self.folderIdentityUpdated.targetFolderFileCount == 8
        assert self.folderIdentityUpdated.targetId == 43
        assert self.folderIdentityUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderIdentityUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="identity_identity",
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
            event="folder identity updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderIdentityUpdated_identity",
            description="instance of folder identity updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderIdentityUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder identity updated event_identity",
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
                FolderIdentityUpdated.__init_from_dict__(instance.to_dict()),
                FolderIdentityUpdated.__init_from_json__(instance.to_json()),
                FolderIdentityUpdated.__init_from_bytes__(instance.to_bytes())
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
