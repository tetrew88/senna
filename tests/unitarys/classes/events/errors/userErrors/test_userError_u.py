"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserError
    target = UserTarget()
    mothers = (UserEvent, ClassError)
    defaultValues = {
        "eventType": "userError",
        "event": "user error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user error",
        "classDescription": "class contained all basic information/functinality of all user error of the core"
    }
