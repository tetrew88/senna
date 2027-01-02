"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.graphicThemeToolEvents.graphicThemeToolEvent import *
from classes.tools.graphicThemeTools.graphicThemeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeToolEvent
    target = ToolTarget(GraphicThemeTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "graphicThemeValue": "",
        "graphicThemeOperation": "",
        "eventType": "graphicThemeToolEvent",
        "event": "graphic theme tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme tool event",
        "classDescription": "class contained all basic information/functinality of all graphic theme tool event of the core"
    }
