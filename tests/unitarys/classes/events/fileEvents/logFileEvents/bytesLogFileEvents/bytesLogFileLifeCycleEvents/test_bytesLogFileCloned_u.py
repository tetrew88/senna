"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileCloned import *

class Test_bytesLogFileCloned_u(unittest.TestCase):
    """
        testing class of the BytesLogFileCloned

            attribute:
                bytesLogFileCloned: class to test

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
        self.bytesLogFileCloned = BytesLogFileCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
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
            eventType="bytesLogFileLifeCycleEvent",
            event="bytes log file cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileCloned",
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
        assert isinstance(self.bytesLogFileCloned, BytesLogFileCloned)
        assert isinstance(self.bytesLogFileCloned, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileCloned, ClassLifeCycleEvent)
        assert isinstance(self.bytesLogFileCloned, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileCloned, ClassEvent)
        assert isinstance(self.bytesLogFileCloned, Event)
        assert isinstance(self.bytesLogFileCloned, MainClass)
        assert isinstance(self.bytesLogFileCloned, Exception)

        assert self.bytesLogFileCloned.id == 1
        assert self.bytesLogFileCloned.cloneId == 99
        assert self.bytesLogFileCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.bytesLogFileCloned.targetFilePath == "data/report.log"
        assert self.bytesLogFileCloned.targetFileName == "report.log"
        assert self.bytesLogFileCloned.targetFileSize == 100
        assert self.bytesLogFileCloned.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileCloned.targetId == 42
        assert self.bytesLogFileCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileCloned.targetClassName == "TestTargetFile"
        assert self.bytesLogFileCloned.targetClassId == 10
        assert self.bytesLogFileCloned.targetClassCode == 0x100
        assert self.bytesLogFileCloned.eventType == "bytesLogFileLifeCycleEvent"
        assert self.bytesLogFileCloned.event == "bytes log file cloned"
        assert self.bytesLogFileCloned.classType == "BytesLogFileCloned"
        assert self.bytesLogFileCloned.className == "BytesLogFileCloned"
        assert self.bytesLogFileCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCloned = BytesLogFileCloned(readOnly=False)
        assert defaultFileCloned.id == 0
        assert defaultFileCloned.cloneId == 0
        assert defaultFileCloned.cloneUuid == ""
        assert defaultFileCloned.targetId == 0
        assert defaultFileCloned.targetClassUuid == ""
        assert defaultFileCloned.eventType == "bytesLogFileLifeCycleEvent"
        assert defaultFileCloned.event == "bytes log file cloned"
        assert defaultFileCloned.classType == "BytesLogFileCloned"
        assert defaultFileCloned.className == "BytesLogFileCloned"
        assert defaultFileCloned.isConform == True

        with self.assertRaises(BytesLogFileCloned):
            raise defaultFileCloned
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassEvent):
            raise defaultFileCloned
        with self.assertRaises(Event):
            raise defaultFileCloned

        with self.assertRaises(TypeError):
            BytesLogFileCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            BytesLogFileCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileCloned.to_dict()
        createdEvent = BytesLogFileCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesLogFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileCloned.to_json()
        createdEvent = BytesLogFileCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesLogFileCloned.id
        assert createdEvent.cloneId == self.bytesLogFileCloned.cloneId
        assert createdEvent.cloneUuid == self.bytesLogFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileCloned.to_bytes()
        createdEvent = BytesLogFileCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesLogFileCloned.id
        assert createdEvent.cloneId == self.bytesLogFileCloned.cloneId
        assert createdEvent.cloneUuid == self.bytesLogFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.bytesLogFileCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.bytesLogFileCloned.cloneId = 150
        assert self.bytesLogFileCloned.cloneId == 150

        self.bytesLogFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileCloned.cloneId = 200
        self.bytesLogFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.bytesLogFileCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.bytesLogFileCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.bytesLogFileCloned.cloneUuid == "new-clone-uuid-9999"

        self.bytesLogFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileCloned.cloneUuid = "blocked"
        self.bytesLogFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.bytesLogFileCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.bytesLogFileCloned, "_cloneId", new="bad"):
            assert self.bytesLogFileCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.bytesLogFileCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.bytesLogFileCloned, "_cloneUuid", new=123):
            assert self.bytesLogFileCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileCloned.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileCloned.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileCloned, 'check_cloneId_conformity', return_value=False):
            assert self.bytesLogFileCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = BytesLogFile(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.bytesLogFileCloned.set_clone_from_instance(clonedObj) == True
        assert self.bytesLogFileCloned.cloneId == 202
        assert self.bytesLogFileCloned.cloneUuid == clonedObj.uuid

        assert self.bytesLogFileCloned.set_clone_from_instance("not_a_mainclass") == False

        self.bytesLogFileCloned._readOnly = True
        assert self.bytesLogFileCloned.set_clone_from_instance(clonedObj) == False
        self.bytesLogFileCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileCloned.update(updateData) == True
        assert self.bytesLogFileCloned.id == 99
        assert self.bytesLogFileCloned.cloneId == 303
        assert self.bytesLogFileCloned.cloneUuid == "updated-clone-uuid"
        assert self.bytesLogFileCloned.targetId == 88

        assert self.bytesLogFileCloned.update(False) == False
        assert self.bytesLogFileCloned.update({"unknownOnly": 123}) == False

        self.bytesLogFileCloned._readOnly = True
        assert self.bytesLogFileCloned.update(updateData) == False
        self.bytesLogFileCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileCloned, 'check_conformity', return_value=False):
            assert self.bytesLogFileCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.bytesLogFileCloned.from_dict(data) == True
        assert self.bytesLogFileCloned.cloneId == 404
        assert self.bytesLogFileCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.bytesLogFileCloned.from_dict(False) == False
        assert self.bytesLogFileCloned.from_dict({"bad": "dict"}) == False

        self.bytesLogFileCloned._readOnly = True
        assert self.bytesLogFileCloned.from_dict(data) == False
        self.bytesLogFileCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesLogFileCloned, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileCloned) == "class not conform"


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

        for setTarget in (self.bytesLogFileCloned.set_target_from_file, self.bytesLogFileCloned.set_target_from_instance):
            self.bytesLogFileCloned.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileCloned.targetId == 55
            assert self.bytesLogFileCloned.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileCloned.targetClassName == "CustomFile"
            assert self.bytesLogFileCloned.targetClassId == 12
            assert self.bytesLogFileCloned.targetClassCode == 0x120
            assert self.bytesLogFileCloned.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileCloned.targetFileName == sourceFile.fileName
            assert self.bytesLogFileCloned.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileCloned.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileCloned.targetId == 55
            assert self.bytesLogFileCloned.targetFileSize == sourceFile.fileSize

        self.bytesLogFileCloned.lock()
        assert self.bytesLogFileCloned.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileCloned.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileCloned.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileCloned.update({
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
        assert self.bytesLogFileCloned.targetFilePath == "data/updated.log"
        assert self.bytesLogFileCloned.targetFileName == "updated.log"
        assert self.bytesLogFileCloned.targetFileSize == 88
        assert self.bytesLogFileCloned.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileCloned.targetId == 43
        assert self.bytesLogFileCloned.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesLogFileCloned.checksum

        assert self.bytesLogFileCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.bytesLogFileCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            eventType="fileLifeCycleEvent_identity",
            event="bytes log file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of bytes log file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file cloned event_identity",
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
                BytesLogFileCloned.__init_from_dict__(instance.to_dict()),
                BytesLogFileCloned.__init_from_json__(instance.to_json()),
                BytesLogFileCloned.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileCloned, FileEvent)
        assert isinstance(self.bytesLogFileCloned, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileCloned, FileCloned)
        assert isinstance(self.bytesLogFileCloned, BytesFileEvent)
        assert isinstance(self.bytesLogFileCloned, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileCloned, BytesFileCloned)
        assert isinstance(self.bytesLogFileCloned, LogFileEvent)
        assert isinstance(self.bytesLogFileCloned, LogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileCloned, LogFileCloned)
        assert isinstance(self.bytesLogFileCloned, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileCloned, BytesLogFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileCloned.set_target_from_file, self.bytesLogFileCloned.set_target_from_instance):
            self.bytesLogFileCloned.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileCloned.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileCloned.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileCloned.targetBytesIsAnalyzed == True
            assert self.bytesLogFileCloned.targetBytesFormat == "png"
            assert self.bytesLogFileCloned.targetBytesIsBinary == True

            checksum = self.bytesLogFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileCloned.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileCloned()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileCloned(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileCloned(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileCloned(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileCloned, attrName, newValue)
            assert getattr(self.bytesLogFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileCloned, attrName, badValue)

            assert getattr(self.bytesLogFileCloned, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileCloned, attrName)
            assert getattr(self.bytesLogFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileCloned, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileCloned, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileCloned.check_attributes_conformity() == False
            assert self.bytesLogFileCloned.to_dict() == {}
            assert str(self.bytesLogFileCloned) == "class not conform"

            setattr(self.bytesLogFileCloned, f"_{attrName}", goodValue)
            assert self.bytesLogFileCloned.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileCloned.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileCloned.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileCloned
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

        for setTarget in (self.bytesLogFileCloned.set_target_from_file, self.bytesLogFileCloned.set_target_from_instance):
            self.bytesLogFileCloned.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileCloned.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileCloned.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileCloned.targetLogIsValid == True
            assert self.bytesLogFileCloned.targetLogEntryCount == 2
            assert self.bytesLogFileCloned.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileCloned.targetLogIsValid == False
            assert self.bytesLogFileCloned.targetLogEntryCount == 2
            assert self.bytesLogFileCloned.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileCloned.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileCloned()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileCloned(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileCloned(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileCloned(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileCloned, attrName, newValue)
            assert getattr(self.bytesLogFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileCloned, attrName, badValue)

            assert getattr(self.bytesLogFileCloned, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileCloned, attrName)
            assert getattr(self.bytesLogFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileCloned, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileCloned, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileCloned.check_attributes_conformity() == False
            assert self.bytesLogFileCloned.to_dict() == {}
            assert str(self.bytesLogFileCloned) == "class not conform"

            setattr(self.bytesLogFileCloned, f"_{attrName}", goodValue)
            assert self.bytesLogFileCloned.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileCloned.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileCloned.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileCloned
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileCloned.to_dict()
        checksum = self.bytesLogFileCloned.checksum

        assert self.bytesLogFileCloned.update("not_a_dict") == False
        assert self.bytesLogFileCloned.update({"unknownKey": 1}) == False
        assert self.bytesLogFileCloned.from_dict("not_a_dict") == False
        assert self.bytesLogFileCloned.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileCloned.checksum == checksum

        with mock.patch.object(BytesFileCloned, "to_dict", return_value=False):
            assert self.bytesLogFileCloned.to_dict() == {}
        with mock.patch.object(BytesFileCloned, "from_dict", return_value=False):
            assert self.bytesLogFileCloned.from_dict(data) == False
        with mock.patch.object(BytesFileCloned, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileCloned.check_attributes_conformity() == False

        self.bytesLogFileCloned.lock()
        assert self.bytesLogFileCloned.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileCloned.from_dict(data) == False


    def test_basic_file_clone_is_refused(self):
        checksum = self.bytesLogFileCloned.checksum
        assert self.bytesLogFileCloned.set_clone_from_instance(File(id=2)) == False
        assert self.bytesLogFileCloned.checksum == checksum

        assert self.bytesLogFileCloned.set_clone_from_instance(BytesLogFile(id=2)) == True
        assert self.bytesLogFileCloned.cloneId == 2
        self.bytesLogFileCloned.lock()
        assert self.bytesLogFileCloned.set_clone_from_instance(BytesLogFile(id=3)) == False