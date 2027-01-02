"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeActivated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme activated event",
        "classDescription": "class contained all basic information/functinality of a graphic theme activated event"
    }
