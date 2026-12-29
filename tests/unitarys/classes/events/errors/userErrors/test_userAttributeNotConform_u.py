"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_userAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserAttributeNotConform
    target = UserTarget()
    mothers = (ClassAttributeNotConform, UserError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "userError",
        "event": "user attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of user attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a user attribute not conform error"
    }
