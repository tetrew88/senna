"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedDisableChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableChildMode
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "childModeStateError",
        "event": "failed disable child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable child mode error",
        "classDescription": "class contained all basic information/functinality of a failed disable child mode error"
    }
