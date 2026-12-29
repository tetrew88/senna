"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserPriorityError
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "userStateError",
        "event": "user priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user priority error",
        "classDescription": "class contained all basic information/functinality of a user priority error"
    }
