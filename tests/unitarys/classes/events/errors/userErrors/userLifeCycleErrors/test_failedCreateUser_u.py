"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedCreateUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateUser
    target = UserTarget()
    mothers = (UserLifeCycleError,)
    defaultValues = {
        "eventType": "userLifeCycleError",
        "event": "failed create user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create user error",
        "classDescription": "class contained all basic information/functinality of a failed create user error"
    }
