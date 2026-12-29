"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.userTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserTagsError
    target = UserTarget()
    mothers = (ClassTagsError, UserError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "userTagsError",
        "event": "user tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user tags error",
        "classDescription": "class contained all basic information/functinality of all user tags error of the core"
    }
