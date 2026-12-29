"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedRemoveUserTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveUserTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveUserTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveUserTag
    target = UserTarget()
    mothers = (UserTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "userTagsError",
        "event": "failed remove user tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove user tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove user tag error"
    }
