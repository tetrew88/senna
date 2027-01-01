"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.failedUpdateUserRightTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserRightTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserRightTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserRightTags
    target = UserRightTarget()
    mothers = (UserRightTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "userRightTagsError",
        "event": "failed update user right tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user right tags error",
        "classDescription": "class contained all basic information/functinality of a failed update user right tags error"
    }
