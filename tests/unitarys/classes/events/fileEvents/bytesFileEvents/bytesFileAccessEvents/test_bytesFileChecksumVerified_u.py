"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileChecksumVerified import *

class Test_bytesFileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the BytesFileChecksumVerified

            attribute:
                bytesFileChecksumVerified: class to test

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
        self.bytesFileChecksumVerified = BytesFileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileAccessEvent",
            event="bytes file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileChecksumVerified",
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
        assert isinstance(self.bytesFileChecksumVerified, BytesFileChecksumVerified)
        assert isinstance(self.bytesFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.bytesFileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.bytesFileChecksumVerified, BytesFileEvent)
        assert isinstance(self.bytesFileChecksumVerified, ClassEvent)
        assert isinstance(self.bytesFileChecksumVerified, Event)
        assert isinstance(self.bytesFileChecksumVerified, MainClass)
        assert isinstance(self.bytesFileChecksumVerified, Exception)

        assert self.bytesFileChecksumVerified.id == 1
        assert self.bytesFileChecksumVerified.isValid == False
        assert self.bytesFileChecksumVerified.accessorName == "integrity_checker"
        assert self.bytesFileChecksumVerified.accessType == "verify"
        assert self.bytesFileChecksumVerified.targetFilePath == "data/report.bin"
        assert self.bytesFileChecksumVerified.targetFileName == "report.bin"
        assert self.bytesFileChecksumVerified.targetFileSize == 100
        assert self.bytesFileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileChecksumVerified.targetId == 42
        assert self.bytesFileChecksumVerified.eventType == "bytesFileAccessEvent"
        assert self.bytesFileChecksumVerified.classType == "BytesFileChecksumVerified"
        assert self.bytesFileChecksumVerified.className == "BytesFileChecksumVerified"
        assert self.bytesFileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileAccessEvent"
        assert defaultEvt.event == "bytes file checksum verified"
        assert defaultEvt.classType == "BytesFileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            BytesFileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            BytesFileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileChecksumVerified.to_dict()
        createdEvent = BytesFileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileChecksumVerified.to_json()
        createdEvent = BytesFileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileChecksumVerified)
        assert createdEvent.isValid == self.bytesFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.bytesFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileChecksumVerified.to_bytes()
        createdEvent = BytesFileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileChecksumVerified)
        assert createdEvent.isValid == self.bytesFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.bytesFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.bytesFileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.bytesFileChecksumVerified.isValid = True
        assert self.bytesFileChecksumVerified.isValid == True

        self.bytesFileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileChecksumVerified.isValid = False
        self.bytesFileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.bytesFileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.bytesFileChecksumVerified, "_isValid", new="bad"):
            assert self.bytesFileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.bytesFileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.bytesFileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = BytesFile(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.bytesFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.bytesFileChecksumVerified.targetId == 202
        assert self.bytesFileChecksumVerified.isValid == True

        assert self.bytesFileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.bytesFileChecksumVerified.isValid == False

        assert self.bytesFileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.bytesFileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.bytesFileChecksumVerified._readOnly = True
        assert self.bytesFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.bytesFileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.bytesFileChecksumVerified.update(updateData) == True
        assert self.bytesFileChecksumVerified.id == 99
        assert self.bytesFileChecksumVerified.isValid == True
        assert self.bytesFileChecksumVerified.accessorName == "security_guard"

        assert self.bytesFileChecksumVerified.update(False) == False
        assert self.bytesFileChecksumVerified.update({"unknownOnly": 123}) == False

        self.bytesFileChecksumVerified._readOnly = True
        assert self.bytesFileChecksumVerified.update(updateData) == False
        self.bytesFileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.bytesFileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileChecksumVerified, 'check_conformity', return_value=False):
            assert self.bytesFileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.bytesFileChecksumVerified.from_dict(data) == True
        assert self.bytesFileChecksumVerified.isValid == True

        assert self.bytesFileChecksumVerified.from_dict(False) == False
        assert self.bytesFileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.bytesFileChecksumVerified._readOnly = True
        assert self.bytesFileChecksumVerified.from_dict(data) == False
        self.bytesFileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.bytesFileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.bytesFileChecksumVerified) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileChecksumVerified.set_target_from_file, self.bytesFileChecksumVerified.set_target_from_instance):
            self.bytesFileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileChecksumVerified.targetId == 55
            assert self.bytesFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.bytesFileChecksumVerified.targetClassName == "CustomFile"
            assert self.bytesFileChecksumVerified.targetClassId == 12
            assert self.bytesFileChecksumVerified.targetClassCode == 0x120
            assert self.bytesFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.bytesFileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.bytesFileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.bytesFileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileChecksumVerified.targetId == 55
            assert self.bytesFileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.bytesFileChecksumVerified.lock()
        assert self.bytesFileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.bytesFileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileChecksumVerified.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileChecksumVerified.targetFilePath == "data/updated.bin"
        assert self.bytesFileChecksumVerified.targetFileName == "updated.bin"
        assert self.bytesFileChecksumVerified.targetFileSize == 88
        assert self.bytesFileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileChecksumVerified.targetId == 43
        assert self.bytesFileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesFileChecksumVerified.checksum

        assert self.bytesFileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.bytesFileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of bytes file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file checksum verified event_identity",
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
                BytesFileChecksumVerified.__init_from_dict__(instance.to_dict()),
                BytesFileChecksumVerified.__init_from_json__(instance.to_json()),
                BytesFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileChecksumVerified, FileEvent)
        assert isinstance(self.bytesFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.bytesFileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.bytesFileChecksumVerified, BytesFileEvent)
        assert isinstance(self.bytesFileChecksumVerified, BytesFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileChecksumVerified.set_target_from_file, self.bytesFileChecksumVerified.set_target_from_instance):
            self.bytesFileChecksumVerified.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.bytesFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.bytesFileChecksumVerified.targetBytesIsAnalyzed == True
            assert self.bytesFileChecksumVerified.targetBytesFormat == "png"
            assert self.bytesFileChecksumVerified.targetBytesIsBinary == True

            checksum = self.bytesFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileChecksumVerified.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileChecksumVerified()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileChecksumVerified(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileChecksumVerified(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileChecksumVerified(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileChecksumVerified, attrName, newValue)
            assert getattr(self.bytesFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileChecksumVerified, attrName, badValue)

            assert getattr(self.bytesFileChecksumVerified, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileChecksumVerified, attrName)
            assert getattr(self.bytesFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.bytesFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.bytesFileChecksumVerified.check_attributes_conformity() == False
            assert self.bytesFileChecksumVerified.to_dict() == {}
            assert str(self.bytesFileChecksumVerified) == "class not conform"

            setattr(self.bytesFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.bytesFileChecksumVerified.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileChecksumVerified.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileChecksumVerified.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileChecksumVerified
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileChecksumVerified.to_dict()
        checksum = self.bytesFileChecksumVerified.checksum

        assert self.bytesFileChecksumVerified.update("not_a_dict") == False
        assert self.bytesFileChecksumVerified.update({"unknownKey": 1}) == False
        assert self.bytesFileChecksumVerified.from_dict("not_a_dict") == False
        assert self.bytesFileChecksumVerified.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileChecksumVerified.checksum == checksum

        with mock.patch.object(FileChecksumVerified, "to_dict", return_value=False):
            assert self.bytesFileChecksumVerified.to_dict() == {}
        with mock.patch.object(FileChecksumVerified, "from_dict", return_value=False):
            assert self.bytesFileChecksumVerified.from_dict(data) == False
        with mock.patch.object(FileChecksumVerified, "check_attributes_conformity", return_value=False):
            assert self.bytesFileChecksumVerified.check_attributes_conformity() == False

        self.bytesFileChecksumVerified.lock()
        assert self.bytesFileChecksumVerified.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileChecksumVerified.from_dict(data) == False
