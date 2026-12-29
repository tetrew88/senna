"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedInitializeUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeUser
    target = UserTarget()
    mothers = (UserLifeCycleError,)
    defaultValues = {
        "eventType": "userLifeCycleError",
        "event": "failed initialize user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize user error",
        "classDescription": "class contained all basic information/functinality of a failed initialize user error"
    }
