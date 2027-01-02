"""extra import"""
import unittest

"""core imports"""
from classes.tools.qtTools.pictureTool import *
from tests.commons.commonToolTests_f import *

class Test_pictureTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the PictureTool

            heritage:
                CommonToolTests_f

            test list:
                CommonToolTests_f
    """

    coreClass = PictureTool

    baseData = {"id": 1, "toolId": 5, "toolName": "PictureTool", "toolVersion": "1.0.0", "toolConfig": {"safe": True}, "readOnly": False}
