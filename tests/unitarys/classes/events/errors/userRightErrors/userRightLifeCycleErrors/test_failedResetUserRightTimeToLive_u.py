"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedResetUserRightTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetUserRightTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetUserRightTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetUserRightTimeToLive
    target = UserRightTarget()
    mothers = (UserRightLifeCycleError,)
    defaultValues = {
        "eventType": "userRightLifeCycleError",
        "event": "failed reset user right time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset user right time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset user right time to live error"
    }
