"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeStateChanged
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme state changed event",
        "classDescription": "class contained all basic information/functinality of a graphic theme state changed event"
    }
