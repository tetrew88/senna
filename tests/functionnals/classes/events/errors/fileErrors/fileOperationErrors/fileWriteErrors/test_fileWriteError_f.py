"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.fileWriteError import *

class Test_fileWriteError_f(unittest.TestCase):
    """
        functional testing class of the FileWriteError

            test scenarios:
                1. FileWriteError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FileWriteError, FileWriteEvent, FileOperationError, FileOperationEvent, FileError, FileEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 10601,
            "targetFilePath": "data/report.txt",
            "fileAction": "write",
            "targetFileSize": 100,
            "targetFileName": "report.txt",
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "target-file-write-error-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 107001,
            "eventType": "fileWriteError",
            "event": "File write error on data/report.txt",
            "subEvent": "operationFailed",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FileWriteError",
            "description": "File write error notification",
            "extraData": {"origin": "nightly job"},
            "classId": 136,
            "classLevel": 2,
            "classCode": 0x546,
            "className": "FileWriteError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "File write error class",
            "tags": ["file", "write", "error"],
            "sourceName": "file_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_file_write_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FileWriteError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "fileWriteError"
            assert err.targetFilePath == "data/report.txt"
            assert err.fileAction == "write"

            targetInstance = File(id=870, readOnly=False, className="File", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 870
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetFileSize == targetInstance.fileSize
            assert err.targetFilePath == targetInstance.filePath
            assert err.targetFileName == targetInstance.fileName
            assert err.targetFileChecksum == targetInstance.fileChecksum

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"targetFilePath": "data/backup.txt", "processed": True}) == True
            assert err.targetFilePath == "data/backup.txt"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"targetFilePath": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.targetFilePath = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FileWriteError(**self.baseData)

        try:
            raise err
        except FileWriteError as caughtError:
            assert caughtError.id == 10601
            assert caughtError.targetFilePath == "data/report.txt"
            assert "targetFilePath: data/report.txt" in str(caughtError)

        with self.assertRaises(FileWriteEvent):
            raise err
        with self.assertRaises(FileOperationError):
            raise err
        with self.assertRaises(FileOperationEvent):
            raise err
        with self.assertRaises(FileError):
            raise err
        with self.assertRaises(FileEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(ClassEvent):
            raise err
        with self.assertRaises(Error):
            raise err
        with self.assertRaises(Event):
            raise err
        with self.assertRaises(Exception):
            raise err
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceErr = FileWriteError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FileWriteError.__init_from_dict__(exportedDict)
        fromJsonErr = FileWriteError.__init_from_json__(exportedJson)
        fromBytesErr = FileWriteError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FileWriteError)
            assert isinstance(reconstructed, FileWriteEvent)
            assert isinstance(reconstructed, FileOperationError)
            assert isinstance(reconstructed, FileOperationEvent)
            assert isinstance(reconstructed, FileError)
            assert isinstance(reconstructed, FileEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, ClassEvent)
            assert isinstance(reconstructed, Error)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.targetFilePath == "data/report.txt"
            assert reconstructed.eventType == "fileWriteError"

        targetErr = FileWriteError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FileWriteError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FileWriteError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetFilePath"] = "forged/path.txt"
        tamperedErr = FileWriteError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FileWriteError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.targetFilePath = "data/moved.txt"
            differences = original.diff(cloneErr)
            assert differences["targetFilePath"] == {"old": "data/report.txt", "new": "data/moved.txt"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileWriteError(
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteError_identity",
            event="file write error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileWriteError_identity",
            description="instance of file write error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file write error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_scenario_transmission_then_clone(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()

        received = source

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FileWriteError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FileWriteError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FileWriteError(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source
