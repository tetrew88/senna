"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.commonToolTests_f import *

class Test_deviceScenarioTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the DeviceScenarioTool

            test list:
                CommonToolTests_f
    """

    coreClass = DeviceScenarioTool
    baseData = {"id": 1, "toolId": 5, "toolName": "DeviceScenarioTool", "toolVersion": "1.0.0", "toolConfig": {"safe": True}, "readOnly": False}