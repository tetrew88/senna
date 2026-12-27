"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystemTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemTimeToLive
    target = SystemTarget()
    mothers = (SystemLifeCycleError,)
    defaultValues = {
        "eventType": "systemLifeCycleError",
        "event": "failed update system time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update system time to live error"
    }
