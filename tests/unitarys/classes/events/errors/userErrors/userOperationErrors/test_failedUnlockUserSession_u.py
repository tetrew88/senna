"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedUnlockUserSession import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockUserSession_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockUserSession

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockUserSession
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "userAction": "session unlock",
        "eventType": "userOperationError",
        "event": "failed unlock user session",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of failed unlock user session error",
        "classDescription": "class contained all basic information/functinality of a failed unlock user session error"
    }
