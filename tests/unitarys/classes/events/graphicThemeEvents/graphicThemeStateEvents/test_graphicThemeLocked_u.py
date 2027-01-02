"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeLocked
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme locked event",
        "classDescription": "class contained all basic information/functinality of a graphic theme locked event"
    }
