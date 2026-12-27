"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedUpdateMessageTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMessageTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMessageTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMessageTags
    target = MessageTarget()
    mothers = (MessageTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "messageTagsError",
        "event": "failed update message tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update message tags error",
        "classDescription": "class contained all basic information/functinality of a failed update message tags error"
    }
