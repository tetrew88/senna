"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileManipulationEvent import *

class Test_fileManipulationEvent_u(unittest.TestCase):
    """
        testing class of the FileManipulationEvent

            attribute:
                fileManipulationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    destinationPath

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_destinationPath_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileManipulationEvent = FileManipulationEvent(
            id=1,
            targetFilePath="data/report.txt",
            fileAction="move",
            destinationPath="data/archive/report.txt",
            targetFileSize=100,
            targetFileName="report.txt",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileManipulationEvent",
            event="file manipulation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileManipulationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileManipulationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileManipulationEvent, FileManipulationEvent)
        assert isinstance(self.fileManipulationEvent, FileOperationEvent)
        assert isinstance(self.fileManipulationEvent, FileEvent)
        assert isinstance(self.fileManipulationEvent, ClassEvent)
        assert isinstance(self.fileManipulationEvent, Event)
        assert isinstance(self.fileManipulationEvent, MainClass)
        assert isinstance(self.fileManipulationEvent, Exception)

        assert self.fileManipulationEvent.id == 1
        assert self.fileManipulationEvent.targetFilePath == "data/report.txt"
        assert self.fileManipulationEvent.fileAction == "move"
        assert self.fileManipulationEvent.destinationPath == "data/archive/report.txt"
        assert self.fileManipulationEvent.targetFileSize == 100
        assert self.fileManipulationEvent.targetFileName == "report.txt"
        assert self.fileManipulationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileManipulationEvent.targetId == 42
        assert self.fileManipulationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileManipulationEvent.eventType == "fileManipulationEvent"
        assert self.fileManipulationEvent.event == "file manipulation event"
        assert self.fileManipulationEvent.classType == "FileManipulationEvent"
        assert self.fileManipulationEvent.className == "FileManipulationEvent"
        assert self.fileManipulationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileManipulationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileManipulationEvent"
        assert defaultEvt.event == "file manipulation event"
        assert defaultEvt.classType == "FileManipulationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileManipulationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileManipulationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            FileManipulationEvent(destinationPath=123)
        with self.assertRaises(TypeError):
            FileManipulationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileManipulationEvent.to_dict()
        createdEvent = FileManipulationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.txt"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileManipulationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileManipulationEvent.__init_from_dict__({"targetFilePath": "data/report.txt"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileManipulationEvent.to_json()
        createdEvent = FileManipulationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.txt"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileManipulationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileManipulationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.txt"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileManipulationEvent.to_bytes()
        createdEvent = FileManipulationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.txt"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.txt"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileManipulationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileManipulationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.txt"}).encode(BYTES_ENCODING))


    ###properties###
    def test_destinationPath(self):
        assert self.fileManipulationEvent.destinationPath == "data/archive/report.txt"

    def test_destinationPath_setter(self):
        self.fileManipulationEvent.destinationPath = "updated"
        assert self.fileManipulationEvent.destinationPath == "updated"

        self.fileManipulationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileManipulationEvent.destinationPath = "blocked"
        self.fileManipulationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileManipulationEvent.destinationPath = 123

    ###methods###
    """check methods"""
    def test_check_destinationPath_conformity(self):
        assert self.fileManipulationEvent.check_destinationPath_conformity() == True
        with mock.patch.object(self.fileManipulationEvent, "_destinationPath", new=123):
            assert self.fileManipulationEvent.check_destinationPath_conformity() == False
            assert self.fileManipulationEvent.check_attributes_conformity() == False
            assert self.fileManipulationEvent.to_dict() == {}
            assert str(self.fileManipulationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.fileManipulationEvent.check_attributes_conformity() == True

        with patch.object(FileOperationEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileManipulationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "destinationPath": "updated_destinationPath",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileManipulationEvent.update(updateData) == True
        assert self.fileManipulationEvent.id == 99
        assert self.fileManipulationEvent.destinationPath == "updated_destinationPath"
        assert self.fileManipulationEvent.targetId == 88

        assert self.fileManipulationEvent.update(False) == False
        assert self.fileManipulationEvent.update({"unknownOnly": 123}) == False

        self.fileManipulationEvent._readOnly = True
        assert self.fileManipulationEvent.update(updateData) == False
        self.fileManipulationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileManipulationEvent.to_dict()
        assert data["destinationPath"] == "data/archive/report.txt"
        assert "checksum" in data
        assert "checksum" not in self.fileManipulationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.fileManipulationEvent.to_dict()
        data["destinationPath"] = "loaded_destinationPath"
        assert self.fileManipulationEvent.from_dict(data) == True
        assert self.fileManipulationEvent.destinationPath == "loaded_destinationPath"

        assert self.fileManipulationEvent.from_dict(False) == False
        assert self.fileManipulationEvent.from_dict({"bad": "dict"}) == False

        self.fileManipulationEvent._readOnly = True
        assert self.fileManipulationEvent.from_dict(data) == False
        self.fileManipulationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileManipulationEvent)
        assert "id: 1" in strOutput
        assert "destinationPath: data/archive/report.txt" in strOutput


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

        for setTarget in (self.fileManipulationEvent.set_target_from_file, self.fileManipulationEvent.set_target_from_instance):
            self.fileManipulationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileManipulationEvent.targetId == 55
            assert self.fileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.fileManipulationEvent.targetClassName == "CustomFile"
            assert self.fileManipulationEvent.targetClassId == 12
            assert self.fileManipulationEvent.targetClassCode == 0x120
            assert self.fileManipulationEvent.targetFileSize == sourceFile.fileSize
            assert self.fileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.fileManipulationEvent.targetFileName == sourceFile.fileName
            assert self.fileManipulationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.fileManipulationEvent.lock()
        assert self.fileManipulationEvent.set_target_from_file(sourceFile) == False
        assert self.fileManipulationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileManipulationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileManipulationEvent.update({
            "targetFileSize": 88,
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileManipulationEvent.targetFileSize == 88
        assert self.fileManipulationEvent.targetFilePath == "data/updated.txt"
        assert self.fileManipulationEvent.targetFileName == "updated.txt"
        assert self.fileManipulationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileManipulationEvent.targetId == 43
        assert self.fileManipulationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileManipulationEvent(
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="file manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileManipulationEvent_identity",
            description="instance of file manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file manipulation event_identity",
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
                FileManipulationEvent.__init_from_dict__(instance.to_dict()),
                FileManipulationEvent.__init_from_json__(instance.to_json()),
                FileManipulationEvent.__init_from_bytes__(instance.to_bytes())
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
