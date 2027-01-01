"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightLifeCycleErrors.userRightLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightLifeCycleError
    target = UserRightTarget()
    mothers = (ClassLifeCycleError, UserRightError)
    defaultValues = {
        "eventType": "userRightLifeCycleError",
        "event": "user right life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user right life cycle error",
        "classDescription": "class contained all basic information/functinality of all user right life cycle error of the core"
    }
