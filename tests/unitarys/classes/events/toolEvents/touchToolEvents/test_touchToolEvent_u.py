"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.touchToolEvents.touchToolEvent import *
from classes.tools.touchTools.touchTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_touchToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TouchToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TouchToolEvent
    target = ToolTarget(TouchTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "graphicElementName": "",
        "touchGesture": "",
        "eventType": "touchToolEvent",
        "event": "touch tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of touch tool event",
        "classDescription": "class contained all basic information/functinality of all touch tool event of the core"
    }
