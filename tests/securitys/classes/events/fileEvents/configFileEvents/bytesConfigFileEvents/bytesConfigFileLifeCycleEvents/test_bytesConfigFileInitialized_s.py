"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileInitialized import *


class Test_bytesConfigFileInitialized_s(unittest.TestCase):
    """
        security testing class of the BytesConfigFileInitialized

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventInitialized = BytesConfigFileInitialized(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="locked-initialized-uuid-1234",
            targetClassName="LockedInitializedFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=211,
            eventType="bytesConfigFileLifeCycleEvent",
            event="Locked bytes config file initialized event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="BytesConfigFileInitialized",
            description="Locked bytes config file initialized event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="BytesConfigFileInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="Bytes config file initialized event class",
            tags=["file", "bytes", "initialized", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventInitialized = BytesConfigFileInitialized(
            id=2,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=10,
            targetClassUuid="writable-initialized-uuid",
            targetClassName="WritableInitializedFile",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("targetFilePath", "forged/path.bin"),
            ("targetFileName", "forged.bin"),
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
                setattr(self.lockedEventInitialized, attrName, maliciousValue)

        attackerInstance = BytesConfigFile(id=666, className="AttackerFile", classId=99, classCode=0x666)
        assert self.lockedEventInitialized.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventInitialized.set_target_from_file(attackerInstance) == False
        assert self.lockedEventInitialized.targetFileSize == 100
        assert self.lockedEventInitialized.targetId == 42

        assert self.lockedEventInitialized.treat() == False
        assert self.lockedEventInitialized.untreat() == False
        assert self.lockedEventInitialized.update({"targetId": 999, "readOnly": False}) == False
        assert self.lockedEventInitialized.readOnly == True

        maliciousDict = self.writableEventInitialized.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventInitialized.from_dict(maliciousDict) == False
        assert self.lockedEventInitialized.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventInitialized.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventInitialized.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEventInitialized.uuid
        originalChecksum = self.writableEventInitialized.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventInitialized, attrName, forgedValue)

        assert self.writableEventInitialized.uuid == originalUuid
        assert self.writableEventInitialized.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventInitialized.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventInitialized.from_bytes(badBytes) == False

        originalTargetId = self.writableEventInitialized.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEventInitialized.update(pollutionPayload) == False
        assert self.writableEventInitialized.targetId == originalTargetId
        assert self.writableEventInitialized.readOnly == False

        corruptedDateDict = self.writableEventInitialized.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventInitialized.from_dict(corruptedDateDict) == False


    def test_security_oversized_payload_resilience(self):
        largeName = "I" * 100_000
        self.writableEventInitialized.targetClassName = largeName
        assert len(self.writableEventInitialized.targetClassName) == 100_000
        assert self.writableEventInitialized.isConform == True
        assert isinstance(self.writableEventInitialized.to_bytes(), bytes)


    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = BytesConfigFileInitialized(
            id=10,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=55,
            targetClassUuid="trusted-initialized-uuid",
            targetClassName="TrustedInitializedFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=311,
            eventType="bytesConfigFileLifeCycleEvent",
            event="Trusted bytes config file initialized event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("targetFileSize", 101),
            ("targetFileName", "spoofed.bin"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-initialized-uuid"),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = BytesConfigFileInitialized(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(BytesConfigFile(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileInitialized(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            eventType="fileLifeCycleEvent_identity",
            event="bytes config file initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInitialized_identity",
            description="instance of bytes config file initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file initialized event_identity",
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
            "targetBytesIsAnalyzed",
            "targetBytesFormat",
            "targetBytesIsBinary",
            "targetConfigIsValid",
            "targetConfigFormat",
            "targetConfigIsComplete",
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
            target = BytesConfigFileInitialized(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "targetBytesIsAnalyzed",
            "targetBytesFormat",
            "targetBytesIsBinary",
            "targetConfigIsValid",
            "targetConfigFormat",
            "targetConfigIsComplete",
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
            target = BytesConfigFileInitialized(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            BytesConfigFileInitialized.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = BytesConfigFileInitialized.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    """bytes security"""
    def test_security_target_bytes_readonly_bypass_attempts(self):
        instance = BytesConfigFileInitialized(targetBytesIsAnalyzed=True, targetBytesFormat="png", targetBytesIsBinary=True, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetBytesIsAnalyzed", False), ("targetBytesFormat", "forged"), ("targetBytesIsBinary", False)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(BytesConfigFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_bytes_values_never_in_event(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "secrets.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"password": "valeur-secrete", "nested": {"token": "jeton-secret"}}')
            instance = BytesConfigFileInitialized(readOnly=False)
            assert instance.set_target_from_file(BytesConfigFile(filePath=filePath)) == True

        assert instance.targetConfigIsValid == True
        for exported in (instance.to_json(), str(instance), repr(instance), instance.to_bytes().decode(BYTES_ENCODING)):
            assert "valeur-secrete" not in exported
            assert "jeton-secret" not in exported
            assert b"jeton-secret".hex() not in exported


    """config security"""
    def test_security_target_config_readonly_bypass_attempts(self):
        instance = BytesConfigFileInitialized(targetConfigIsValid=True, targetConfigFormat="bytes", targetConfigIsComplete=True, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetConfigIsValid", False), ("targetConfigFormat", "forged"), ("targetConfigIsComplete", False)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(BytesConfigFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_basic_file_is_refused(self):
        instance = BytesConfigFileInitialized(readOnly=False)
        checksum = instance.checksum

        notConformFile = BytesConfigFile(id=666)
        notConformFile._configFormat = 123
        assert instance.set_target_from_file(notConformFile) == False

        for notBytesConfigFile in (BytesFile(id=666), ConfigFile(id=666), File(id=666), MainClass(id=666), {"filePath": "forged.bin"}, None):
            assert instance.set_target_from_file(notBytesConfigFile) == False
            assert instance.set_target_from_instance(notBytesConfigFile) == False

        assert instance.checksum == checksum