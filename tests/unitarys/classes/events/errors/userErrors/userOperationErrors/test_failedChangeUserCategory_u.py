"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserCategory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserCategory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserCategory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserCategory
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "userAction": "changeCategory",
        "eventType": "userOperationError",
        "event": "failed change user category",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user category error",
        "classDescription": "class contained all basic information/functinality of a failed change user category error"
    }
