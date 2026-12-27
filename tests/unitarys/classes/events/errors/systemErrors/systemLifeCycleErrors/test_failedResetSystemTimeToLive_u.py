"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedResetSystemTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetSystemTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetSystemTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetSystemTimeToLive
    target = SystemTarget()
    mothers = (SystemLifeCycleError,)
    defaultValues = {
        "eventType": "systemLifeCycleError",
        "event": "failed reset system time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset system time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset system time to live error"
    }
