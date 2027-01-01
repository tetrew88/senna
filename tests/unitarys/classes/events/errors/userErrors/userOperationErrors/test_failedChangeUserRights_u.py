"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserRights import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserRights_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserRights

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserRights
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "changedUserRightName": "",
        "changedUserRightState": "",
        "userAction": "changeRights",
        "eventType": "userOperationError",
        "event": "failed change user rights",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user rights error",
        "classDescription": "class contained all basic information/functinality of a failed change user rights error"
    }
