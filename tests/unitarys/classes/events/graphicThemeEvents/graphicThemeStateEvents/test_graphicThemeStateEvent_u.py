"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeStateEvent
    target = GraphicThemeTarget()
    mothers = (ClassStateEvent, GraphicThemeEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme state event",
        "classDescription": "class contained all basic information/functinality of a graphic theme state event"
    }
