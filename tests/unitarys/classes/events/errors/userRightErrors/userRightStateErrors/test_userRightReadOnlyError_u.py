"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightReadOnlyError
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userRightStateError",
        "event": "user right read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user right read only error",
        "classDescription": "class contained all basic information/functinality of a user right read only error"
    }
