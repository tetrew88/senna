"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.failedAddUserRightTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddUserRightTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddUserRightTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddUserRightTag
    target = UserRightTarget()
    mothers = (UserRightTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "userRightTagsError",
        "event": "failed add user right tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add user right tag error",
        "classDescription": "class contained all basic information/functinality of a failed add user right tag error"
    }
