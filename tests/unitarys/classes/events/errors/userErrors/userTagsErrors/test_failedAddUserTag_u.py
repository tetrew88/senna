"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedAddUserTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddUserTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddUserTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddUserTag
    target = UserTarget()
    mothers = (UserTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "userTagsError",
        "event": "failed add user tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add user tag error",
        "classDescription": "class contained all basic information/functinality of a failed add user tag error"
    }
