"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeActiveError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "graphicThemeStateError",
        "event": "graphic theme active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of graphic theme active error",
        "classDescription": "class contained all basic information/functinality of a graphic theme active error"
    }
