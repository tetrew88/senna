"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedChangeGraphicThemeState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeGraphicThemeState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeGraphicThemeState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeGraphicThemeState
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "graphicThemeStateError",
        "event": "failed change graphic theme state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change graphic theme state error",
        "classDescription": "class contained all basic information/functinality of a failed change graphic theme state error"
    }
