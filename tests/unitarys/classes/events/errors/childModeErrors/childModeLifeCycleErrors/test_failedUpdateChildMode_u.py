"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedUpdateChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateChildMode
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleError,)
    defaultValues = {
        "eventType": "childModeLifeCycleError",
        "event": "failed update child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update child mode error",
        "classDescription": "class contained all basic information/functinality of a failed update child mode error"
    }
