"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedActivateGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "graphicThemeStateError",
        "event": "failed activate graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed activate graphic theme error"
    }
