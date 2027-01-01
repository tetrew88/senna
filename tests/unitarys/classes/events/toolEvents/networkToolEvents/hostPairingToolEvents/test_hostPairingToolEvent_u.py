"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.hostPairingToolEvents.hostPairingToolEvent import *
from classes.tools.networkTools.hostPairingTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingToolEvent
    target = ToolTarget(HostPairingTool)
    mothers = (NetworkToolEvent,)
    defaultValues = {
        "networkPort": -1,
        "networkAction": "",
        "eventType": "hostPairingToolEvent",
        "event": "host pairing tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing tool event",
        "classDescription": "class contained all basic information/functinality of all host pairing tool event of the core"
    }
