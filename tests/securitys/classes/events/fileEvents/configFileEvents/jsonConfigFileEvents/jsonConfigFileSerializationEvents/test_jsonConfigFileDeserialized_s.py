"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileDeserialized import *

class Test_jsonConfigFileDeserialized_s(unittest.TestCase):
    """
        security testing class of the JsonConfigFileDeserialized

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed format/target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventDeserialized = JsonConfigFileDeserialized(
            id=1,
            serializationFormat="json",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="locked-deserialized-uuid-1234",
            targetClassName="LockedDeserializedFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=210,
            eventType="jsonConfigFileDeserialized",
            event="Locked json config file deserialized event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="JsonConfigFileDeserialized",
            description="Locked json config file deserialized event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="JsonConfigFileDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="Json config file deserialized event class",
            tags=["file", "json", "deserialized", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventDeserialized = JsonConfigFileDeserialized(
            id=2,
            serializationFormat="dict",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=10,
            targetClassUuid="writable-deserialized-uuid",
            targetClassName="WritableDeserializedFile",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("serializationFormat", "bytes"),
            ("targetFilePath", "forged/path.json"),
            ("targetFileName", "forged.json"),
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
                setattr(self.lockedEventDeserialized, attrName, maliciousValue)

        attackerInstance = JsonConfigFile(id=666, className="AttackerFile", classId=99, classCode=0x666)
        assert self.lockedEventDeserialized.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventDeserialized.set_target_from_file(attackerInstance) == False
        assert self.lockedEventDeserialized.targetFileSize == 100
        assert self.lockedEventDeserialized.targetId == 42
        assert self.lockedEventDeserialized.serializationFormat == "json"

        assert self.lockedEventDeserialized.treat() == False
        assert self.lockedEventDeserialized.untreat() == False
        assert self.lockedEventDeserialized.update({"serializationFormat": "bytes", "readOnly": False}) == False
        assert self.lockedEventDeserialized.readOnly == True

        maliciousDict = self.writableEventDeserialized.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventDeserialized.from_dict(maliciousDict) == False
        assert self.lockedEventDeserialized.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventDeserialized.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventDeserialized.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEventDeserialized.uuid
        originalChecksum = self.writableEventDeserialized.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventDeserialized, attrName, forgedValue)

        assert self.writableEventDeserialized.uuid == originalUuid
        assert self.writableEventDeserialized.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventDeserialized.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventDeserialized.from_bytes(badBytes) == False

        originalFormat = self.writableEventDeserialized.serializationFormat
        pollutionPayload = {
            "_serializationFormat": "malicious_bin",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEventDeserialized.update(pollutionPayload) == False
        assert self.writableEventDeserialized.serializationFormat == originalFormat
        assert self.writableEventDeserialized.readOnly == False

        corruptedDateDict = self.writableEventDeserialized.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventDeserialized.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeFormat = "D" * 100_000
        self.writableEventDeserialized.serializationFormat = largeFormat
        assert len(self.writableEventDeserialized.serializationFormat) == 100_000
        assert self.writableEventDeserialized.isConform == True
        assert isinstance(self.writableEventDeserialized.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = JsonConfigFileDeserialized(
            id=10,
            serializationFormat="json",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=55,
            targetClassUuid="trusted-deserialized-uuid",
            targetClassName="TrustedDeserializedFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=310,
            eventType="jsonConfigFileDeserialized",
            event="Trusted json config file deserialized event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("serializationFormat", "bytes"),
            ("targetFileSize", 101),
            ("targetFileName", "spoofed.json"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-deserialized-uuid"),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = JsonConfigFileDeserialized(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(JsonConfigFile(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileDeserialized(
            serializationFormat="json_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            eventType="fileSerializationEvent_identity",
            event="json config file deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeserialized_identity",
            description="instance of json config file deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file deserialized event_identity",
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
            "serializationFormat",
            "targetJsonIsValid",
            "targetJsonRootType",
            "targetJsonLength",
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
            target = JsonConfigFileDeserialized(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "serializationFormat",
            "targetJsonIsValid",
            "targetJsonRootType",
            "targetJsonLength",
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
            target = JsonConfigFileDeserialized(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            JsonConfigFileDeserialized.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = JsonConfigFileDeserialized.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    """json security"""
    def test_security_target_json_readonly_bypass_attempts(self):
        instance = JsonConfigFileDeserialized(targetJsonIsValid=True, targetJsonRootType="object", targetJsonLength=2, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetJsonIsValid", False), ("targetJsonRootType", "forged"), ("targetJsonLength", 999)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(JsonConfigFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_json_values_never_in_event(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "secrets.json")
            FileTool.write_file(filePath, '{"password": "valeur-secrete", "nested": {"token": "jeton-secret"}}')
            instance = JsonConfigFileDeserialized(readOnly=False)
            assert instance.set_target_from_file(JsonConfigFile(filePath=filePath)) == True

        assert instance.targetJsonLength == 2
        for exported in (instance.to_json(), str(instance), repr(instance), instance.to_bytes().decode(BYTES_ENCODING)):
            assert "valeur-secrete" not in exported
            assert "jeton-secret" not in exported


    """config security"""
    def test_security_target_config_readonly_bypass_attempts(self):
        instance = JsonConfigFileDeserialized(targetConfigIsValid=True, targetConfigFormat="json", targetConfigIsComplete=True, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetConfigIsValid", False), ("targetConfigFormat", "forged"), ("targetConfigIsComplete", False)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(JsonConfigFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_basic_file_is_refused(self):
        instance = JsonConfigFileDeserialized(readOnly=False)
        checksum = instance.checksum

        notConformFile = JsonConfigFile(id=666)
        notConformFile._configFormat = 123
        assert instance.set_target_from_file(notConformFile) == False

        for notJsonConfigFile in (JsonFile(id=666), ConfigFile(id=666), File(id=666), MainClass(id=666), {"filePath": "forged.json"}, None):
            assert instance.set_target_from_file(notJsonConfigFile) == False
            assert instance.set_target_from_instance(notJsonConfigFile) == False

        assert instance.checksum == checksum