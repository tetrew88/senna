"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedRemoveExternalProcessTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveExternalProcessTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveExternalProcessTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveExternalProcessTag
    target = ExternalProcessTarget()
    mothers = (FailedRemoveProcessTag, ExternalProcessTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "externalProcessTagsError",
        "event": "failed remove external process tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove external process tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove external process tag error"
    }
