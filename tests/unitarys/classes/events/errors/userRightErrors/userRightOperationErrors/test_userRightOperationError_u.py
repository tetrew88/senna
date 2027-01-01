"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightOperationError
    target = UserRightTarget()
    mothers = (UserRightOperationEvent, UserRightError)
    defaultValues = {
        "userRightAction": "",
        "eventType": "userRightOperationError",
        "event": "user right operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right operation error",
        "classDescription": "class contained all basic information/functinality of all user right operation error of the core"
    }
