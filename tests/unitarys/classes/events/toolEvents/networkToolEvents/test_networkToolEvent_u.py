"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.networkToolEvents.networkToolEvent import *
from classes.tools.networkTools.networkTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkToolEvent
    target = ToolTarget(NetworkTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "networkPort": -1,
        "networkAction": "",
        "eventType": "networkToolEvent",
        "event": "network tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network tool event",
        "classDescription": "class contained all basic information/functinality of all network tool event of the core"
    }
