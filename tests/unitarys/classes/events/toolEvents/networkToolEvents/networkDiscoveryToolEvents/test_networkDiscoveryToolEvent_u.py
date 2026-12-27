"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.networkDiscoveryToolEvents.networkDiscoveryToolEvent import *
from classes.tools.networkTools.networkDiscoveryTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkDiscoveryToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkDiscoveryToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkDiscoveryToolEvent
    target = ToolTarget(NetworkDiscoveryTool)
    mothers = (NetworkToolEvent,)
    defaultValues = {
        "networkPort": -1,
        "networkAction": "",
        "eventType": "networkDiscoveryToolEvent",
        "event": "network discovery tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network discovery tool event",
        "classDescription": "class contained all basic information/functinality of all network discovery tool event of the core"
    }
