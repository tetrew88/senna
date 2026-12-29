"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedCloneUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneUser
    target = UserTarget()
    mothers = (UserLifeCycleError,)
    defaultValues = {
        "eventType": "userLifeCycleError",
        "event": "failed clone user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone user error",
        "classDescription": "class contained all basic information/functinality of a failed clone user error"
    }
