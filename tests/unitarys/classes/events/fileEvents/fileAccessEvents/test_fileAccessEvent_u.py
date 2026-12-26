"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileAccessEvents.fileAccessEvent import *

class Test_fileAccessEvent_u(unittest.TestCase):
    """
        testing class of the FileAccessEvent

            attribute:
                fileAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
        self.fileAccessEvent = FileAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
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
            event="file access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileAccessEvent, FileAccessEvent)
        assert isinstance(self.fileAccessEvent, ClassAccessEvent)
        assert isinstance(self.fileAccessEvent, FileEvent)
        assert isinstance(self.fileAccessEvent, ClassEvent)
        assert isinstance(self.fileAccessEvent, Event)
        assert isinstance(self.fileAccessEvent, MainClass)
        assert isinstance(self.fileAccessEvent, Exception)

        assert self.fileAccessEvent.id == 1
        assert self.fileAccessEvent.accessorName == "audit_service"
        assert self.fileAccessEvent.accessType == "inspect"
        assert self.fileAccessEvent.targetFilePath == "data/report.txt"
        assert self.fileAccessEvent.targetFileName == "report.txt"
        assert self.fileAccessEvent.targetFileSize == 100
        assert self.fileAccessEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileAccessEvent.targetId == 42
        assert self.fileAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileAccessEvent.eventType == "fileAccessEvent"
        assert self.fileAccessEvent.classType == "FileAccessEvent"
        assert self.fileAccessEvent.className == "FileAccessEvent"
        assert self.fileAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FileAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "fileAccessEvent"
        assert defaultEvent.event == "file access event"
        assert defaultEvent.classType == "FileAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FileAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(FileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FileAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            FileAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            FileAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileAccessEvent.to_dict()
        createdEvent = FileAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileAccessEvent.to_json()
        createdEvent = FileAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == self.fileAccessEvent.accessorName
        assert createdEvent.accessType == self.fileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileAccessEvent.to_bytes()
        createdEvent = FileAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == self.fileAccessEvent.accessorName
        assert createdEvent.accessType == self.fileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.fileAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.fileAccessEvent.accessorName = "monitor_node"
        assert self.fileAccessEvent.accessorName == "monitor_node"

        self.fileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileAccessEvent.accessorName = "blocked"
        self.fileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.fileAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.fileAccessEvent.accessType = "verify"
        assert self.fileAccessEvent.accessType == "verify"

        self.fileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileAccessEvent.accessType = "blocked"
        self.fileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.fileAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.fileAccessEvent, "_accessorName", new=123):
            assert self.fileAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.fileAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.fileAccessEvent, "_accessType", new=123):
            assert self.fileAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileAccessEvent.check_attributes_conformity() == False

        with patch.object(self.fileAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.fileAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileAccessEvent.update(updateData) == True
        assert self.fileAccessEvent.id == 99
        assert self.fileAccessEvent.accessorName == "security_daemon"
        assert self.fileAccessEvent.accessType == "verify"
        assert self.fileAccessEvent.targetId == 88

        assert self.fileAccessEvent.update(False) == False
        assert self.fileAccessEvent.update({"unknownOnly": 123}) == False

        self.fileAccessEvent._readOnly = True
        assert self.fileAccessEvent.update(updateData) == False
        self.fileAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.fileAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileAccessEvent, 'check_conformity', return_value=False):
            assert self.fileAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.fileAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.fileAccessEvent.from_dict(data) == True
        assert self.fileAccessEvent.accessorName == "cli_inspector"
        assert self.fileAccessEvent.accessType == "read"

        assert self.fileAccessEvent.from_dict(False) == False
        assert self.fileAccessEvent.from_dict({"bad": "dict"}) == False

        self.fileAccessEvent._readOnly = True
        assert self.fileAccessEvent.from_dict(data) == False
        self.fileAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.fileAccessEvent, 'check_conformity', return_value=False):
            assert str(self.fileAccessEvent) == "class not conform"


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

        for setTarget in (self.fileAccessEvent.set_target_from_file, self.fileAccessEvent.set_target_from_instance):
            self.fileAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileAccessEvent.targetId == 55
            assert self.fileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.fileAccessEvent.targetClassName == "CustomFile"
            assert self.fileAccessEvent.targetClassId == 12
            assert self.fileAccessEvent.targetClassCode == 0x120
            assert self.fileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.fileAccessEvent.targetFileName == sourceFile.fileName
            assert self.fileAccessEvent.targetFileSize == sourceFile.fileSize
            assert self.fileAccessEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileAccessEvent.targetId == 55
            assert self.fileAccessEvent.targetFileSize == sourceFile.fileSize

        self.fileAccessEvent.lock()
        assert self.fileAccessEvent.set_target_from_file(sourceFile) == False
        assert self.fileAccessEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileAccessEvent.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileAccessEvent.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileAccessEvent.targetFilePath == "data/updated.txt"
        assert self.fileAccessEvent.targetFileName == "updated.txt"
        assert self.fileAccessEvent.targetFileSize == 88
        assert self.fileAccessEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileAccessEvent.targetId == 43
        assert self.fileAccessEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileAccessEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileAccessEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileAccessEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            FileAccessEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileAccessEvent, attrName, new=badValue):
                assert self.fileAccessEvent.check_attributes_conformity() == False
                assert self.fileAccessEvent.to_dict() == {}
                assert str(self.fileAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileAccessEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileAccessEvent)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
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
            event="file access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAccessEvent_identity",
            description="instance of file access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file access event_identity",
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
                FileAccessEvent.__init_from_dict__(instance.to_dict()),
                FileAccessEvent.__init_from_json__(instance.to_json()),
                FileAccessEvent.__init_from_bytes__(instance.to_bytes())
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
