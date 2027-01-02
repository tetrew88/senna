"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.graphicThemeReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeReadOnlyError
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "graphicThemeStateError",
        "event": "graphic theme read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of graphic theme read only error",
        "classDescription": "class contained all basic information/functinality of a graphic theme read only error"
    }
