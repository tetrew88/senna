"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedRemoveMessageTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveMessageTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveMessageTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveMessageTag
    target = MessageTarget()
    mothers = (MessageTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "messageTagsError",
        "event": "failed remove message tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove message tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove message tag error"
    }
