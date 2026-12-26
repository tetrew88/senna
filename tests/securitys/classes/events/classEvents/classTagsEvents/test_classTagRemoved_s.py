"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagRemoved import *

class Test_classTagRemoved_s(unittest.TestCase):
    """
        security testing class of the ClassTagRemoved

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed targetTag/tagAction, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on tag & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassTagRemoved = ClassTagRemoved(
            id=1,
            targetTag="security_verified",
            tagAction="removed",
            targetId=42,
            targetClassUuid="locked-tag-removed-uuid-1234",
            targetClassName="LockedTagRemovedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=214,
            eventType="classTagRemoved",
            event="Locked class tag removed event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassTagRemoved",
            description="Locked class tag removed event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="Class tag removed event class",
            tags=["class", "tag", "removed", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassTagRemoved = ClassTagRemoved(
            id=2,
            targetTag="temp_tag",
            tagAction="removed",
            targetId=10,
            targetClassUuid="writable-tag-removed-uuid",
            targetClassName="WritableTagRemovedClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("targetTag", "forged_tag"),
            ("tagAction", "added"),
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
                setattr(self.lockedClassTagRemoved, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassTagRemoved.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassTagRemoved.targetId == 42
        assert self.lockedClassTagRemoved.targetTag == "security_verified"
        assert self.lockedClassTagRemoved.tagAction == "removed"

        assert self.lockedClassTagRemoved.treat() == False
        assert self.lockedClassTagRemoved.untreat() == False

        assert self.lockedClassTagRemoved.update({
            "targetTag": "forged_tag",
            "tagAction": "added",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedClassTagRemoved.targetTag == "security_verified"
        assert self.lockedClassTagRemoved.tagAction == "removed"
        assert self.lockedClassTagRemoved.readOnly == True

        maliciousDict = self.writableClassTagRemoved.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassTagRemoved.from_dict(maliciousDict) == False
        assert self.lockedClassTagRemoved.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassTagRemoved.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassTagRemoved.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassTagRemoved.eventDatetime
        originalUuid = self.writableClassTagRemoved.uuid
        originalChecksum = self.writableClassTagRemoved.checksum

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
                setattr(self.writableClassTagRemoved, attrName, forgedValue)

        assert self.writableClassTagRemoved.eventDatetime == originalEventDatetime
        assert self.writableClassTagRemoved.uuid == originalUuid
        assert self.writableClassTagRemoved.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassTagRemoved.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassTagRemoved.from_bytes(badBytes) == False

        originalTargetTag = self.writableClassTagRemoved.targetTag
        originalTagAction = self.writableClassTagRemoved.tagAction
        pollutionPayload = {
            "_targetTag": "forged_tag",
            "_tagAction": "forged_action",
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassTagRemoved",
            "checksum": "forged-checksum"
        }

        assert self.writableClassTagRemoved.update(pollutionPayload) == False
        assert self.writableClassTagRemoved.targetTag == originalTargetTag
        assert self.writableClassTagRemoved.tagAction == originalTagAction
        assert self.writableClassTagRemoved.readOnly == False

        corruptedDateDict = self.writableClassTagRemoved.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassTagRemoved.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeTag = "R" * 100_000
        self.writableClassTagRemoved.targetTag = largeTag
        assert len(self.writableClassTagRemoved.targetTag) == 100_000
        assert self.writableClassTagRemoved.isConform == True
        assert isinstance(self.writableClassTagRemoved.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassTagRemoved(
            id=10,
            targetTag="trusted_removed_tag",
            tagAction="removed",
            targetId=55,
            targetClassUuid="trusted-tag-removed-uuid",
            targetClassName="TrustedTagRemovedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=314,
            eventType="classTagRemoved",
            event="Trusted class tag removed event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetTag", "spoofed_removed_tag"),
            ("tagAction", "added"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-tag-removed-uuid"),
            ("targetClassName", "SpoofedTagRemovedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 315),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassTagRemoved(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classTagsEvent_identity",
            event="class tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassTagRemoved_identity",
            description="instance of class tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class tag removed event_identity",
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
            target = ClassTagRemoved(readOnly=False)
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
            target = ClassTagRemoved(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            ClassTagRemoved.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = ClassTagRemoved.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
