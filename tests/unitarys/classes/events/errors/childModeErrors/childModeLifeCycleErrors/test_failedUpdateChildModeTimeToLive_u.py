"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.failedUpdateChildModeTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateChildModeTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateChildModeTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateChildModeTimeToLive
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleError,)
    defaultValues = {
        "eventType": "childModeLifeCycleError",
        "event": "failed update child mode time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update child mode time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update child mode time to live error"
    }
