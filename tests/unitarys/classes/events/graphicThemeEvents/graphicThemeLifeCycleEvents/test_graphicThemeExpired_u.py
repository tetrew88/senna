"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeExpired
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleEvent,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleEvent",
        "event": "graphic theme expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme expired event",
        "classDescription": "class contained all basic information/functinality of a graphic theme expired event"
    }
