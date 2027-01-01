"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightAttributeNotConform
    target = UserRightTarget()
    mothers = (ClassAttributeNotConform, UserRightError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "userRightError",
        "event": "user right attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of user right attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a user right attribute not conform error"
    }
