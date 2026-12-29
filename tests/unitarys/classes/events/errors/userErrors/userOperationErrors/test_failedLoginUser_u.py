"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedLoginUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoginUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoginUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoginUser
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "userAction": "login",
        "eventType": "userOperationError",
        "event": "failed login user",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of failed login user error",
        "classDescription": "class contained all basic information/functinality of a failed login user error"
    }
