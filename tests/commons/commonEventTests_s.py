"""extra import"""
import json
from datetime import datetime

"""core imports"""
from tests.commons.commonEventTests_u import *

class CommonEventTests_s:
    """
        security tests shared by all the events and errors

            each test class of an event inherit of this class and give:
                eventClass: class to test

            attributes:
                lockedInstance: readOnly instance, nobody can modify it
                writableInstance: instance which can be modified

            test scenarios:
                1. Read-only bypass attempts (setters, update, deserialization, treat, set_target_from_instance)
                2. Protected attributes tampering (uuid, checksum, datetimes...)
                3. Malicious & malformed payloads injection
                4. Missing or corrupted key: nothing is modified
                5. Oversized payload, special texts and extreme numbers resilience
                6. Checksum integrity: the modification of any attribute is detected
                7. Containers of a locked class cannot be modified
                8. Forged identity is rejected and a locked source stays locked
    """

    eventClass = None

    get_attributes = CommonEventTests_u.get_attributes
    get_value = CommonEventTests_u.get_value
    build_instance = CommonEventTests_u.build_instance

    def setUp(self):
        self.lockedInstance = self.build_instance(readOnly=True)
        self.writableInstance = self.build_instance()


    def test_security_readonly_bypass_attempts(self):
        checksum = self.lockedInstance.checksum
        forgedData = self.build_instance(position=1).to_dict()

        for name in self.get_attributes():
            with self.assertRaises(PermissionError, msg=name):
                setattr(self.lockedInstance, name, self.get_value(name, 1))

            assert self.lockedInstance.update({name: self.get_value(name, 1), "readOnly": False}) == False, name

        with self.assertRaises(PermissionError):
            self.lockedInstance.readOnly = False

        assert self.lockedInstance.treat() == False
        assert self.lockedInstance.untreat() == False
        assert self.lockedInstance.from_dict(forgedData) == False
        assert self.lockedInstance.from_json(json.dumps(forgedData)) == False
        assert self.lockedInstance.from_bytes(json.dumps(forgedData).encode(BYTES_ENCODING)) == False

        assert self.lockedInstance.readOnly == True
        assert self.lockedInstance.checksum == checksum


    def test_security_protected_attributes_tampering(self):
        checksum = self.writableInstance.checksum

        for name, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("strEventDatetime", "forged"),
            ("eventDatetimeIsoFormat", "forged"),
            ("instantiationDatetime", datetime(1999, 1, 1)),
            ("strInstantiationDatetime", "forged"),
            ("instantiationDatetimeIsoFormat", "forged"),
            ("strLastModificationDatetime", "forged"),
            ("lastModificationDatetimeIsoFormat", "forged"),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError, msg=name):
                setattr(self.writableInstance, name, forgedValue)

        assert self.writableInstance.checksum == checksum


    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.writableInstance.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableInstance.from_json(payload) == False, payload

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableInstance.from_bytes(badBytes) == False, badBytes

        # the private attributes and the calculated attributes are ignored
        pollution = {f"_{name}": self.get_value(name, 1) for name in self.get_attributes()}
        pollution.update({"_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged-checksum"})
        assert self.writableInstance.update(pollution) == False
        assert self.writableInstance.readOnly == False

        corruptedData = self.writableInstance.to_dict()
        corruptedData["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableInstance.from_dict(corruptedData) == False

        assert self.writableInstance.checksum == checksum


    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.build_instance(position=1).to_dict()
        checksum = self.writableInstance.checksum

        for name in [
            *self.get_attributes(), "readOnly", "eventDatetimeIsoFormat", "uuid",
            "instantiationDatetimeIsoFormat", "lastModificationDatetimeIsoFormat"
        ]:
            assert self.writableInstance.from_dict({key: value for key, value in data.items() if key != name}) == False, name
            assert self.writableInstance.checksum == checksum, name

            assert self.writableInstance.from_dict({**data, name: object()}) == False, name
            assert self.writableInstance.checksum == checksum, name


    def test_security_oversized_payload_resilience(self):
        for name, attributeType in self.get_attributes().items():
            if attributeType == str:
                setattr(self.writableInstance, name, "x" * 10_000)

        self.writableInstance.extraData = {f"key_{number}": number for number in range(1_000)}
        self.writableInstance.tags = [f"tag_{number}" for number in range(1_000)]

        assert self.writableInstance.isConform == True
        assert self.eventClass.__init_from_bytes__(self.writableInstance.to_bytes()) == self.writableInstance


    def test_security_special_values_are_kept_unchanged(self):
        specialTexts = "\n".join([
            "C:\\Users\\senna\\report.log", "/home/senna/report.log", "dossier été/rapport 日本.log", "undecodable\udce9.log",
            "Europe/Paris", "release+00:00", "26 décembre 2026", "1\u202f234\xa0jours", "12月26日"
        ])

        for name, attributeType in self.get_attributes().items():
            if attributeType == str:
                setattr(self.writableInstance, name, specialTexts)

        for rebuilt in (
            self.eventClass.__init_from_json__(self.writableInstance.to_json()),
            self.eventClass.__init_from_bytes__(self.writableInstance.to_bytes())
        ):
            assert rebuilt == self.writableInstance
            assert rebuilt.description == specialTexts
            assert rebuilt.checksum == self.writableInstance.checksum


    def test_security_integer_boundaries_resilience(self):
        for extremeValue in [0, 1, 2**31 - 1, 2**63 - 1]:
            for name, attributeType in self.get_attributes().items():
                # the levels are limited (0 to 3), the instanceVersion change at each modification
                if attributeType == int and name not in ("classLevel", "eventLevel", "priority", "instanceVersion"):
                    setattr(self.writableInstance, name, extremeValue)
                    assert getattr(self.writableInstance, name) == extremeValue, name

            assert self.writableInstance.isConform == True
            assert self.eventClass.__init_from_bytes__(self.writableInstance.to_bytes()) == self.writableInstance


    def test_security_checksum_tampering_detection(self):
        data = self.writableInstance.to_dict()

        for name in self.get_attributes():
            tampered = self.eventClass(readOnly=False)
            assert tampered.from_dict({**data, name: self.get_value(name, 1)}) == True, name
            assert tampered.checksum != data["checksum"], name

        secureClone = self.writableInstance.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.treat() == False


    def test_security_readonly_containers_cannot_be_mutated(self):
        checksum = self.lockedInstance.checksum

        for name, attributeType in self.get_attributes().items():
            if attributeType == dict:
                getattr(self.lockedInstance, name)["intrus"] = True
                self.lockedInstance.to_dict()[name]["intrus"] = True
            elif attributeType == list:
                getattr(self.lockedInstance, name).append("intrus")
                self.lockedInstance.to_dict()[name].append("intrus")

        # also in the containers of the containers
        self.lockedInstance.extraData["zone"]["name"] = "intrus"

        assert self.lockedInstance.checksum == checksum


    def test_security_external_reference_cannot_modify_the_class(self):
        for name, attributeType in self.get_attributes().items():
            if attributeType in (dict, list):
                value = self.get_value(name)
                instance = self.eventClass(**{name: value}, readOnly=True)
                value.clear()
                assert getattr(instance, name) == self.get_value(name), name

                value = self.get_value(name)
                setattr(self.writableInstance, name, value)
                value.clear()
                assert getattr(self.writableInstance, name) == self.get_value(name), name


    def test_security_forged_identity_is_rejected(self):
        data = self.lockedInstance.to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            self.eventClass.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        rebuilt = self.eventClass.__init_from_json__(self.lockedInstance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == self.lockedInstance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
