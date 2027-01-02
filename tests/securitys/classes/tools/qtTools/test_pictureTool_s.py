"""extra import"""
import unittest

"""core imports"""
from classes.tools.qtTools.pictureTool import *
from tests.commons.commonToolTests_s import *

class Test_pictureTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the PictureTool

            heritage:
                CommonToolTests_s

            test list:
                CommonToolTests_s
    """

    coreClass = PictureTool

    def setUp(self):
        self.lockedTool = PictureTool()
