"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagsEvent import *

class Test_bytesLogFileTagsEvent_s(unittest.TestCase):
    """
        security testing class of the BytesLogFileTagsEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed tagAction/targetTag, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on tag & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventTagsEvent = BytesLogFileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="security_verified",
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
            targetClassUuid="locked-tags-uuid-1234",
            targetClassName="LockedTagsFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=212,
            eventType="bytesLogFileTagsEvent",
            event="Locked bytes log file tags event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="BytesLogFileTagsEvent",
            description="Locked bytes log file tags event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="BytesLogFileTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Bytes log file tags event class",
            tags=["file", "bytes", "tags", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventTagsEvent = BytesLogFileTagsEvent(
            id=2,
            tagAction="removed",
            targetTag="temp_tag",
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
            targetClassUuid="writable-tags-uuid",
            targetClassName="WritableTagsFile",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("tagAction", "removed"),
            ("targetTag", "forged_tag"),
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
                setattr(self.lockedEventTagsEvent, attrName, maliciousValue)

        attackerInstance = BytesLogFile(id=666, className="AttackerFile", classId=99, classCode=0x666)
        assert self.lockedEventTagsEvent.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventTagsEvent.set_target_from_file(attackerInstance) == False
        assert self.lockedEventTagsEvent.targetFileSize == 100
        assert self.lockedEventTagsEvent.targetId == 42
        assert self.lockedEventTagsEvent.tagAction == "added"
        assert self.lockedEventTagsEvent.targetTag == "security_verified"

        assert self.lockedEventTagsEvent.treat() == False
        assert self.lockedEventTagsEvent.untreat() == False

        assert self.lockedEventTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "forged_tag",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedEventTagsEvent.tagAction == "added"
        assert self.lockedEventTagsEvent.targetTag == "security_verified"
        assert self.lockedEventTagsEvent.readOnly == True

        maliciousDict = self.writableEventTagsEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventTagsEvent.from_dict(maliciousDict) == False
        assert self.lockedEventTagsEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventTagsEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventTagsEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableEventTagsEvent.eventDatetime
        originalUuid = self.writableEventTagsEvent.uuid
        originalChecksum = self.writableEventTagsEvent.checksum

        protectedAttributes = [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("strEventDatetime", "tampered date"),
            ("eventDatetimeIsoFormat", "1999-01-01T00:00:00"),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]

        for attrName, forgedValue in protectedAttributes:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventTagsEvent, attrName, forgedValue)

        assert self.writableEventTagsEvent.eventDatetime == originalEventDatetime
        assert self.writableEventTagsEvent.uuid == originalUuid
        assert self.writableEventTagsEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventTagsEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventTagsEvent.from_bytes(badBytes) == False

        originalTagAction = self.writableEventTagsEvent.tagAction
        originalTargetTag = self.writableEventTagsEvent.targetTag
        pollutionPayload = {
            "_tagAction": "forged_action",
            "_targetTag": "forged_tag",
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedEventTagsFile",
            "checksum": "forged-checksum"
        }

        assert self.writableEventTagsEvent.update(pollutionPayload) == False
        assert self.writableEventTagsEvent.tagAction == originalTagAction
        assert self.writableEventTagsEvent.targetTag == originalTargetTag
        assert self.writableEventTagsEvent.readOnly == False

        corruptedDateDict = self.writableEventTagsEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventTagsEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeTag = "T" * 100_000
        self.writableEventTagsEvent.targetTag = largeTag
        assert len(self.writableEventTagsEvent.targetTag) == 100_000
        assert self.writableEventTagsEvent.isConform == True
        assert isinstance(self.writableEventTagsEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = BytesLogFileTagsEvent(
            id=10,
            tagAction="added",
            targetTag="trusted_tag",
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
            targetClassUuid="trusted-tags-uuid",
            targetClassName="TrustedTagsFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=312,
            eventType="bytesLogFileTagsEvent",
            event="Trusted bytes log file tags event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("tagAction", "removed"),
            ("targetTag", "spoofed_tag"),
            ("targetFileSize", 101),
            ("targetFileName", "spoofed.log"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-tags-uuid"),
            ("targetClassName", "SpoofedTagsFile"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 313),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = BytesLogFileTagsEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = BytesLogFile(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsEvent_identity",
            event="bytes log file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of bytes log file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file tags event_identity",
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
            "tagAction",
            "targetTag",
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
            target = BytesLogFileTagsEvent(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "tagAction",
            "targetTag",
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
            target = BytesLogFileTagsEvent(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            BytesLogFileTagsEvent.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = BytesLogFileTagsEvent.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    """bytes security"""
    def test_security_target_bytes_readonly_bypass_attempts(self):
        instance = BytesLogFileTagsEvent(targetBytesIsAnalyzed=True, targetBytesFormat="png", targetBytesIsBinary=True, readOnly=True)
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
            instance = BytesLogFileTagsEvent(readOnly=False)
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
        instance = BytesLogFileTagsEvent(targetLogIsValid=True, targetLogEntryCount=3, targetLogDamagedLineCount=0, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetLogIsValid", False), ("targetLogEntryCount", 999), ("targetLogDamagedLineCount", 999)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(BytesLogFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_basic_file_is_refused(self):
        instance = BytesLogFileTagsEvent(readOnly=False)
        checksum = instance.checksum

        notConformFile = BytesLogFile(id=666)
        notConformFile._logEntryCount = "bad_int"
        assert instance.set_target_from_file(notConformFile) == False

        for notBytesLogFile in (BytesFile(id=666), LogFile(id=666), File(id=666), MainClass(id=666), {"filePath": "forged.log"}, None):
            assert instance.set_target_from_file(notBytesLogFile) == False
            assert instance.set_target_from_instance(notBytesLogFile) == False

        assert instance.checksum == checksum