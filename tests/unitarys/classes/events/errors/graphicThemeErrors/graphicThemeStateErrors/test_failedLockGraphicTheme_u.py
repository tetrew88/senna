"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedLockGraphicTheme import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockGraphicTheme_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockGraphicTheme

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockGraphicTheme
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "graphicThemeStateError",
        "event": "failed lock graphic theme",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock graphic theme error",
        "classDescription": "class contained all basic information/functinality of a failed lock graphic theme error"
    }
