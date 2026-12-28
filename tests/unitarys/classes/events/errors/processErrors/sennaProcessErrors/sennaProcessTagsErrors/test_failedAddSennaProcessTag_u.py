"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedAddSennaProcessTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSennaProcessTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSennaProcessTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSennaProcessTag
    target = SennaProcessTarget()
    mothers = (FailedAddProcessTag, SennaProcessTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "sennaProcessTagsError",
        "event": "failed add senna process tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add senna process tag error",
        "classDescription": "class contained all basic information/functinality of a failed add senna process tag error"
    }
