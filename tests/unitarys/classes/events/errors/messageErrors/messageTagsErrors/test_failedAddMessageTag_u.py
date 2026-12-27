"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedAddMessageTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddMessageTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddMessageTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddMessageTag
    target = MessageTarget()
    mothers = (MessageTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "messageTagsError",
        "event": "failed add message tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add message tag error",
        "classDescription": "class contained all basic information/functinality of a failed add message tag error"
    }
