"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileCloned import *

class Test_jsonConfigFileCloned_s(unittest.TestCase):
    """
        security testing class of the JsonConfigFileCloned

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, set_clone_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed clone/target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventCloned = JsonConfigFileCloned(
            id=1,
            cloneId=99,
            cloneUuid="locked-clone-uuid-5678",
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
            targetClassUuid="locked-cloned-uuid-1234",
            targetClassName="LockedClonedFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=208,
            eventType="jsonConfigFileLifeCycleEvent",
            event="Locked json config file cloned event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=201,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="JsonConfigFileCloned",
            description="Locked json config file cloned event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="JsonConfigFileCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="Json config file cloned event class",
            tags=["file", "json", "cloned", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventCloned = JsonConfigFileCloned(
            id=2,
            cloneId=20,
            cloneUuid="writable-clone-uuid",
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
            targetClassUuid="writable-cloned-uuid",
            targetClassName="WritableClonedFile",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("cloneId", 999),
            ("cloneUuid", "forged-clone-uuid"),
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
                setattr(self.lockedEventCloned, attrName, maliciousValue)

        attackerInstance = JsonConfigFile(id=666, className="AttackerFile", classId=99, classCode=0x666)
        assert self.lockedEventCloned.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventCloned.set_target_from_file(attackerInstance) == False
        assert self.lockedEventCloned.targetFileSize == 100
        assert self.lockedEventCloned.set_clone_from_instance(attackerInstance) == False
        assert self.lockedEventCloned.targetId == 42
        assert self.lockedEventCloned.cloneId == 99

        assert self.lockedEventCloned.treat() == False
        assert self.lockedEventCloned.untreat() == False
        assert self.lockedEventCloned.update({"cloneId": 999, "targetId": 999, "readOnly": False}) == False
        assert self.lockedEventCloned.readOnly == True

        maliciousDict = self.writableEventCloned.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventCloned.from_dict(maliciousDict) == False
        assert self.lockedEventCloned.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventCloned.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventCloned.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEventCloned.uuid
        originalChecksum = self.writableEventCloned.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventCloned, attrName, forgedValue)

        assert self.writableEventCloned.uuid == originalUuid
        assert self.writableEventCloned.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventCloned.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventCloned.from_bytes(badBytes) == False

        originalCloneId = self.writableEventCloned.cloneId
        pollutionPayload = {
            "_cloneId": 999,
            "_cloneUuid": "forged-clone-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEventCloned.update(pollutionPayload) == False
        assert self.writableEventCloned.cloneId == originalCloneId
        assert self.writableEventCloned.readOnly == False

        corruptedDateDict = self.writableEventCloned.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventCloned.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeUuid = "U" * 100_000
        self.writableEventCloned.cloneUuid = largeUuid
        assert len(self.writableEventCloned.cloneUuid) == 100_000
        assert self.writableEventCloned.isConform == True
        assert isinstance(self.writableEventCloned.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = JsonConfigFileCloned(
            id=10,
            cloneId=77,
            cloneUuid="trusted-clone-uuid",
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
            targetClassUuid="trusted-cloned-uuid",
            targetClassName="TrustedClonedFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=308,
            eventType="jsonConfigFileLifeCycleEvent",
            event="Trusted json config file cloned event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("cloneId", 78),
            ("cloneUuid", "spoofed-clone-uuid"),
            ("targetFileSize", 101),
            ("targetFileName", "spoofed.json"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = JsonConfigFileCloned(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attacker = JsonConfigFile(id=666)
        assert secureClone.set_target_from_instance(attacker) == False
        assert secureClone.set_clone_from_instance(attacker) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            eventType="fileLifeCycleEvent_identity",
            event="json config file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of json config file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file cloned event_identity",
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
            "cloneId",
            "cloneUuid",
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
            target = JsonConfigFileCloned(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "cloneId",
            "cloneUuid",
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
            target = JsonConfigFileCloned(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            JsonConfigFileCloned.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = JsonConfigFileCloned.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    """json security"""
    def test_security_target_json_readonly_bypass_attempts(self):
        instance = JsonConfigFileCloned(targetJsonIsValid=True, targetJsonRootType="object", targetJsonLength=2, readOnly=True)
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
            instance = JsonConfigFileCloned(readOnly=False)
            assert instance.set_target_from_file(JsonConfigFile(filePath=filePath)) == True

        assert instance.targetJsonLength == 2
        for exported in (instance.to_json(), str(instance), repr(instance), instance.to_bytes().decode(BYTES_ENCODING)):
            assert "valeur-secrete" not in exported
            assert "jeton-secret" not in exported


    """config security"""
    def test_security_target_config_readonly_bypass_attempts(self):
        instance = JsonConfigFileCloned(targetConfigIsValid=True, targetConfigFormat="json", targetConfigIsComplete=True, readOnly=True)
        checksum = instance.checksum

        for attrName, maliciousValue in [("targetConfigIsValid", False), ("targetConfigFormat", "forged"), ("targetConfigIsComplete", False)]:
            with self.assertRaises(PermissionError):
                setattr(instance, attrName, maliciousValue)

            assert instance.update({attrName: maliciousValue}) == False

        assert instance.set_target_from_file(JsonConfigFile(id=666)) == False
        assert instance.checksum == checksum


    def test_security_basic_file_is_refused(self):
        instance = JsonConfigFileCloned(readOnly=False)
        checksum = instance.checksum

        notConformFile = JsonConfigFile(id=666)
        notConformFile._configFormat = 123
        assert instance.set_target_from_file(notConformFile) == False

        for notJsonConfigFile in (JsonFile(id=666), ConfigFile(id=666), File(id=666), MainClass(id=666), {"filePath": "forged.json"}, None):
            assert instance.set_target_from_file(notJsonConfigFile) == False
            assert instance.set_target_from_instance(notJsonConfigFile) == False

        assert instance.checksum == checksum