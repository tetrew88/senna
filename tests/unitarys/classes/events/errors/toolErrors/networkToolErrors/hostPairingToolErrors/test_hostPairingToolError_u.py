"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.networkToolErrors.hostPairingToolErrors.hostPairingToolError import *
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingToolError
    target = ToolTarget(HostPairingTool)
    mothers = (HostPairingToolEvent, NetworkToolError)
    defaultValues = {
        "networkPort": -1,
        "networkAction": "",
        "eventType": "hostPairingToolError",
        "event": "host pairing tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing tool error",
        "classDescription": "class contained all basic information/functinality of all host pairing tool error of the core"
    }
