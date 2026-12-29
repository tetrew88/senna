"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.userLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserLifeCycleError
    target = UserTarget()
    mothers = (ClassLifeCycleError, UserError)
    defaultValues = {
        "eventType": "userLifeCycleError",
        "event": "user life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user life cycle error",
        "classDescription": "class contained all basic information/functinality of all user life cycle error of the core"
    }
