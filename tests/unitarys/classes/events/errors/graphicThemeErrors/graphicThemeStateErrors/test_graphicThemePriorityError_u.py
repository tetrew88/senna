"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemePriorityError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "graphicThemeStateError",
        "event": "graphic theme priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of graphic theme priority error",
        "classDescription": "class contained all basic information/functinality of a graphic theme priority error"
    }
