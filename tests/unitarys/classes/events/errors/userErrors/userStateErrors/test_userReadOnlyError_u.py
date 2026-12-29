"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserReadOnlyError
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userStateError",
        "event": "user read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user read only error",
        "classDescription": "class contained all basic information/functinality of a user read only error"
    }
