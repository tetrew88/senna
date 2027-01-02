"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeConformityChecked
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme conformity checked event",
        "classDescription": "class contained all basic information/functinality of a graphic theme conformity checked event"
    }
