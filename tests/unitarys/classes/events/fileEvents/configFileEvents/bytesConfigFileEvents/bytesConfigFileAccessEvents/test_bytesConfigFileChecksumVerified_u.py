"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileChecksumVerified import *

class Test_bytesConfigFileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileChecksumVerified

            attribute:
                bytesConfigFileChecksumVerified: class to test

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
        self.bytesConfigFileChecksumVerified = BytesConfigFileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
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
            eventType="bytesConfigFileAccessEvent",
            event="bytes config file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileChecksumVerified",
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
        assert isinstance(self.bytesConfigFileChecksumVerified, BytesConfigFileChecksumVerified)
        assert isinstance(self.bytesConfigFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, ClassEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, Event)
        assert isinstance(self.bytesConfigFileChecksumVerified, MainClass)
        assert isinstance(self.bytesConfigFileChecksumVerified, Exception)

        assert self.bytesConfigFileChecksumVerified.id == 1
        assert self.bytesConfigFileChecksumVerified.isValid == False
        assert self.bytesConfigFileChecksumVerified.accessorName == "integrity_checker"
        assert self.bytesConfigFileChecksumVerified.accessType == "verify"
        assert self.bytesConfigFileChecksumVerified.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileChecksumVerified.targetFileName == "report.bin"
        assert self.bytesConfigFileChecksumVerified.targetFileSize == 100
        assert self.bytesConfigFileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileChecksumVerified.targetId == 42
        assert self.bytesConfigFileChecksumVerified.eventType == "bytesConfigFileAccessEvent"
        assert self.bytesConfigFileChecksumVerified.classType == "BytesConfigFileChecksumVerified"
        assert self.bytesConfigFileChecksumVerified.className == "BytesConfigFileChecksumVerified"
        assert self.bytesConfigFileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileAccessEvent"
        assert defaultEvt.event == "bytes config file checksum verified"
        assert defaultEvt.classType == "BytesConfigFileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileChecksumVerified.to_dict()
        createdEvent = BytesConfigFileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileChecksumVerified.to_json()
        createdEvent = BytesConfigFileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileChecksumVerified)
        assert createdEvent.isValid == self.bytesConfigFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.bytesConfigFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileChecksumVerified.to_bytes()
        createdEvent = BytesConfigFileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileChecksumVerified)
        assert createdEvent.isValid == self.bytesConfigFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.bytesConfigFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.bytesConfigFileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.bytesConfigFileChecksumVerified.isValid = True
        assert self.bytesConfigFileChecksumVerified.isValid == True

        self.bytesConfigFileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileChecksumVerified.isValid = False
        self.bytesConfigFileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.bytesConfigFileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.bytesConfigFileChecksumVerified, "_isValid", new="bad"):
            assert self.bytesConfigFileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.bytesConfigFileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = BytesConfigFile(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.bytesConfigFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.bytesConfigFileChecksumVerified.targetId == 202
        assert self.bytesConfigFileChecksumVerified.isValid == True

        assert self.bytesConfigFileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.bytesConfigFileChecksumVerified.isValid == False

        assert self.bytesConfigFileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.bytesConfigFileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.bytesConfigFileChecksumVerified._readOnly = True
        assert self.bytesConfigFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.bytesConfigFileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileChecksumVerified.update(updateData) == True
        assert self.bytesConfigFileChecksumVerified.id == 99
        assert self.bytesConfigFileChecksumVerified.isValid == True
        assert self.bytesConfigFileChecksumVerified.accessorName == "security_guard"

        assert self.bytesConfigFileChecksumVerified.update(False) == False
        assert self.bytesConfigFileChecksumVerified.update({"unknownOnly": 123}) == False

        self.bytesConfigFileChecksumVerified._readOnly = True
        assert self.bytesConfigFileChecksumVerified.update(updateData) == False
        self.bytesConfigFileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileChecksumVerified, 'check_conformity', return_value=False):
            assert self.bytesConfigFileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.bytesConfigFileChecksumVerified.from_dict(data) == True
        assert self.bytesConfigFileChecksumVerified.isValid == True

        assert self.bytesConfigFileChecksumVerified.from_dict(False) == False
        assert self.bytesConfigFileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileChecksumVerified._readOnly = True
        assert self.bytesConfigFileChecksumVerified.from_dict(data) == False
        self.bytesConfigFileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.bytesConfigFileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileChecksumVerified) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesConfigFileChecksumVerified.set_target_from_file, self.bytesConfigFileChecksumVerified.set_target_from_instance):
            self.bytesConfigFileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileChecksumVerified.targetId == 55
            assert self.bytesConfigFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileChecksumVerified.targetClassName == "CustomFile"
            assert self.bytesConfigFileChecksumVerified.targetClassId == 12
            assert self.bytesConfigFileChecksumVerified.targetClassCode == 0x120
            assert self.bytesConfigFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileChecksumVerified.targetId == 55
            assert self.bytesConfigFileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileChecksumVerified.lock()
        assert self.bytesConfigFileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileChecksumVerified.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileChecksumVerified.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileChecksumVerified.targetFileName == "updated.bin"
        assert self.bytesConfigFileChecksumVerified.targetFileSize == 88
        assert self.bytesConfigFileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileChecksumVerified.targetId == 43
        assert self.bytesConfigFileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesConfigFileChecksumVerified.checksum

        assert self.bytesConfigFileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.bytesConfigFileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="bytes config file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of bytes config file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file checksum verified event_identity",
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
                BytesConfigFileChecksumVerified.__init_from_dict__(instance.to_dict()),
                BytesConfigFileChecksumVerified.__init_from_json__(instance.to_json()),
                BytesConfigFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileChecksumVerified, FileEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.bytesConfigFileChecksumVerified, BytesFileEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, BytesFileAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, BytesFileChecksumVerified)
        assert isinstance(self.bytesConfigFileChecksumVerified, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, ConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, ConfigFileChecksumVerified)
        assert isinstance(self.bytesConfigFileChecksumVerified, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileChecksumVerified, BytesConfigFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileChecksumVerified.set_target_from_file, self.bytesConfigFileChecksumVerified.set_target_from_instance):
            self.bytesConfigFileChecksumVerified.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileChecksumVerified.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileChecksumVerified.targetBytesFormat == "png"
            assert self.bytesConfigFileChecksumVerified.targetBytesIsBinary == True

            checksum = self.bytesConfigFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileChecksumVerified.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileChecksumVerified()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileChecksumVerified, attrName, newValue)
            assert getattr(self.bytesConfigFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileChecksumVerified, attrName, badValue)

            assert getattr(self.bytesConfigFileChecksumVerified, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileChecksumVerified, attrName)
            assert getattr(self.bytesConfigFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileChecksumVerified.check_attributes_conformity() == False
            assert self.bytesConfigFileChecksumVerified.to_dict() == {}
            assert str(self.bytesConfigFileChecksumVerified) == "class not conform"

            setattr(self.bytesConfigFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.bytesConfigFileChecksumVerified.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileChecksumVerified.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileChecksumVerified.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileChecksumVerified
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileChecksumVerified.set_target_from_file, self.bytesConfigFileChecksumVerified.set_target_from_instance):
            self.bytesConfigFileChecksumVerified.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileChecksumVerified.targetConfigIsValid == True
            assert self.bytesConfigFileChecksumVerified.targetConfigFormat == "bytes"
            assert self.bytesConfigFileChecksumVerified.targetConfigIsComplete == True

            checksum = self.bytesConfigFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileChecksumVerified.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileChecksumVerified()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumVerified(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileChecksumVerified, attrName, newValue)
            assert getattr(self.bytesConfigFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileChecksumVerified, attrName, badValue)

            assert getattr(self.bytesConfigFileChecksumVerified, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileChecksumVerified, attrName)
            assert getattr(self.bytesConfigFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileChecksumVerified.check_attributes_conformity() == False
            assert self.bytesConfigFileChecksumVerified.to_dict() == {}
            assert str(self.bytesConfigFileChecksumVerified) == "class not conform"

            setattr(self.bytesConfigFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.bytesConfigFileChecksumVerified.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileChecksumVerified.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileChecksumVerified.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileChecksumVerified
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileChecksumVerified.to_dict()
        checksum = self.bytesConfigFileChecksumVerified.checksum

        assert self.bytesConfigFileChecksumVerified.update("not_a_dict") == False
        assert self.bytesConfigFileChecksumVerified.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileChecksumVerified.from_dict("not_a_dict") == False
        assert self.bytesConfigFileChecksumVerified.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileChecksumVerified.checksum == checksum

        with mock.patch.object(BytesFileChecksumVerified, "to_dict", return_value=False):
            assert self.bytesConfigFileChecksumVerified.to_dict() == {}
        with mock.patch.object(BytesFileChecksumVerified, "from_dict", return_value=False):
            assert self.bytesConfigFileChecksumVerified.from_dict(data) == False
        with mock.patch.object(BytesFileChecksumVerified, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileChecksumVerified.check_attributes_conformity() == False

        self.bytesConfigFileChecksumVerified.lock()
        assert self.bytesConfigFileChecksumVerified.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileChecksumVerified.from_dict(data) == False