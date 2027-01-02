"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeOperationEvents.graphicThemeOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeOperationEvent
    target = GraphicThemeTarget()
    mothers = (GraphicThemeEvent,)
    defaultValues = {
        "graphicThemeAction": "",
        "eventType": "graphicThemeOperationEvent",
        "event": "graphic theme operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme operation event",
        "classDescription": "class contained all basic information/functinality of all graphic theme operation event of the core"
    }
