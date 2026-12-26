"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileDiffChecked import *

class Test_bytesLogFileDiffChecked_u(unittest.TestCase):
    """
        testing class of the BytesLogFileDiffChecked

            attribute:
                bytesLogFileDiffChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    differences
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_differences_conformity
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        compare_instances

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
        self.bytesLogFileDiffChecked = BytesLogFileDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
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
            event="bytes log file diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDiffCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileDiffChecked, BytesLogFileDiffChecked)
        assert isinstance(self.bytesLogFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.bytesLogFileDiffChecked, ClassComparisonEvent)
        assert isinstance(self.bytesLogFileDiffChecked, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileDiffChecked, ClassEvent)
        assert isinstance(self.bytesLogFileDiffChecked, Event)
        assert isinstance(self.bytesLogFileDiffChecked, MainClass)
        assert isinstance(self.bytesLogFileDiffChecked, Exception)

        assert self.bytesLogFileDiffChecked.id == 1
        assert self.bytesLogFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.bytesLogFileDiffChecked.isEqual == False
        assert self.bytesLogFileDiffChecked.comparedId == 99
        assert self.bytesLogFileDiffChecked.targetFilePath == "data/report.log"
        assert self.bytesLogFileDiffChecked.targetFileName == "report.log"
        assert self.bytesLogFileDiffChecked.targetFileSize == 100
        assert self.bytesLogFileDiffChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileDiffChecked.targetId == 42
        assert self.bytesLogFileDiffChecked.eventType == "bytesLogFileComparisonEvent"
        assert self.bytesLogFileDiffChecked.classType == "BytesLogFileDiffChecked"
        assert self.bytesLogFileDiffChecked.className == "BytesLogFileDiffChecked"
        assert self.bytesLogFileDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileComparisonEvent"
        assert defaultEvt.event == "bytes log file diff checked"
        assert defaultEvt.classType == "BytesLogFileDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileDiffChecked):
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
            BytesLogFileDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileDiffChecked.to_dict()
        createdEvent = BytesLogFileDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileDiffChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileDiffChecked.to_json()
        createdEvent = BytesLogFileDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileDiffChecked)
        assert createdEvent.differences == self.bytesLogFileDiffChecked.differences
        assert createdEvent.isEqual == self.bytesLogFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileDiffChecked.to_bytes()
        createdEvent = BytesLogFileDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileDiffChecked)
        assert createdEvent.differences == self.bytesLogFileDiffChecked.differences
        assert createdEvent.isEqual == self.bytesLogFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.bytesLogFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.bytesLogFileDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.bytesLogFileDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.bytesLogFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileDiffChecked.differences = {}
        self.bytesLogFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.bytesLogFileDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.bytesLogFileDiffChecked.isEqual = True
        assert self.bytesLogFileDiffChecked.isEqual == True

        self.bytesLogFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileDiffChecked.isEqual = False
        self.bytesLogFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.bytesLogFileDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.bytesLogFileDiffChecked, "_differences", new="bad"):
            assert self.bytesLogFileDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.bytesLogFileDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.bytesLogFileDiffChecked, "_isEqual", new="bad"):
            assert self.bytesLogFileDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileDiffChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileDiffChecked.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.bytesLogFileDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = BytesLogFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = BytesLogFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.bytesLogFileDiffChecked.compare_instances(inst1, inst2) == True
        assert self.bytesLogFileDiffChecked.targetId == 10
        assert self.bytesLogFileDiffChecked.comparedId == 20
        assert self.bytesLogFileDiffChecked.isEqual == False
        assert self.bytesLogFileDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.bytesLogFileDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.bytesLogFileDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.bytesLogFileDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.bytesLogFileDiffChecked._readOnly = True
        assert self.bytesLogFileDiffChecked.compare_instances(inst1, inst2) == False
        self.bytesLogFileDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileDiffChecked.update(updateData) == True
        assert self.bytesLogFileDiffChecked.id == 99
        assert self.bytesLogFileDiffChecked.differences == {}
        assert self.bytesLogFileDiffChecked.isEqual == True
        assert self.bytesLogFileDiffChecked.comparedId == 88

        assert self.bytesLogFileDiffChecked.update(False) == False
        assert self.bytesLogFileDiffChecked.update({"unknownOnly": 123}) == False

        self.bytesLogFileDiffChecked._readOnly = True
        assert self.bytesLogFileDiffChecked.update(updateData) == False
        self.bytesLogFileDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileDiffChecked, 'check_conformity', return_value=False):
            assert self.bytesLogFileDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.bytesLogFileDiffChecked.from_dict(data) == True
        assert self.bytesLogFileDiffChecked.differences == {}
        assert self.bytesLogFileDiffChecked.isEqual == True

        assert self.bytesLogFileDiffChecked.from_dict(False) == False
        assert self.bytesLogFileDiffChecked.from_dict({"bad": "dict"}) == False

        self.bytesLogFileDiffChecked._readOnly = True
        assert self.bytesLogFileDiffChecked.from_dict(data) == False
        self.bytesLogFileDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.bytesLogFileDiffChecked, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileDiffChecked) == "class not conform"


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

        for setTarget in (self.bytesLogFileDiffChecked.set_target_from_file, self.bytesLogFileDiffChecked.set_target_from_instance):
            self.bytesLogFileDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDiffChecked.targetId == 55
            assert self.bytesLogFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDiffChecked.targetClassName == "CustomFile"
            assert self.bytesLogFileDiffChecked.targetClassId == 12
            assert self.bytesLogFileDiffChecked.targetClassCode == 0x120
            assert self.bytesLogFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDiffChecked.targetFileName == sourceFile.fileName
            assert self.bytesLogFileDiffChecked.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileDiffChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileDiffChecked.targetId == 55
            assert self.bytesLogFileDiffChecked.targetFileSize == sourceFile.fileSize

        self.bytesLogFileDiffChecked.lock()
        assert self.bytesLogFileDiffChecked.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileDiffChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileDiffChecked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileDiffChecked.update({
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
        assert self.bytesLogFileDiffChecked.targetFilePath == "data/updated.log"
        assert self.bytesLogFileDiffChecked.targetFileName == "updated.log"
        assert self.bytesLogFileDiffChecked.targetFileSize == 88
        assert self.bytesLogFileDiffChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileDiffChecked.targetId == 43
        assert self.bytesLogFileDiffChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesLogFileDiffChecked.checksum

        assert self.bytesLogFileDiffChecked.compare_instances(BytesLogFile(id=9), MainClass(id=9)) == False
        assert self.bytesLogFileDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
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
            event="bytes log file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of bytes log file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file diff checked event_identity",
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
                BytesLogFileDiffChecked.__init_from_dict__(instance.to_dict()),
                BytesLogFileDiffChecked.__init_from_json__(instance.to_json()),
                BytesLogFileDiffChecked.__init_from_bytes__(instance.to_bytes())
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

        assert instance.differences is instance.differences
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_differences(self):
        data = {"audit": {"history": [1]}}
        instance = BytesLogFileDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileDiffChecked, FileEvent)
        assert isinstance(self.bytesLogFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.bytesLogFileDiffChecked, FileDiffChecked)
        assert isinstance(self.bytesLogFileDiffChecked, BytesFileEvent)
        assert isinstance(self.bytesLogFileDiffChecked, BytesFileComparisonEvent)
        assert isinstance(self.bytesLogFileDiffChecked, BytesFileDiffChecked)
        assert isinstance(self.bytesLogFileDiffChecked, LogFileEvent)
        assert isinstance(self.bytesLogFileDiffChecked, LogFileComparisonEvent)
        assert isinstance(self.bytesLogFileDiffChecked, LogFileDiffChecked)
        assert isinstance(self.bytesLogFileDiffChecked, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileDiffChecked, BytesLogFileComparisonEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileDiffChecked.set_target_from_file, self.bytesLogFileDiffChecked.set_target_from_instance):
            self.bytesLogFileDiffChecked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDiffChecked.targetBytesIsAnalyzed == True
            assert self.bytesLogFileDiffChecked.targetBytesFormat == "png"
            assert self.bytesLogFileDiffChecked.targetBytesIsBinary == True

            checksum = self.bytesLogFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileDiffChecked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileDiffChecked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileDiffChecked, attrName, newValue)
            assert getattr(self.bytesLogFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileDiffChecked, attrName, badValue)

            assert getattr(self.bytesLogFileDiffChecked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileDiffChecked, attrName)
            assert getattr(self.bytesLogFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileDiffChecked.check_attributes_conformity() == False
            assert self.bytesLogFileDiffChecked.to_dict() == {}
            assert str(self.bytesLogFileDiffChecked) == "class not conform"

            setattr(self.bytesLogFileDiffChecked, f"_{attrName}", goodValue)
            assert self.bytesLogFileDiffChecked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileDiffChecked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileDiffChecked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileDiffChecked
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

        for setTarget in (self.bytesLogFileDiffChecked.set_target_from_file, self.bytesLogFileDiffChecked.set_target_from_instance):
            self.bytesLogFileDiffChecked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDiffChecked.targetLogIsValid == True
            assert self.bytesLogFileDiffChecked.targetLogEntryCount == 2
            assert self.bytesLogFileDiffChecked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileDiffChecked.targetLogIsValid == False
            assert self.bytesLogFileDiffChecked.targetLogEntryCount == 2
            assert self.bytesLogFileDiffChecked.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileDiffChecked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileDiffChecked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileDiffChecked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileDiffChecked, attrName, newValue)
            assert getattr(self.bytesLogFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileDiffChecked, attrName, badValue)

            assert getattr(self.bytesLogFileDiffChecked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileDiffChecked, attrName)
            assert getattr(self.bytesLogFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileDiffChecked.check_attributes_conformity() == False
            assert self.bytesLogFileDiffChecked.to_dict() == {}
            assert str(self.bytesLogFileDiffChecked) == "class not conform"

            setattr(self.bytesLogFileDiffChecked, f"_{attrName}", goodValue)
            assert self.bytesLogFileDiffChecked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileDiffChecked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileDiffChecked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileDiffChecked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileDiffChecked.to_dict()
        checksum = self.bytesLogFileDiffChecked.checksum

        assert self.bytesLogFileDiffChecked.update("not_a_dict") == False
        assert self.bytesLogFileDiffChecked.update({"unknownKey": 1}) == False
        assert self.bytesLogFileDiffChecked.from_dict("not_a_dict") == False
        assert self.bytesLogFileDiffChecked.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileDiffChecked.checksum == checksum

        with mock.patch.object(BytesFileDiffChecked, "to_dict", return_value=False):
            assert self.bytesLogFileDiffChecked.to_dict() == {}
        with mock.patch.object(BytesFileDiffChecked, "from_dict", return_value=False):
            assert self.bytesLogFileDiffChecked.from_dict(data) == False
        with mock.patch.object(BytesFileDiffChecked, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileDiffChecked.check_attributes_conformity() == False

        self.bytesLogFileDiffChecked.lock()
        assert self.bytesLogFileDiffChecked.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileDiffChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.bytesLogFileDiffChecked.checksum

        for primary, compared in [(File(id=1), BytesLogFile(id=2)), (BytesLogFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.bytesLogFileDiffChecked.compare_instances(primary, compared) == False

        assert self.bytesLogFileDiffChecked.checksum == checksum
        assert self.bytesLogFileDiffChecked.compare_instances(BytesLogFile(id=1), BytesLogFile(id=2)) == True
        self.bytesLogFileDiffChecked.lock()
        assert self.bytesLogFileDiffChecked.compare_instances(BytesLogFile(id=1), BytesLogFile(id=2)) == False