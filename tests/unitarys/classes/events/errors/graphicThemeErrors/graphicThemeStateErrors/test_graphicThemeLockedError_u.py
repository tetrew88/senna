"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeLockedError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "graphicThemeStateError",
        "event": "graphic theme locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of graphic theme locked error",
        "classDescription": "class contained all basic information/functinality of a graphic theme locked error"
    }
