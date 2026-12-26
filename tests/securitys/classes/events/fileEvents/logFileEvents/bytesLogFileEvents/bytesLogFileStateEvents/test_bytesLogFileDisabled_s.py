"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileDisabled import *

class Test_bytesLogFileDisabled_s(unittest.TestCase):
    """
        security testing class of the BytesLogFileDisabled

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed stateName/oldState/newState, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventDisabled = BytesLogFileDisabled(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            targetClassUuid="locked-disabled-uuid-1234",
            targetClassName="LockedDisabledFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=204,
            eventType="bytesLogFileDisabled",
            event="Locked bytes log file disabled event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="BytesLogFileDisabled",
            description="Locked bytes log file disabled event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="BytesLogFileDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="Bytes log file disabled event class",
            tags=["file", "bytes", "disabled", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventDisabled = BytesLogFileDisabled(
            id=2,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            targetClassUuid="writable-disabled-uuid",
            targetClassName="WritableDisabledFile",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("stateName", "readOnly"),
            ("oldState", "False"),
            ("newState", "True"),
            ("targetFilePath", "forged/path.log"),
            ("targetFileName", "forged.log"),
            ("targetFileSize", 999),
            ("targetFileChecksum", "0000000000000000000000000000000000000000000000000000000000000000"),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("targetClassName", "ForgedFile"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEventDisabled, attrName, maliciousValue)

        attackerInstance = BytesLogFile(id=666, className="AttackerFile", classId=99, classCode=0x666)
        assert self.lockedEventDisabled.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventDisabled.set_target_from_file(attackerInstance) == False
        assert self.lockedEventDisabled.targetFileSize == 100
        assert self.lockedEventDisabled.targetId == 42
        assert self.lockedEventDisabled.stateName == "isActive"

        assert self.lockedEventDisabled.treat() == False
        assert self.lockedEventDisabled.untreat() == False
        assert self.lockedEventDisabled.update({"newState": "True", "readOnly": False}) == False
        assert self.lockedEventDisabled.readOnly == True

        maliciousDict = self.writableEventDisabled.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventDisabled.from_dict(maliciousDict) == False
        assert self.lockedEventDisabled.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventDisabled.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventDisabled.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEventDisabled.uuid
        originalChecksum = self.writableEventDisabled.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventDisabled, attrName, forgedValue)

        assert self.writableEventDisabled.uuid == originalUuid
        assert self.writableEventDisabled.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventDisabled.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventDisabled.from_bytes(badBytes) == False

        originalNewState = self.writableEventDisabled.newState
        pollutionPayload = {
            "_stateName": "forged_state",
            "_newState": "True",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEventDisabled.update(pollutionPayload) == False
        assert self.writableEventDisabled.newState == originalNewState
        assert self.writableEventDisabled.readOnly == False

        corruptedDateDict = self.writableEventDisabled.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventDisabled.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "A" * 100_000
        self.writableEventDisabled.targetClassName = largeName
        assert len(self.writableEventDisabled.targetClassName) == 100_000
        assert self.writableEventDisabled.isConform == True
        assert isinstance(self.writableEventDisabled.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = BytesLogFileDisabled(
            id=10,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            targetClassUuid="trusted-disabled-uuid",
            targetClassName="TrustedDisabledFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=304,
            eventType="bytesLogFileDisabled",
            event="Trusted bytes log file disabled event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("stateName", "readOnly"),
            ("oldState", "False"),
            ("newState", "True"),
            ("targetFileSize", 101),
            ("targetFileName", "spoofed.log"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = BytesLogFileDisabled(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(BytesLogFile(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileDisabled(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            eventType="fileStateEvent_identity",
            event="bytes log file disabled_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDisabled_identity",
            description="instance of bytes log file disabled event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDisabled_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file disabled event_identity",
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
            "stateName",
            "oldState",
            "newState",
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
            target = BytesLogFileDisabled(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "stateName",
            "oldState",
            "newState",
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
            target = BytesLogFileDisabled(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            BytesLogFileDisabled.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = BytesLogFileDisabled.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    """bytes security"""
    def test_security_target_bytes_readonly_bypass_attempts(self):
        instance = BytesLogFileDisabled(targetBytesIsAnalyzed=True, targetBytesFormat="png", targetBytesIsBinary=True, readOnly=True)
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
            instance = BytesLogFileDisabled(readOnly=False)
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
        instance = BytesLogFileDisabled(targetLogIsValid=True, targetLogEntryCount=3, targetLogDamagedLineCount=0, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetLogIsValid", False), ("targetLogEntryCount", 999), ("targetLogDamagedLineCount", 999)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(BytesLogFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_basic_file_is_refused(self):
        instance = BytesLogFileDisabled(readOnly=False)
        checksum = instance.checksum

        notConformFile = BytesLogFile(id=666)
        notConformFile._logEntryCount = "bad_int"
        assert instance.set_target_from_file(notConformFile) == False

        for notBytesLogFile in (BytesFile(id=666), LogFile(id=666), File(id=666), MainClass(id=666), {"filePath": "forged.log"}, None):
            assert instance.set_target_from_file(notBytesLogFile) == False
            assert instance.set_target_from_instance(notBytesLogFile) == False

        assert instance.checksum == checksum