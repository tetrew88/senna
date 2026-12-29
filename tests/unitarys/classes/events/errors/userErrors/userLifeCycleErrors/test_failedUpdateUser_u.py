"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedUpdateUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUser
    target = UserTarget()
    mothers = (UserLifeCycleError,)
    defaultValues = {
        "eventType": "userLifeCycleError",
        "event": "failed update user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user error",
        "classDescription": "class contained all basic information/functinality of a failed update user error"
    }
