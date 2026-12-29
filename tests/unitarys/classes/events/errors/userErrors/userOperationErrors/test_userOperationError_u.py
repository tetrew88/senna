"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserOperationError
    target = UserTarget()
    mothers = (UserOperationEvent, UserError)
    defaultValues = {
        "userAction": "",
        "eventType": "userOperationError",
        "event": "user operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user operation error",
        "classDescription": "class contained all basic information/functinality of all user operation error of the core"
    }
