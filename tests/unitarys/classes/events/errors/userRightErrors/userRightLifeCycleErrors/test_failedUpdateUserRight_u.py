"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedUpdateUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserRight
    target = UserRightTarget()
    mothers = (UserRightLifeCycleError,)
    defaultValues = {
        "eventType": "userRightLifeCycleError",
        "event": "failed update user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user right error",
        "classDescription": "class contained all basic information/functinality of a failed update user right error"
    }
