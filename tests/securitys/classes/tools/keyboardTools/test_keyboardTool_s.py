"""extra import"""
import unittest

"""core imports"""
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonToolTests_s import *

class Test_keyboardTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the KeyboardTool

            heritage:
                CommonToolTests_s

            test list:
                CommonToolTests_s
    """

    coreClass = KeyboardTool

    def setUp(self):
        self.lockedTool = KeyboardTool()
