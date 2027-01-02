"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeDisabled
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme disabled event",
        "classDescription": "class contained all basic information/functinality of a graphic theme disabled event"
    }
