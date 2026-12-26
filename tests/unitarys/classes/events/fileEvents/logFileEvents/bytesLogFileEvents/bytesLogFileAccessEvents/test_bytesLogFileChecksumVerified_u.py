"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileChecksumVerified import *

class Test_bytesLogFileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the BytesLogFileChecksumVerified

            attribute:
                bytesLogFileChecksumVerified: class to test

            test list:
                class conformity
                creation

                properties:
                    isValid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isValid_conformity
                        check_attributes_conformity

                    verify methods:
                        verify_instance_checksum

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
        self.bytesLogFileChecksumVerified = BytesLogFileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileAccessEvent",
            event="bytes log file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileChecksumVerified, BytesLogFileChecksumVerified)
        assert isinstance(self.bytesLogFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, ClassEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, Event)
        assert isinstance(self.bytesLogFileChecksumVerified, MainClass)
        assert isinstance(self.bytesLogFileChecksumVerified, Exception)

        assert self.bytesLogFileChecksumVerified.id == 1
        assert self.bytesLogFileChecksumVerified.isValid == False
        assert self.bytesLogFileChecksumVerified.accessorName == "integrity_checker"
        assert self.bytesLogFileChecksumVerified.accessType == "verify"
        assert self.bytesLogFileChecksumVerified.targetFilePath == "data/report.log"
        assert self.bytesLogFileChecksumVerified.targetFileName == "report.log"
        assert self.bytesLogFileChecksumVerified.targetFileSize == 100
        assert self.bytesLogFileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileChecksumVerified.targetId == 42
        assert self.bytesLogFileChecksumVerified.eventType == "bytesLogFileAccessEvent"
        assert self.bytesLogFileChecksumVerified.classType == "BytesLogFileChecksumVerified"
        assert self.bytesLogFileChecksumVerified.className == "BytesLogFileChecksumVerified"
        assert self.bytesLogFileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileAccessEvent"
        assert defaultEvt.event == "bytes log file checksum verified"
        assert defaultEvt.classType == "BytesLogFileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileChecksumVerified.to_dict()
        createdEvent = BytesLogFileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileChecksumVerified.to_json()
        createdEvent = BytesLogFileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileChecksumVerified)
        assert createdEvent.isValid == self.bytesLogFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.bytesLogFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileChecksumVerified.to_bytes()
        createdEvent = BytesLogFileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileChecksumVerified)
        assert createdEvent.isValid == self.bytesLogFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.bytesLogFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.bytesLogFileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.bytesLogFileChecksumVerified.isValid = True
        assert self.bytesLogFileChecksumVerified.isValid == True

        self.bytesLogFileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileChecksumVerified.isValid = False
        self.bytesLogFileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.bytesLogFileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.bytesLogFileChecksumVerified, "_isValid", new="bad"):
            assert self.bytesLogFileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.bytesLogFileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = BytesLogFile(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.bytesLogFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.bytesLogFileChecksumVerified.targetId == 202
        assert self.bytesLogFileChecksumVerified.isValid == True

        assert self.bytesLogFileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.bytesLogFileChecksumVerified.isValid == False

        assert self.bytesLogFileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.bytesLogFileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.bytesLogFileChecksumVerified._readOnly = True
        assert self.bytesLogFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.bytesLogFileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileChecksumVerified.update(updateData) == True
        assert self.bytesLogFileChecksumVerified.id == 99
        assert self.bytesLogFileChecksumVerified.isValid == True
        assert self.bytesLogFileChecksumVerified.accessorName == "security_guard"

        assert self.bytesLogFileChecksumVerified.update(False) == False
        assert self.bytesLogFileChecksumVerified.update({"unknownOnly": 123}) == False

        self.bytesLogFileChecksumVerified._readOnly = True
        assert self.bytesLogFileChecksumVerified.update(updateData) == False
        self.bytesLogFileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileChecksumVerified, 'check_conformity', return_value=False):
            assert self.bytesLogFileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.bytesLogFileChecksumVerified.from_dict(data) == True
        assert self.bytesLogFileChecksumVerified.isValid == True

        assert self.bytesLogFileChecksumVerified.from_dict(False) == False
        assert self.bytesLogFileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.bytesLogFileChecksumVerified._readOnly = True
        assert self.bytesLogFileChecksumVerified.from_dict(data) == False
        self.bytesLogFileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.bytesLogFileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileChecksumVerified) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesLogFileChecksumVerified.set_target_from_file, self.bytesLogFileChecksumVerified.set_target_from_instance):
            self.bytesLogFileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileChecksumVerified.targetId == 55
            assert self.bytesLogFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileChecksumVerified.targetClassName == "CustomFile"
            assert self.bytesLogFileChecksumVerified.targetClassId == 12
            assert self.bytesLogFileChecksumVerified.targetClassCode == 0x120
            assert self.bytesLogFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.bytesLogFileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileChecksumVerified.targetId == 55
            assert self.bytesLogFileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.bytesLogFileChecksumVerified.lock()
        assert self.bytesLogFileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileChecksumVerified.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesLogFileChecksumVerified.targetFilePath == "data/updated.log"
        assert self.bytesLogFileChecksumVerified.targetFileName == "updated.log"
        assert self.bytesLogFileChecksumVerified.targetFileSize == 88
        assert self.bytesLogFileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileChecksumVerified.targetId == 43
        assert self.bytesLogFileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesLogFileChecksumVerified.checksum

        assert self.bytesLogFileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.bytesLogFileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            event="bytes log file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of bytes log file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file checksum verified event_identity",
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
                BytesLogFileChecksumVerified.__init_from_dict__(instance.to_dict()),
                BytesLogFileChecksumVerified.__init_from_json__(instance.to_json()),
                BytesLogFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileChecksumVerified, FileEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.bytesLogFileChecksumVerified, BytesFileEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, BytesFileAccessEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, BytesFileChecksumVerified)
        assert isinstance(self.bytesLogFileChecksumVerified, LogFileEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, LogFileAccessEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, LogFileChecksumVerified)
        assert isinstance(self.bytesLogFileChecksumVerified, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileChecksumVerified, BytesLogFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileChecksumVerified.set_target_from_file, self.bytesLogFileChecksumVerified.set_target_from_instance):
            self.bytesLogFileChecksumVerified.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileChecksumVerified.targetBytesIsAnalyzed == True
            assert self.bytesLogFileChecksumVerified.targetBytesFormat == "png"
            assert self.bytesLogFileChecksumVerified.targetBytesIsBinary == True

            checksum = self.bytesLogFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileChecksumVerified.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileChecksumVerified()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileChecksumVerified, attrName, newValue)
            assert getattr(self.bytesLogFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileChecksumVerified, attrName, badValue)

            assert getattr(self.bytesLogFileChecksumVerified, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileChecksumVerified, attrName)
            assert getattr(self.bytesLogFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileChecksumVerified.check_attributes_conformity() == False
            assert self.bytesLogFileChecksumVerified.to_dict() == {}
            assert str(self.bytesLogFileChecksumVerified) == "class not conform"

            setattr(self.bytesLogFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.bytesLogFileChecksumVerified.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileChecksumVerified.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileChecksumVerified.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileChecksumVerified
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.bytesLogFileChecksumVerified.set_target_from_file, self.bytesLogFileChecksumVerified.set_target_from_instance):
            self.bytesLogFileChecksumVerified.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileChecksumVerified.targetLogIsValid == True
            assert self.bytesLogFileChecksumVerified.targetLogEntryCount == 2
            assert self.bytesLogFileChecksumVerified.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileChecksumVerified.targetLogIsValid == False
            assert self.bytesLogFileChecksumVerified.targetLogEntryCount == 2
            assert self.bytesLogFileChecksumVerified.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileChecksumVerified.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileChecksumVerified()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileChecksumVerified(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileChecksumVerified, attrName, newValue)
            assert getattr(self.bytesLogFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileChecksumVerified, attrName, badValue)

            assert getattr(self.bytesLogFileChecksumVerified, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileChecksumVerified, attrName)
            assert getattr(self.bytesLogFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileChecksumVerified.check_attributes_conformity() == False
            assert self.bytesLogFileChecksumVerified.to_dict() == {}
            assert str(self.bytesLogFileChecksumVerified) == "class not conform"

            setattr(self.bytesLogFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.bytesLogFileChecksumVerified.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileChecksumVerified.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileChecksumVerified.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileChecksumVerified
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileChecksumVerified.to_dict()
        checksum = self.bytesLogFileChecksumVerified.checksum

        assert self.bytesLogFileChecksumVerified.update("not_a_dict") == False
        assert self.bytesLogFileChecksumVerified.update({"unknownKey": 1}) == False
        assert self.bytesLogFileChecksumVerified.from_dict("not_a_dict") == False
        assert self.bytesLogFileChecksumVerified.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileChecksumVerified.checksum == checksum

        with mock.patch.object(BytesFileChecksumVerified, "to_dict", return_value=False):
            assert self.bytesLogFileChecksumVerified.to_dict() == {}
        with mock.patch.object(BytesFileChecksumVerified, "from_dict", return_value=False):
            assert self.bytesLogFileChecksumVerified.from_dict(data) == False
        with mock.patch.object(BytesFileChecksumVerified, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileChecksumVerified.check_attributes_conformity() == False

        self.bytesLogFileChecksumVerified.lock()
        assert self.bytesLogFileChecksumVerified.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileChecksumVerified.from_dict(data) == False