"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedActivateChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateChildMode
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "childModeStateError",
        "event": "failed activate child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate child mode error",
        "classDescription": "class contained all basic information/functinality of a failed activate child mode error"
    }
