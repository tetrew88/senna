"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightPriorityError
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "userRightStateError",
        "event": "user right priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user right priority error",
        "classDescription": "class contained all basic information/functinality of a user right priority error"
    }
