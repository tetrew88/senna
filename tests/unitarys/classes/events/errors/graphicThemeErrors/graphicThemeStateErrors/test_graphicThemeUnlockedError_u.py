"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeUnlockedError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "graphicThemeStateError",
        "event": "graphic theme unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of graphic theme unlocked error",
        "classDescription": "class contained all basic information/functinality of a graphic theme unlocked error"
    }
