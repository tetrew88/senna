"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileCloned import *

class Test_logFileCloned_u(unittest.TestCase):
    """
        testing class of the LogFileCloned

            attribute:
                logFileCloned: class to test

            test list:
                class conformity
                creation

                properties:
                    cloneId
                    cloneUuid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_cloneId_conformity
                        check_cloneUuid_conformity
                        check_attributes_conformity

                    set methods:
                        set_clone_from_instance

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
        self.logFileCloned = LogFileCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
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
            eventType="logFileLifeCycleEvent",
            event="log file cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileCloned, LogFileCloned)
        assert isinstance(self.logFileCloned, FileLifeCycleEvent)
        assert isinstance(self.logFileCloned, ClassLifeCycleEvent)
        assert isinstance(self.logFileCloned, LogFileEvent)
        assert isinstance(self.logFileCloned, ClassEvent)
        assert isinstance(self.logFileCloned, Event)
        assert isinstance(self.logFileCloned, MainClass)
        assert isinstance(self.logFileCloned, Exception)

        assert self.logFileCloned.id == 1
        assert self.logFileCloned.cloneId == 99
        assert self.logFileCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.logFileCloned.targetFilePath == "data/report.log"
        assert self.logFileCloned.targetFileName == "report.log"
        assert self.logFileCloned.targetFileSize == 100
        assert self.logFileCloned.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileCloned.targetId == 42
        assert self.logFileCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileCloned.targetClassName == "TestTargetFile"
        assert self.logFileCloned.targetClassId == 10
        assert self.logFileCloned.targetClassCode == 0x100
        assert self.logFileCloned.eventType == "logFileLifeCycleEvent"
        assert self.logFileCloned.event == "log file cloned"
        assert self.logFileCloned.classType == "LogFileCloned"
        assert self.logFileCloned.className == "LogFileCloned"
        assert self.logFileCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCloned = LogFileCloned(readOnly=False)
        assert defaultFileCloned.id == 0
        assert defaultFileCloned.cloneId == 0
        assert defaultFileCloned.cloneUuid == ""
        assert defaultFileCloned.targetId == 0
        assert defaultFileCloned.targetClassUuid == ""
        assert defaultFileCloned.eventType == "logFileLifeCycleEvent"
        assert defaultFileCloned.event == "log file cloned"
        assert defaultFileCloned.classType == "LogFileCloned"
        assert defaultFileCloned.className == "LogFileCloned"
        assert defaultFileCloned.isConform == True

        with self.assertRaises(LogFileCloned):
            raise defaultFileCloned
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(LogFileEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassEvent):
            raise defaultFileCloned
        with self.assertRaises(Event):
            raise defaultFileCloned

        with self.assertRaises(TypeError):
            LogFileCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            LogFileCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            LogFileCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileCloned.to_dict()
        createdEvent = LogFileCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "logFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileCloned.to_json()
        createdEvent = LogFileCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.logFileCloned.id
        assert createdEvent.cloneId == self.logFileCloned.cloneId
        assert createdEvent.cloneUuid == self.logFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileCloned.to_bytes()
        createdEvent = LogFileCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.logFileCloned.id
        assert createdEvent.cloneId == self.logFileCloned.cloneId
        assert createdEvent.cloneUuid == self.logFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.logFileCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.logFileCloned.cloneId = 150
        assert self.logFileCloned.cloneId == 150

        self.logFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileCloned.cloneId = 200
        self.logFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.logFileCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.logFileCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.logFileCloned.cloneUuid == "new-clone-uuid-9999"

        self.logFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileCloned.cloneUuid = "blocked"
        self.logFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.logFileCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.logFileCloned, "_cloneId", new="bad"):
            assert self.logFileCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.logFileCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.logFileCloned, "_cloneUuid", new=123):
            assert self.logFileCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.logFileCloned.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileCloned.check_attributes_conformity() == False

        with patch.object(self.logFileCloned, 'check_cloneId_conformity', return_value=False):
            assert self.logFileCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = LogFile(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.logFileCloned.set_clone_from_instance(clonedObj) == True
        assert self.logFileCloned.cloneId == 202
        assert self.logFileCloned.cloneUuid == clonedObj.uuid

        assert self.logFileCloned.set_clone_from_instance("not_a_mainclass") == False

        self.logFileCloned._readOnly = True
        assert self.logFileCloned.set_clone_from_instance(clonedObj) == False
        self.logFileCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.logFileCloned.update(updateData) == True
        assert self.logFileCloned.id == 99
        assert self.logFileCloned.cloneId == 303
        assert self.logFileCloned.cloneUuid == "updated-clone-uuid"
        assert self.logFileCloned.targetId == 88

        assert self.logFileCloned.update(False) == False
        assert self.logFileCloned.update({"unknownOnly": 123}) == False

        self.logFileCloned._readOnly = True
        assert self.logFileCloned.update(updateData) == False
        self.logFileCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.logFileCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.logFileCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.logFileCloned, 'check_conformity', return_value=False):
            assert self.logFileCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.logFileCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.logFileCloned.from_dict(data) == True
        assert self.logFileCloned.cloneId == 404
        assert self.logFileCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.logFileCloned.from_dict(False) == False
        assert self.logFileCloned.from_dict({"bad": "dict"}) == False

        self.logFileCloned._readOnly = True
        assert self.logFileCloned.from_dict(data) == False
        self.logFileCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.logFileCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.logFileCloned, 'check_conformity', return_value=False):
            assert str(self.logFileCloned) == "class not conform"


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

        for setTarget in (self.logFileCloned.set_target_from_file, self.logFileCloned.set_target_from_instance):
            self.logFileCloned.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileCloned.targetId == 55
            assert self.logFileCloned.targetClassUuid == sourceFile.uuid
            assert self.logFileCloned.targetClassName == "CustomFile"
            assert self.logFileCloned.targetClassId == 12
            assert self.logFileCloned.targetClassCode == 0x120
            assert self.logFileCloned.targetFilePath == sourceFile.filePath
            assert self.logFileCloned.targetFileName == sourceFile.fileName
            assert self.logFileCloned.targetFileSize == sourceFile.fileSize
            assert self.logFileCloned.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileCloned.targetId == 55
            assert self.logFileCloned.targetFileSize == sourceFile.fileSize

        self.logFileCloned.lock()
        assert self.logFileCloned.set_target_from_file(sourceFile) == False
        assert self.logFileCloned.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileCloned.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileCloned.update({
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
        assert self.logFileCloned.targetFilePath == "data/updated.log"
        assert self.logFileCloned.targetFileName == "updated.log"
        assert self.logFileCloned.targetFileSize == 88
        assert self.logFileCloned.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileCloned.targetId == 43
        assert self.logFileCloned.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.logFileCloned.checksum

        assert self.logFileCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.logFileCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            eventType="fileLifeCycleEvent_identity",
            event="log file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of log file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file cloned event_identity",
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
                LogFileCloned.__init_from_dict__(instance.to_dict()),
                LogFileCloned.__init_from_json__(instance.to_json()),
                LogFileCloned.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileCloned, FileEvent)
        assert isinstance(self.logFileCloned, FileLifeCycleEvent)
        assert isinstance(self.logFileCloned, FileCloned)
        assert isinstance(self.logFileCloned, LogFileEvent)
        assert isinstance(self.logFileCloned, LogFileLifeCycleEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileCloned.set_target_from_file, self.logFileCloned.set_target_from_instance):
            self.logFileCloned.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileCloned.targetClassUuid == sourceFile.uuid
            assert self.logFileCloned.targetFilePath == sourceFile.filePath
            assert self.logFileCloned.targetLogIsValid == True
            assert self.logFileCloned.targetLogEntryCount == 2
            assert self.logFileCloned.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileCloned.targetLogIsValid == False
            assert self.logFileCloned.targetLogEntryCount == 2
            assert self.logFileCloned.targetLogDamagedLineCount == 1

            checksum = self.logFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.logFileCloned.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileCloned()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileCloned(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileCloned(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileCloned(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileCloned, attrName, newValue)
            assert getattr(self.logFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileCloned, attrName, badValue)

            assert getattr(self.logFileCloned, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileCloned, attrName)
            assert getattr(self.logFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.logFileCloned, f"_{attrName}", badValue)
            assert getattr(self.logFileCloned, f"check_{attrName}_conformity")() == False
            assert self.logFileCloned.check_attributes_conformity() == False
            assert self.logFileCloned.to_dict() == {}
            assert str(self.logFileCloned) == "class not conform"

            setattr(self.logFileCloned, f"_{attrName}", goodValue)
            assert self.logFileCloned.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileCloned.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileCloned.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileCloned
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileCloned.to_dict()
        checksum = self.logFileCloned.checksum

        assert self.logFileCloned.update("not_a_dict") == False
        assert self.logFileCloned.update({"unknownKey": 1}) == False
        assert self.logFileCloned.from_dict("not_a_dict") == False
        assert self.logFileCloned.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileCloned.checksum == checksum

        with mock.patch.object(FileCloned, "to_dict", return_value=False):
            assert self.logFileCloned.to_dict() == {}
        with mock.patch.object(FileCloned, "from_dict", return_value=False):
            assert self.logFileCloned.from_dict(data) == False
        with mock.patch.object(FileCloned, "check_attributes_conformity", return_value=False):
            assert self.logFileCloned.check_attributes_conformity() == False

        self.logFileCloned.lock()
        assert self.logFileCloned.update({"targetLogIsValid": False}) == False
        assert self.logFileCloned.from_dict(data) == False


    def test_basic_file_clone_is_refused(self):
        checksum = self.logFileCloned.checksum
        assert self.logFileCloned.set_clone_from_instance(File(id=2)) == False
        assert self.logFileCloned.checksum == checksum

        assert self.logFileCloned.set_clone_from_instance(LogFile(id=2)) == True
        assert self.logFileCloned.cloneId == 2
        self.logFileCloned.lock()
        assert self.logFileCloned.set_clone_from_instance(LogFile(id=3)) == False