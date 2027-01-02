"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeUnlocked
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme unlocked event",
        "classDescription": "class contained all basic information/functinality of a graphic theme unlocked event"
    }
