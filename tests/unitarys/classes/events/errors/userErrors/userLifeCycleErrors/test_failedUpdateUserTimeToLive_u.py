"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedUpdateUserTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserTimeToLive
    target = UserTarget()
    mothers = (UserLifeCycleError,)
    defaultValues = {
        "eventType": "userLifeCycleError",
        "event": "failed update user time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update user time to live error"
    }
