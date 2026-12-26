"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.bytesLogFileComparisonError import *

class Test_bytesLogFileComparisonError_f(unittest.TestCase):
    """
        functional testing class of the BytesLogFileComparisonError

            test scenarios:
                1. BytesLogFileComparisonError lifecycle & dual binding via set_target_from_instance() and set_compared_from_instance()
                2. Exception raising & multiple inheritance catching behavior (BytesLogFileComparisonError, ClassComparisonError, ClassComparisonEvent, ClassError, BytesLogFileError, BytesLogFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8101,
            "comparedId": 99,
            "comparedClassUuid": "compared-target-uuid-5678",
            "comparedClassName": "SensorFileBackup",
            "comparedClassId": 16,
            "comparedClassCode": 0x160,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "comparison-error-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 82001,
            "eventType": "bytesLogFileComparisonError",
            "event": "Comparison failure between SensorFile and SensorFileBackup",
            "subEvent": "incompatibleInstances",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "BytesLogFileComparisonError",
            "description": "Bytes log file comparison error notification",
            "extraData": {"reason": "type_mismatch"},
            "classId": 111,
            "classLevel": 2,
            "classCode": 0x521,
            "className": "BytesLogFileComparisonError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes log file comparison error class",
            "tags": ["event", "comparison", "error"],
            "sourceName": "diff_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_bytes_file_comparison_error_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = BytesLogFileComparisonError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "bytesLogFileComparisonError"
            assert err.comparedId == 99

            primaryInstance = BytesLogFile(id=620, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            secondaryInstance = BytesLogFile(id=621, readOnly=False, className="BackupFile", classId=23, classCode=0x230)
            assert err.set_target_from_instance(primaryInstance) == True
            assert err.targetFilePath == primaryInstance.filePath
            assert err.targetFileName == primaryInstance.fileName
            assert err.targetFileSize == primaryInstance.fileSize
            assert err.targetFileChecksum == primaryInstance.fileChecksum
            assert err.set_compared_from_instance(secondaryInstance) == True
            assert err.targetId == 620
            assert err.comparedId == 621
            assert err.comparedClassUuid == secondaryInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "comparisonAborted", "processed": True}) == True
            assert err.subEvent == "comparisonAborted"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_compared_from_instance(secondaryInstance) == False
        assert err.update({"comparedId": 999}) == False
        with self.assertRaises(PermissionError):
            err.comparedId = 999

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = BytesLogFileComparisonError(**self.baseData)

        try:
            raise err
        except BytesLogFileComparisonError as caughtError:
            assert caughtError.id == 8101
            assert caughtError.comparedId == 99
            assert "comparedId: 99" in str(caughtError)

        with self.assertRaises(ClassComparisonError):
            raise err
        with self.assertRaises(ClassComparisonEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(BytesLogFileError):
            raise err
        with self.assertRaises(BytesLogFileEvent):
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
        sourceErr = BytesLogFileComparisonError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = BytesLogFileComparisonError.__init_from_dict__(exportedDict)
        fromJsonErr = BytesLogFileComparisonError.__init_from_json__(exportedJson)
        fromBytesErr = BytesLogFileComparisonError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, BytesLogFileComparisonError)
            assert isinstance(reconstructed, ClassComparisonError)
            assert isinstance(reconstructed, ClassComparisonEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, BytesLogFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.comparedId == 99
            assert reconstructed.eventType == "bytesLogFileComparisonError"

        targetErr = BytesLogFileComparisonError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = BytesLogFileComparisonError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = BytesLogFileComparisonError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["comparedId"] = 888
        tamperedErr = BytesLogFileComparisonError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesLogFileComparisonError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.comparedId = 100
            differences = original.diff(cloneErr)
            assert differences["comparedId"] == {"old": 99, "new": 100}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileComparisonError(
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
            eventType="fileComparisonError_identity",
            event="bytes log file comparison error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileComparisonError_identity",
            description="instance of bytes log file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileComparisonError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes log file comparison error of the core_identity",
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
                received = BytesLogFileComparisonError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesLogFileComparisonError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesLogFileComparisonError(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_bytes_and_log_mothers(self):
        for mother in (BytesFileComparisonError, LogFileComparisonError, BytesLogFileError):
            with self.assertRaises(mother):
                raise BytesLogFileComparisonError()


    """bytes scenarios"""
    def test_scenario_real_bytes_log_then_png_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.log")
            targetFile = BytesLogFile(filePath=filePath, readOnly=False)
            instance = BytesLogFileComparisonError(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                ("2026-01-01T08:00:00.000000\tINFO\tsenna core\tété\n".encode(BYTES_ENCODING), True, "", False),
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesLogFileComparisonError.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetBytesIsAnalyzed == isAnalyzed
                assert received.targetBytesFormat == bytesFormat
                assert received.targetBytesIsBinary == isBinary


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = BytesLogFile(filePath=filePath, readOnly=False)
            instance = BytesLogFileComparisonError(readOnly=False)

            for step, isValid, entryCount, damagedLineCount in [
                ("file not found", False, -1, -1),
                ("first entry", True, 1, 0),
                ("second entry", True, 2, 0),
                ("damaged line", False, 2, 1),
                ("log not analyzed", False, -1, -1),
            ]:
                if step in ("first entry", "second entry"):
                    assert BytesLogFileTool.append_log_entry(filePath, "démarrage réussi".encode(BYTES_ENCODING), level="INFO", sourceName="capteur") == True
                elif step == "damaged line":
                    assert FileTool.append_file(filePath, "ligne abîmée\n") == True
                elif step == "log not analyzed":
                    targetFile.includeChecksum = False

                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesLogFileComparisonError.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount