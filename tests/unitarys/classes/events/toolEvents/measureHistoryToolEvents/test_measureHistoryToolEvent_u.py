"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.measureHistoryToolEvents.measureHistoryToolEvent import *
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryToolEvent
    target = ToolTarget(MeasureHistoryTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "measureHistoryValue": "",
        "measureHistoryOperation": "",
        "eventType": "measureHistoryToolEvent",
        "event": "measure history tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history tool event",
        "classDescription": "class contained all basic information/functinality of all measure history tool event of the core"
    }
