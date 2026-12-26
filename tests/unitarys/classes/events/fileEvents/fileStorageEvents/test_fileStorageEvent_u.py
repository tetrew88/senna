"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileStorageEvents.fileStorageEvent import *

class Test_fileStorageEvent_u(unittest.TestCase):
    """
        testing class of the FileStorageEvent

            attribute:
                fileStorageEvent: class to test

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

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileStorageEvent = FileStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileStorageEvent",
            event="file storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileStorageEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileStorageEvent, FileStorageEvent)
        assert isinstance(self.fileStorageEvent, ClassStorageEvent)
        assert isinstance(self.fileStorageEvent, FileEvent)
        assert isinstance(self.fileStorageEvent, ClassEvent)
        assert isinstance(self.fileStorageEvent, Event)
        assert isinstance(self.fileStorageEvent, MainClass)
        assert isinstance(self.fileStorageEvent, Exception)

        assert self.fileStorageEvent.id == 1
        assert self.fileStorageEvent.storageName == "memory_registry"
        assert self.fileStorageEvent.storageAction == "register"
        assert self.fileStorageEvent.targetFilePath == "data/report.txt"
        assert self.fileStorageEvent.targetFileName == "report.txt"
        assert self.fileStorageEvent.targetFileSize == 100
        assert self.fileStorageEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileStorageEvent.targetId == 42
        assert self.fileStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileStorageEvent.eventType == "fileStorageEvent"
        assert self.fileStorageEvent.classType == "FileStorageEvent"
        assert self.fileStorageEvent.className == "FileStorageEvent"
        assert self.fileStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FileStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "fileStorageEvent"
        assert defaultEvent.event == "file storage event"
        assert defaultEvent.classType == "FileStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FileStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(FileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FileStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            FileStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            FileStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileStorageEvent.to_dict()
        createdEvent = FileStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileStorageEvent.to_json()
        createdEvent = FileStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == self.fileStorageEvent.storageName
        assert createdEvent.storageAction == self.fileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileStorageEvent.to_bytes()
        createdEvent = FileStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == self.fileStorageEvent.storageName
        assert createdEvent.storageAction == self.fileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.fileStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.fileStorageEvent.storageName = "sqlite_db"
        assert self.fileStorageEvent.storageName == "sqlite_db"

        self.fileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileStorageEvent.storageName = "blocked"
        self.fileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.fileStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.fileStorageEvent.storageAction = "save"
        assert self.fileStorageEvent.storageAction == "save"

        self.fileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileStorageEvent.storageAction = "blocked"
        self.fileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.fileStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.fileStorageEvent, "_storageName", new=123):
            assert self.fileStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.fileStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.fileStorageEvent, "_storageAction", new=123):
            assert self.fileStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileStorageEvent.check_attributes_conformity() == False

        with patch.object(self.fileStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.fileStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileStorageEvent.update(updateData) == True
        assert self.fileStorageEvent.id == 99
        assert self.fileStorageEvent.storageName == "redis_cache"
        assert self.fileStorageEvent.storageAction == "load"
        assert self.fileStorageEvent.targetId == 88

        assert self.fileStorageEvent.update(False) == False
        assert self.fileStorageEvent.update({"unknownOnly": 123}) == False

        self.fileStorageEvent._readOnly = True
        assert self.fileStorageEvent.update(updateData) == False
        self.fileStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.fileStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileStorageEvent, 'check_conformity', return_value=False):
            assert self.fileStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.fileStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.fileStorageEvent.from_dict(data) == True
        assert self.fileStorageEvent.storageName == "file_store"
        assert self.fileStorageEvent.storageAction == "save"

        assert self.fileStorageEvent.from_dict(False) == False
        assert self.fileStorageEvent.from_dict({"bad": "dict"}) == False

        self.fileStorageEvent._readOnly = True
        assert self.fileStorageEvent.from_dict(data) == False
        self.fileStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.fileStorageEvent, 'check_conformity', return_value=False):
            assert str(self.fileStorageEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileStorageEvent.set_target_from_file, self.fileStorageEvent.set_target_from_instance):
            self.fileStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileStorageEvent.targetId == 55
            assert self.fileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.fileStorageEvent.targetClassName == "CustomFile"
            assert self.fileStorageEvent.targetClassId == 12
            assert self.fileStorageEvent.targetClassCode == 0x120
            assert self.fileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.fileStorageEvent.targetFileName == sourceFile.fileName
            assert self.fileStorageEvent.targetFileSize == sourceFile.fileSize
            assert self.fileStorageEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileStorageEvent.targetId == 55
            assert self.fileStorageEvent.targetFileSize == sourceFile.fileSize

        self.fileStorageEvent.lock()
        assert self.fileStorageEvent.set_target_from_file(sourceFile) == False
        assert self.fileStorageEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileStorageEvent.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileStorageEvent.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileStorageEvent.targetFilePath == "data/updated.txt"
        assert self.fileStorageEvent.targetFileName == "updated.txt"
        assert self.fileStorageEvent.targetFileSize == 88
        assert self.fileStorageEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileStorageEvent.targetId == 43
        assert self.fileStorageEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileStorageEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileStorageEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileStorageEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            FileStorageEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileStorageEvent, attrName, new=badValue):
                assert self.fileStorageEvent.check_attributes_conformity() == False
                assert self.fileStorageEvent.to_dict() == {}
                assert str(self.fileStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileStorageEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileStorageEvent)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileStorageEvent(
            storageName="_identity",
            storageAction="_identity",
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileStorageEvent_identity",
            event="file storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStorageEvent_identity",
            description="instance of file storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file storage event_identity",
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
                FileStorageEvent.__init_from_dict__(instance.to_dict()),
                FileStorageEvent.__init_from_json__(instance.to_json()),
                FileStorageEvent.__init_from_bytes__(instance.to_bytes())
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
