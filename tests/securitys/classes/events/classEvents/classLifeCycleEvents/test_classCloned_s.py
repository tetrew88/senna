"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCloned import *

class Test_classCloned_s(unittest.TestCase):
    """
        security testing class of the ClassCloned

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, set_clone_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed clone/target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassCloned = ClassCloned(
            id=1,
            cloneId=99,
            cloneUuid="locked-clone-uuid-5678",
            targetId=42,
            targetClassUuid="locked-cloned-uuid-1234",
            targetClassName="LockedClonedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=208,
            eventType="classLifeCycleEvent",
            event="Locked class cloned event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=201,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassCloned",
            description="Locked class cloned event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="Class cloned event class",
            tags=["class", "cloned", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassCloned = ClassCloned(
            id=2,
            cloneId=20,
            cloneUuid="writable-clone-uuid",
            targetId=10,
            targetClassUuid="writable-cloned-uuid",
            targetClassName="WritableClonedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("cloneId", 999),
            ("cloneUuid", "forged-clone-uuid"),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("targetClassName", "ForgedClass"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedClassCloned, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassCloned.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassCloned.set_clone_from_instance(attackerInstance) == False
        assert self.lockedClassCloned.targetId == 42
        assert self.lockedClassCloned.cloneId == 99

        assert self.lockedClassCloned.treat() == False
        assert self.lockedClassCloned.untreat() == False
        assert self.lockedClassCloned.update({"cloneId": 999, "targetId": 999, "readOnly": False}) == False
        assert self.lockedClassCloned.readOnly == True

        maliciousDict = self.writableClassCloned.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassCloned.from_dict(maliciousDict) == False
        assert self.lockedClassCloned.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassCloned.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassCloned.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableClassCloned.uuid
        originalChecksum = self.writableClassCloned.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableClassCloned, attrName, forgedValue)

        assert self.writableClassCloned.uuid == originalUuid
        assert self.writableClassCloned.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassCloned.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassCloned.from_bytes(badBytes) == False

        originalCloneId = self.writableClassCloned.cloneId
        pollutionPayload = {
            "_cloneId": 999,
            "_cloneUuid": "forged-clone-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableClassCloned.update(pollutionPayload) == False
        assert self.writableClassCloned.cloneId == originalCloneId
        assert self.writableClassCloned.readOnly == False

        corruptedDateDict = self.writableClassCloned.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassCloned.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeUuid = "U" * 100_000
        self.writableClassCloned.cloneUuid = largeUuid
        assert len(self.writableClassCloned.cloneUuid) == 100_000
        assert self.writableClassCloned.isConform == True
        assert isinstance(self.writableClassCloned.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassCloned(
            id=10,
            cloneId=77,
            cloneUuid="trusted-clone-uuid",
            targetId=55,
            targetClassUuid="trusted-cloned-uuid",
            targetClassName="TrustedClonedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=308,
            eventType="classLifeCycleEvent",
            event="Trusted class cloned event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("cloneId", 78),
            ("cloneUuid", "spoofed-clone-uuid"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassCloned(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attacker = MainClass(id=666)
        assert secureClone.set_target_from_instance(attacker) == False
        assert secureClone.set_clone_from_instance(attacker) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassCloned(
            cloneId=1,
            cloneUuid="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classLifeCycleEvent_identity",
            event="class cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassCloned_identity",
            description="instance of class cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class cloned event_identity",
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
            target = ClassCloned(readOnly=False)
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
            target = ClassCloned(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            ClassCloned.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = ClassCloned.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
