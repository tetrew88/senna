"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedCreateChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateChildMode
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleError,)
    defaultValues = {
        "eventType": "childModeLifeCycleError",
        "event": "failed create child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create child mode error",
        "classDescription": "class contained all basic information/functinality of a failed create child mode error"
    }
