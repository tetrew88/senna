"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.incompatibleBytesLogFileComparison import *

class Test_incompatibleBytesLogFileComparison_s(unittest.TestCase):
    """
        security testing class of the IncompatibleBytesLogFileComparison

            test scenarios:
                1. Read-only bypass attempts (setters, set_compared_from_instance, update, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed comparedId/comparedClassUuid, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedError = IncompatibleBytesLogFileComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="locked-compared-uuid-5678",
            comparedClassName="LockedComparedFile",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            targetClassUuid="locked-incompatible-comparison-uuid-1234",
            targetClassName="LockedIncompatibleComparisonFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=316,
            eventType="bytesLogFileComparisonError",
            event="Locked incompatible bytes log file comparison error",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="IncompatibleBytesLogFileComparison",
            description="Locked incompatible bytes log file comparison error",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="IncompatibleBytesLogFileComparison",
            isActive=True,
            instanceVersion=1,
            classDescription="Incompatible bytes log file comparison error class",
            tags=["event", "comparison", "incompatible", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableError = IncompatibleBytesLogFileComparison(
            id=2,
            comparedId=50,
            comparedClassUuid="writable-compared-uuid",
            comparedClassName="WritableComparedFile",
            comparedClassId=8,
            comparedClassCode=0x80,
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
            targetId=10,
            targetClassUuid="writable-incompatible-comparison-uuid",
            targetClassName="WritableIncompatibleComparisonFile",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=317,
            eventType="bytesLogFileComparisonError",
            event="Writable incompatible bytes log file comparison error",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("comparedId", 999),
            ("comparedClassUuid", "forged-compared-uuid"),
            ("targetFilePath", "forged/path.log"),
            ("targetFileName", "forged.log"),
            ("targetFileSize", 999),
            ("targetFileChecksum", "0000000000000000000000000000000000000000000000000000000000000000"),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedError, attrName, maliciousValue)

        attackerInstance = BytesLogFile(id=666, className="AttackerFile", classId=99, classCode=0x666)
        assert self.lockedError.set_compared_from_instance(attackerInstance) == False
        assert self.lockedError.comparedId == 99

        assert self.lockedError.treat() == False
        assert self.lockedError.untreat() == False
        assert self.lockedError.update({"comparedId": 999, "readOnly": False}) == False
        assert self.lockedError.readOnly == True

        maliciousDict = self.writableError.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedError.from_dict(maliciousDict) == False
        assert self.lockedError.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedError.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedError.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableError.uuid
        originalChecksum = self.writableError.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableError, attrName, forgedValue)

        assert self.writableError.uuid == originalUuid
        assert self.writableError.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableError.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableError.from_bytes(badBytes) == False

        originalComparedName = self.writableError.comparedClassName
        pollutionPayload = {
            "_comparedClassName": "forged_compared",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableError.update(pollutionPayload) == False
        assert self.writableError.comparedClassName == originalComparedName
        assert self.writableError.readOnly == False

        corruptedDateDict = self.writableError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE file_errors;"
        assert self.writableError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeComparedName = "I" * 100_000
        self.writableError.comparedClassName = largeComparedName
        assert len(self.writableError.comparedClassName) == 100_000
        assert self.writableError.isConform == True
        assert isinstance(self.writableError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = IncompatibleBytesLogFileComparison(
            id=10,
            comparedId=77,
            comparedClassUuid="trusted-compared-uuid",
            comparedClassName="TrustedComparedFile",
            comparedClassId=14,
            comparedClassCode=0x140,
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
            targetId=55,
            targetClassUuid="trusted-incompatible-comparison-uuid",
            targetClassName="TrustedIncompatibleComparisonFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=416,
            eventType="bytesLogFileComparisonError",
            event="Trusted incompatible bytes log file comparison error",
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]
        assert err.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("comparedId", 78),
            ("comparedClassName", "spoofed_compared"),
            ("targetFileSize", 101),
            ("targetFileName", "spoofed.log"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = IncompatibleBytesLogFileComparison(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        secureClone = err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_compared_from_instance(BytesLogFile(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleBytesLogFileComparison(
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
            event="incompatible bytes log file comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleFileComparison_identity",
            description="instance of incompatible bytes log file comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleFileComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible bytes log file comparison error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_security_readonly_containers_cannot_be_mutated(self):
        instance = self.build_identity_instance(readOnly=True)
        checksum = instance.checksum

        instance.extraData["intrus"] = True
        instance.tags.append("intrus")
        instance.to_dict()["tags"].append("intrus")
        instance.to_dict()["extraData"]["intrus"] = True

        assert instance.checksum == checksum


    def test_security_readonly_nested_extraData_cannot_be_mutated(self):
        instance = self.build_identity_instance()
        instance.extraData = {"audit": {"history": [1]}}
        instance.lock()
        checksum = instance.checksum

        instance.extraData["audit"]["history"].append(2)

        assert instance.checksum == checksum


    def test_security_from_dict_missing_key_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        requiredKeys = [
            "comparedId",
            "comparedClassUuid",
            "comparedClassName",
            "comparedClassId",
            "comparedClassCode",
            "targetBytesIsAnalyzed",
            "targetBytesFormat",
            "targetBytesIsBinary",
            "targetLogIsValid",
            "targetLogEntryCount",
            "targetLogDamagedLineCount",
            "targetFilePath",
            "targetFileName",
            "targetFileSize",
            "targetFileChecksum",
            "targetId",
            "targetClassUuid",
            "targetClassName",
            "targetClassId",
            "targetClassCode",
            "eventId",
            "eventType",
            "event",
            "subEvent",
            "eventCode",
            "eventLevel",
            "processed",
            "eventDatetimeIsoFormat",
            "id",
            "readOnly",
            "classId",
            "classType",
            "classCode",
            "classLevel",
            "className",
            "classDescription",
            "description",
            "extraData",
            "tags",
            "sourceName",
            "timeToLive",
            "priority",
            "isActive",
            "uuid",
            "instantiationDatetimeIsoFormat",
            "lastModificationDatetimeIsoFormat",
            "instanceVersion",
        ]

        for key in requiredKeys:
            target = IncompatibleBytesLogFileComparison(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "comparedId",
            "comparedClassUuid",
            "comparedClassName",
            "comparedClassId",
            "comparedClassCode",
            "targetBytesIsAnalyzed",
            "targetBytesFormat",
            "targetBytesIsBinary",
            "targetLogIsValid",
            "targetLogEntryCount",
            "targetLogDamagedLineCount",
            "targetFilePath",
            "targetFileName",
            "targetFileSize",
            "targetFileChecksum",
            "targetId",
            "targetClassUuid",
            "targetClassName",
            "targetClassId",
            "targetClassCode",
            "eventId",
            "eventType",
            "event",
            "subEvent",
            "eventCode",
            "eventLevel",
            "processed",
            "eventDatetimeIsoFormat",
            "id",
            "readOnly",
            "classId",
            "classType",
            "classCode",
            "classLevel",
            "className",
            "classDescription",
            "description",
            "extraData",
            "tags",
            "sourceName",
            "timeToLive",
            "priority",
            "isActive",
            "uuid",
            "instantiationDatetimeIsoFormat",
            "lastModificationDatetimeIsoFormat",
            "instanceVersion",
        ]

        for key in corruptedKeys:
            target = IncompatibleBytesLogFileComparison(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            IncompatibleBytesLogFileComparison.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = IncompatibleBytesLogFileComparison.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    """bytes security"""
    def test_security_target_bytes_readonly_bypass_attempts(self):
        instance = IncompatibleBytesLogFileComparison(targetBytesIsAnalyzed=True, targetBytesFormat="png", targetBytesIsBinary=True, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetBytesIsAnalyzed", False), ("targetBytesFormat", "forged"), ("targetBytesIsBinary", False)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(BytesLogFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_log_content_never_in_event(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "secrets.log")
            assert BytesLogFileTool.append_log_entry(filePath, "password: valeur-secrete".encode(BYTES_ENCODING), level="ERROR", sourceName="compte-secret") == True
            assert FileTool.append_file(filePath, "jeton-secret\n") == True
            instance = IncompatibleBytesLogFileComparison(readOnly=False)
            assert instance.set_target_from_file(BytesLogFile(filePath=filePath)) == True

            assert instance.targetLogEntryCount == 1
            assert instance.targetLogDamagedLineCount == 1
            for exported in (instance.to_json(), str(instance), repr(instance), instance.to_bytes().decode(BYTES_ENCODING)):
                assert "valeur-secrete" not in exported
                assert "compte-secret" not in exported
                assert "jeton-secret" not in exported
                assert "valeur-secrete".encode(BYTES_ENCODING).hex() not in exported


    """log security"""
    def test_security_target_log_readonly_bypass_attempts(self):
        instance = IncompatibleBytesLogFileComparison(targetLogIsValid=True, targetLogEntryCount=3, targetLogDamagedLineCount=0, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetLogIsValid", False), ("targetLogEntryCount", 999), ("targetLogDamagedLineCount", 999)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(BytesLogFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_basic_file_is_refused(self):
        instance = IncompatibleBytesLogFileComparison(readOnly=False)
        checksum = instance.checksum

        notConformFile = BytesLogFile(id=666)
        notConformFile._logEntryCount = "bad_int"
        assert instance.set_target_from_file(notConformFile) == False

        for notBytesLogFile in (BytesFile(id=666), LogFile(id=666), File(id=666), MainClass(id=666), {"filePath": "forged.log"}, None):
            assert instance.set_target_from_file(notBytesLogFile) == False
            assert instance.set_target_from_instance(notBytesLogFile) == False

        assert instance.checksum == checksum