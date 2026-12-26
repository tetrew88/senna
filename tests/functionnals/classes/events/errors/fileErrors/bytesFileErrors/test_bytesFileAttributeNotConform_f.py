"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAttributeNotConform import *

class Test_bytesFileAttributeNotConform_f(unittest.TestCase):
    """
        functional testing class of the BytesFileAttributeNotConform

            test scenarios:
                1. BytesFileAttributeNotConform lifecycle & target binding via set_target_from_instance()
                2. Exception raising & multiple inheritance catching behavior (BytesFileAttributeNotConform, ClassAttributeNotConform, BytesFileError, BytesFileEvent, ClassError, ClassEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 9901,
            "attributeName": "priority",
            "expectedType": "int",
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/report.bin",
            "targetFileName": "report.bin",
            "targetFileSize": 100,
            "targetFileChecksum": "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            "targetId": 42,
            "targetClassUuid": "attr-not-conform-target-uuid-1234",
            "targetClassName": "SensorFile",
            "targetClassId": 15,
            "targetClassCode": 0x150,
            "eventId": 100001,
            "eventType": "bytesFileError",
            "event": "Attribute priority on SensorFile is not conform (expected int)",
            "subEvent": "typeValidationFailed",
            "eventCode": 422,
            "eventLevel": 2,
            "processed": False,
            "readOnly": False,
            "classType": "BytesFileAttributeNotConform",
            "description": "Bytes file attribute not conform error notification",
            "extraData": {"receivedValue": "high"},
            "classId": 129,
            "classLevel": 2,
            "classCode": 0x539,
            "className": "BytesFileAttributeNotConform",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Bytes file attribute not conform error class",
            "tags": ["event", "attribute", "conformity", "error"],
            "sourceName": "schema_validator",
            "timeToLive": 300,
            "priority": 2
        }

    def test_scenario_bytes_file_attribute_not_conform_lifecycle_and_target_binding(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = BytesFileAttributeNotConform(**self.baseData)
            assert err.isConform == True
            assert err.attributeName == "priority"
            assert err.expectedType == "int"

            targetInstance = BytesFile(id=800, readOnly=False, className="SystemFile", classId=22, classCode=0x220, filePath=__file__)
            assert err.set_target_from_instance(targetInstance) == True
            assert err.targetId == 800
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
            assert err.update({"attributeName": "timeToLive", "expectedType": "int", "processed": True}) == True
            assert err.attributeName == "timeToLive"
            assert err.processed == True

        assert err.lock() == True
        assert err.set_target_from_instance(targetInstance) == False
        assert err.update({"attributeName": "forged"}) == False
        with self.assertRaises(PermissionError):
            err.attributeName = "forged"

        assert err.unlock() == True
        assert err.untreat() == True

    def test_scenario_exception_raising_and_multiple_inheritance_catching(self):
        err = BytesFileAttributeNotConform(**self.baseData)

        try:
            raise err
        except BytesFileAttributeNotConform as caughtError:
            assert caughtError.id == 9901
            assert caughtError.attributeName == "priority"
            assert "attributeName: priority" in str(caughtError)

        with self.assertRaises(ClassAttributeNotConform):
            raise err
        with self.assertRaises(BytesFileError):
            raise err
        with self.assertRaises(BytesFileEvent):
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
        sourceErr = BytesFileAttributeNotConform(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = BytesFileAttributeNotConform.__init_from_dict__(exportedDict)
        fromJsonErr = BytesFileAttributeNotConform.__init_from_json__(exportedJson)
        fromBytesErr = BytesFileAttributeNotConform.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, BytesFileAttributeNotConform)
            assert isinstance(reconstructed, ClassAttributeNotConform)
            assert isinstance(reconstructed, BytesFileError)
            assert isinstance(reconstructed, Error)
            assert reconstructed.isConform == True
            assert reconstructed.attributeName == "priority"
            assert reconstructed.expectedType == "int"

        targetErr = BytesFileAttributeNotConform(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = BytesFileAttributeNotConform(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = BytesFileAttributeNotConform(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["attributeName"] = "forgedAttr"
        tamperedErr = BytesFileAttributeNotConform(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = BytesFileAttributeNotConform(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.expectedType = "float"
            differences = original.diff(cloneErr)
            assert differences["expectedType"] == {"old": "int", "new": "float"}


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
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
            eventType="fileError_identity",
            event="bytes file attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileAttributeNotConform_identity",
            description="instance of bytes file attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file attribute not conform error_identity",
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
                received = BytesFileAttributeNotConform.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = BytesFileAttributeNotConform.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = BytesFileAttributeNotConform(readOnly=False)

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
        for mother in (FileAttributeNotConform, BytesFileError,):
            with self.assertRaises(mother):
                raise BytesFileAttributeNotConform()


    """bytes scenarios"""
    def test_scenario_real_bytes_png_then_text_then_empty_then_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "données été.bin")
            targetFile = BytesFile(filePath=filePath, readOnly=False)
            instance = BytesFileAttributeNotConform(readOnly=False)

            for content, isAnalyzed, bytesFormat, isBinary in [
                (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", True, "png", True),
                ("été".encode(BYTES_ENCODING), True, "", False),
                (b"", True, "", False),
                (b"%PDF-1.7", True, "pdf", True),
            ]:
                assert BytesFileTool.write_bytes_file(filePath, content) == True
                assert targetFile.refresh() == True
                assert instance.set_target_from_file(targetFile) == True

                received = BytesFileAttributeNotConform.__init_from_bytes__(instance.to_bytes())
                assert received == instance
                assert received.targetFileSize == targetFile.fileSize
                assert received.targetBytesIsAnalyzed == isAnalyzed
                assert received.targetBytesFormat == bytesFormat
                assert received.targetBytesIsBinary == isBinary
