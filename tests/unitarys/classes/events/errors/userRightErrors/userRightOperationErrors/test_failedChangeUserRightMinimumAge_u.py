"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.failedChangeUserRightMinimumAge import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserRightMinimumAge_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserRightMinimumAge

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserRightMinimumAge
    target = UserRightTarget()
    mothers = (UserRightOperationError,)
    defaultValues = {
        "userRightAction": "changeMinimumAge",
        "eventType": "userRightOperationError",
        "event": "failed change user right minimum age",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user right minimum age error",
        "classDescription": "class contained all basic information/functinality of a failed change user right minimum age error"
    }
