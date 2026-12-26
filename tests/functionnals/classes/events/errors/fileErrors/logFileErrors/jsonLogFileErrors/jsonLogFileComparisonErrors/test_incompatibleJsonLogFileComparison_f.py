"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.incompatibleJsonLogFileComparison import *

class Test_incompatibleJsonLogFileComparison_f(unittest.TestCase):
    """
        functional testing class of the IncompatibleJsonLogFileComparison

            test scenarios:
                1. IncompatibleJsonLogFileComparison lifecycle & dual binding via set_target_from_instance() and set_compared_from_instance()
                2. Exception raising & multiple inheritance catching behavior (IncompatibleJsonLogFileComparison, FileComparisonError, ClassComparisonError, ClassComparisonEvent, ClassError, JsonLogFileError, JsonLogFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8401,
            "comparedId": 99,
            "comparedClassUuid": "compared-target-uuid-5678",
            "comparedClassName": "NetworkPacket",
            "comparedClassId": 16,
            "comparedClassCode": 0x160,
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
            "targetClassUuid": "incompatible-comparison-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 85001,
            "eventType": "jsonLogFileComparisonError",
            "event": "Incompatible comparison between SensorFile and NetworkPacket",
            "subEvent": "classTypeMismatch",
            "eventCode": 422,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "IncompatibleJsonLogFileComparison",
            "description": "Incompatible json log file comparison error notification",
            "extraData": {"expectedFile": "SensorFile", "receivedFile": "NetworkPacket"},
            "classId": 114,
            "classLevel": 2,
            "classCode": 0x524,
            "className": "IncompatibleJsonLogFileComparison",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Incompatible json log file comparison error class",
            "tags": ["event", "comparison", "incompatible", "error"],
            "sourceName": "type_validator",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_incompatible_file_comparison_lifecycle_and_dual_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = IncompatibleJsonLogFileComparison(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "jsonLogFileComparisonError"
            assert err.comparedId == 99

            primaryInstance = JsonLogFile(id=650, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            secondaryInstance = JsonLogFile(id=651, readOnly=False, className="LogFile", classId=23, classCode=0x230)
            assert err.set_target_from_instance(primaryInstance) == True
            assert err.targetFilePath == primaryInstance.filePath
            assert err.targetFileName == primaryInstance.fileName
            assert err.targetFileSize == primaryInstance.fileSize
            assert err.targetFileChecksum == primaryInstance.fileChecksum
            assert err.set_compared_from_instance(secondaryInstance) == True
            assert err.targetId == 650
            assert err.comparedId == 651
            assert err.comparedClassUuid == secondaryInstance.uuid

            assert err.treat() == True
            assert err.processed == True
            assert err.untreat() == True
            assert err.processed == False

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({"subEvent": "schemaMismatch", "processed": True}) == True
            assert err.subEvent == "schemaMismatch"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_compared_from_instance(secondaryInstance) == False
        assert err.update({"comparedId": 999}) == False
        with self.assertRaises(PermissionError):
            err.comparedId = 999

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = IncompatibleJsonLogFileComparison(**self.baseData)

        try:
            raise err
        except IncompatibleJsonLogFileComparison as caughtError:
            assert caughtError.id == 8401
            assert caughtError.comparedId == 99
            assert "comparedId: 99" in str(caughtError)

        with self.assertRaises(FileComparisonError):
            raise err
        with self.assertRaises(ClassComparisonError):
            raise err
        with self.assertRaises(ClassComparisonEvent):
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
        sourceErr = IncompatibleJsonLogFileComparison(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = IncompatibleJsonLogFileComparison.__init_from_dict__(exportedDict)
        fromJsonErr = IncompatibleJsonLogFileComparison.__init_from_json__(exportedJson)
        fromBytesErr = IncompatibleJsonLogFileComparison.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, IncompatibleJsonLogFileComparison)
            assert isinstance(reconstructed, FileComparisonError)
            assert isinstance(reconstructed, JsonLogFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.comparedId == 99
            assert reconstructed.eventType == "jsonLogFileComparisonError"

        targetErr = IncompatibleJsonLogFileComparison(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = IncompatibleJsonLogFileComparison(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = IncompatibleJsonLogFileComparison(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["comparedId"] = 888
        tamperedErr = IncompatibleJsonLogFileComparison(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = IncompatibleJsonLogFileComparison(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedTypeMismatch"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "classTypeMismatch", "new": "resolvedTypeMismatch"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleJsonLogFileComparison(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonError_identity",
            event="incompatible json log file comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleFileComparison_identity",
            description="instance of incompatible json log file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleFileComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible json log file comparison error_identity",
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
                received = IncompatibleJsonLogFileComparison.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = IncompatibleJsonLogFileComparison.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = IncompatibleJsonLogFileComparison(readOnly=False)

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
        for mother in (IncompatibleJsonFileComparison, IncompatibleLogFileComparison, JsonLogFileComparisonError):
            with self.assertRaises(mother):
                raise IncompatibleJsonLogFileComparison()


    """json scenarios"""
    def test_scenario_real_json_lines_valid_then_broken_then_repaired(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "journal été.log")
            targetFile = JsonLogFile(filePath=filePath, readOnly=False)
            instance = IncompatibleJsonLogFileComparison(readOnly=False)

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

                received = IncompatibleJsonLogFileComparison.__init_from_bytes__(instance.to_bytes())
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
            instance = IncompatibleJsonLogFileComparison(readOnly=False)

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

                received = IncompatibleJsonLogFileComparison.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetLogIsValid == isValid
                assert received.targetLogEntryCount == entryCount
                assert received.targetLogDamagedLineCount == damagedLineCount