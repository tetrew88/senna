"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileEqualityChecked import *

class Test_logFileEqualityChecked_u(unittest.TestCase):
    """
        testing class of the LogFileEqualityChecked

            attribute:
                logFileEqualityChecked: class to test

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
        self.logFileEqualityChecked = LogFileEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="logFileComparisonEvent",
            event="log file equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileEqualityChecked",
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
        assert isinstance(self.logFileEqualityChecked, LogFileEqualityChecked)
        assert isinstance(self.logFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.logFileEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.logFileEqualityChecked, LogFileEvent)
        assert isinstance(self.logFileEqualityChecked, ClassEvent)
        assert isinstance(self.logFileEqualityChecked, Event)
        assert isinstance(self.logFileEqualityChecked, MainClass)
        assert isinstance(self.logFileEqualityChecked, Exception)

        assert self.logFileEqualityChecked.id == 1
        assert self.logFileEqualityChecked.isEqual == False
        assert self.logFileEqualityChecked.comparedId == 99
        assert self.logFileEqualityChecked.targetFilePath == "data/report.log"
        assert self.logFileEqualityChecked.targetFileName == "report.log"
        assert self.logFileEqualityChecked.targetFileSize == 100
        assert self.logFileEqualityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileEqualityChecked.targetId == 42
        assert self.logFileEqualityChecked.eventType == "logFileComparisonEvent"
        assert self.logFileEqualityChecked.classType == "LogFileEqualityChecked"
        assert self.logFileEqualityChecked.className == "LogFileEqualityChecked"
        assert self.logFileEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "logFileComparisonEvent"
        assert defaultEvt.event == "log file equality checked"
        assert defaultEvt.classType == "LogFileEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileEqualityChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(LogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            LogFileEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            LogFileEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            LogFileEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileEqualityChecked.to_dict()
        createdEvent = LogFileEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileEqualityChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileEqualityChecked.to_json()
        createdEvent = LogFileEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileEqualityChecked)
        assert createdEvent.isEqual == self.logFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.logFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileEqualityChecked.to_bytes()
        createdEvent = LogFileEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileEqualityChecked)
        assert createdEvent.isEqual == self.logFileEqualityChecked.isEqual
        assert createdEvent.comparedId == self.logFileEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.logFileEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.logFileEqualityChecked.isEqual = True
        assert self.logFileEqualityChecked.isEqual == True

        self.logFileEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileEqualityChecked.isEqual = False
        self.logFileEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.logFileEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.logFileEqualityChecked, "_isEqual", new="bad"):
            assert self.logFileEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.logFileEqualityChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.logFileEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.logFileEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = LogFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = LogFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.logFileEqualityChecked.check_equality(inst1, inst2) == True
        assert self.logFileEqualityChecked.targetId == 10
        assert self.logFileEqualityChecked.comparedId == 20
        assert self.logFileEqualityChecked.isEqual == False

        assert self.logFileEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.logFileEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.logFileEqualityChecked._readOnly = True
        assert self.logFileEqualityChecked.check_equality(inst1, inst2) == False
        self.logFileEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.logFileEqualityChecked.update(updateData) == True
        assert self.logFileEqualityChecked.id == 99
        assert self.logFileEqualityChecked.isEqual == True
        assert self.logFileEqualityChecked.comparedId == 88

        assert self.logFileEqualityChecked.update(False) == False
        assert self.logFileEqualityChecked.update({"unknownOnly": 123}) == False

        self.logFileEqualityChecked._readOnly = True
        assert self.logFileEqualityChecked.update(updateData) == False
        self.logFileEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.logFileEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.logFileEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.logFileEqualityChecked, 'check_conformity', return_value=False):
            assert self.logFileEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.logFileEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.logFileEqualityChecked.from_dict(data) == True
        assert self.logFileEqualityChecked.isEqual == True

        assert self.logFileEqualityChecked.from_dict(False) == False
        assert self.logFileEqualityChecked.from_dict({"bad": "dict"}) == False

        self.logFileEqualityChecked._readOnly = True
        assert self.logFileEqualityChecked.from_dict(data) == False
        self.logFileEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.logFileEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.logFileEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.logFileEqualityChecked) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.logFileEqualityChecked.set_target_from_file, self.logFileEqualityChecked.set_target_from_instance):
            self.logFileEqualityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileEqualityChecked.targetId == 55
            assert self.logFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.logFileEqualityChecked.targetClassName == "CustomFile"
            assert self.logFileEqualityChecked.targetClassId == 12
            assert self.logFileEqualityChecked.targetClassCode == 0x120
            assert self.logFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.logFileEqualityChecked.targetFileName == sourceFile.fileName
            assert self.logFileEqualityChecked.targetFileSize == sourceFile.fileSize
            assert self.logFileEqualityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileEqualityChecked.targetId == 55
            assert self.logFileEqualityChecked.targetFileSize == sourceFile.fileSize

        self.logFileEqualityChecked.lock()
        assert self.logFileEqualityChecked.set_target_from_file(sourceFile) == False
        assert self.logFileEqualityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileEqualityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileEqualityChecked.update({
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
        assert self.logFileEqualityChecked.targetFilePath == "data/updated.log"
        assert self.logFileEqualityChecked.targetFileName == "updated.log"
        assert self.logFileEqualityChecked.targetFileSize == 88
        assert self.logFileEqualityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileEqualityChecked.targetId == 43
        assert self.logFileEqualityChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.logFileEqualityChecked.checksum

        assert self.logFileEqualityChecked.check_equality(LogFile(id=9), MainClass(id=9)) == False
        assert self.logFileEqualityChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            event="log file equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileEqualityChecked_identity",
            description="instance of log file equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file equality checked event_identity",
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
                LogFileEqualityChecked.__init_from_dict__(instance.to_dict()),
                LogFileEqualityChecked.__init_from_json__(instance.to_json()),
                LogFileEqualityChecked.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileEqualityChecked, FileEvent)
        assert isinstance(self.logFileEqualityChecked, FileComparisonEvent)
        assert isinstance(self.logFileEqualityChecked, FileEqualityChecked)
        assert isinstance(self.logFileEqualityChecked, LogFileEvent)
        assert isinstance(self.logFileEqualityChecked, LogFileComparisonEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileEqualityChecked.set_target_from_file, self.logFileEqualityChecked.set_target_from_instance):
            self.logFileEqualityChecked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileEqualityChecked.targetClassUuid == sourceFile.uuid
            assert self.logFileEqualityChecked.targetFilePath == sourceFile.filePath
            assert self.logFileEqualityChecked.targetLogIsValid == True
            assert self.logFileEqualityChecked.targetLogEntryCount == 2
            assert self.logFileEqualityChecked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileEqualityChecked.targetLogIsValid == False
            assert self.logFileEqualityChecked.targetLogEntryCount == 2
            assert self.logFileEqualityChecked.targetLogDamagedLineCount == 1

            checksum = self.logFileEqualityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.logFileEqualityChecked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileEqualityChecked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileEqualityChecked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileEqualityChecked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileEqualityChecked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileEqualityChecked, attrName, newValue)
            assert getattr(self.logFileEqualityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileEqualityChecked, attrName, badValue)

            assert getattr(self.logFileEqualityChecked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileEqualityChecked, attrName)
            assert getattr(self.logFileEqualityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.logFileEqualityChecked, f"_{attrName}", badValue)
            assert getattr(self.logFileEqualityChecked, f"check_{attrName}_conformity")() == False
            assert self.logFileEqualityChecked.check_attributes_conformity() == False
            assert self.logFileEqualityChecked.to_dict() == {}
            assert str(self.logFileEqualityChecked) == "class not conform"

            setattr(self.logFileEqualityChecked, f"_{attrName}", goodValue)
            assert self.logFileEqualityChecked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileEqualityChecked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileEqualityChecked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileEqualityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileEqualityChecked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileEqualityChecked.to_dict()
        checksum = self.logFileEqualityChecked.checksum

        assert self.logFileEqualityChecked.update("not_a_dict") == False
        assert self.logFileEqualityChecked.update({"unknownKey": 1}) == False
        assert self.logFileEqualityChecked.from_dict("not_a_dict") == False
        assert self.logFileEqualityChecked.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileEqualityChecked.checksum == checksum

        with mock.patch.object(FileEqualityChecked, "to_dict", return_value=False):
            assert self.logFileEqualityChecked.to_dict() == {}
        with mock.patch.object(FileEqualityChecked, "from_dict", return_value=False):
            assert self.logFileEqualityChecked.from_dict(data) == False
        with mock.patch.object(FileEqualityChecked, "check_attributes_conformity", return_value=False):
            assert self.logFileEqualityChecked.check_attributes_conformity() == False

        self.logFileEqualityChecked.lock()
        assert self.logFileEqualityChecked.update({"targetLogIsValid": False}) == False
        assert self.logFileEqualityChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.logFileEqualityChecked.checksum

        for primary, compared in [(File(id=1), LogFile(id=2)), (LogFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.logFileEqualityChecked.check_equality(primary, compared) == False

        assert self.logFileEqualityChecked.checksum == checksum
        assert self.logFileEqualityChecked.check_equality(LogFile(id=1), LogFile(id=2)) == True
        self.logFileEqualityChecked.lock()
        assert self.logFileEqualityChecked.check_equality(LogFile(id=1), LogFile(id=2)) == False