"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedResetUserTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetUserTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetUserTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetUserTimeToLive
    target = UserTarget()
    mothers = (UserLifeCycleError,)
    defaultValues = {
        "eventType": "userLifeCycleError",
        "event": "failed reset user time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset user time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset user time to live error"
    }
