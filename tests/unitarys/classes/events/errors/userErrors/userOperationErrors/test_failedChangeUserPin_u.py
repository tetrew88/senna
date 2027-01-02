"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPin import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserPin_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserPin

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserPin
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "userAction": "changePin",
        "eventType": "userOperationError",
        "event": "failed change user pin",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user pin error",
        "classDescription": "class contained all basic information/functinality of a failed change user pin error"
    }
