"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.event import *

class Test_event_s(unittest.TestCase):
    """
        security testing class of the Event

            test scenarios:
                1. Read-only bypass attempts (setters, update, treat/untreat, deserialization)
                2. Protected event & system attributes tampering (eventDatetime, strEventDatetime, eventDatetimeIsoFormat, uuid, checksum)
                3. Malicious & malformed payloads injection (corrupted JSON/bytes, invalid ISO dates, attribute pollution)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on event fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = Event(
            id=1,
            eventId=100,
            eventType="securityAlert",
            event="Unauthorized access attempt",
            subEvent="sshBruteForce",
            eventDatetime=datetime.now(),
            eventCode=401,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="Event",
            description="Locked security event",
            extraData={"ip": "192.168.1.50"},
            classId=10,
            classLevel=3,
            classCode=0x401,
            className="SecurityEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Security event class",
            tags=["security", "critical"],
            sourceName="firewall_node",
            timeToLive=300,
            priority=3
        )

        self.writableEvent = Event(
            id=2,
            eventId=200,
            eventType="infoEvent",
            event="Standard log",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        # 1. Tentatives via tous les setters publics d'Event
        readonlySetters = [
            ("eventId", 999),
            ("eventType", "forgedType"),
            ("event", "forged message"),
            ("subEvent", "forgedSubEvent"),
            ("eventCode", 0),
            ("eventLevel", 0),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvent, attrName, maliciousValue)

        # 2. Tentatives via les méthodes de mutation et désérialisation
        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.processed == False

        assert self.lockedEvent.update({
            "eventId": 999,
            "eventLevel": 0,
            "processed": True,
            "readOnly": False
        }) == False
        assert self.lockedEvent.eventId == 100
        assert self.lockedEvent.eventLevel == 3
        assert self.lockedEvent.readOnly == True

        maliciousDict = self.writableEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEvent.from_dict(maliciousDict) == False
        assert self.lockedEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableEvent.eventDatetime
        originalUuid = self.writableEvent.uuid
        originalChecksum = self.writableEvent.checksum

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
                setattr(self.writableEvent, attrName, forgedValue)

        assert self.writableEvent.eventDatetime == originalEventDatetime
        assert self.writableEvent.uuid == originalUuid
        assert self.writableEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        # 1. JSON malformés et types non-dict
        corruptedInputs = [
            "",
            "{invalid_json",
            "[]",
            "null",
            "12345",
            '"just_a_string"',
        ]

        for payload in corruptedInputs:
            assert self.writableEvent.from_json(payload) == False

        # 2. Bytes invalides (non UTF-8 / tronqués)
        invalidBytesPayloads = [
            b"\xff\xfe\xfd",
            b"\x80\x81\x82",
            b"{incomplete",
            b"",
        ]

        for badBytes in invalidBytesPayloads:
            assert self.writableEvent.from_bytes(badBytes) == False

        # 3. Tentative de pollution d'attributs privés via update()
        originalEventDatetime = self.writableEvent.eventDatetime
        pollutionPayload = {
            "_eventDatetime": datetime(1999, 1, 1),
            "eventDatetime": datetime(1999, 1, 1),
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedEvent",
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.eventDatetime == originalEventDatetime
        assert self.writableEvent.readOnly == False

        # 4. Injection de date ISO corrompue dans from_dict()
        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeMessage = "X" * 100_000
        self.writableEvent.event = largeMessage
        assert len(self.writableEvent.event) == 100_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = Event(
            id=10,
            eventId=777,
            eventType="authEvent",
            event="User login",
            subEvent="adminLogin",
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        # Altération de chaque champ spécifique à Event et vérification que le checksum change
        sensitiveEventMutations = [
            ("eventId", 778),
            ("eventType", "authEventTampered"),
            ("event", "Admin login bypassed"),
            ("subEvent", "rootLogin"),
            ("eventCode", 500),
            ("eventLevel", 3),
            ("processed", True),
            ("eventDatetimeIsoFormat", "2026-01-01T00:00:01"),
        ]

        for field, alteredValue in sensitiveEventMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = Event(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        # Vérifie que clone(readOnly=True) produit un événement verrouillé non modifiable
        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.treat() == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return Event(
            eventId=1,
            eventType="event_identity",
            event="event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="Event_identity",
            description="instance of event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="Event_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all event of the core_identity",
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
            target = Event(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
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
            target = Event(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            Event.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = Event.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


