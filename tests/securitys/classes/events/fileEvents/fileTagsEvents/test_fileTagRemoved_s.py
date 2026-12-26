"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileTagsEvents.fileTagRemoved import *

class Test_fileTagRemoved_s(unittest.TestCase):
    """
        security testing class of the FileTagRemoved

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed targetTag/tagAction, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on tag & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventTagRemoved = FileTagRemoved(
            id=1,
            targetTag="security_verified",
            tagAction="removed",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="locked-tag-removed-uuid-1234",
            targetClassName="LockedTagRemovedFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=214,
            eventType="fileTagRemoved",
            event="Locked file tag removed event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="FileTagRemoved",
            description="Locked file tag removed event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="FileTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="File tag removed event class",
            tags=["file", "tag", "removed", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventTagRemoved = FileTagRemoved(
            id=2,
            targetTag="temp_tag",
            tagAction="removed",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=10,
            targetClassUuid="writable-tag-removed-uuid",
            targetClassName="WritableTagRemovedFile",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("targetTag", "forged_tag"),
            ("tagAction", "added"),
            ("targetFilePath", "forged/path.txt"),
            ("targetFileName", "forged.txt"),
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
                setattr(self.lockedEventTagRemoved, attrName, maliciousValue)

        attackerInstance = File(id=666, className="AttackerFile", classId=99, classCode=0x666)
        assert self.lockedEventTagRemoved.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventTagRemoved.set_target_from_file(attackerInstance) == False
        assert self.lockedEventTagRemoved.targetFileSize == 100
        assert self.lockedEventTagRemoved.targetId == 42
        assert self.lockedEventTagRemoved.targetTag == "security_verified"
        assert self.lockedEventTagRemoved.tagAction == "removed"

        assert self.lockedEventTagRemoved.treat() == False
        assert self.lockedEventTagRemoved.untreat() == False

        assert self.lockedEventTagRemoved.update({
            "targetTag": "forged_tag",
            "tagAction": "added",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedEventTagRemoved.targetTag == "security_verified"
        assert self.lockedEventTagRemoved.tagAction == "removed"
        assert self.lockedEventTagRemoved.readOnly == True

        maliciousDict = self.writableEventTagRemoved.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventTagRemoved.from_dict(maliciousDict) == False
        assert self.lockedEventTagRemoved.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventTagRemoved.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventTagRemoved.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableEventTagRemoved.eventDatetime
        originalUuid = self.writableEventTagRemoved.uuid
        originalChecksum = self.writableEventTagRemoved.checksum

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
                setattr(self.writableEventTagRemoved, attrName, forgedValue)

        assert self.writableEventTagRemoved.eventDatetime == originalEventDatetime
        assert self.writableEventTagRemoved.uuid == originalUuid
        assert self.writableEventTagRemoved.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventTagRemoved.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventTagRemoved.from_bytes(badBytes) == False

        originalTargetTag = self.writableEventTagRemoved.targetTag
        originalTagAction = self.writableEventTagRemoved.tagAction
        pollutionPayload = {
            "_targetTag": "forged_tag",
            "_tagAction": "forged_action",
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedEventTagRemoved",
            "checksum": "forged-checksum"
        }

        assert self.writableEventTagRemoved.update(pollutionPayload) == False
        assert self.writableEventTagRemoved.targetTag == originalTargetTag
        assert self.writableEventTagRemoved.tagAction == originalTagAction
        assert self.writableEventTagRemoved.readOnly == False

        corruptedDateDict = self.writableEventTagRemoved.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventTagRemoved.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeTag = "R" * 100_000
        self.writableEventTagRemoved.targetTag = largeTag
        assert len(self.writableEventTagRemoved.targetTag) == 100_000
        assert self.writableEventTagRemoved.isConform == True
        assert isinstance(self.writableEventTagRemoved.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = FileTagRemoved(
            id=10,
            targetTag="trusted_removed_tag",
            tagAction="removed",
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=55,
            targetClassUuid="trusted-tag-removed-uuid",
            targetClassName="TrustedTagRemovedFile",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=314,
            eventType="fileTagRemoved",
            event="Trusted file tag removed event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("targetTag", "spoofed_removed_tag"),
            ("tagAction", "added"),
            ("targetFileSize", 101),
            ("targetFileName", "spoofed.txt"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-tag-removed-uuid"),
            ("targetClassName", "SpoofedTagRemovedFile"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 315),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = FileTagRemoved(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = File(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            event="file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file tag removed event_identity",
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
            target = FileTagRemoved(readOnly=False)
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
            target = FileTagRemoved(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            FileTagRemoved.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = FileTagRemoved.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
