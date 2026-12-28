"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedUpdateSennaProcessTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaProcessTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaProcessTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaProcessTags
    target = SennaProcessTarget()
    mothers = (FailedUpdateProcessTags, SennaProcessTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "sennaProcessTagsError",
        "event": "failed update senna process tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna process tags error",
        "classDescription": "class contained all basic information/functinality of a failed update senna process tags error"
    }
