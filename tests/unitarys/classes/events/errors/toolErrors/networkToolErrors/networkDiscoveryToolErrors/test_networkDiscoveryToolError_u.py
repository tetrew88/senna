"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.networkDiscoveryToolErrors.networkDiscoveryToolError import *
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkDiscoveryToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkDiscoveryToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkDiscoveryToolError
    target = ToolTarget(NetworkDiscoveryTool)
    mothers = (NetworkDiscoveryToolEvent, NetworkToolError)
    defaultValues = {
        "networkPort": -1,
        "networkAction": "",
        "eventType": "networkDiscoveryToolError",
        "event": "network discovery tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network discovery tool error",
        "classDescription": "class contained all basic information/functinality of all network discovery tool error of the core"
    }
