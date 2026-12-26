"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderCloned import *

class Test_folderCloned_u(unittest.TestCase):
    """
        testing class of the FolderCloned

            attribute:
                folderCloned: class to test

            test list:
                class conformity
                creation

                properties:
                    cloneId
                    cloneUuid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_cloneId_conformity
                        check_cloneUuid_conformity
                        check_attributes_conformity

                    set methods:
                        set_clone_from_instance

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
        self.folderCloned = FolderCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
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
            event="folder cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderCloned, FolderCloned)
        assert isinstance(self.folderCloned, FolderLifeCycleEvent)
        assert isinstance(self.folderCloned, ClassLifeCycleEvent)
        assert isinstance(self.folderCloned, FolderEvent)
        assert isinstance(self.folderCloned, ClassEvent)
        assert isinstance(self.folderCloned, Event)
        assert isinstance(self.folderCloned, MainClass)
        assert isinstance(self.folderCloned, Exception)

        assert self.folderCloned.id == 1
        assert self.folderCloned.cloneId == 99
        assert self.folderCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.folderCloned.targetFolderPath == "data/reports"
        assert self.folderCloned.targetFolderName == "reports"
        assert self.folderCloned.targetFolderSize == 100
        assert self.folderCloned.targetFolderFileCount == 12
        assert self.folderCloned.targetId == 42
        assert self.folderCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.folderCloned.targetClassName == "TestTargetFolder"
        assert self.folderCloned.targetClassId == 10
        assert self.folderCloned.targetClassCode == 0x100
        assert self.folderCloned.eventType == "folderLifeCycleEvent"
        assert self.folderCloned.event == "folder cloned"
        assert self.folderCloned.classType == "FolderCloned"
        assert self.folderCloned.className == "FolderCloned"
        assert self.folderCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderCloned = FolderCloned(readOnly=False)
        assert defaultFolderCloned.id == 0
        assert defaultFolderCloned.cloneId == 0
        assert defaultFolderCloned.cloneUuid == ""
        assert defaultFolderCloned.targetId == 0
        assert defaultFolderCloned.targetClassUuid == ""
        assert defaultFolderCloned.eventType == "folderLifeCycleEvent"
        assert defaultFolderCloned.event == "folder cloned"
        assert defaultFolderCloned.classType == "FolderCloned"
        assert defaultFolderCloned.className == "FolderCloned"
        assert defaultFolderCloned.isConform == True

        with self.assertRaises(FolderCloned):
            raise defaultFolderCloned
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultFolderCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFolderCloned
        with self.assertRaises(FolderEvent):
            raise defaultFolderCloned
        with self.assertRaises(ClassEvent):
            raise defaultFolderCloned
        with self.assertRaises(Event):
            raise defaultFolderCloned

        with self.assertRaises(TypeError):
            FolderCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            FolderCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            FolderCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderCloned.to_dict()
        createdEvent = FolderCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderCloned)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "folderLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderCloned.to_json()
        createdEvent = FolderCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderCloned)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert createdEvent.id == self.folderCloned.id
        assert createdEvent.cloneId == self.folderCloned.cloneId
        assert createdEvent.cloneUuid == self.folderCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderCloned.to_bytes()
        createdEvent = FolderCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderCloned)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert createdEvent.id == self.folderCloned.id
        assert createdEvent.cloneId == self.folderCloned.cloneId
        assert createdEvent.cloneUuid == self.folderCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.folderCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.folderCloned.cloneId = 150
        assert self.folderCloned.cloneId == 150

        self.folderCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderCloned.cloneId = 200
        self.folderCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.folderCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.folderCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.folderCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.folderCloned.cloneUuid == "new-clone-uuid-9999"

        self.folderCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderCloned.cloneUuid = "blocked"
        self.folderCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.folderCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.folderCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.folderCloned, "_cloneId", new="bad"):
            assert self.folderCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.folderCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.folderCloned, "_cloneUuid", new=123):
            assert self.folderCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderCloned.check_attributes_conformity() == True

        with patch.object(FolderLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderCloned.check_attributes_conformity() == False

        with patch.object(self.folderCloned, 'check_cloneId_conformity', return_value=False):
            assert self.folderCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = Folder(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.folderCloned.set_clone_from_instance(clonedObj) == True
        assert self.folderCloned.cloneId == 202
        assert self.folderCloned.cloneUuid == clonedObj.uuid

        assert self.folderCloned.set_clone_from_instance("not_a_mainclass") == False

        self.folderCloned._readOnly = True
        assert self.folderCloned.set_clone_from_instance(clonedObj) == False
        self.folderCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderCloned.update(updateData) == True
        assert self.folderCloned.id == 99
        assert self.folderCloned.cloneId == 303
        assert self.folderCloned.cloneUuid == "updated-clone-uuid"
        assert self.folderCloned.targetId == 88

        assert self.folderCloned.update(False) == False
        assert self.folderCloned.update({"unknownOnly": 123}) == False

        self.folderCloned._readOnly = True
        assert self.folderCloned.update(updateData) == False
        self.folderCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.folderCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderCloned, 'check_conformity', return_value=False):
            assert self.folderCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.folderCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.folderCloned.from_dict(data) == True
        assert self.folderCloned.cloneId == 404
        assert self.folderCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.folderCloned.from_dict(False) == False
        assert self.folderCloned.from_dict({"bad": "dict"}) == False

        self.folderCloned._readOnly = True
        assert self.folderCloned.from_dict(data) == False
        self.folderCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.folderCloned, 'check_conformity', return_value=False):
            assert str(self.folderCloned) == "class not conform"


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

        for setTarget in (self.folderCloned.set_target_from_folder, self.folderCloned.set_target_from_instance):
            self.folderCloned.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderCloned.targetId == 55
            assert self.folderCloned.targetClassUuid == sourceFolder.uuid
            assert self.folderCloned.targetClassName == "CustomFolder"
            assert self.folderCloned.targetClassId == 12
            assert self.folderCloned.targetClassCode == 0x120
            assert self.folderCloned.targetFolderPath == sourceFolder.folderPath
            assert self.folderCloned.targetFolderName == sourceFolder.folderName
            assert self.folderCloned.targetFolderSize == sourceFolder.folderSize
            assert self.folderCloned.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderCloned.targetId == 55
            assert self.folderCloned.targetFolderSize == sourceFolder.folderSize

        self.folderCloned.lock()
        assert self.folderCloned.set_target_from_folder(sourceFolder) == False
        assert self.folderCloned.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderCloned.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderCloned.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderCloned.targetFolderPath == "data/updated"
        assert self.folderCloned.targetFolderName == "updated"
        assert self.folderCloned.targetFolderSize == 88
        assert self.folderCloned.targetFolderFileCount == 8
        assert self.folderCloned.targetId == 43
        assert self.folderCloned.readOnly == True


    def test_not_folder_instance_is_refused(self):
        checksum = self.folderCloned.checksum

        assert self.folderCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.folderCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            event="folder cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderCloned_identity",
            description="instance of folder cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder cloned event_identity",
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
                FolderCloned.__init_from_dict__(instance.to_dict()),
                FolderCloned.__init_from_json__(instance.to_json()),
                FolderCloned.__init_from_bytes__(instance.to_bytes())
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
