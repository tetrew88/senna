"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonToolTests_f import *

class Test_scenarioTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTool

            test list:
                CommonToolTests_f
    """

    coreClass = ScenarioTool
    baseData = {"id": 1, "toolId": 5, "toolName": "ScenarioTool", "toolVersion": "1.0.0", "toolConfig": {"safe": True}, "readOnly": False}