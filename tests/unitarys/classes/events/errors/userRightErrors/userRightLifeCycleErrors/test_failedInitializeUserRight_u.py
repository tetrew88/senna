"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedInitializeUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeUserRight
    target = UserRightTarget()
    mothers = (UserRightLifeCycleError,)
    defaultValues = {
        "eventType": "userRightLifeCycleError",
        "event": "failed initialize user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize user right error",
        "classDescription": "class contained all basic information/functinality of a failed initialize user right error"
    }
