"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_userAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserAlreadyExists
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "userAction": "create",
        "eventType": "userOperationError",
        "event": "user already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user already exists error",
        "classDescription": "class contained all basic information/functinality of a user already exists error"
    }
