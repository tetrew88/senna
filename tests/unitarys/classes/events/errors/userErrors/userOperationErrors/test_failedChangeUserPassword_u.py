"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPassword import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserPassword_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserPassword

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserPassword
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "userAction": "changePassword",
        "eventType": "userOperationError",
        "event": "failed change user password",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user password error",
        "classDescription": "class contained all basic information/functinality of a failed change user password error"
    }
