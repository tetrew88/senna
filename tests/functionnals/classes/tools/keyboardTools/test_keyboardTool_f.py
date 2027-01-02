"""extra import"""
import unittest

"""core imports"""
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonToolTests_f import *

class Test_keyboardTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the KeyboardTool

            heritage:
                CommonToolTests_f

            test list:
                CommonToolTests_f
    """

    coreClass = KeyboardTool

    baseData = {"id": 1, "toolId": 5, "toolName": "KeyboardTool", "toolVersion": "1.0.0", "toolConfig": {"safe": True}, "readOnly": False}
