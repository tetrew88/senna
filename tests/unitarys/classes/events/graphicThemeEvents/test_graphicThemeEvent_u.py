"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeEvent
    target = GraphicThemeTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "graphicThemeEvent",
        "event": "graphic theme event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme event",
        "classDescription": "class contained all basic information/functinality of all graphic theme event of the core"
    }
