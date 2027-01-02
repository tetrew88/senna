"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeStateError
    target = GraphicThemeTarget()
    mothers = (ClassStateError, GraphicThemeError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "graphicThemeStateError",
        "event": "graphic theme state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme state error",
        "classDescription": "class contained all basic information/functinality of all graphic theme state error of the core"
    }
