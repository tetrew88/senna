"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.ramToolEvents.ramToolEvent import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamToolEvent
    target = ToolTarget(RamTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "ramValue": "",
        "ramAction": "",
        "eventType": "ramToolEvent",
        "event": "ram tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram tool event",
        "classDescription": "class contained all basic information/functinality of all ram tool event of the core"
    }
