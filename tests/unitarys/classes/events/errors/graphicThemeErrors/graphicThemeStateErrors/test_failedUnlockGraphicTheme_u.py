"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedUnlockGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "graphicThemeStateError",
        "event": "failed unlock graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed unlock graphic theme error"
    }
