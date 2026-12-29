"""extra import"""
import unittest

"""core imports"""
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonToolTests_s import *

class Test_passwordTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the PasswordTool

            heritage:
                CommonToolTests_s

            test list:
                password never in its fingerprint
                endless work refused
    """

    coreClass = PasswordTool

    def setUp(self):
        self.lockedTool = PasswordTool()

    def test_security_password_never_in_its_fingerprint(self):
        passwordHash = PasswordTool.create_password_hash("motdepasse")
        assert "motdepasse" not in passwordHash
        assert "motdepasse".encode().hex() not in passwordHash

    def test_security_endless_work_refused(self):
        end = "$" + "ab" * 16 + "$" + "cd" * 32

        for values in ["30$8$1", "15$99$1", "15$8$99", "0$8$1", "15$0$1", "15$8$0", "-1$8$1", "15$8"]:
            assert PasswordTool.read_password_hash(f"scrypt${values}{end}") == {}, values

        for text in [None, 1, "", "md5$15$8$1" + end, "scrypt$15$8$1" + end + "\n", "scrypt$15$8$1$zz$zz"]:
            assert PasswordTool.check_password_hash_conformity(text) == False
