"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedUpdateSennaHostTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaHostTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaHostTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaHostTags
    target = SennaHostTarget()
    mothers = (FailedUpdateHostTags, SennaHostTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "sennaHostTagsError",
        "event": "failed update senna host tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna host tags error",
        "classDescription": "class contained all basic information/functinality of a failed update senna host tags error"
    }
