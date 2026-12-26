"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileChecksumComputed import *

class Test_fileChecksumComputed_u(unittest.TestCase):
    """
        testing class of the FileChecksumComputed

            attribute:
                fileChecksumComputed: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileChecksumComputed = FileChecksumComputed(
            id=1,
            accessorName="debug_console",
            accessType="checksum",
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
            eventType="fileAccessEvent",
            event="file checksum computed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileChecksumComputed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileChecksumComputed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumComputedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileChecksumComputed, FileChecksumComputed)
        assert isinstance(self.fileChecksumComputed, FileAccessEvent)
        assert isinstance(self.fileChecksumComputed, ClassAccessEvent)
        assert isinstance(self.fileChecksumComputed, FileEvent)
        assert isinstance(self.fileChecksumComputed, ClassEvent)
        assert isinstance(self.fileChecksumComputed, Event)
        assert isinstance(self.fileChecksumComputed, MainClass)
        assert isinstance(self.fileChecksumComputed, Exception)

        assert self.fileChecksumComputed.id == 1
        assert self.fileChecksumComputed.accessorName == "debug_console"
        assert self.fileChecksumComputed.accessType == "checksum"
        assert self.fileChecksumComputed.targetFilePath == "data/report.txt"
        assert self.fileChecksumComputed.targetFileName == "report.txt"
        assert self.fileChecksumComputed.targetFileSize == 100
        assert self.fileChecksumComputed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileChecksumComputed.targetId == 42
        assert self.fileChecksumComputed.targetClassUuid == "test-target-uuid-1234"
        assert self.fileChecksumComputed.eventType == "fileAccessEvent"
        assert self.fileChecksumComputed.event == "file checksum computed"
        assert self.fileChecksumComputed.classType == "FileChecksumComputed"
        assert self.fileChecksumComputed.className == "FileChecksumComputed"
        assert self.fileChecksumComputed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileChecksumComputed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "checksum"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileAccessEvent"
        assert defaultEvt.event == "file checksum computed"
        assert defaultEvt.classType == "FileChecksumComputed"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileChecksumComputed):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileChecksumComputed(accessorName=123)
        with self.assertRaises(TypeError):
            FileChecksumComputed(accessType=123)
        with self.assertRaises(TypeError):
            FileChecksumComputed(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileChecksumComputed.to_dict()
        createdEvent = FileChecksumComputed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileChecksumComputed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileChecksumComputed.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileChecksumComputed.to_json()
        createdEvent = FileChecksumComputed.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileChecksumComputed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileChecksumComputed.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileChecksumComputed.to_bytes()
        createdEvent = FileChecksumComputed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileChecksumComputed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileChecksumComputed.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileChecksumComputed.set_target_from_file, self.fileChecksumComputed.set_target_from_instance):
            self.fileChecksumComputed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileChecksumComputed.targetId == 55
            assert self.fileChecksumComputed.targetClassUuid == sourceFile.uuid
            assert self.fileChecksumComputed.targetClassName == "CustomFile"
            assert self.fileChecksumComputed.targetClassId == 12
            assert self.fileChecksumComputed.targetClassCode == 0x120
            assert self.fileChecksumComputed.targetFilePath == sourceFile.filePath
            assert self.fileChecksumComputed.targetFileName == sourceFile.fileName
            assert self.fileChecksumComputed.targetFileSize == sourceFile.fileSize
            assert self.fileChecksumComputed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileChecksumComputed.targetId == 55
            assert self.fileChecksumComputed.targetFileSize == sourceFile.fileSize

        self.fileChecksumComputed.lock()
        assert self.fileChecksumComputed.set_target_from_file(sourceFile) == False
        assert self.fileChecksumComputed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileChecksumComputed.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileChecksumComputed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileChecksumComputed.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileChecksumComputed.targetFilePath == "data/updated.txt"
        assert self.fileChecksumComputed.targetFileName == "updated.txt"
        assert self.fileChecksumComputed.targetFileSize == 88
        assert self.fileChecksumComputed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileChecksumComputed.targetId == 43
        assert self.fileChecksumComputed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileChecksumComputed(
            accessorName="_identity",
            accessType="checksum_identity",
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
            eventType="fileAccessEvent_identity",
            event="file checksum computed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumComputed_identity",
            description="instance of file checksum computed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumComputed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file checksum computed event_identity",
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
                FileChecksumComputed.__init_from_dict__(instance.to_dict()),
                FileChecksumComputed.__init_from_json__(instance.to_json()),
                FileChecksumComputed.__init_from_bytes__(instance.to_bytes())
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
