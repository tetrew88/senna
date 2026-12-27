"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.networkToolError import *
from classes.tools.networkTools.networkTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkToolError
    target = ToolTarget(NetworkTool)
    mothers = (NetworkToolEvent, ToolError)
    defaultValues = {
        "networkPort": -1,
        "networkAction": "",
        "eventType": "networkToolError",
        "event": "network tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network tool error",
        "classDescription": "class contained all basic information/functinality of all network tool error of the core"
    }
