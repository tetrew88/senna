"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.bytesFileLifeCycleError import *

class Test_bytesFileLifeCycleError_f(unittest.TestCase):
    """
        functional testing class of the BytesFileLifeCycleError

            test scenarios:
                1. BytesFileLifeCycleError lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (BytesFileLifeCycleError, ClassLifeCycleError, ClassLifeCycleEvent, ClassError, BytesFileError, BytesFileEvent, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 8501,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/report.bin",
            "targetFileName": "report.bin",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "lifecycle-error-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 86001,
            "eventType": "bytesFileLifeCycleError",
            "event": "Life cycle error on SensorFile",
            "subEvent": "lifeCycleAborted",
            "eventCode": 500,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "BytesFileLifeCycleError",
            "description": "Bytes file life cycle error notification",
            "extraData": {"phase": "update"},
            "classId": 115,
            "classLevel": 2,
            "classCode": 0x525,
            "className": "BytesFileLifeCycleError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes file life cycle error class",
            "tags": ["event", "lifecycle", "error"],
            "sourceName": "lifecycle_engine",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_bytes_file_lifecycle_error_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = BytesFileLifeCycleError(**self.baseData)
            assert err.isConform == True
            assert err.eventType == "bytesFileLifeCycleError"
            assert err.targetId == 42

            targetInstance = BytesFile(id=660, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 660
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
            assert err.update({"subEvent": "escalatedLifeCycleError", "processed": True}) == True
            assert err.subEvent == "escalatedLifeCycleError"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"subEvent": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.subEvent = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = BytesFileLifeCycleError(**self.baseData)

        try:
            raise err
        except BytesFileLifeCycleError as caughtError:
            assert caughtError.id == 8501
            assert caughtError.targetId == 42
            assert "targetId: 42" in str(caughtError)

        with self.assertRaises(ClassLifeCycleError):
            raise err
        with self.assertRaises(ClassLifeCycleEvent):
            raise err
        with self.assertRaises(ClassError):
            raise err
        with self.assertRaises(BytesFileError):
            raise err
        with self.assertRaises(BytesFileEvent):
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
        sourceErr = BytesFileLifeCycleError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = BytesFileLifeCycleError.__init_from_dict__(exportedDict)
        fromJsonErr = BytesFileLifeCycleError.__init_from_json__(exportedJson)
        fromBytesErr = BytesFileLifeCycleError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, BytesFileLifeCycleError)
            assert isinstance(reconstructed, ClassLifeCycleError)
            assert isinstance(reconstructed, ClassLifeCycleEvent)
            assert isinstance(reconstructed, ClassError)
            assert isinstance(reconstructed, BytesFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.targetId == 42
            assert reconstructed.eventType == "bytesFileLifeCycleError"

        targetErr = BytesFileLifeCycleError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = BytesFileLifeCycleError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = BytesFileLifeCycleError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["targetId"] = 888
        tamperedErr = BytesFileLifeCycleError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesFileLifeCycleError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.subEvent = "resolvedLifeCycle"
            differences = original.diff(cloneErr)
            assert differences["subEvent"] == {"old": "lifeCycleAborted", "new": "resolvedLifeCycle"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileLifeCycleError(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            eventType="fileLifeCycleError_identity",
            event="bytes file life cycle error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileLifeCycleError_identity",
            description="instance of bytes file life cycle error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLifeCycleError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes file life cycle error of the core_identity",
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
                received = BytesFileLifeCycleError.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesFileLifeCycleError.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesFileLifeCycleError(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    """heritage scenarios"""
    def test_scenario_caught_by_file_and_bytes_mothers(self):
        for mother in (FileLifeCycleError, BytesFileError,):
            with self.assertRaises(mother):
                raise BytesFileLifeCycleError()


    """bytes scenarios"""
    def test_scenario_real_bytes_png_then_text_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données été.bin")
            targetFile = BytesFile(filePath=filePath, readOnly=False)
            instance = BytesFileLifeCycleError(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                ("été".encode(BYTES_ENCODING), True, "", False),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesFileLifeCycleError.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetBytesIsAnalyzed == isAnalyzed
                assert received.targetBytesFormat == bytesFormat
                assert received.targetBytesIsBinary == isBinary
