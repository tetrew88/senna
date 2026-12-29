"""extra import"""
import unittest

"""core imports"""
from classes.tools.userTools.userTool import *
from tests.commons.commonToolTests_f import *

class Test_userTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the UserTool

            heritage:
                CommonToolTests_f

            test list:
                name and token of a visitor
    """

    coreClass = UserTool
    baseData = {"id": 1, "readOnly": False}

    def test_scenario_name_and_token_of_a_visitor(self):
        # the same account, whatever the way to write its name
        accounts = {UserTool.get_user_name_key("Tetrew"): "Tetrew"}
        assert accounts[UserTool.get_user_name_key("TETREW")] == "Tetrew"

        # the visitor keeps the token, the computer only keeps its fingerprint
        token = UserTool.create_session_token()
        sessions = {UserTool.get_token_fingerprint(token): "Tetrew"}
        assert UserTool.check_token_conformity(token) == True
        assert sessions[UserTool.get_token_fingerprint(token)] == "Tetrew"
        assert UserTool.get_token_fingerprint(UserTool.create_session_token()) not in sessions
