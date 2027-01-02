"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedInitializeChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeChildMode
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleError,)
    defaultValues = {
        "eventType": "childModeLifeCycleError",
        "event": "failed initialize child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize child mode error",
        "classDescription": "class contained all basic information/functinality of a failed initialize child mode error"
    }
