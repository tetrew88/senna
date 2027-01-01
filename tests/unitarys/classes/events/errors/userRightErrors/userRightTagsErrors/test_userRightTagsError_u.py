"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.userRightTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightTagsError
    target = UserRightTarget()
    mothers = (ClassTagsError, UserRightError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "userRightTagsError",
        "event": "user right tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user right tags error",
        "classDescription": "class contained all basic information/functinality of all user right tags error of the core"
    }
