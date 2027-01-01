"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightError
    target = UserRightTarget()
    mothers = (UserRightEvent, ClassError)
    defaultValues = {
        "eventType": "userRightError",
        "event": "user right error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right error",
        "classDescription": "class contained all basic information/functinality of all user right error of the core"
    }
