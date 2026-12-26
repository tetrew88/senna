"""extra import"""
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileModificationDatetime import *

class Test_failedGetJsonLogFileModificationDatetime_f(unittest.TestCase):
    """
        functional testing class of the FailedGetJsonLogFileModificationDatetime

            test scenarios:
                1. FailedGetJsonLogFileModificationDatetime lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (FailedGetJsonLogFileModificationDatetime, FileInformationError, FileAccessError, ClassAccessError, ClassAccessEvent, ClassError, JsonLogFileError, JsonLogFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 7801,
            "accessorName": "diagnostic_agent",
            "accessType": "get",
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/report.log",
            "targetFileName": "report.log",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "failed-get-file-modification-datetime-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 79001,
            "eventType": "jsonLogFileInformationError",
            "event": "Failed to get the fileModificationDatetime of SensorFile",
            "subEvent": "searchAborted",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "FailedGetJsonLogFileModificationDatetime",
            "description": "Failed get json log file modification datetime error notification",
            "extraData": {"reason": "corrupted_attributes"},
            "classId": 108,
            "classLevel": 2,
            "classCode": 0x518,
            "className": "FailedGetJsonLogFileModificationDatetime",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Failed get json log file modification datetime error class",
            "tags": ["event", "get", "failed", "error"],
            "sourceName": "accessor_service",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_failed_get_file_modification_datetime_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = FailedGetJsonLogFileModificationDatetime(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "jsonLogFileInformationError"
            assert err.accessorName == "diagnostic_agent"
            assert err.accessType == "get"

            targetInstance = JsonLogFile(id=590, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 590
            assert err.targetClassUuid == targetInstance.uuid
            assert err.targetFilePath == targetInstance.filePath
            assert err.targetFileName == targetInstance.fileName
            assert err.targetFileSize == targetInstance.fileSize
            assert err.targetFileChecksum == targetInstance.fileChecksum

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "retryScheduled", "processed": True}) == True
            assert err.subEvent == "retryScheduled"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"accessorName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.accessorName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = FailedGetJsonLogFileModificationDatetime(**self.baseData)

        try:
            raise err
        except FailedGetJsonLogFileModificationDatetime as caughtError:
            assert caughtError.id == 7801
            assert caughtError.accessorName == "diagnostic_agent"
            assert "accessorName: diagnostic_agent" in str(caughtError)

        with self.assertRaises(FileInformationError):
            raise err
        with self.assertRaises(FileAccessError):
            raise err
        with self.assertRaises(ClassAccessError):
            raise err
        with self.assertRaises(ClassAccessEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(JsonLogFileError):
            raise err
        with self.assertRaises(JsonLogFileEvent):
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
        sourceErr = FailedGetJsonLogFileModificationDatetime(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = FailedGetJsonLogFileModificationDatetime.__init_from_dict__(exportedDict)
        fromJsonErr = FailedGetJsonLogFileModificationDatetime.__init_from_json__(exportedJson)
        fromBytesErr = FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, FailedGetJsonLogFileModificationDatetime)
            assert isinstance(reconstructed, FileInformationError)
            assert isinstance(reconstructed, FileAccessError)
            assert isinstance(reconstructed, JsonLogFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.accessorName == "diagnostic_agent"
            assert reconstructed.eventType == "jsonLogFileInformationError"

        targetErr = FailedGetJsonLogFileModificationDatetime(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = FailedGetJsonLogFileModificationDatetime(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = FailedGetJsonLogFileModificationDatetime(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["accessorName"] = "forged_accessor"
        tamperedErr = FailedGetJsonLogFileModificationDatetime(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = FailedGetJsonLogFileModificationDatetime(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedSearch"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "searchAborted", "new": "resolvedSearch"}


    """json log file scenarios"""
    def test_scenario_real_file_operation(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "rapport été.log")
            assert FileTool.get_file_modification_datetime(filePath) is None

            targetFile = JsonLogFile(filePath=filePath)
            err = FailedGetJsonLogFileModificationDatetime(accessorName="FileTool", readOnly=False)
            assert err.set_target_from_file(targetFile) == True

            received = FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(err.to_bytes())
            assert received == err
            assert received.accessType == "get"
            assert received.targetFilePath == targetFile.filePath
            assert received.targetFileSize == -1


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetJsonLogFileModificationDatetime(
            accessorName="_identity",
            accessType="get_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            eventType="fileInformationError_identity",
            event="failed get json log file modification datetime_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileModificationDatetime_identity",
            description="instance of failed get json log file modification datetime error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileModificationDatetime_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get json log file modification datetime error_identity",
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
                received = FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = FailedGetJsonLogFileModificationDatetime.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = FailedGetJsonLogFileModificationDatetime(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_json_and_log_mothers(self):
        for mother in (FailedGetJsonFileModificationDatetime, FailedGetLogFileModificationDatetime, JsonLogFileInformationError):
            with self.assertRaises(mother):
                raise FailedGetJsonLogFileModificationDatetime()


    """json scenarios"""
    def test_scenario_real_json_lines_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = FailedGetJsonLogFileModificationDatetime(readOnly=False)

            assert JsonLogFileTool.append_log_entry(filePath, "démarrage", extraData={"zone": "été"}) == True
            validContent = FileTool.read_file(filePath)

            for content, isValid, rootType, length in [
                (validContent, True, "lines", 1),
                (validContent + '{"level": \n', False, "lines", 1),
                (validContent + validContent, True, "lines", 2),
                ("", True, "lines", 0),
            ]:
                assert FileTool.write_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetJsonIsValid == isValid
                assert received.targetJsonRootType == rootType
                assert received.targetJsonLength == length


    """log scenarios"""
    def test_scenario_real_log_filled_then_damaged_then_not_analyzed(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = FailedGetJsonLogFileModificationDatetime(readOnly=False)

            for step, isValid, entryCount, damagedLineCount in [
                ("file not found", False, -1, -1),
                ("first entry", True, 1, 0),
                ("second entry", True, 2, 0),
                ("damaged line", False, 2, 1),
                ("log not analyzed", False, -1, -1),
            ]:
                if step in ("first entry", "second entry"):
                    assert JsonLogFileTool.append_log_entry(filePath, "démarrage réussi", level="INFO", sourceName="capteur") == True
                elif step == "damaged line":
                    assert FileTool.append_file(filePath, "ligne abîmée\n") == True
                elif step == "log not analyzed":
                    targetFile.includeChecksum = False

                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = FailedGetJsonLogFileModificationDatetime.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount