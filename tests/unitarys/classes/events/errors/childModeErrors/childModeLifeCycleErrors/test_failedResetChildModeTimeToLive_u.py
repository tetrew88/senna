"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedResetChildModeTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetChildModeTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetChildModeTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetChildModeTimeToLive
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleError,)
    defaultValues = {
        "eventType": "childModeLifeCycleError",
        "event": "failed reset child mode time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset child mode time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset child mode time to live error"
    }
