"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedUpdateUserTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserTags
    target = UserTarget()
    mothers = (UserTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "userTagsError",
        "event": "failed update user tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user tags error",
        "classDescription": "class contained all basic information/functinality of a failed update user tags error"
    }
