"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedRemoveProcessTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProcessTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProcessTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProcessTag
    target = ProcessTarget()
    mothers = (ProcessTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "processTagsError",
        "event": "failed remove process tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove process tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove process tag error"
    }
