"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.failedRemoveUserRightTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveUserRightTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveUserRightTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveUserRightTag
    target = UserRightTarget()
    mothers = (UserRightTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "userRightTagsError",
        "event": "failed remove user right tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove user right tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove user right tag error"
    }
