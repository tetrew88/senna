"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedUpdateProcessTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessTags
    target = ProcessTarget()
    mothers = (ProcessTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "processTagsError",
        "event": "failed update process tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process tags error",
        "classDescription": "class contained all basic information/functinality of a failed update process tags error"
    }
