"""extra import"""
import re
from unittest import mock
import unittest

"""core imports"""
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonClassTests_u import *

class Test_passwordTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PasswordTool

            heritage:
                CommonClassTests_u

            test list:
                creation
                check password conformity
                create and check
                known result
                accents
                is password hash old
                pin
    """

    coreClass = PasswordTool

    def setUp(self):
        self.instance = PasswordTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("passwordTool", "PasswordTool", True)

        with self.assertRaises(TypeError):
            PasswordTool(toolName=1)

    def test_check_password_conformity(self):
        for password, answer in [("a" * 8, True), ("a" * 128, True), ("a" * 7, False), ("a" * 129, False), ("", False), (None, False), (b"a" * 8, False), ("\ud800" * 8, False)]:
            assert PasswordTool.check_password_conformity(password) == answer, password

    def test_create_and_check(self):
        passwordHash = PasswordTool.create_password_hash("motdepasse")
        assert re.fullmatch(r"scrypt\$15\$8\$3\$[0-9a-f]{32}\$[0-9a-f]{64}", passwordHash) is not None
        assert PasswordTool.check_password_hash_conformity(passwordHash) == True
        assert PasswordTool.check_password("motdepasse", passwordHash) == True

        for password in ["motdepassE", "motdepasse ", "", None]:
            assert PasswordTool.check_password(password, passwordHash) == False

        assert PasswordTool.create_password_hash("short") == ""
        assert PasswordTool.check_password("motdepasse", "") == False

        with mock.patch.object(PasswordTool, "compute_password_hash", return_value=b""):
            assert PasswordTool.create_password_hash("motdepasse") == ""
            assert PasswordTool.check_password("motdepasse", passwordHash) == False

    def test_known_result(self):
        # example of the document which describes scrypt (RFC 7914)
        result = PasswordTool.compute_password_hash("password", b"NaCl", 10, 8, 16)
        assert result.hex() == "fdbabe1c9d3472007856e7190d01e9fe7c6ad7cbc8237830e77376634b373162"
        assert PasswordTool.compute_password_hash("password", None, 10, 8, 16) == b""

    def test_accents(self):
        # the same letter written in two ways
        passwordHash = PasswordTool.create_password_hash("\u00e9t\u00e9 2026")
        assert PasswordTool.check_password("e\u0301te\u0301 2026", passwordHash) == True

    def test_is_password_hash_old(self):
        old = "scrypt$14$8$1$" + "ab" * 16 + "$" + "cd" * 32
        assert PasswordTool.is_password_hash_old(old) == True
        assert PasswordTool.is_password_hash_old(old.replace("$14$8$1$", "$15$8$3$")) == False
        assert PasswordTool.is_password_hash_old("bad") == False

    def test_pin(self):
        for pin, isConform in [("1234", True), ("12345678", True), ("123", False), ("123456789", False), ("12a4", False), ("١٢٣٤", False), (1234, False), (None, False)]:
            assert PasswordTool.check_pin_conformity(pin) == isConform, pin

        pinHash = PasswordTool.create_pin_hash("1234")
        assert PasswordTool.check_password_hash_conformity(pinHash) == True
        assert (PasswordTool.check_pin("1234", pinHash), PasswordTool.check_pin("4321", pinHash), PasswordTool.check_pin("1234", "bad"), PasswordTool.check_pin(None, pinHash)) == (True, False, False, False)
        assert PasswordTool.create_pin_hash("12") == PasswordTool.create_pin_hash(None) == ""
