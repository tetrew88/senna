"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeStateErrors.failedChangeGraphicThemePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeGraphicThemePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeGraphicThemePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeGraphicThemePriority
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "graphicThemeStateError",
        "event": "failed change graphic theme priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change graphic theme priority error",
        "classDescription": "class contained all basic information/functinality of a failed change graphic theme priority error"
    }
