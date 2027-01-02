"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedCloneChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneChildMode
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleError,)
    defaultValues = {
        "eventType": "childModeLifeCycleError",
        "event": "failed clone child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone child mode error",
        "classDescription": "class contained all basic information/functinality of a failed clone child mode error"
    }
