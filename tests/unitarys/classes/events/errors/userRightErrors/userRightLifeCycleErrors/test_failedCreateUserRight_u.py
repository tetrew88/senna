"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedCreateUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateUserRight
    target = UserRightTarget()
    mothers = (UserRightLifeCycleError,)
    defaultValues = {
        "eventType": "userRightLifeCycleError",
        "event": "failed create user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create user right error",
        "classDescription": "class contained all basic information/functinality of a failed create user right error"
    }
