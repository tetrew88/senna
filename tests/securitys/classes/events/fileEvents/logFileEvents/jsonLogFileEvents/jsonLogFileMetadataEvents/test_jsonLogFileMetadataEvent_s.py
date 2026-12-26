"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileMetadataEvent import *

class Test_jsonLogFileMetadataEvent_s(unittest.TestCase):
    """
        security testing class of the JsonLogFileMetadataEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed metadataField/modifiedKeys, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = JsonLogFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["secretKey"],
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="locked-metadata-uuid-1234",
            targetClassName="LockedMetadataFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=221,
            eventType="jsonLogFileMetadataEvent",
            event="Locked json log file metadata event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="JsonLogFileMetadataEvent",
            description="Locked json log file metadata event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="JsonLogFileMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Json log file metadata event class",
            tags=["file", "json", "metadata", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = JsonLogFileMetadataEvent(
            id=2,
            metadataField="description",
            modifiedKeys=[],
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=10,
            targetClassUuid="writable-metadata-uuid",
            targetClassName="WritableMetadataFile",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("metadataField", "forgedField"),
            ("modifiedKeys", ["forgedKey"]),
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
                setattr(self.lockedEvent, attrName, maliciousValue)

        attackerInstance = JsonLogFile(id=666, className="AttackerFile", classId=99, classCode=0x666)
        assert self.lockedEvent.set_target_from_instance(attackerInstance) == False
        assert self.lockedEvent.set_target_from_file(attackerInstance) == False
        assert self.lockedEvent.targetFileSize == 100
        assert self.lockedEvent.targetId == 42
        assert self.lockedEvent.metadataField == "extraData"

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"metadataField": "forged", "readOnly": False}) == False
        assert self.lockedEvent.readOnly == True

        maliciousDict = self.writableEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEvent.from_dict(maliciousDict) == False
        assert self.lockedEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEvent.uuid
        originalChecksum = self.writableEvent.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEvent, attrName, forgedValue)

        assert self.writableEvent.uuid == originalUuid
        assert self.writableEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEvent.from_bytes(badBytes) == False

        originalField = self.writableEvent.metadataField
        pollutionPayload = {
            "_metadataField": "forged_field",
            "_modifiedKeys": ["forged_key"],
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.metadataField == originalField
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeKeys = [f"key_{i}" for i in range(10_000)]
        self.writableEvent.modifiedKeys = largeKeys
        assert len(self.writableEvent.modifiedKeys) == 10_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = JsonLogFileMetadataEvent(
            id=10,
            metadataField="extraData",
            modifiedKeys=["token"],
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=55,
            targetClassUuid="trusted-metadata-uuid",
            targetClassName="TrustedMetadataFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=321,
            eventType="jsonLogFileMetadataEvent",
            event="Trusted json log file metadata event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("metadataField", "description"),
            ("modifiedKeys", ["adminToken"]),
            ("targetFileSize", 101),
            ("targetFileName", "spoofed.log"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = JsonLogFileMetadataEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(JsonLogFile(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataEvent_identity",
            event="json log file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of json log file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file metadata event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_security_readonly_containers_cannot_be_mutated(self):
        instance = self.build_identity_instance(readOnly=True)
        checksum = instance.checksum

        instance.modifiedKeys.append("intrus")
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
            "metadataField",
            "modifiedKeys",
            "targetJsonIsValid",
            "targetJsonRootType",
            "targetJsonLength",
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
            target = JsonLogFileMetadataEvent(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "metadataField",
            "modifiedKeys",
            "targetJsonIsValid",
            "targetJsonRootType",
            "targetJsonLength",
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
            target = JsonLogFileMetadataEvent(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = JsonLogFileMetadataEvent.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    def test_security_external_reference_cannot_modify_modifiedKeys(self):
        data = ["description"]
        instance = JsonLogFileMetadataEvent(modifiedKeys=data, readOnly=True)
        checksum = instance.checksum

        data.append("intrus")

        assert instance.checksum == checksum
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance = JsonLogFileMetadataEvent(readOnly=False)
        instance.modifiedKeys = data
        instance.lock()
        checksum = instance.checksum

        data.append("intrus")

        assert instance.checksum == checksum


    """json security"""
    def test_security_target_json_readonly_bypass_attempts(self):
        instance = JsonLogFileMetadataEvent(targetJsonIsValid=True, targetJsonRootType="lines", targetJsonLength=2, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetJsonIsValid", False), ("targetJsonRootType", "forged"), ("targetJsonLength", 999)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(JsonLogFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_log_content_never_in_event(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "secrets.log")
            assert JsonLogFileTool.append_log_entry(filePath, "password: valeur-secrete", level="ERROR", sourceName="compte-secret", extraData={"token": "jeton-secret"}) == True
            assert FileTool.append_file(filePath, "jeton-secret\n") == True
            instance = JsonLogFileMetadataEvent(readOnly=False)
            assert instance.set_target_from_file(JsonLogFile(filePath=filePath)) == True

            assert instance.targetLogEntryCount == 1
            assert instance.targetLogDamagedLineCount == 1
            for exported in (instance.to_json(), str(instance), repr(instance), instance.to_bytes().decode(BYTES_ENCODING)):
                assert "valeur-secrete" not in exported
                assert "compte-secret" not in exported
                assert "jeton-secret" not in exported


    """log security"""
    def test_security_target_log_readonly_bypass_attempts(self):
        instance = JsonLogFileMetadataEvent(targetLogIsValid=True, targetLogEntryCount=3, targetLogDamagedLineCount=0, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetLogIsValid", False), ("targetLogEntryCount", 999), ("targetLogDamagedLineCount", 999)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(JsonLogFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_basic_file_is_refused(self):
        instance = JsonLogFileMetadataEvent(readOnly=False)
        checksum = instance.checksum

        notConformFile = JsonLogFile(id=666)
        notConformFile._logEntryCount = "bad_int"
        assert instance.set_target_from_file(notConformFile) == False

        for notJsonLogFile in (JsonFile(id=666), LogFile(id=666), File(id=666), MainClass(id=666), {"filePath": "forged.log"}, None):
            assert instance.set_target_from_file(notJsonLogFile) == False
            assert instance.set_target_from_instance(notJsonLogFile) == False

        assert instance.checksum == checksum