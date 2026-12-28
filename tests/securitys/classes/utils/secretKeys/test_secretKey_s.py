"""extra import"""
import json
import unittest

"""core imports"""
from classes.utils.secretKeys.secretKey import *

class Test_secretKey_s(unittest.TestCase):
    """
        security testing class of the SecretKey

            test scenarios:
                1. The value is never exported
                2. The value is never in an error message
                3. A saved class can not bring a value
                4. Forged fingerprint: the value is forgotten
                5. Read-only bypass attempts
                6. Malicious & malformed payloads
    """

    def setUp(self):
        self.value = SecretKeyTool.create_secret_key()
        self.secretKey = SecretKey(secretKeyValue=self.value, readOnly=False)

    def test_security_value_never_exported(self):
        otherKey = SecretKey(secretKeyValue=SecretKeyTool.create_secret_key())
        exportedTexts = [str(self.secretKey), repr(self.secretKey), f"{self.secretKey}", self.secretKey.to_json(), str(self.secretKey.to_dict()), str(self.secretKey.to_bytes()),
                         str(self.secretKey.to_dict(excludeChecksum=True)), str(self.secretKey.diff(otherKey)), str(otherKey.diff(self.secretKey)), str([self.secretKey])]

        for exported in exportedTexts:
            for value in (self.value, self.value.upper(), otherKey.secretKeyValue, self.value[:16], self.value[-16:]):
                assert value not in exported

    def test_security_value_never_in_an_error_message(self):
        for action in (lambda: SecretKey(secretKeyValue=self.value.encode()), lambda: setattr(self.secretKey, "secretKeyValue", [self.value]),
                       lambda: setattr(self.secretKey, "secretKeyFingerprint", self.value), lambda: setattr(self.secretKey.clone(readOnly=True), "secretKeyValue", self.value)):
            with self.assertRaises((TypeError, PermissionError)) as context:
                action()
            assert self.value not in str(context.exception)

    def test_security_value_never_restored(self):
        data = SecretKey().to_dict() | {"secretKeyValue": self.value, "_secretKeyValue": self.value}
        assert SecretKey.__init_from_dict__(data).secretKeyValue == ""

        rebuilt = SecretKey(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert self.value not in str(rebuilt.__dict__)

    def test_security_forged_fingerprint(self):
        assert self.secretKey.from_dict(self.secretKey.to_dict() | {"secretKeyFingerprint": "0000-0000-0000-0000"}) == True
        assert self.secretKey.secretKeyIsLoaded == False
        assert self.secretKey.is_same_secret_key(SecretKey(secretKeyValue=self.value)) == False

    def test_security_readonly_bypass_attempts(self):
        lockedKey = self.secretKey.clone(readOnly=True)
        maliciousDict = SecretKey(secretKeyValue=SecretKeyTool.create_secret_key(), readOnly=False).to_dict()

        for attrName, forgedValue in [("secretKeyValue", "a" * 64), ("secretKeyFingerprint", "forged"), ("secretKeyIsValid", False), ("secretKeyIsLoaded", False), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedKey, attrName, forgedValue)
        assert lockedKey.create_secret_key() == False
        assert lockedKey.update({"secretKeyValue": "a" * 64, "readOnly": False}) == False
        assert lockedKey.from_dict(maliciousDict) == False
        assert lockedKey.from_json(json.dumps(maliciousDict)) == False
        assert lockedKey.secretKeyValue == self.value

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.secretKey.from_json(payload) == False
        for badBytes in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.secretKey.from_bytes(badBytes) == False
        for key, badValue in [("secretKeyFingerprint", b"forged"), ("secretKeyIsValid", 1)]:
            assert self.secretKey.from_dict(self.secretKey.to_dict() | {key: badValue}) == False
        assert self.secretKey.secretKeyValue == self.value
