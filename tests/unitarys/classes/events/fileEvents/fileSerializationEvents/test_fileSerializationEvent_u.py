"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileSerializationEvent import *

class Test_fileSerializationEvent_u(unittest.TestCase):
    """
        testing class of the FileSerializationEvent

            attribute:
                fileSerializationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    serializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_serializationFormat_conformity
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
        self.fileSerializationEvent = FileSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="fileSerializationEvent",
            event="file serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileSerializationEvent, FileSerializationEvent)
        assert isinstance(self.fileSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.fileSerializationEvent, FileEvent)
        assert isinstance(self.fileSerializationEvent, ClassEvent)
        assert isinstance(self.fileSerializationEvent, Event)
        assert isinstance(self.fileSerializationEvent, MainClass)
        assert isinstance(self.fileSerializationEvent, Exception)

        assert self.fileSerializationEvent.id == 1
        assert self.fileSerializationEvent.serializationFormat == "json"
        assert self.fileSerializationEvent.targetFilePath == "data/report.txt"
        assert self.fileSerializationEvent.targetFileName == "report.txt"
        assert self.fileSerializationEvent.targetFileSize == 100
        assert self.fileSerializationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileSerializationEvent.targetId == 42
        assert self.fileSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileSerializationEvent.eventType == "fileSerializationEvent"
        assert self.fileSerializationEvent.classType == "FileSerializationEvent"
        assert self.fileSerializationEvent.className == "FileSerializationEvent"
        assert self.fileSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FileSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "fileSerializationEvent"
        assert defaultEvent.event == "file serialization event"
        assert defaultEvent.classType == "FileSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FileSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(FileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FileSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            FileSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileSerializationEvent.to_dict()
        createdEvent = FileSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileSerializationEvent.to_json()
        createdEvent = FileSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.serializationFormat == self.fileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileSerializationEvent.to_bytes()
        createdEvent = FileSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.serializationFormat == self.fileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.fileSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.fileSerializationEvent.serializationFormat = "bytes"
        assert self.fileSerializationEvent.serializationFormat == "bytes"

        self.fileSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileSerializationEvent.serializationFormat = "dict"
        self.fileSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.fileSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.fileSerializationEvent, "_serializationFormat", new=123):
            assert self.fileSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.fileSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.fileSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileSerializationEvent.update(updateData) == True
        assert self.fileSerializationEvent.id == 99
        assert self.fileSerializationEvent.serializationFormat == "bytes"
        assert self.fileSerializationEvent.targetId == 88

        assert self.fileSerializationEvent.update(False) == False
        assert self.fileSerializationEvent.update({"unknownOnly": 123}) == False

        self.fileSerializationEvent._readOnly = True
        assert self.fileSerializationEvent.update(updateData) == False
        self.fileSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.fileSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.fileSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileSerializationEvent, 'check_conformity', return_value=False):
            assert self.fileSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.fileSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.fileSerializationEvent.from_dict(data) == True
        assert self.fileSerializationEvent.serializationFormat == "dict"
        assert self.fileSerializationEvent.targetId == 77

        assert self.fileSerializationEvent.from_dict(False) == False
        assert self.fileSerializationEvent.from_dict({"bad": "dict"}) == False

        self.fileSerializationEvent._readOnly = True
        assert self.fileSerializationEvent.from_dict(data) == False
        self.fileSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.fileSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.fileSerializationEvent) == "class not conform"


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

        for setTarget in (self.fileSerializationEvent.set_target_from_file, self.fileSerializationEvent.set_target_from_instance):
            self.fileSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileSerializationEvent.targetId == 55
            assert self.fileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.fileSerializationEvent.targetClassName == "CustomFile"
            assert self.fileSerializationEvent.targetClassId == 12
            assert self.fileSerializationEvent.targetClassCode == 0x120
            assert self.fileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.fileSerializationEvent.targetFileName == sourceFile.fileName
            assert self.fileSerializationEvent.targetFileSize == sourceFile.fileSize
            assert self.fileSerializationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileSerializationEvent.targetId == 55
            assert self.fileSerializationEvent.targetFileSize == sourceFile.fileSize

        self.fileSerializationEvent.lock()
        assert self.fileSerializationEvent.set_target_from_file(sourceFile) == False
        assert self.fileSerializationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileSerializationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileSerializationEvent.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileSerializationEvent.targetFilePath == "data/updated.txt"
        assert self.fileSerializationEvent.targetFileName == "updated.txt"
        assert self.fileSerializationEvent.targetFileSize == 88
        assert self.fileSerializationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileSerializationEvent.targetId == 43
        assert self.fileSerializationEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileSerializationEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileSerializationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileSerializationEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            FileSerializationEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileSerializationEvent, attrName, new=badValue):
                assert self.fileSerializationEvent.check_attributes_conformity() == False
                assert self.fileSerializationEvent.to_dict() == {}
                assert str(self.fileSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileSerializationEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileSerializationEvent)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileSerializationEvent(
            serializationFormat="json_identity",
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
            eventType="fileSerializationEvent_identity",
            event="file serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerializationEvent_identity",
            description="instance of file serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file serialization event_identity",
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
                FileSerializationEvent.__init_from_dict__(instance.to_dict()),
                FileSerializationEvent.__init_from_json__(instance.to_json()),
                FileSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
