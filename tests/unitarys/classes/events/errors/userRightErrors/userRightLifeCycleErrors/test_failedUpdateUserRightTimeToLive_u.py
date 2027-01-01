"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedUpdateUserRightTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserRightTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserRightTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserRightTimeToLive
    target = UserRightTarget()
    mothers = (UserRightLifeCycleError,)
    defaultValues = {
        "eventType": "userRightLifeCycleError",
        "event": "failed update user right time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user right time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update user right time to live error"
    }
