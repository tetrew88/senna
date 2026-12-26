"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileMetadataEvents.bytesConfigFileMetadataEvent import *

class Test_bytesConfigFileMetadataEvent_s(unittest.TestCase):
    """
        security testing class of the BytesConfigFileMetadataEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed metadataField/modifiedKeys, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = BytesConfigFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["secretKey"],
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
            targetClassUuid="locked-metadata-uuid-1234",
            targetClassName="LockedMetadataFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=221,
            eventType="bytesConfigFileMetadataEvent",
            event="Locked bytes config file metadata event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="BytesConfigFileMetadataEvent",
            description="Locked bytes config file metadata event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="BytesConfigFileMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Bytes config file metadata event class",
            tags=["file", "bytes", "metadata", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = BytesConfigFileMetadataEvent(
            id=2,
            metadataField="description",
            modifiedKeys=[],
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
                setattr(self.lockedEvent, attrName, maliciousValue)

        attackerInstance = BytesConfigFile(id=666, className="AttackerFile", classId=99, classCode=0x666)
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
        evt = BytesConfigFileMetadataEvent(
            id=10,
            metadataField="extraData",
            modifiedKeys=["token"],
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
            targetClassUuid="trusted-metadata-uuid",
            targetClassName="TrustedMetadataFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=321,
            eventType="bytesConfigFileMetadataEvent",
            event="Trusted bytes config file metadata event",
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
            ("targetFileName", "spoofed.bin"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = BytesConfigFileMetadataEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(BytesConfigFile(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataEvent_identity",
            event="bytes config file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of bytes config file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file metadata event_identity",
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
            target = BytesConfigFileMetadataEvent(readOnly=False)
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
            target = BytesConfigFileMetadataEvent(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataEvent.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = BytesConfigFileMetadataEvent.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    def test_security_external_reference_cannot_modify_modifiedKeys(self):
        data = ["description"]
        instance = BytesConfigFileMetadataEvent(modifiedKeys=data, readOnly=True)
        checksum = instance.checksum

        data.append("intrus")

        assert instance.checksum == checksum
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance = BytesConfigFileMetadataEvent(readOnly=False)
        instance.modifiedKeys = data
        instance.lock()
        checksum = instance.checksum

        data.append("intrus")

        assert instance.checksum == checksum


    """bytes security"""
    def test_security_target_bytes_readonly_bypass_attempts(self):
        instance = BytesConfigFileMetadataEvent(targetBytesIsAnalyzed=True, targetBytesFormat="png", targetBytesIsBinary=True, readOnly=True)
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
            instance = BytesConfigFileMetadataEvent(readOnly=False)
            assert instance.set_target_from_file(BytesConfigFile(filePath=filePath)) == True

        assert instance.targetConfigIsValid == True
        for exported in (instance.to_json(), str(instance), repr(instance), instance.to_bytes().decode(BYTES_ENCODING)):
            assert "valeur-secrete" not in exported
            assert "jeton-secret" not in exported
            assert b"jeton-secret".hex() not in exported


    """config security"""
    def test_security_target_config_readonly_bypass_attempts(self):
        instance = BytesConfigFileMetadataEvent(targetConfigIsValid=True, targetConfigFormat="bytes", targetConfigIsComplete=True, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetConfigIsValid", False), ("targetConfigFormat", "forged"), ("targetConfigIsComplete", False)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(BytesConfigFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_basic_file_is_refused(self):
        instance = BytesConfigFileMetadataEvent(readOnly=False)
        checksum = instance.checksum

        notConformFile = BytesConfigFile(id=666)
        notConformFile._configFormat = 123
        assert instance.set_target_from_file(notConformFile) == False

        for notBytesConfigFile in (BytesFile(id=666), ConfigFile(id=666), File(id=666), MainClass(id=666), {"filePath": "forged.bin"}, None):
            assert instance.set_target_from_file(notBytesConfigFile) == False
            assert instance.set_target_from_instance(notBytesConfigFile) == False

        assert instance.checksum == checksum