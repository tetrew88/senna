"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedDisableGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "graphicThemeStateError",
        "event": "failed disable graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed disable graphic theme error"
    }
