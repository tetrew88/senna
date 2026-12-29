"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserStateError
    target = UserTarget()
    mothers = (ClassStateError, UserError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userStateError",
        "event": "user state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user state error",
        "classDescription": "class contained all basic information/functinality of all user state error of the core"
    }
