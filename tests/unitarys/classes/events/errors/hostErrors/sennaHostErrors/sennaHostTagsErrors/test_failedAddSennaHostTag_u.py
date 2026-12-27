"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedAddSennaHostTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSennaHostTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSennaHostTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSennaHostTag
    target = SennaHostTarget()
    mothers = (FailedAddHostTag, SennaHostTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "sennaHostTagsError",
        "event": "failed add senna host tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add senna host tag error",
        "classDescription": "class contained all basic information/functinality of a failed add senna host tag error"
    }
