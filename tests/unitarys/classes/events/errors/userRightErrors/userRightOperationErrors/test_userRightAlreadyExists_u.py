"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightAlreadyExists
    target = UserRightTarget()
    mothers = (UserRightOperationError,)
    defaultValues = {
        "userRightAction": "create",
        "eventType": "userRightOperationError",
        "event": "user right already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user right already exists error",
        "classDescription": "class contained all basic information/functinality of a user right already exists error"
    }
