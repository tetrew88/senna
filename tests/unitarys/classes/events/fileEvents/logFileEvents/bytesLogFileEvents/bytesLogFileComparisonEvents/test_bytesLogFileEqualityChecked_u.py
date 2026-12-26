"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileEqualityChecked import *

class Test_bytesLogFileEqualityChecked_u(unittest.TestCase):
    """
        testing class of the BytesLogFileEqualityChecked

            attribute:
                bytesLogFileEqualityChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        check_equality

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
        self.bytesLogFileEqualityChecked = BytesLogFileEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="bytesLogFileComparisonEvent",
            event="bytes log file equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileEqualityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileEqualityChecked, BytesLogFileEqualityChecked)
        assert isinstance(self.bytesLogFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, ClassEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, Event)
        assert isinstance(self.bytesLogFileEqualityChecked, MainClass)
        assert isinstance(self.bytesLogFileEqualityChecked, Exception)

        assert self.bytesLogFileEqualityChecked.id == 1
        assert self.bytesLogFileEqualityChecked.isEqual == False
        assert self.bytesLogFileEqualityChecked.comparedId == 99
        assert self.bytesLogFileEqualityChecked.targetFilePath == "data/report.log"
        assert self.bytesLogFileEqualityChecked.targetFileName == "report.log"
        assert self.bytesLogFileEqualityChecked.targetFileSize == 100
        assert self.bytesLogFileEqualityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileEqualityChecked.targetId == 42
        assert self.bytesLogFileEqualityChecked.eventType == "bytesLogFileComparisonEvent"
        assert self.bytesLogFileEqualityChecked.classType == "BytesLogFileEqualityChecked"
        assert self.bytesLogFileEqualityChecked.className == "BytesLogFileEqualityChecked"
        assert self.bytesLogFileEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileComparisonEvent"
        assert defaultEvt.event == "bytes log file equality checked"
        assert defaultEvt.classType == "BytesLogFileEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileEqualityChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileEqualityChecked.to_dict()
        createdEvent = BytesLogFileEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileEqualityChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileEqualityChecked.to_json()
        createdEvent = BytesLogFileEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileEqualityChecked)
        assert createdEvent.isEqual == self.bytesLogFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.bytesLogFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileEqualityChecked.to_bytes()
        createdEvent = BytesLogFileEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileEqualityChecked)
        assert createdEvent.isEqual == self.bytesLogFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.bytesLogFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.bytesLogFileEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.bytesLogFileEqualityChecked.isEqual = True
        assert self.bytesLogFileEqualityChecked.isEqual == True

        self.bytesLogFileEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileEqualityChecked.isEqual = False
        self.bytesLogFileEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.bytesLogFileEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.bytesLogFileEqualityChecked, "_isEqual", new="bad"):
            assert self.bytesLogFileEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileEqualityChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.bytesLogFileEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = BytesLogFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = BytesLogFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.bytesLogFileEqualityChecked.check_equality(inst1, inst2) == True
        assert self.bytesLogFileEqualityChecked.targetId == 10
        assert self.bytesLogFileEqualityChecked.comparedId == 20
        assert self.bytesLogFileEqualityChecked.isEqual == False

        assert self.bytesLogFileEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.bytesLogFileEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.bytesLogFileEqualityChecked._readOnly = True
        assert self.bytesLogFileEqualityChecked.check_equality(inst1, inst2) == False
        self.bytesLogFileEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileEqualityChecked.update(updateData) == True
        assert self.bytesLogFileEqualityChecked.id == 99
        assert self.bytesLogFileEqualityChecked.isEqual == True
        assert self.bytesLogFileEqualityChecked.comparedId == 88

        assert self.bytesLogFileEqualityChecked.update(False) == False
        assert self.bytesLogFileEqualityChecked.update({"unknownOnly": 123}) == False

        self.bytesLogFileEqualityChecked._readOnly = True
        assert self.bytesLogFileEqualityChecked.update(updateData) == False
        self.bytesLogFileEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileEqualityChecked, 'check_conformity', return_value=False):
            assert self.bytesLogFileEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.bytesLogFileEqualityChecked.from_dict(data) == True
        assert self.bytesLogFileEqualityChecked.isEqual == True

        assert self.bytesLogFileEqualityChecked.from_dict(False) == False
        assert self.bytesLogFileEqualityChecked.from_dict({"bad": "dict"}) == False

        self.bytesLogFileEqualityChecked._readOnly = True
        assert self.bytesLogFileEqualityChecked.from_dict(data) == False
        self.bytesLogFileEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.bytesLogFileEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileEqualityChecked) == "class not conform"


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

        for setTarget in (self.bytesLogFileEqualityChecked.set_target_from_file, self.bytesLogFileEqualityChecked.set_target_from_instance):
            self.bytesLogFileEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileEqualityChecked.targetId == 55
            assert self.bytesLogFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileEqualityChecked.targetClassName == "CustomFile"
            assert self.bytesLogFileEqualityChecked.targetClassId == 12
            assert self.bytesLogFileEqualityChecked.targetClassCode == 0x120
            assert self.bytesLogFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileEqualityChecked.targetFileName == sourceFile.fileName
            assert self.bytesLogFileEqualityChecked.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileEqualityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileEqualityChecked.targetId == 55
            assert self.bytesLogFileEqualityChecked.targetFileSize == sourceFile.fileSize

        self.bytesLogFileEqualityChecked.lock()
        assert self.bytesLogFileEqualityChecked.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileEqualityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileEqualityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileEqualityChecked.update({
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
        assert self.bytesLogFileEqualityChecked.targetFilePath == "data/updated.log"
        assert self.bytesLogFileEqualityChecked.targetFileName == "updated.log"
        assert self.bytesLogFileEqualityChecked.targetFileSize == 88
        assert self.bytesLogFileEqualityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileEqualityChecked.targetId == 43
        assert self.bytesLogFileEqualityChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesLogFileEqualityChecked.checksum

        assert self.bytesLogFileEqualityChecked.check_equality(BytesLogFile(id=9), MainClass(id=9)) == False
        assert self.bytesLogFileEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="bytes log file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of bytes log file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file equality checked event_identity",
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
                BytesLogFileEqualityChecked.__init_from_dict__(instance.to_dict()),
                BytesLogFileEqualityChecked.__init_from_json__(instance.to_json()),
                BytesLogFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileEqualityChecked, FileEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, FileEqualityChecked)
        assert isinstance(self.bytesLogFileEqualityChecked, BytesFileEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, BytesFileComparisonEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, BytesFileEqualityChecked)
        assert isinstance(self.bytesLogFileEqualityChecked, LogFileEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, LogFileComparisonEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, LogFileEqualityChecked)
        assert isinstance(self.bytesLogFileEqualityChecked, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileEqualityChecked, BytesLogFileComparisonEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileEqualityChecked.set_target_from_file, self.bytesLogFileEqualityChecked.set_target_from_instance):
            self.bytesLogFileEqualityChecked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileEqualityChecked.targetBytesIsAnalyzed == True
            assert self.bytesLogFileEqualityChecked.targetBytesFormat == "png"
            assert self.bytesLogFileEqualityChecked.targetBytesIsBinary == True

            checksum = self.bytesLogFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileEqualityChecked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileEqualityChecked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileEqualityChecked, attrName, newValue)
            assert getattr(self.bytesLogFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileEqualityChecked, attrName, badValue)

            assert getattr(self.bytesLogFileEqualityChecked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileEqualityChecked, attrName)
            assert getattr(self.bytesLogFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileEqualityChecked.check_attributes_conformity() == False
            assert self.bytesLogFileEqualityChecked.to_dict() == {}
            assert str(self.bytesLogFileEqualityChecked) == "class not conform"

            setattr(self.bytesLogFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.bytesLogFileEqualityChecked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileEqualityChecked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileEqualityChecked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileEqualityChecked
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

        for setTarget in (self.bytesLogFileEqualityChecked.set_target_from_file, self.bytesLogFileEqualityChecked.set_target_from_instance):
            self.bytesLogFileEqualityChecked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileEqualityChecked.targetLogIsValid == True
            assert self.bytesLogFileEqualityChecked.targetLogEntryCount == 2
            assert self.bytesLogFileEqualityChecked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileEqualityChecked.targetLogIsValid == False
            assert self.bytesLogFileEqualityChecked.targetLogEntryCount == 2
            assert self.bytesLogFileEqualityChecked.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileEqualityChecked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileEqualityChecked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileEqualityChecked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileEqualityChecked, attrName, newValue)
            assert getattr(self.bytesLogFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileEqualityChecked, attrName, badValue)

            assert getattr(self.bytesLogFileEqualityChecked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileEqualityChecked, attrName)
            assert getattr(self.bytesLogFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileEqualityChecked.check_attributes_conformity() == False
            assert self.bytesLogFileEqualityChecked.to_dict() == {}
            assert str(self.bytesLogFileEqualityChecked) == "class not conform"

            setattr(self.bytesLogFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.bytesLogFileEqualityChecked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileEqualityChecked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileEqualityChecked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileEqualityChecked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileEqualityChecked.to_dict()
        checksum = self.bytesLogFileEqualityChecked.checksum

        assert self.bytesLogFileEqualityChecked.update("not_a_dict") == False
        assert self.bytesLogFileEqualityChecked.update({"unknownKey": 1}) == False
        assert self.bytesLogFileEqualityChecked.from_dict("not_a_dict") == False
        assert self.bytesLogFileEqualityChecked.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileEqualityChecked.checksum == checksum

        with mock.patch.object(BytesFileEqualityChecked, "to_dict", return_value=False):
            assert self.bytesLogFileEqualityChecked.to_dict() == {}
        with mock.patch.object(BytesFileEqualityChecked, "from_dict", return_value=False):
            assert self.bytesLogFileEqualityChecked.from_dict(data) == False
        with mock.patch.object(BytesFileEqualityChecked, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileEqualityChecked.check_attributes_conformity() == False

        self.bytesLogFileEqualityChecked.lock()
        assert self.bytesLogFileEqualityChecked.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileEqualityChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.bytesLogFileEqualityChecked.checksum

        for primary, compared in [(File(id=1), BytesLogFile(id=2)), (BytesLogFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.bytesLogFileEqualityChecked.check_equality(primary, compared) == False

        assert self.bytesLogFileEqualityChecked.checksum == checksum
        assert self.bytesLogFileEqualityChecked.check_equality(BytesLogFile(id=1), BytesLogFile(id=2)) == True
        self.bytesLogFileEqualityChecked.lock()
        assert self.bytesLogFileEqualityChecked.check_equality(BytesLogFile(id=1), BytesLogFile(id=2)) == False