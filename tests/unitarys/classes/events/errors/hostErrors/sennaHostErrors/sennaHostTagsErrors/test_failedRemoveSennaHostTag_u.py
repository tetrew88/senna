"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedRemoveSennaHostTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSennaHostTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSennaHostTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSennaHostTag
    target = SennaHostTarget()
    mothers = (FailedRemoveHostTag, SennaHostTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "sennaHostTagsError",
        "event": "failed remove senna host tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove senna host tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove senna host tag error"
    }
