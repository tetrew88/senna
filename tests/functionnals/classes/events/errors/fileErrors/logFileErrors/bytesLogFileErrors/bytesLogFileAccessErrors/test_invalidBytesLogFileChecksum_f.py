"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.invalidBytesLogFileChecksum import *

class Test_invalidBytesLogFileChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidBytesLogFileChecksum

            test scenarios:
                1. InvalidBytesLogFileChecksum tampering detection via verify_instance_checksum() & lifecycle
                2. Exception raising & multiple inheritance catching behavior (InvalidBytesLogFileChecksum, FileAccessError, ClassAccessError, ClassAccessEvent, ClassError, BytesLogFileError, BytesLogFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7701,
            "expectedChecksum": "a" * 64,
            "actualChecksum": "b" * 64,
            "accessorName": "integrity_guard",
            "accessType": "verify",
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
            "targetClassUuid": "invalid-checksum-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 78001,
            "eventType": "bytesLogFileAccessError",
            "event": "Checksum mismatch detected on SensorFile",
            "subEvent": "checksumTampered",
            "eventCode": 422,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "InvalidBytesLogFileChecksum",
            "description": "Invalid bytes log file checksum error notification",
            "extraData": {"source": "network_transfer"},
            "classId": 107,
            "classLevel": 3,
            "classCode": 0x517,
            "className": "InvalidBytesLogFileChecksum",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Invalid bytes log file checksum error class",
            "tags": ["event", "checksum", "invalid", "error"],
            "sourceName": "integrity_guard",
            "timeToLive": 300,
            "priority": 3
        }

    def test_scenario_tampering_detection_and_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = InvalidBytesLogFileChecksum(**self.baseData)
            node = BytesLogFile(id=580, readOnly=False, className="SystemFile", classId=22, classCode=0x220)
            trustedChecksum = node.checksum

            assert err.verify_instance_checksum(node, trustedChecksum) == False

            node.priority = 3
            assert err.verify_instance_checksum(node, trustedChecksum) == True
            assert err.targetId == 580
            assert err.expectedChecksum == trustedChecksum
            assert err.actualChecksum == node.checksum

            assert err.treat() == True
            assert err.processed == True

        assert err.lock() == True
        assert err.verify_instance_checksum(node, "0" * 64) == False
        with self.assertRaises(PermissionError):
            err.expectedChecksum = "0" * 64

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = InvalidBytesLogFileChecksum(**self.baseData)

        try:
            raise err
        except InvalidBytesLogFileChecksum as caughtError:
            assert caughtError.id == 7701
            assert caughtError.expectedChecksum == "a" * 64
            assert "expectedChecksum:" in str(caughtError)

        with self.assertRaises(FileAccessError):
            raise err
        with self.assertRaises(ClassAccessError):
            raise err
        with self.assertRaises(ClassAccessEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(BytesLogFileError):
            raise err
        with self.assertRaises(Error):
            raise err
        with self.assertRaises(Exception):
            raise err
        
    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceErr = InvalidBytesLogFileChecksum(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = InvalidBytesLogFileChecksum.__init_from_dict__(exportedDict)
        fromJsonErr = InvalidBytesLogFileChecksum.__init_from_json__(exportedJson)
        fromBytesErr = InvalidBytesLogFileChecksum.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, InvalidBytesLogFileChecksum)
            assert isinstance(reconstructed, FileAccessError)
            assert reconstructed.expectedChecksum == sourceErr.expectedChecksum
            assert reconstructed.actualChecksum == sourceErr.actualChecksum

        targetErr = InvalidBytesLogFileChecksum(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = InvalidBytesLogFileChecksum(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        tamperedDict = transmittedDict.copy()
        tamperedDict["actualChecksum"] = "f" * 64
        tamperedErr = InvalidBytesLogFileChecksum(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = InvalidBytesLogFileChecksum(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.actualChecksum = "c" * 64
            differences = original.diff(cloneErr)
            assert differences["actualChecksum"] == {"old": "b" * 64, "new": "c" * 64}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidBytesLogFileChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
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
            eventType="fileAccessError_identity",
            event="invalid bytes log file checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidFileChecksum_identity",
            description="instance of invalid bytes log file checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFileChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid bytes log file checksum error_identity",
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
                received = InvalidBytesLogFileChecksum.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = InvalidBytesLogFileChecksum.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = InvalidBytesLogFileChecksum(readOnly=False)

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
        for mother in (InvalidBytesFileChecksum, InvalidLogFileChecksum, BytesLogFileAccessError):
            with self.assertRaises(mother):
                raise InvalidBytesLogFileChecksum()


    """bytes scenarios"""
    def test_scenario_real_bytes_log_then_png_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "réglages été.log")
            targetFile = BytesLogFile(filePath=filePath, readOnly=False)
            instance = InvalidBytesLogFileChecksum(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                ("2026-01-01T08:00:00.000000\tINFO\tsenna core\tété\n".encode(BYTES_ENCODING), True, "", False),
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = InvalidBytesLogFileChecksum.__init_from_bytes__(instance.to_bytes())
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
            instance = InvalidBytesLogFileChecksum(readOnly=False)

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

                received = InvalidBytesLogFileChecksum.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount