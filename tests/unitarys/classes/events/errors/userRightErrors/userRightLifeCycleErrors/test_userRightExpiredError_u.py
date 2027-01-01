"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.userRightExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightExpiredError
    target = UserRightTarget()
    mothers = (UserRightLifeCycleError,)
    defaultValues = {
        "eventType": "userRightLifeCycleError",
        "event": "user right expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of user right expired error",
        "classDescription": "class contained all basic information/functinality of a user right expired error"
    }
