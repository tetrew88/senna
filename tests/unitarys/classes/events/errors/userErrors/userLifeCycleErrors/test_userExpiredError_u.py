"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.userExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserExpiredError
    target = UserTarget()
    mothers = (UserLifeCycleError,)
    defaultValues = {
        "eventType": "userLifeCycleError",
        "event": "user expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of user expired error",
        "classDescription": "class contained all basic information/functinality of a user expired error"
    }
