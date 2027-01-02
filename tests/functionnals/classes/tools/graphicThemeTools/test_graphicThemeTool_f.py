"""extra import"""
import unittest

"""core imports"""
from classes.tools.graphicThemeTools.graphicThemeTool import *
from tests.commons.commonToolTests_f import *

class Test_graphicThemeTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeTool

            heritage:
                CommonToolTests_f

            test list:
                CommonToolTests_f
    """

    coreClass = GraphicThemeTool

    baseData = {"id": 1, "toolId": 5, "toolName": "GraphicThemeTool", "toolVersion": "1.0.0", "toolConfig": {"safe": True}, "readOnly": False}
