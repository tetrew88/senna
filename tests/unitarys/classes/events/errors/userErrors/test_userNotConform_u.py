"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_userNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserNotConform
    target = UserTarget()
    mothers = (ClassNotConform, UserError)
    defaultValues = {
        "eventType": "userError",
        "event": "user not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of user not conform error",
        "classDescription": "class contained all basic information/functinality of a user not conform error"
    }
