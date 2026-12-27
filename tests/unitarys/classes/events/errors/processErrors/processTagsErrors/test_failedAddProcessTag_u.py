"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedAddProcessTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProcessTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProcessTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProcessTag
    target = ProcessTarget()
    mothers = (ProcessTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "processTagsError",
        "event": "failed add process tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add process tag error",
        "classDescription": "class contained all basic information/functinality of a failed add process tag error"
    }
