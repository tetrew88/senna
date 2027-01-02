"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeInactiveError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "graphicThemeStateError",
        "event": "graphic theme inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of graphic theme inactive error",
        "classDescription": "class contained all basic information/functinality of a graphic theme inactive error"
    }
