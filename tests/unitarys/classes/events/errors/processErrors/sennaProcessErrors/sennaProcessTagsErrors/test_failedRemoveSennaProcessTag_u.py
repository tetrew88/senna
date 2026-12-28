"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedRemoveSennaProcessTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSennaProcessTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSennaProcessTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSennaProcessTag
    target = SennaProcessTarget()
    mothers = (FailedRemoveProcessTag, SennaProcessTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "sennaProcessTagsError",
        "event": "failed remove senna process tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove senna process tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove senna process tag error"
    }
