"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemePriorityChanged
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme priority changed event",
        "classDescription": "class contained all basic information/functinality of a graphic theme priority changed event"
    }
