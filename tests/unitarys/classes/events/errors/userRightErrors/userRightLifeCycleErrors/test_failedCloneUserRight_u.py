"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.failedCloneUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneUserRight
    target = UserRightTarget()
    mothers = (UserRightLifeCycleError,)
    defaultValues = {
        "eventType": "userRightLifeCycleError",
        "event": "failed clone user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone user right error",
        "classDescription": "class contained all basic information/functinality of a failed clone user right error"
    }
