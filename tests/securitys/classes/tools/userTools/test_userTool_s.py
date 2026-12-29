"""extra import"""
import os
import unittest
from unittest import mock

"""core imports"""
from classes.tools.userTools.userTool import *
from tests.commons.commonToolTests_s import *

class Test_userTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the UserTool

            heritage:
                CommonToolTests_s

            test list:
                token never in its fingerprint
                user of the computer not chosen by the terminal
                too long texts refused
    """

    coreClass = UserTool

    def setUp(self):
        self.lockedTool = UserTool()

    def test_security_token_never_in_its_fingerprint(self):
        token = UserTool.create_session_token()
        fingerprint = UserTool.get_token_fingerprint(token)
        assert len(token) >= 43
        assert token not in fingerprint and token.encode().hex() not in fingerprint

    @unittest.skipIf(platform.system() == "Windows", "windows gives the name of the session")
    def test_security_user_of_the_computer(self):
        name = UserTool.get_system_user_name()

        with mock.patch.dict(os.environ, {"USER": "thief", "LOGNAME": "thief", "USERNAME": "thief"}):
            assert UserTool.get_system_user_name() == name != "thief"

    def test_security_too_long_texts(self):
        text = "a" * 1000000
        assert UserTool.check_user_name_conformity(text) == UserTool.check_token_conformity(text) == UserTool.check_user_address_conformity(text) == False
        assert UserTool.get_user_name_key(text) == UserTool.get_token_fingerprint(text) == ""
