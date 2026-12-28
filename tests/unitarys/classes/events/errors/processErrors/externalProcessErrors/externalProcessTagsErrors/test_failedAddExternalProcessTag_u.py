"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedAddExternalProcessTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddExternalProcessTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddExternalProcessTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddExternalProcessTag
    target = ExternalProcessTarget()
    mothers = (FailedAddProcessTag, ExternalProcessTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "externalProcessTagsError",
        "event": "failed add external process tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add external process tag error",
        "classDescription": "class contained all basic information/functinality of a failed add external process tag error"
    }
